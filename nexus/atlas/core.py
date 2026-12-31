"""Static Python codebase graph built with ``ast`` only (no runtime imports).

Capabilities
------------
* ``symbols``: functions, classes, methods and module-level assignments with
  line ranges and cyclomatic-ish complexity.
* ``imports``: internal + external import edges between files.
* ``references``: name occurrences that link call sites to definitions.
* ``impact(symbol)``: transitive reverse-dependency closure (who breaks if I
  change this?).
* ``dead_code``: private/unglobally-referenced definitions as a review list.
* ``metrics``: files, symbols, edges, complexity hotspots, external libraries.
"""

from __future__ import annotations

import ast
import json
import re
from collections import defaultdict, deque
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "build", "dist",
             ".mypy_cache", ".pytest_cache", ".ruff_cache", ".tox", "out", "target"}
BUILTINS = set(dir(__builtins__)) if isinstance(__builtins__, dict) else set(dir(__builtins__))


@dataclass(frozen=True)
class Symbol:
    name: str
    qualname: str
    kind: str            # function | class | method | assignment
    file: str
    line: int
    end_line: int
    complexity: int = 1
    docstring: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Edge:
    source: str          # file or qualified symbol
    target: str
    kind: str            # import | call | inherit | attribute
    line: int = 0

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class FileNode:
    path: str
    lines: int
    symbols: list[str] = field(default_factory=list)
    imports: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


_MATCH_CASE = getattr(ast, "match_case", getattr(ast, "MatchCase", ()))


def _complexity(node: ast.AST) -> int:
    score = 1
    decision_nodes = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler,
                      ast.With, ast.AsyncWith, ast.IfExp, ast.comprehension, ast.Assert)
    if isinstance(_MATCH_CASE, type):
        decision_nodes = (*decision_nodes, _MATCH_CASE)
    for child in ast.walk(node):
        if isinstance(child, decision_nodes):
            score += 1
        elif isinstance(child, ast.BoolOp):
            score += len(child.values) - 1
    return score


def _first_doc(node: ast.AST) -> str:
    try:
        doc = ast.get_docstring(node)
    except (TypeError, ValueError):
        return ""
    return (doc or "").strip().splitlines()[0][:160] if doc else ""


def _module_name(path: Path, root: Path) -> str:
    rel = path.relative_to(root).with_suffix("")
    parts = [p for p in rel.parts if p != "__init__"]
    return ".".join(parts)


def _resolve_import(module: str, root: Path, package_roots: set[str]) -> str | None:
    if not module:
        return None
    candidates: list[str] = []
    matched_pkg = False
    for pkg in sorted(package_roots, key=len, reverse=True):
        if module == pkg or module.startswith(pkg + "."):
            tail = module[len(pkg):].lstrip(".")
            base = f"{pkg}/{tail.replace('.', '/')}"
            candidates.extend([f"{base}.py", f"{base}/__init__.py"])
            matched_pkg = True
            break
    if not matched_pkg:
        base = module.replace(".", "/")
        candidates.extend([f"{base}.py", f"{base}/__init__.py"])
    for rel in candidates:
        if (root / rel).is_file():
            return rel
    return None


class Atlas:
    """Queryable graph of a Python tree."""

    def __init__(self, root: Path):
        self.root = Path(root).resolve()
        self.files: dict[str, FileNode] = {}
        self.symbols: dict[str, Symbol] = {}
        self.symbols_by_name: dict[str, list[Symbol]] = defaultdict(list)
        self.edges: list[Edge] = []
        self._reverse_imports: dict[str, set[str]] = defaultdict(set)
        self._reverse_refs: dict[str, set[str]] = defaultdict(set)
        self.external_imports: set[str] = set()

    def index(self, paths: Iterable[Path] | None = None,
              *, include_tests: bool = False) -> "Atlas":
        files = list(paths) if paths is not None else self._discover(include_tests=include_tests)
        sources: dict[str, str] = {}
        trees: dict[str, ast.Module] = {}
        package_roots: set[str] = set()

        for path in sorted(files):
            rel = path.relative_to(self.root).as_posix()
            try:
                text = path.read_text(encoding="utf-8")
                tree = ast.parse(text, filename=rel)
            except (OSError, UnicodeDecodeError, SyntaxError):
                continue
            sources[rel] = text
            trees[rel] = tree
            module = _module_name(path, self.root)
            if path.name == "__init__.py" and module:
                package_roots.add(module)

        for rel, tree in trees.items():
            path = self.root / rel
            node = FileNode(path=rel, lines=len(sources[rel].splitlines()))
            self.files[rel] = node
            prefix = _module_name(path, self.root)

            # imports
            for item in ast.walk(tree):
                modules: list[str] = []
                if isinstance(item, ast.Import):
                    modules = [a.name for a in item.names]
                elif isinstance(item, ast.ImportFrom) and item.module:
                    level = item.level or 0
                    if level:
                        base = prefix.split(".")
                        if path.name != "__init__.py":
                            base = base[:-1]
                        base = base[:max(0, len(base) - level + 1)]
                        modules = [".".join([*base, item.module])]
                    elif item.module:
                        modules = [item.module]
                for mod in modules:
                    node.imports.append(mod)
                    resolved = _resolve_import(mod, self.root, package_roots)
                    if resolved and resolved != rel:
                        self.edges.append(Edge(rel, resolved, "import", getattr(item, "lineno", 0)))
                        self._reverse_imports[resolved].add(rel)
                    else:
                        top = mod.split(".")[0]
                        if top and top not in package_roots and top not in BUILTINS:
                            self.external_imports.add(top)

            # definitions
            self._collect_defs(tree, rel, prefix, node)

        # name references (function/class names referenced anywhere in source)
        defined_names = {s.name: s for s in self.symbols.values()}
        for rel, tree in trees.items():
            for item in ast.walk(tree):
                name = None
                if isinstance(item, ast.Name) and isinstance(item.ctx, ast.Load):
                    name = item.id
                elif isinstance(item, ast.Attribute):
                    name = item.attr
                if name and name in defined_names:
                    for sym in self.symbols_by_name.get(name, []):
                        if sym.file != rel and name not in {"main", "run", "get", "set", "load"}:
                            self._reverse_refs[sym.qualname].add(rel)
                            self.edges.append(Edge(rel, sym.qualname, "call", getattr(item, "lineno", 0)))
        return self

    def _collect_defs(self, tree: ast.Module, rel: str, prefix: str, node: FileNode) -> None:
        def visit(body: list[ast.stmt], scope: list[str]) -> None:
            for stmt in body:
                if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    qual = ".".join([*([prefix] if prefix else []), *scope, stmt.name])
                    kind = "class" if isinstance(stmt, ast.ClassDef) else (
                        "method" if scope else "function")
                    sym = Symbol(
                        name=stmt.name, qualname=qual, kind=kind, file=rel,
                        line=stmt.lineno, end_line=getattr(stmt, "end_lineno", stmt.lineno),
                        complexity=_complexity(stmt), docstring=_first_doc(stmt),
                    )
                    self.symbols[qual] = sym
                    self.symbols_by_name[stmt.name].append(sym)
                    node.symbols.append(qual)
                    if isinstance(stmt, ast.ClassDef):
                        for base in stmt.bases:
                            if isinstance(base, ast.Name):
                                self.edges.append(Edge(qual, base.id, "inherit", base.lineno))
                        visit(stmt.body, [*scope, stmt.name])
                elif isinstance(stmt, ast.Assign):
                    for target in stmt.targets:
                        if isinstance(target, ast.Name) and target.id.isupper():
                            qual = ".".join([*([prefix] if prefix else []), *scope, target.id])
                            sym = Symbol(target.id, qual, "assignment", rel, stmt.lineno,
                                         getattr(stmt, "end_lineno", stmt.lineno))
                            self.symbols[qual] = sym
                            self.symbols_by_name[target.id].append(sym)
                            node.symbols.append(qual)

        visit(tree.body, [])

    def _discover(self, *, include_tests: bool) -> list[Path]:
        out: list[Path] = []
        for path in self.root.rglob("*.py"):
            if any(part in SKIP_DIRS for part in path.relative_to(self.root).parts):
                continue
            if not include_tests and ("tests" in path.parts or path.name.startswith("test_")):
                continue
            out.append(path)
        return out

    def find(self, query: str, *, limit: int = 50) -> list[dict[str, Any]]:
        needle = query.strip().lower()
        hits: list[Symbol] = []
        for sym in self.symbols.values():
            if needle in sym.name.lower() or needle in sym.qualname.lower():
                hits.append(sym)
        hits.sort(key=lambda s: (abs(len(s.name) - len(needle)), s.qualname))
        return [s.to_dict() for s in hits[:limit]]

    def impact(self, query: str, *, max_depth: int = 4) -> dict[str, Any]:
        """Files and symbols affected by changing ``query`` (a file or symbol)."""
        target = query.strip()
        if target in self.files:
            direct = sorted(self._reverse_imports.get(target, set())
                            | self._reverse_refs.get(target, set()))
            queue = deque([(target, 0)])
            seen = {target}
            chain: list[dict[str, Any]] = []
            while queue:
                cur, depth = queue.popleft()
                if depth >= max_depth:
                    continue
                for nxt in self._reverse_imports.get(cur, set()) | self._reverse_refs.get(cur, set()):
                    if nxt not in seen:
                        seen.add(nxt)
                        chain.append({"from": nxt, "to": cur, "depth": depth + 1})
                        queue.append((nxt, depth + 1))
            return {"target": target, "kind": "file", "direct": direct,
                    "transitive": sorted(seen - {target}), "chain": chain,
                    "risk": "high" if len(seen) > 10 else "medium" if len(seen) > 3 else "low"}
        matched = self.find(target, limit=1)
        if not matched:
            return {"target": target, "kind": "unknown", "direct": [], "transitive": [],
                    "chain": [], "risk": "unknown"}
        qual = matched[0]["qualname"]
        direct = sorted({e.source for e in self.edges if e.target == qual and e.kind == "call"})
        return {"target": qual, "kind": "symbol", "direct": direct,
                "transitive": direct, "chain": [{"from": d, "to": qual, "depth": 1} for d in direct],
                "risk": "high" if len(direct) > 8 else "medium" if direct else "low"}

    def dead_code(self, *, limit: int = 100) -> list[dict[str, Any]]:
        """Private functions/methods never referenced outside their defining file."""
        used = {e.target for e in self.edges if e.kind == "call"}
        out: list[dict[str, Any]] = []
        for sym in self.symbols.values():
            if sym.kind not in {"function", "method"} or sym.name.startswith("__"):
                continue
            if sym.qualname in used or sym.name in {"main", "command", "add_parser"}:
                continue
            if sym.name.startswith("_") or self._reverse_refs.get(sym.qualname):
                out.append(sym.to_dict())
        out.sort(key=lambda s: (s["file"], s["line"]))
        return out[:limit]

    def hotspots(self, *, limit: int = 20) -> list[dict[str, Any]]:
        rows = [s.to_dict() for s in self.symbols.values() if s.complexity >= 12]
        rows.sort(key=lambda s: (-s["complexity"], s["qualname"]))
        return rows[:limit]

    def metrics(self) -> dict[str, Any]:
        by_kind: dict[str, int] = {}
        for sym in self.symbols.values():
            by_kind[sym.kind] = by_kind.get(sym.kind, 0) + 1
        return {
            "root": str(self.root),
            "files": len(self.files),
            "lines": sum(f.lines for f in self.files.values()),
            "symbols": len(self.symbols),
            "by_kind": by_kind,
            "edges": len(self.edges),
            "external_imports": sorted(self.external_imports),
            "hotspots": len([s for s in self.symbols.values() if s.complexity >= 12]),
        }

    def to_dict(self) -> dict[str, Any]:
        return {"metrics": self.metrics(),
                "files": [f.to_dict() for f in self.files.values()],
                "symbols": [s.to_dict() for s in self.symbols.values()],
                "edges": [e.to_dict() for e in self.edges]}


def build_atlas(root: Path, *, include_tests: bool = False) -> Atlas:
    return Atlas(root).index(include_tests=include_tests)


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
