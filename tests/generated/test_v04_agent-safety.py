"""Generated schema/contract checks for the Agent Safety role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["agent-safety-architect-lead", "agent-safety-architect-senior", "agent-safety-architect-principal", "agent-safety-architect-forensic", "agent-safety-architect-pragmatic", "agent-safety-builder-lead", "agent-safety-builder-senior", "agent-safety-builder-principal", "agent-safety-builder-forensic", "agent-safety-builder-pragmatic", "agent-safety-reviewer-lead", "agent-safety-reviewer-senior", "agent-safety-reviewer-principal", "agent-safety-reviewer-forensic", "agent-safety-reviewer-pragmatic", "agent-safety-tester-lead", "agent-safety-tester-senior", "agent-safety-tester-principal", "agent-safety-tester-forensic", "agent-safety-tester-pragmatic", "agent-safety-debugger-lead", "agent-safety-debugger-senior", "agent-safety-debugger-principal", "agent-safety-debugger-forensic", "agent-safety-debugger-pragmatic", "agent-safety-optimizer-lead", "agent-safety-optimizer-senior", "agent-safety-optimizer-principal", "agent-safety-optimizer-forensic", "agent-safety-optimizer-pragmatic", "agent-safety-hardener-lead", "agent-safety-hardener-senior", "agent-safety-hardener-principal", "agent-safety-hardener-forensic", "agent-safety-hardener-pragmatic", "agent-safety-migrator-lead", "agent-safety-migrator-senior", "agent-safety-migrator-principal", "agent-safety-migrator-forensic", "agent-safety-migrator-pragmatic", "agent-safety-operator-lead", "agent-safety-operator-senior", "agent-safety-operator-principal", "agent-safety-operator-forensic", "agent-safety-operator-pragmatic", "agent-safety-auditor-lead", "agent-safety-auditor-senior", "agent-safety-auditor-principal", "agent-safety-auditor-forensic", "agent-safety-auditor-pragmatic", "agent-safety-automator-lead", "agent-safety-automator-senior", "agent-safety-automator-principal", "agent-safety-automator-forensic", "agent-safety-automator-pragmatic", "agent-safety-documenter-lead", "agent-safety-documenter-senior", "agent-safety-documenter-principal", "agent-safety-documenter-forensic", "agent-safety-documenter-pragmatic"]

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
