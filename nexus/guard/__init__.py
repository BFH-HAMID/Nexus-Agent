"""Defensive file-system and secret checks (v0.5.0).

``nexus guard`` runs the native Nim ``nexus-guard`` when it is built and falls
back to the pure-Python reference otherwise. ``nexus sentinel`` runs the Rust
``nexus-sentinel`` mass-change detector. Both are read-only.
"""

from .core import Result, list_files, run_python, sha256_file
from .native import find_binary, guard_status, run_guard, run_sentinel

__all__ = [
    "Result", "find_binary", "guard_status", "list_files", "run_guard",
    "run_python", "run_sentinel", "sha256_file",
]
