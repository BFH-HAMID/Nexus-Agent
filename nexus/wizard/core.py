"""Bilingual (Bangla / English) guided setup and plain-language discovery.

The project has 100+ commands and 2500+ roles. ``nexus guide "..."`` maps a
plain-language goal (in Bangla or English) to concrete commands and roles, so
a newcomer never has to memorise the CLI. ``nexus setup`` walks through a short
checklist, writes ``.nexus/setup.yaml`` and prints exactly what to do next.
Flip the language with ``NEXUS_LANG=bn`` (or ``--lang bn``) everywhere.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None  # type: ignore[assignment]

MESSAGES: dict[str, dict[str, str]] = {
    "en": {
        "welcome": "Welcome to Nexus Agent — your 2500+ specialist AI team.",
        "step_keys": "Step 1/5: API keys (optional — offline --demo works without any)",
        "step_provider": "Step 2/5: Choose a default provider",
        "step_role": "Step 3/5: Pick your primary role",
        "step_lang": "Step 4/5: Choose interface language",
        "step_ready": "Step 5/5: Verify with `nexus doctor`",
        "done": "Setup complete. Try: nexus guide \"what can I do?\"",
        "no_match": "I could not match that goal. Try `nexus guide` for the full menu.",
        "suggested": "Suggested commands",
        "suggested_roles": "Suggested roles",
        "next_steps": "Next steps",
    },
    "bn": {
        "welcome": "Nexus Agent-এ স্বাগতম — ২৫০০+ বিশেষজ্ঞ AI টিম আপনার হাতে।",
        "step_keys": "ধাপ ১/৫: API key (ঐচ্ছিক — কোনো key ছাড়াই `nexus --demo` চলে)",
        "step_provider": "ধাপ ২/৫: ডিফল্ট provider বেছে নিন",
        "step_role": "ধাপ ৩/৫: প্রধান role বেছে নিন",
        "step_lang": "ধাপ ৪/৫: ইন্টারফেসের ভাষা বেছে নিন",
        "step_ready": "ধাপ ৫/৫: `nexus doctor` দিয়ে সব ঠিক আছে কি যাচাই করুন",
        "done": "সেটআপ সম্পন্ন। চেষ্টা করুন: nexus guide \"আমি কী করতে পারি?\"",
        "no_match": "সেই লক্ষ্যটি মেলেনি। পুরো তালিকার জন্য `nexus guide` চালান।",
        "suggested": "প্রস্তাবিত কমান্ড",
        "suggested_roles": "প্রস্তাবিত role",
        "next_steps": "পরবর্তী ধাপ",
    },
}

# Each intent carries bilingual phrases, concrete commands and role hints.
INTENTS: list[dict[str, Any]] = [
    {"id": "start", "phrases": ["start", "begin", "setup", "install", "configure", "শুরু", "সেটআপ", "কনফিগার"],
     "commands": ["nexus setup", "nexus doctor", "nexus keys list"],
     "roles": ["general"]},
    {"id": "demo", "phrases": ["demo", "offline", "try", " без", "no key", "অফলাইন", "ডেমো", "চেষ্টা"],
     "commands": ["nexus --demo", "nexus local status"],
     "roles": ["general"]},
    {"id": "security", "phrases": ["hack", "pentest", "security", "vulnerability", "audit", "exploit",
                                   "নিরাপত্তা", "হ্যাক", "পেনটেস্ট", "দুর্বলতা"],
     "commands": ["nexus task \"audit this repo\"", "nexus explain audit", "nexus policy check --tool shell"],
     "roles": ["pentesting", "security-audit", "threat-modeling"]},
    {"id": "code", "phrases": ["code", "build", "feature", "bug", "fix", "refactor", "app", "website",
                               "কোড", "বানাও", "বাগ", "ফিক্স", "অ্যাপ", "ওয়েবসাইট"],
     "commands": ["nexus task \"build ...\"", "nexus atlas stats", "nexus plan draft \"...\""],
     "roles": ["backend", "frontend", "code-review", "debugging"]},
    {"id": "team", "phrases": ["role", "team", "specialist", "agent", "who", "রোল", "টিম", "বিশেষজ্ঞ", "কে"],
     "commands": ["nexus roles --search <keyword>", "nexus teams", "nexus teams show red-team"],
     "roles": ["general"]},
    {"id": "cost", "phrases": ["cost", "budget", "price", "spend", "cheap", "খরচ", "বাজেট", "দাম", "সস্তা"],
     "commands": ["nexus budget status", "nexus budget lane", "nexus costcenter report"],
     "roles": ["finance-analyst"]},
    {"id": "memory", "phrases": ["remember", "memory", "recall", "skill", "learn", "মনে", "মেমরি", "স্কিল", "শেখা"],
     "commands": ["nexus recall <query>", "nexus memory show", "nexus skills list"],
     "roles": ["knowledge-manager"]},
    {"id": "swarm", "phrases": ["parallel", "swarm", "multi-agent", "consensus", "সমান্তরাল", "সোয়ার্ম", "কনসেনসাস"],
     "commands": ["nexus swarm example", "nexus swarm validate .nexus/swarm.yaml", "nexus council status"],
     "roles": ["orchestrator"]},
    {"id": "docs", "phrases": ["docs", "documentation", "explain", "search", "vault", "ডক্স", "ব্যাখ্যা", "খুঁজুন"],
     "commands": ["nexus vault search <query>", "nexus vault bundle <query>", "nexus atlas find <symbol>"],
     "roles": ["technical-writer"]},
    {"id": "trace", "phrases": ["trace", "debug run", "slow", "performance", "ট্রেস", "ধীর", "পারফরম্যান্স"],
     "commands": ["nexus trace list", "nexus timeline sessions", "nexus lab property nexus.budget:human_usd"],
     "roles": ["performance-engineer"]},
    {"id": "mcp", "phrases": ["mcp", "tool", "connect", "external", "টুল", "সংযোগ"],
     "commands": ["nexus mcp init", "nexus mcp list", "nexus mcp tools"],
     "roles": ["integration-engineer"]},
    {"id": "plan", "phrases": ["plan", "checklist", "approve", "review", "প্ল্যান", "অনুমোদন", "চেকলিস্ট"],
     "commands": ["nexus plan draft \"...\"", "nexus plan show", "nexus plan approve"],
     "roles": ["project-manager"]},
    {"id": "voice", "phrases": ["voice", "speak", "listen", "ভয়েস", "কথা", "শোনা"],
     "commands": ["nexus voice status", "nexus hud status"],
     "roles": ["voice-assistant"]},
]


@dataclass(frozen=True)
class Intent:
    id: str
    commands: tuple[str, ...]
    roles: tuple[str, ...]
    score: int

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def t(key: str, lang: str | None = None) -> str:
    """Translate a UI string, falling back to English."""
    code = (lang or os.environ.get("NEXUS_LANG") or "en").lower().split("-")[0]
    table = MESSAGES.get(code, MESSAGES["en"])
    return table.get(key, MESSAGES["en"].get(key, key))


def suggest(text: str, *, limit: int = 3) -> list[Intent]:
    """Rank intents by bilingual phrase hits in a plain-language goal."""
    needle = text.lower()
    if not needle.strip():
        return []
    scored: list[Intent] = []
    for item in INTENTS:
        score = 0
        for phrase in item["phrases"]:
            phrase = phrase.strip()
            if phrase and phrase in needle:
                score += len(phrase.split()) * 3 + min(len(phrase), 10)
        if score:
            scored.append(Intent(item["id"], tuple(item["commands"]),
                                 tuple(item["roles"]), score))
    scored.sort(key=lambda i: (-i.score, i.id))
    return scored[:limit]


class Guide:
    """Human-friendly command discovery, with Bangla/English output."""

    def __init__(self, lang: str | None = None):
        self.lang = (lang or os.environ.get("NEXUS_LANG") or "en").lower().split("-")[0]
        if self.lang not in MESSAGES:
            self.lang = "en"

    def answer(self, question: str = "") -> dict[str, Any]:
        hits = suggest(question) if question.strip() else []
        if not hits:
            return {"lang": self.lang, "matched": False,
                    "message": t("no_match", self.lang),
                    "menu": [{"id": i["id"], "commands": list(i["commands"][:1])}
                             for i in INTENTS]}
        commands = list(dict.fromkeys(c for h in hits for c in h.commands))
        roles = list(dict.fromkeys(r for h in hits for r in h.roles))
        return {"lang": self.lang, "matched": True, "intents": [h.id for h in hits],
                t("suggested", self.lang): commands[:6],
                t("suggested_roles", self.lang): roles[:6],
                "message": t("suggested", self.lang)}

    def render(self, question: str = "") -> str:
        data = self.answer(question)
        if not data["matched"]:
            lines = [data["message"], "", t("suggested", self.lang) + ":"]
            lines.extend(f"  {m['id']:<10} {m['commands'][0]}" for m in data["menu"])
            return "\n".join(lines)
        key_cmds = t("suggested", self.lang)
        key_roles = t("suggested_roles", self.lang)
        return "\n".join([
            f"{key_cmds}:",
            *(f"  {c}" for c in data[key_cmds]),
            "",
            f"{key_roles}:",
            *(f"  {r}" for r in data[key_roles]),
        ])


class SetupWizard:
    """Five-step, non-destructive onboarding that writes ``.nexus/setup.yaml``."""

    def __init__(self, workspace: Path, lang: str | None = None):
        self.workspace = Path(workspace).resolve()
        self.lang = (lang or os.environ.get("NEXUS_LANG") or "en").lower().split("-")[0]
        if self.lang not in MESSAGES:
            self.lang = "en"
        self.path = self.workspace / ".nexus" / "setup.yaml"

    def steps(self) -> list[dict[str, str]]:
        keys = ["step_keys", "step_provider", "step_role", "step_lang", "step_ready"]
        return [{"step": str(i + 1), "key": k, "title": t(k, self.lang)}
                for i, k in enumerate(keys)]

    def finish(self, *, provider: str = "gemini", role: str = "general",
               language: str | None = None, demo: bool = False) -> dict[str, Any]:
        state = {
            "version": 1, "provider": provider, "role": role,
            "language": language or self.lang, "demo": demo,
            "next": ["nexus doctor", "nexus guide \"what can I do?\"",
                     "nexus --demo" if demo else "nexus chat"],
        }
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if yaml is not None:
            self.path.write_text(yaml.safe_dump(state, sort_keys=False,
                                                allow_unicode=True), encoding="utf-8")
        else:
            self.path.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
        return {**state, "message": t("done", self.lang), "path": str(self.path)}

    def render(self) -> str:
        lines = [t("welcome", self.lang), ""]
        for s in self.steps():
            lines.append(f"  {s['step']}. {s['title']}")
        lines.append("")
        lines.append(t("next_steps", self.lang) + ":")
        lines.append("  nexus setup --provider gemini --role general")
        lines.append("  nexus doctor")
        return "\n".join(lines)
