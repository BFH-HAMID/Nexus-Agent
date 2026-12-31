"""v0.5.0 defensive checks: Python reference, native parity, and CLI wiring.

Parity tests run whenever the Nim ``nexus-guard`` binary is built (``sh native/build.sh``).
They are skipped, not failed, on machines without it.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

import pytest

from nexus.guard import core
from nexus.guard.native import find_binary, run_binary, run_guard
from nexus.guard.core import cmd_confine, cmd_manifest, cmd_scan, cmd_sha256, cmd_verify, run_python

NATIVE = find_binary("nexus-guard")
needs_native = pytest.mark.skipif(NATIVE is None, reason="nexus-guard not built (sh native/build.sh)")

AWS = "AKIA" + "ABCDEFGHIJKLMNOP"
GITHUB = "ghp_" + "a" * 36
GOOGLE = "AIza" + "A1" * 17 + "A"
SLACK = "xoxb-1234567890-abcdef"
OPENAI = "sk-" + "a" * 32


@pytest.fixture()
def secret_tree(tmp_path: Path) -> Path:
    root = tmp_path / "tree"
    (root / "sub").mkdir(parents=True)
    (root / ".git").mkdir()
    (root / "node_modules" / "pkg").mkdir(parents=True)
    (root / "secrets.env").write_text(
        "\n".join([
            f"AWS_KEY={AWS}",
            f'gh = "{GITHUB}"',
            f"google={GOOGLE}",
            f"slack={SLACK}",
            'password = "hunter2hunter2!!"',
            "api_key: 'short'",
            "-----BEGIN RSA PRIVATE KEY-----",
            'blob = "Zx9Qm2Lp8Vr4Tw7Ys1Ub6Nc3Hd5Jf0Ge"',
            'flat = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"',
            f'example = "{AWS}" # nexus-guard:allow',
            "",
        ]),
        encoding="utf-8",
    )
    (root / "sub" / "code.py").write_text(f"KEY = '{OPENAI}'\n", encoding="utf-8")
    (root / "node_modules" / "pkg" / "leak.txt").write_text(AWS, encoding="utf-8")
    (root / ".git" / "leak").write_text(AWS, encoding="utf-8")
    (root / "image.dat").write_bytes(b"\x00\x01" + AWS.encode())
    return root


def test_sha256_matches_hashlib_for_edge_sizes(tmp_path: Path) -> None:
    for size in (0, 1, 55, 56, 63, 64, 65, 127, 128, 1000, 65536, 300_003):
        target = tmp_path / f"blob-{size}.bin"
        target.write_bytes(os.urandom(size))
        result = cmd_sha256([str(target)])
        assert result.rc == 0
        digest, name = result.lines[0].split("\t", 1)
        assert digest == hashlib.sha256(target.read_bytes()).hexdigest()
        assert name == str(target)


def test_sha256_missing_file_is_an_error(tmp_path: Path) -> None:
    result = cmd_sha256([str(tmp_path / "nope.bin")])
    assert result.rc == 2
    assert result.errors and "cannot open" in result.errors[0]


def test_scan_detects_each_token_family(secret_tree: Path) -> None:
    result = cmd_scan(str(secret_tree))
    rules = {line.split("\t")[1] for line in result.lines if not line.startswith("#")}
    assert {"aws-access-key-id", "github-token", "google-api-key", "slack-token",
            "private-key-block", "credential-assignment", "high-entropy-string"} <= rules
    assert "openai-style-key" in rules
    assert result.rc == 1


def test_scan_never_prints_secret_values(secret_tree: Path) -> None:
    text = cmd_scan(str(secret_tree)).stdout
    for value in (AWS, GITHUB, GOOGLE, SLACK, OPENAI, "hunter2"):
        assert value not in text


def test_scan_skips_vcs_deps_binaries_and_allow_marked_lines(secret_tree: Path) -> None:
    text = cmd_scan(str(secret_tree)).stdout
    assert ".git" not in text
    assert "node_modules" not in text
    assert "image.dat" not in text
    assert "secrets.env:10" not in text  # the line carrying nexus-guard:allow


def test_clean_tree_scan_exits_zero(tmp_path: Path) -> None:
    (tmp_path / "readme.md").write_text("nothing sensitive here\n", encoding="utf-8")
    result = cmd_scan(str(tmp_path))
    assert result.rc == 0
    assert result.lines == ["# findings=0 files=1"]


def test_manifest_verify_roundtrip_and_drift(tmp_path: Path) -> None:
    root = tmp_path / "root"
    (root / "a").mkdir(parents=True)
    (root / "a" / "x.txt").write_text("one", encoding="utf-8")
    (root / "z.txt").write_text("three", encoding="utf-8")
    manifest = tmp_path / "manifest.tsv"
    manifest.write_text("\n".join(cmd_manifest(str(root)).lines) + "\n", encoding="utf-8")

    clean = cmd_verify(str(root), str(manifest))
    assert clean.rc == 0 and clean.lines[-1] == "# drift=0"

    (root / "a" / "x.txt").write_text("tampered", encoding="utf-8")
    (root / "z.txt").unlink()
    (root / "new.txt").write_text("hello", encoding="utf-8")
    drift = cmd_verify(str(root), str(manifest))
    assert drift.rc == 1
    assert "MODIFIED\ta/x.txt" in drift.lines
    assert "MISSING\tz.txt" in drift.lines
    assert "NEW\tnew.txt" in drift.lines
    assert drift.lines[-1] == "# drift=3"


def test_manifest_ignores_symlinks(tmp_path: Path) -> None:
    root = tmp_path / "root"
    root.mkdir()
    (root / "real.txt").write_text("x", encoding="utf-8")
    try:
        os.symlink(tmp_path / "real.txt", root / "link.txt")
    except (OSError, NotImplementedError):
        pytest.skip("symlinks unavailable")
    rels = [line.split("\t")[2] for line in cmd_manifest(str(root)).lines]
    assert rels == ["real.txt"]


def test_confine_blocks_traversal_and_symlink_components(tmp_path: Path) -> None:
    root = tmp_path / "root"
    (root / "inside").mkdir(parents=True)
    (root / "inside" / "f.txt").write_text("ok", encoding="utf-8")
    assert cmd_confine(str(root), "inside/f.txt").rc == 0
    assert cmd_confine(str(root), "../escape.txt").lines == ["deny\toutside-root"]
    try:
        os.symlink(tmp_path, root / "jump")
    except (OSError, NotImplementedError):
        pytest.skip("symlinks unavailable")
    denied = cmd_confine(str(root), "jump/anything")
    assert denied.rc == 1
    assert denied.lines[0].startswith("deny\tsymlink-component\t")


def test_unknown_command_is_usage_error() -> None:
    assert run_python("explode", []).rc == 2
    assert run_python("scan", []).rc == 2


@needs_native
def test_native_matches_python_on_secret_tree(secret_tree: Path) -> None:
    for command, args in (("scan", [str(secret_tree)]),):
        native = run_binary(NATIVE, [command, *args])
        python = run_python(command, args)
        assert native.rc == python.rc
        assert native.stdout == python.stdout


@needs_native
def test_native_matches_python_on_manifest_and_verify(tmp_path: Path) -> None:
    root = tmp_path / "root"
    (root / "d" / "e").mkdir(parents=True)
    (root / "d" / "e" / "f.txt").write_bytes(os.urandom(70_000))
    (root / "g.bin").write_bytes(b"")
    native_manifest = run_binary(NATIVE, ["manifest", str(root)])
    python_manifest = run_python("manifest", [str(root)])
    assert native_manifest.stdout == python_manifest.stdout
    manifest = tmp_path / "m.tsv"
    manifest.write_text(python_manifest.stdout, encoding="utf-8")
    (root / "g.bin").write_bytes(b"x")
    native_verify = run_binary(NATIVE, ["verify", str(root), str(manifest)])
    python_verify = run_python("verify", [str(root), str(manifest)])
    assert native_verify.rc == python_verify.rc == 1
    assert native_verify.stdout == python_verify.stdout


@needs_native
def test_native_matches_python_on_sha256_and_confine(tmp_path: Path, secret_tree: Path) -> None:
    blob = tmp_path / "blob.bin"
    blob.write_bytes(os.urandom(12345))
    assert run_binary(NATIVE, ["sha256", str(blob)]).stdout == run_python("sha256", [str(blob)]).stdout
    for candidate in ("sub/code.py", "../outside", "sub/../secrets.env"):
        native = run_binary(NATIVE, ["confine", str(secret_tree), candidate])
        python = run_python("confine", [str(secret_tree), candidate])
        assert (native.rc, native.stdout) == (python.rc, python.stdout), candidate


@needs_native
def test_engine_auto_prefers_native(secret_tree: Path) -> None:
    result, engine = run_guard("scan", [str(secret_tree)], engine="auto")
    assert engine == "native"
    assert result.stdout == run_python("scan", [str(secret_tree)]).stdout


def test_engine_python_always_available(secret_tree: Path) -> None:
    result, engine = run_guard("scan", [str(secret_tree)], engine="python")
    assert engine == "python"
    assert result.rc == 1


def test_list_files_is_sorted_and_relative(secret_tree: Path) -> None:
    files = core.list_files(secret_tree)
    assert files == sorted(files)
    assert all(not f.startswith("/") for f in files)
    assert "sub/code.py" in files


def test_cli_status_and_scan(capsys: pytest.CaptureFixture[str], secret_tree: Path) -> None:
    from nexus.cli import main

    assert main(["guard", "status"]) == 0
    assert "nexus-guard" in capsys.readouterr().out
    assert main(["guard", "scan", str(secret_tree), "--engine", "python"]) == 1
    assert "aws-access-key-id" in capsys.readouterr().out


def test_cli_rejects_bad_usage(capsys: pytest.CaptureFixture[str]) -> None:
    from nexus.cli import main

    assert main(["guard", "verify", "only-one-arg"]) == 2
    assert "usage" in capsys.readouterr().err


def test_sentinel_reports_missing_binary_cleanly(monkeypatch: pytest.MonkeyPatch,
                                                  capsys: pytest.CaptureFixture[str]) -> None:
    from nexus.cli import main

    monkeypatch.setenv("NEXUS_SENTINEL_BIN", "/nonexistent/nexus-sentinel")
    monkeypatch.setattr("nexus.guard.native.REPO_ROOT", Path("/nonexistent-root"))
    monkeypatch.setattr("nexus.guard.native.shutil.which", lambda _name: None)
    assert main(["sentinel", "version"]) == 2
    assert "not found" in capsys.readouterr().err
