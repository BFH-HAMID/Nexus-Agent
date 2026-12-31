"""Tests for the v0.4.0 bilingual UX layer and CLI integration."""

from __future__ import annotations

from nexus.cli import build_parser
from nexus.wizard import Guide, SetupWizard, suggest, t


def test_bilingual_translations():
    assert t("welcome", "en").startswith("Welcome")
    assert "স্বাগতম" in t("welcome", "bn")
    assert t("unknown.key", "bn") == "unknown.key"


def test_intent_suggestions_bangla_and_english():
    assert any(i.id == "security" for i in suggest("নিরাপত্তা অডিট চাই"))
    assert any(i.id == "cost" for i in suggest("how much does this cost"))
    assert any(i.id == "code" for i in suggest("build a new app"))
    assert suggest("") == []
    guide = Guide("bn")
    out = guide.render("নিরাপত্তা")
    assert "প্রস্তাবিত কমান্ড" in out and "nexus" in out
    menu = guide.render("")
    assert "no_match" not in menu and "প্রস্তাবিত কমান্ড" in menu
    assert guide.answer("build an app")["matched"] is True


def test_setup_wizard_steps_and_state(tmp_path):
    wiz = SetupWizard(tmp_path, "bn")
    assert len(wiz.steps()) == 5
    assert "ধাপ ১/৫" in wiz.steps()[0]["title"]
    state = wiz.finish(provider="ollama", role="backend", demo=True)
    assert state["language"] == "bn" and state["demo"] is True
    assert (tmp_path / ".nexus" / "setup.yaml").is_file()


def test_all_new_commands_are_registered():
    parser = build_parser()
    sub_action = next(a for a in parser._actions if getattr(a, "dest", "") == "command")
    actions = set(sub_action.choices)
    for command in ("budget", "mcp", "timeline", "plan", "routelearn", "swarm",
                    "atlas", "lab", "policy", "vault", "spans", "setup", "guide"):
        assert command in actions, f"missing command: {command}"


def test_cli_guide_and_budget_smoke(tmp_path, capsys):
    from nexus.cli import main

    assert main(["guide", "--lang", "bn", "খরচ"]) == 0
    out = capsys.readouterr().out
    assert "বাজেট" in out or "budget" in out
    assert main(["budget", "-C", str(tmp_path), "status", "--json"]) == 0
    assert '"state"' in capsys.readouterr().out
