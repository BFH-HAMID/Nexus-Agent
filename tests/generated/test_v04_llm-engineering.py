"""Generated schema/contract checks for the LLM Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["llm-engineering-architect-lead", "llm-engineering-architect-senior", "llm-engineering-architect-principal", "llm-engineering-architect-forensic", "llm-engineering-architect-pragmatic", "llm-engineering-builder-lead", "llm-engineering-builder-senior", "llm-engineering-builder-principal", "llm-engineering-builder-forensic", "llm-engineering-builder-pragmatic", "llm-engineering-reviewer-lead", "llm-engineering-reviewer-senior", "llm-engineering-reviewer-principal", "llm-engineering-reviewer-forensic", "llm-engineering-reviewer-pragmatic", "llm-engineering-tester-lead", "llm-engineering-tester-senior", "llm-engineering-tester-principal", "llm-engineering-tester-forensic", "llm-engineering-tester-pragmatic", "llm-engineering-debugger-lead", "llm-engineering-debugger-senior", "llm-engineering-debugger-principal", "llm-engineering-debugger-forensic", "llm-engineering-debugger-pragmatic", "llm-engineering-optimizer-lead", "llm-engineering-optimizer-senior", "llm-engineering-optimizer-principal", "llm-engineering-optimizer-forensic", "llm-engineering-optimizer-pragmatic", "llm-engineering-hardener-lead", "llm-engineering-hardener-senior", "llm-engineering-hardener-principal", "llm-engineering-hardener-forensic", "llm-engineering-hardener-pragmatic", "llm-engineering-migrator-lead", "llm-engineering-migrator-senior", "llm-engineering-migrator-principal", "llm-engineering-migrator-forensic", "llm-engineering-migrator-pragmatic", "llm-engineering-operator-lead", "llm-engineering-operator-senior", "llm-engineering-operator-principal", "llm-engineering-operator-forensic", "llm-engineering-operator-pragmatic", "llm-engineering-auditor-lead", "llm-engineering-auditor-senior", "llm-engineering-auditor-principal", "llm-engineering-auditor-forensic", "llm-engineering-auditor-pragmatic", "llm-engineering-automator-lead", "llm-engineering-automator-senior", "llm-engineering-automator-principal", "llm-engineering-automator-forensic", "llm-engineering-automator-pragmatic", "llm-engineering-documenter-lead", "llm-engineering-documenter-senior", "llm-engineering-documenter-principal", "llm-engineering-documenter-forensic", "llm-engineering-documenter-pragmatic"]

def _load_roles():
    out = {}
    for path in [ROOT / 'roles.yaml', *sorted((ROOT / 'roles.d').glob('*.yaml'))]:
        data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
        for name, cfg in (data.get('roles') or {}).items():
            out[str(name)] = cfg
    return out

_ALL = None

def all_roles():
    global _ALL
    if _ALL is None:
        _ALL = _load_roles()
    return _ALL

def test_domain_roles_present():
    registry = all_roles()
    for name in ROLES:
        assert name in registry, f'missing role {name}'

def test_domain_role_schema():
    registry = all_roles()
    for name in ROLES:
        cfg = registry[name]
        assert re.match(r'^[a-z0-9][a-z0-9-]{0,63}$', name)
        assert cfg.get('title') and cfg.get('persona')
        kws = cfg.get('keywords') or []
        assert len(kws) >= 3, name
        assert all(isinstance(k, str) and k == k.lower() for k in kws), name
        assert cfg.get('agent', 'gemini').replace('-', '').isalnum()

def test_domain_aliases_unique():
    registry = all_roles()
    for name in ROLES:
        for alias in registry[name].get('aliases') or []:
            assert alias not in registry, f'{name}: alias {alias} is a role name'

def test_domain_teams_cover_roles():
    teams = yaml.safe_load((ROOT / 'teams.yaml').read_text(encoding='utf-8')) or {}
    placed = {r for t in (teams.get('teams') or {}).values()
              for s in (t.get('stages') or []) for r in (s.get('roles') or [])}
    for name in ROLES:
        assert name in placed, f'{name} is not in any team'
