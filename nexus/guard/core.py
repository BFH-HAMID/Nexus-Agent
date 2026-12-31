"""Pure-Python reference for ``nexus-guard`` (v0.5.0 defensive checks).

Every function here mirrors a command in ``native/nim/nexus_guard.nim``. The
two implementations must produce identical stdout and exit codes; the parity
tests in ``tests/test_v05_guard.py`` enforce that. Nothing in this module
executes, writes, or follows symlinks in the tree it inspects.
"""

from __future__ import annotations

import hashlib
import math
import os
from dataclasses import dataclass, field
from pathlib import Path

VERSION = "0.5.0"

SKIP_DIRS = frozenset({
    ".git", "node_modules", "__pycache__", ".venv", "venv",
    "dist", "build", ".mypy_cache", ".pytest_cache",
})
MAX_SCAN_BYTES = 1024 * 1024
BINARY_SNIFF_BYTES = 4096
ENTROPY_MIN_LEN = 24
ENTROPY_THRESHOLD = 4.3
ALLOW_MARKER = "nexus-guard:allow"
ENTROPY_BODY = frozenset(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/=_-"  # nexus-guard:allow (alphabet constant)
)
QUOTES = frozenset({'"', "'"})
ASSIGN_KEYWORDS = (
    "api_key", "apikey", "api-key", "secret", "password",
    "passwd", "token", "access_key", "access-key",
)

_ALNUM = frozenset(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"  # nexus-guard:allow (alphabet constant)
)
_LOWER_TABLE = {ord(c): ord(c) + 32 for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}  # nexus-guard:allow (alphabet constant)
_LOWER_AZ, _UPPER_AZ, _DIGITS = (
    frozenset("abcdefghijklmnopqrstuvwxyz"),  # nexus-guard:allow (alphabet constant)
    frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),  # nexus-guard:allow (alphabet constant)
    frozenset("0123456789"),
)

_UPPER_DIGITS = _UPPER_AZ | _DIGITS
_LOWER_UPPER_DIGITS = _LOWER_AZ | _UPPER_AZ | _DIGITS

# (name, prefixes, body characters, min body length, max body length)
TOKEN_RULES: tuple[tuple[str, tuple[str, ...], frozenset[str], int, int], ...] = (
    ("aws-access-key-id", ("AKIA", "ASIA"), _UPPER_DIGITS, 16, 16),
    ("github-token", ("ghp_", "gho_", "ghu_", "ghs_", "ghr_"), _LOWER_UPPER_DIGITS, 36, 36),
    ("github-fine-grained-pat", ("github_pat_",), _LOWER_UPPER_DIGITS | {"_"}, 22, 255),
    ("slack-token", ("xoxb-", "xoxa-", "xoxp-", "xoxr-", "xoxs-"),
     _LOWER_UPPER_DIGITS | {"-"}, 10, 200),
    ("google-api-key", ("AIza",), _LOWER_UPPER_DIGITS | {"_", "-"}, 35, 35),
    ("openai-style-key", ("sk-",), _LOWER_UPPER_DIGITS | {"_", "-"}, 32, 200),
)


@dataclass
class Result:
    rc: int
    lines: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def stdout(self) -> str:
        return "".join(line + "\n" for line in self.lines)


def _is_alnum(ch: str) -> bool:
    return ch in _ALNUM


def _ascii_lower(text: str) -> str:
    return text.translate(_LOWER_TABLE)


def _posix(path: str) -> str:
    return path.replace("\\", "/")


# ── sha256 ─────────────────────────────────────────────────────────────────

def sha256_file(path: str | os.PathLike[str]) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def cmd_sha256(files: list[str]) -> Result:
    if not files:
        return Result(2, errors=["usage: nexus-guard sha256 FILE..."])
    out = Result(0)
    for name in files:
        try:
            out.lines.append(f"{sha256_file(name)}\t{_posix(name)}")
        except OSError:
            return Result(2, lines=out.lines, errors=[f"cannot open {name}"])
    return out


# ── file inventory (no symlinks, no skipped dirs) ──────────────────────────

def list_files(root: str | os.PathLike[str]) -> list[str]:
    found: list[str] = []

    def walk(directory: str, rel: str) -> None:
        with os.scandir(directory) as entries:
            for entry in entries:
                name = entry.name
                rel_path = name if not rel else f"{rel}/{name}"
                if entry.is_symlink():
                    continue
                if entry.is_dir(follow_symlinks=False):
                    if name not in SKIP_DIRS:
                        walk(entry.path, rel_path)
                elif entry.is_file(follow_symlinks=False):
                    found.append(rel_path)

    walk(str(root), "")
    found.sort()
    return found


def cmd_manifest(root: str) -> Result:
    out = Result(0)
    for rel in list_files(root):
        full = os.path.join(root, rel)
        digest = sha256_file(full)
        out.lines.append(f"{digest}\t{os.path.getsize(full)}\t{rel}")
    return out


def cmd_verify(root: str, manifest_path: str) -> Result:
    if not os.path.isfile(manifest_path):
        return Result(2, errors=[f"manifest not found: {manifest_path}"])
    expected: dict[str, tuple[str, str]] = {}
    with open(manifest_path, encoding="utf-8", errors="replace") as handle:
        rows = handle.read().split("\n")
    if rows and rows[-1] == "":
        rows.pop()
    for raw in rows:
        parts = raw.split("\t", 2)
        if len(parts) != 3 or len(parts[0]) != 64:
            return Result(2, errors=["malformed manifest line"])
        expected[parts[2]] = (parts[0], parts[1])
    out = Result(0)
    drift = 0
    seen: set[str] = set()
    for rel in list_files(root):
        seen.add(rel)
        if rel not in expected:
            out.lines.append(f"NEW\t{rel}")
            drift += 1
            continue
        if sha256_file(os.path.join(root, rel)) != expected[rel][0]:
            out.lines.append(f"MODIFIED\t{rel}")
            drift += 1
        else:
            out.lines.append(f"OK\t{rel}")
    for rel in expected:
        if rel not in seen:
            out.lines.append(f"MISSING\t{rel}")
            drift += 1
    out.lines.append(f"# drift={drift}")
    out.rc = 1 if drift > 0 else 0
    return out


# ── secret scanner ──────────────────────────────────────────────────────────

def _shannon(text: str) -> float:
    counts = [0] * 256
    for ch in text:
        counts[ord(ch)] += 1
    n = float(len(text))
    bits = 0.0
    for value in counts:
        if value > 0:
            p = value / n
            bits -= p * math.log2(p)
    return bits


def _token_findings(line: str) -> list[str]:
    hits: list[str] = []
    for name, prefixes, body, min_len, max_len in TOKEN_RULES:
        found = False
        for prefix in prefixes:
            pos = line.find(prefix)
            while pos >= 0 and not found:
                before = line[pos - 1] if pos > 0 else " "
                start = pos + len(prefix)
                j = start
                while j < len(line) and line[j] in body and (j - start) < max_len:
                    j += 1
                body_len = j - start
                after = line[j] if j < len(line) else " "
                boundary_after = not (after in body or _is_alnum(after))
                if (not _is_alnum(before)) and min_len <= body_len <= max_len and boundary_after:
                    found = True
                pos = line.find(prefix, pos + 1)
        if found:
            hits.append(name)
    if "-----BEGIN" in line and "PRIVATE KEY-----" in line:  # nexus-guard:allow (detector literal)
        hits.append("private-key-block")
    return hits


def _assignment_finding(line: str) -> bool:
    lower = _ascii_lower(line)
    n = len(line)
    for keyword in ASSIGN_KEYWORDS:
        pos = lower.find(keyword)
        while pos >= 0:
            i = pos + len(keyword)
            limit = min(n, i + 20)
            while i < limit and line[i] not in QUOTES:
                i += 1
            if i < n and line[i] in QUOTES:
                j = i + 1
                while j < n and line[j] not in QUOTES and line[j] != "\n":
                    j += 1
                if j - (i + 1) >= 12 and j < n and line[j] in QUOTES:
                    return True
            pos = lower.find(keyword, pos + 1)
    return False


def _entropy_finding(line: str) -> bool:
    i = 0
    n = len(line)
    while i < n:
        if line[i] in QUOTES:
            j = i + 1
            while j < n and line[j] in ENTROPY_BODY:
                j += 1
            run_len = j - (i + 1)
            if run_len >= ENTROPY_MIN_LEN and j < n and line[j] in QUOTES:
                if _shannon(line[i + 1:j]) >= ENTROPY_THRESHOLD:
                    return True
                i = j + 1
                continue
        i += 1
    return False


def _looks_binary(data: bytes) -> bool:
    return b"\x00" in data[:BINARY_SNIFF_BYTES]


def cmd_scan(root: str) -> Result:
    out = Result(0)
    scanned = 0
    for rel in list_files(root):
        full = os.path.join(root, rel)
        if os.path.getsize(full) > MAX_SCAN_BYTES:
            continue
        with open(full, "rb") as handle:
            raw = handle.read()
        if _looks_binary(raw):
            continue
        scanned += 1
        text = raw.decode("latin-1")
        lines = text.split("\n")
        if lines and lines[-1] == "":
            lines.pop()
        for number, line in enumerate(lines, start=1):
            line = line.rstrip("\r")
            if len(line) > 4000 or ALLOW_MARKER in line:
                continue
            location = f"{_posix(rel)}:{number}"
            for rule in _token_findings(line):
                out.lines.append(f"{location}\t{rule}\ttoken")
            if _assignment_finding(line):
                out.lines.append(f"{location}\tcredential-assignment\tvalue")
            if _entropy_finding(line):
                out.lines.append(f"{location}\thigh-entropy-string\tquoted")
    findings = len(out.lines)
    out.lines.append(f"# findings={findings} files={scanned}")
    out.rc = 1 if findings > 0 else 0
    return out


# ── path confinement ────────────────────────────────────────────────────────

def cmd_confine(root: str, candidate: str) -> Result:
    real_root = os.path.realpath(root)
    if not os.path.isdir(real_root):
        return Result(2, errors=["root is not a directory"])
    joined = candidate if os.path.isabs(candidate) else os.path.join(real_root, candidate)
    norm = os.path.normpath(os.path.abspath(joined))
    prefix = real_root.rstrip("/") + "/"
    if not (norm == real_root or norm.startswith(prefix)):
        return Result(1, lines=["deny\toutside-root"])
    rest = norm[len(real_root):].strip("/")
    current = real_root
    if rest:
        for part in rest.split("/"):
            current = os.path.join(current, part)
            if os.path.islink(current):
                return Result(1, lines=[f"deny\tsymlink-component\t{_posix(current)}"])
    return Result(0, lines=[f"ok\t{_posix(norm)}"])


def run_python(command: str, args: list[str]) -> Result:
    """Dispatch a guard command with the reference implementation."""
    if command == "version":
        return Result(0, lines=[VERSION])
    if command == "sha256":
        return cmd_sha256(args)
    if command == "manifest" and len(args) == 1:
        return cmd_manifest(args[0])
    if command == "verify" and len(args) == 2:
        return cmd_verify(args[0], args[1])
    if command == "scan" and len(args) == 1:
        return cmd_scan(args[0])
    if command == "confine" and len(args) == 2:
        return cmd_confine(args[0], args[1])
    return Result(2, errors=["usage: nexus-guard sha256|manifest|verify|scan|confine ..."])


__all__ = [
    "VERSION", "Result", "TOKEN_RULES", "list_files", "run_python", "sha256_file",
    "cmd_sha256", "cmd_manifest", "cmd_verify", "cmd_scan", "cmd_confine",
]
