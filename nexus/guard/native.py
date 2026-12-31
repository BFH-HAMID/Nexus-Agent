"""Locate and run the native ``nexus-guard`` (Nim) and ``nexus-sentinel`` (Rust) binaries.

Lookup order: ``NEXUS_GUARD_BIN`` / ``NEXUS_SENTINEL_BIN``, then the repo's
``native/bin/`` build output, then ``PATH``. Binaries are optional: when
``nexus-guard`` is missing the pure-Python reference runs instead, and when
``nexus-sentinel`` is missing its command reports how to build it.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

from .core import Result, run_python

REPO_ROOT = Path(__file__).resolve().parents[2]
GUARD_ENV = "NEXUS_GUARD_BIN"
SENTINEL_ENV = "NEXUS_SENTINEL_BIN"
BUILD_HINT = "build with: sh native/build.sh (needs nim >= 2.2 and cargo)"


def find_binary(name: str) -> Path | None:
    env_name = GUARD_ENV if name == "nexus-guard" else SENTINEL_ENV
    exe = name + (".exe" if os.name == "nt" else "")
    candidates: list[Path] = []
    if os.environ.get(env_name):
        candidates.append(Path(os.environ[env_name]))
    candidates.append(REPO_ROOT / "native" / "bin" / exe)
    which = shutil.which(name)
    if which:
        candidates.append(Path(which))
    for candidate in candidates:
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return candidate
    return None


def run_binary(binary: Path, args: list[str], timeout: int = 600) -> Result:
    proc = subprocess.run(
        [str(binary), *args],
        capture_output=True,
        timeout=timeout,
        check=False,
    )
    stdout = proc.stdout.decode("utf-8", errors="surrogateescape")
    rows = stdout.split("\n")
    if rows and rows[-1] == "":
        rows.pop()
    errors = [line for line in proc.stderr.decode("utf-8", errors="replace").split("\n") if line]
    return Result(proc.returncode, rows, errors)


def run_guard(command: str, args: list[str], engine: str = "auto") -> tuple[Result, str]:
    """Run a guard command. Returns ``(result, engine_used)``."""
    if engine not in {"auto", "native", "python"}:
        return Result(2, errors=[f"unknown engine: {engine}"]), "none"
    if engine in {"auto", "native"}:
        binary = find_binary("nexus-guard")
        if binary is not None:
            return run_binary(binary, [command, *args]), "native"
        if engine == "native":
            return Result(2, errors=[f"nexus-guard binary not found; {BUILD_HINT}"]), "none"
    return run_python(command, args), "python"


def run_sentinel(args: list[str]) -> Result:
    binary = find_binary("nexus-sentinel")
    if binary is None:
        return Result(2, errors=[f"nexus-sentinel binary not found; {BUILD_HINT}"])
    return run_binary(binary, args)


def guard_status() -> dict[str, object]:
    guard = find_binary("nexus-guard")
    sentinel = find_binary("nexus-sentinel")
    return {
        "guard_native": str(guard) if guard else "",
        "sentinel_native": str(sentinel) if sentinel else "",
        "guard_engine_default": "native" if guard else "python",
        "sentinel_available": sentinel is not None,
    }


__all__ = ["find_binary", "guard_status", "run_binary", "run_guard", "run_sentinel"]
