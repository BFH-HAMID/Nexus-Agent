"""Offline property/fuzz/mutation testing harness for pure Python functions.

The lab imports a target callable (from a ``module:function`` spec), generates
deterministic edge-case inputs from a declarative profile, checks invariants
("never raises", "output is JSON-serialisable", "idempotent on repeat",
"output type stable"), and optionally applies simple source mutations to
measure whether a test suite notices the change (mutation score).

Nothing here executes shell commands or untrusted network calls. Targets are
loaded with ``importlib`` from the current workspace, so use only code you
trust — the same trust boundary as running its tests.
"""

from __future__ import annotations

import ast
import copy
import json
import random
import string
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Callable

PROFILES = ("text", "int", "list", "dict", "mixed")


@dataclass(frozen=True)
class PropertyCheck:
    name: str
    check: str           # no_raise | deterministic | json_safe | type_stable | length_bounded
    enabled: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class PropertyResult:
    target: str
    profile: str
    cases: int
    passed: int
    failures: list[dict[str, Any]] = field(default_factory=list)
    duration: float = 0.0

    @property
    def ok(self) -> bool:
        return not self.failures

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "ok": self.ok}


@dataclass(frozen=True)
class Mutation:
    id: str
    file: str
    line: int
    description: str
    killed: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def fuzz_inputs(profile: str, *, count: int = 24, seed: int = 2026) -> list[tuple[tuple[Any, ...], dict[str, Any]]]:
    """Deterministic edge-case corpus for one argument profile."""
    rng = random.Random(seed)
    alphabet = string.ascii_letters + string.digits + " \t-_/.:@"
    texts = ["", " ", "a", "hello world", " Bangla টেস্ট ", "x" * 300, "../etc/passwd",
             "0000", "True", "null", "\n\t", *[
                 "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 24)))
                 for _ in range(max(0, count - 12))]]
    ints = [0, 1, -1, 2, -99, 10**6, 10**12, *[rng.randint(-10_000, 10_000)
                                               for _ in range(max(0, count - 7))]]
    lists = [[], [1], [1, 2, 3], ["a", "b"], [None], [{}], [[]],
             *[[rng.randint(-10, 10) for _ in range(rng.randint(1, 8))]
               for _ in range(max(0, count - 7))]]
    dicts = [{}, {"a": 1}, {"key": "value", "n": 0}, {"nested": {"x": [1, 2]}},
             *[{f"k{i}": rng.choice([None, 0, "v", [1], {}]) for i in range(rng.randint(1, 4))}
               for _ in range(max(0, count - 4))]]
    cases: list[tuple[tuple[Any, ...], dict[str, Any]]] = []
    if profile == "text":
        cases = [((t,), {}) for t in texts[:count]]
    elif profile == "int":
        cases = [((n,), {}) for n in ints[:count]]
    elif profile == "list":
        cases = [((lst,), {}) for lst in lists[:count]]
    elif profile == "dict":
        cases = [((d,), {}) for d in dicts[:count]]
    else:
        pool = [("text", v) for v in texts[:5]] + [("int", v) for v in ints[:5]] \
            + [("list", v) for v in lists[:5]] + [("dict", v) for v in dicts[:5]]
        for i in range(count):
            kind, val = pool[i % len(pool)]
            cases.append(((val,), {"kind": kind}))
    return cases


DEFAULT_CHECKS = (
    PropertyCheck("no_raise", "no_raise"),
    PropertyCheck("deterministic", "deterministic"),
    PropertyCheck("json_safe", "json_safe"),
)


def _check_invariant(name: str, fn: Callable[..., Any], args, kwargs, baseline=None):
    try:
        out = fn(*copy.deepcopy(args), **copy.deepcopy(kwargs))
    except Exception as exc:  # noqa: BLE001 - property violation is data
        return f"raised {type(exc).__name__}: {exc}", baseline
    if name == "deterministic":
        if baseline is not None and out != baseline:
            return f"non-deterministic output: {out!r} != {baseline!r}", out
        return None, out
    if name == "json_safe":
        try:
            json.dumps(out, default=str)
        except (TypeError, ValueError) as exc:
            return f"not serialisable: {exc}", out
        return None, out
    if name == "type_stable":
        if baseline is not None and type(out) is not type(baseline):
            return f"type changed: {type(out).__name__} vs {type(baseline).__name__}", out
        return None, out
    return None, out


class Lab:
    """Property checks and mutation scoring."""

    def __init__(self, workspace: Path, *, seed: int = 2026):
        self.workspace = Path(workspace).resolve()
        self.seed = seed

    @staticmethod
    def load_target(spec: str) -> Callable[..., Any]:
        import importlib
        if ":" not in spec:
            raise ValueError("target must be 'module:function'")
        module_name, attr = spec.rsplit(":", 1)
        module = importlib.import_module(module_name)
        obj: Any = module
        for part in attr.split("."):
            obj = getattr(obj, part)
        if not callable(obj):
            raise ValueError(f"{spec} is not callable")
        return obj

    def properties(self, target: str, *, profile: str = "mixed",
                   cases: int = 24,
                   checks: tuple[PropertyCheck, ...] = DEFAULT_CHECKS) -> PropertyResult:
        import time
        start = time.monotonic()
        fn = self.load_target(target)
        inputs = fuzz_inputs(profile, count=cases, seed=self.seed)
        failures: list[dict[str, Any]] = []
        passed = 0
        for args, kwargs in inputs:
            case_ok = True
            baseline = None
            for check in checks:
                if not check.enabled:
                    continue
                err, baseline = _check_invariant(check.check, fn, args, kwargs,
                                                 baseline if check.check != "no_raise" else None)
                if err:
                    failures.append({"args": repr(args)[:120], "kwargs": repr(kwargs)[:120],
                                     "check": check.name, "error": err})
                    case_ok = False
                    break
            if case_ok:
                passed += 1
        return PropertyResult(target=target, profile=profile, cases=len(inputs),
                              passed=passed, failures=failures[:20],
                              duration=round(time.monotonic() - start, 4))

    @staticmethod
    def mutations(source: str, path: str = "<memory>") -> list[Mutation]:
        """Generate simple arithmetic/comparison mutations from Python source."""
        try:
            tree = ast.parse(source)
        except SyntaxError:
            return []
        lines = source.splitlines()
        out: list[Mutation] = []
        flips = {"+": "-", "-": "+", "*": "/", "/": "*", "==": "!=", "!=": "==",
                 "<": ">=", ">": "<=", "<=": ">", ">=": "<"}
        for node in ast.walk(tree):
            line_no = getattr(node, "lineno", 0)
            if not (1 <= line_no <= len(lines)):
                continue
            if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
                op = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}[type(node.op)]
                out.append(Mutation(f"binop-{line_no}", path, line_no,
                                    f"swap {op} -> {flips[op]} on line {line_no}"))
            elif isinstance(node, ast.Compare) and len(node.ops) == 1:
                op = {ast.Eq: "==", ast.NotEq: "!=", ast.Lt: "<", ast.Gt: ">",
                      ast.LtE: "<=", ast.GtE: ">="}.get(type(node.ops[0]))
                if op:
                    out.append(Mutation(f"cmp-{line_no}", path, line_no,
                                        f"swap {op} -> {flips[op]} on line {line_no}"))
        seen: set[str] = set()
        unique = []
        for m in out:
            if m.id not in seen:
                seen.add(m.id)
                unique.append(m)
        return unique

    def mutation_score(self, source: str, path: str,
                       test_fn: Callable[[str], bool]) -> dict[str, Any]:
        """Apply mutations to a source string in memory and score detection.

        ``test_fn(mutated_source) -> bool`` returns True when the tests fail
        (i.e. the mutant was "killed"). The original file is never modified.
        """
        mutants = self.mutations(source, path)
        killed = 0
        survivors: list[str] = []
        for mut in mutants:
            line_idx = mut.line - 1
            lines = source.splitlines()
            original = lines[line_idx] if 0 <= line_idx < len(lines) else ""
            flipped = _flip_first_operator(original)
            if flipped == original:
                survivors.append(mut.id)
                continue
            lines[line_idx] = flipped
            try:
                detected = bool(test_fn("\n".join(lines)))
            except Exception:  # noqa: BLE001 - a crashing mutant is killed
                detected = True
            if detected:
                killed += 1
            else:
                survivors.append(mut.id)
        return {"mutants": len(mutants), "killed": killed, "survived": len(survivors),
                "score": round(killed / len(mutants), 4) if mutants else 1.0,
                "survivors": survivors}


def _flip_first_operator(line: str) -> str:
    flips = [("==", "!="), ("!=", "=="), (">=", "<"), ("<=", ">"),
             ("+", "-"), ("-", "+"), ("*", "/"), ("/", "*")]
    for old, new in flips:
        if old in line:
            return line.replace(old, new, 1)
    return line
