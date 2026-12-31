"""Tests for v0.4.0 swarm, mcp, timeline, plans, routelearn, lab and observability."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from nexus.atlas import build_atlas  # noqa: F401
from nexus.lab import Lab, fuzz_inputs
from nexus.mcp import MCPConfig, classify_risk
from nexus.observability import Span, Tracer, find_anomalies, render_waterfall
from nexus.plans import Plan, draft_plan, parse_plan, render_checklist, render_prompt
from nexus.routelearn import RouteLearner, keywords_from_task
from nexus.swarm import Swarm, SwarmTask, parse_swarm_yaml
from nexus.timeline import Timeline, diff_checkpoints


# --------------------------------------------------------------------------- #
# swarm
# --------------------------------------------------------------------------- #

def test_swarm_validates_dag():
    tasks = [SwarmTask("a", "do a"), SwarmTask("b", "do b", depends_on=["a"]),
             SwarmTask("c", "do c", depends_on=["a", "b"], quorum=2)]
    assert Swarm.validate(tasks) == []
    assert any("cycle" in e for e in Swarm.validate([
        SwarmTask("a", "", depends_on=["b"]), SwarmTask("b", "", depends_on=["a"])]))
    assert any("unknown" in e for e in Swarm.validate([SwarmTask("a", "", depends_on=["z"])]))
    assert any("duplicate" in e for e in Swarm.validate([SwarmTask("a", "1"), SwarmTask("a", "2")]))


def test_swarm_runs_parallel_with_quorum():
    tasks = [
        SwarmTask("left", "analyse left", role="auditor"),
        SwarmTask("right", "analyse right", role="auditor"),
        SwarmTask("merge", "merge", role="lead", depends_on=["left", "right"], quorum=3),
    ]
    seen: list[str] = []

    def runner(task, upstream, vote):
        seen.append(task.id)
        if task.id == "merge":
            return "consensus" if vote < 2 else "outlier"
        return f"result:{task.id}"

    res = Swarm(max_workers=3).run("audit", tasks, runner)
    assert res.ok
    assert set(seen) == {"left", "right", "merge"}
    node = next(n for n in res.nodes if n.task.id == "merge")
    assert node.consensus == "consensus" and node.agreement == pytest.approx(2 / 3, abs=1e-3)
    assert "consensus" in res.render()


def test_swarm_handles_upstream_failure_and_parse():
    goal, tasks = parse_swarm_yaml(
        "goal: demo\ntasks:\n  - id: first\n    prompt: x\n  - id: second\n    prompt: y\n    depends_on: [first]\n")
    assert goal == "demo" and len(tasks) == 2
    res = Swarm().run(goal, tasks, lambda *_: (_ for _ in ()).throw(RuntimeError("boom")))
    assert not res.ok and "skipped" in " ".join(res.errors)


# --------------------------------------------------------------------------- #
# mcp
# --------------------------------------------------------------------------- #

def test_mcp_classification_and_config(tmp_path):
    assert classify_risk("read_file", "reads a file") == "read"
    assert classify_risk("create_issue", "opens an issue") == "write"
    assert classify_risk("delete_database", "removes data") == "danger"
    assert classify_risk("delete_database", "removes data", "read") == "read"
    (tmp_path / ".nexus").mkdir()
    (tmp_path / ".nexus" / "mcp.yaml").write_text(
        "servers:\n  demo:\n    command: python\n    args: ['-m', 'demo']\n    risk: read\n",
        encoding="utf-8")
    cfg = MCPConfig.from_yaml(tmp_path / ".nexus" / "mcp.yaml")
    assert len(cfg.servers) == 1 and cfg.servers[0].risk_override == "read"
    assert cfg.to_dict()["servers"][0]["name"] == "demo"


def test_mcp_register_maps_risk_and_approval(tmp_path):
    from nexus.mcp import register_mcp_tools
    from nexus.tools import ApprovalGate, PathGuard, ToolContext, ToolRegistry

    (tmp_path / ".nexus").mkdir()
    (tmp_path / ".nexus" / "mcp.yaml").write_text(
        "servers:\n  fake:\n    command: /bin/true\n",
        encoding="utf-8")
    ctx = ToolContext(workspace=tmp_path, guard=PathGuard(tmp_path),
                      gate=ApprovalGate(mode="ask"))
    registry = ToolRegistry(ctx)
    # No real MCP server is running; discovery must fail softly and leave registry clean.
    assert register_mcp_tools(registry, tmp_path) == []
    assert "mcp_fake_read" not in registry._tools


# --------------------------------------------------------------------------- #
# timeline
# --------------------------------------------------------------------------- #

def test_timeline_checkpoints_branches_and_diff(tmp_path):
    tl = Timeline(tmp_path, "session one")
    a = tl.add(label="start", task="build", role="backend",
               messages=[{"role": "user", "content": "hi"}], files={"a.py": "v1"})
    b = tl.add(label="step", status="done",
               messages=[{"role": "user", "content": "hi"},
                         {"role": "assistant", "content": "ok"}],
               files={"a.py": "v2", "b.py": "new"})
    c = tl.branch(b.id, "alt")
    assert tl.get(a.id) is not None and len(tl.checkpoints()) == 3
    assert [x.id for x in tl.lineage(c.id)] == [a.id, b.id, c.id]
    diff = tl.diff(a.id, b.id)
    assert len(diff["messages_added"]) == 1
    assert diff["files_changed"] == ["a.py"] and diff["files_added"] == ["b.py"]
    assert c.parent == b.id and Timeline.sessions(tmp_path)[0]["session"] == "session-one"
    with pytest.raises(KeyError):
        tl.diff(a.id, "missing")


# --------------------------------------------------------------------------- #
# plans
# --------------------------------------------------------------------------- #

def test_plan_parse_tick_and_brief():
    plan = parse_plan("- [x] Inspect [read]\n2. Implement [write]\n* Verify", task="fix bug")
    assert plan.total == 3 and plan.completed == 1
    assert plan.items[0].risk == "read" and plan.items[1].risk == "write"
    plan.tick(2)
    assert plan.progress == pytest.approx(2 / 3)
    assert "Approved: no" in plan.apply_brief()
    plan.approved = True
    assert "Approved: yes" in render_prompt(plan) or "Approved: yes" in plan.apply_brief()
    with pytest.raises(KeyError):
        plan.tick(99)


def test_plan_roundtrip_yaml(tmp_path):
    plan = draft_plan("ship feature", role="backend")
    plan.save(tmp_path)
    loaded = Plan.load(tmp_path)
    assert loaded.task == "ship feature" and loaded.total == 6
    assert "0/6" in render_checklist(loaded)


# --------------------------------------------------------------------------- #
# routelearn
# --------------------------------------------------------------------------- #

def test_routelearn_records_conflicts_and_promotes(tmp_path):
    learner = RouteLearner(tmp_path, min_votes=2)
    assert keywords_from_task("Fix postgres query timeout in backend") == ["postgres", "query", "timeout", "backend"]
    for _ in range(2):
        learner.record("fix postgres query timeout", "general", "database-engineer")
    for _ in range(2):
        learner.record("fix postgres query timeout", "general", "frontend")
    props = learner.proposed_keywords()
    assert "postgres" in props and "database-engineer" in props["postgres"]
    assert any(c["keyword"] == "postgres" for c in learner.conflicts())
    rep = learner.promote(dry_run=True)
    assert "database-engineer" not in rep["additions"].get("postgres", [])
    st = learner.stats()
    assert st.overrides == 4 and st.corrections == 4 and 0 <= st.accuracy <= 1


def test_routelearn_promotes_unambiguous(tmp_path):
    learner = RouteLearner(tmp_path, min_votes=1)
    learner.record("audit kubernetes rbac", "general", "security-audit")
    learner.record("audit kubernetes rbac", "general", "security-audit")
    rep = learner.promote()
    assert "security-audit" in rep["additions"]
    assert (tmp_path / ".nexus" / "roles.yaml").is_file()
    assert learner.promote()["additions"] == {}  # no duplicate promotion


# --------------------------------------------------------------------------- #
# lab
# --------------------------------------------------------------------------- #

def test_lab_fuzz_and_properties():
    cases = fuzz_inputs("text", count=8, seed=7)
    assert len(cases) == 8 and all(isinstance(c[0][0], str) for c in cases)
    res = Lab(Path(".")).properties("nexus.budget:human_usd", profile="text", cases=10)
    assert res.ok and res.passed == 10


def test_lab_mutations_and_score():
    src = "def add(a, b):\n    if a > 0:\n        return a + b\n    return b\n"
    muts = Lab.mutations(src, "a.py")
    assert len(muts) >= 2
    score = Lab(Path(".")).mutation_score(src, "a.py", lambda mutated: "a + b" not in mutated)
    assert score["mutants"] >= 2 and 0 <= score["score"] <= 1


# --------------------------------------------------------------------------- #
# observability
# --------------------------------------------------------------------------- #

def test_tracer_spans_json_and_waterfall(tmp_path):
    tick = iter(range(100, 200))
    tracer = Tracer(tmp_path, "trace-1", clock=lambda: float(next(tick)))
    with tracer.span("router") as sp:
        sp.attributes["role"] = "backend"
        with tracer.span("tool.read_file", parent_id=sp.span_id):
            pass
    assert len(tracer.spans) == 2
    assert tracer.spans[0].end > tracer.spans[0].start
    assert tracer.spans[0].to_otlp()["name"] == "router"
    path = tracer.save()
    trace_id, loaded = Tracer.load(path)
    assert trace_id == "trace-1" and len(loaded) == 2
    assert "router" in render_waterfall(loaded)
    assert Tracer.traces(tmp_path)[0]["spans"] == 2


def test_anomalies_detect_slow_error_retry():
    spans = [
        Span("1", "t", "slow", start=0, end=4),
        Span("2", "t", "bad", start=0, end=0.1, status="error", attributes={"error": "oops"}),
        Span("3", "t", "retry", start=0, end=0.1),
        Span("4", "t", "retry", start=0.2, end=0.3),
        Span("5", "t", "retry", start=0.4, end=0.5),
    ]
    kinds = {a["kind"] for a in find_anomalies(spans)}
    assert kinds == {"slow_span", "error_span", "retry_loop"}
