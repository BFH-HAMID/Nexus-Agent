"""Generated schema/contract checks for the Frontend Architecture role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["frontend-architecture-architect-lead", "frontend-architecture-architect-senior", "frontend-architecture-architect-principal", "frontend-architecture-architect-forensic", "frontend-architecture-architect-pragmatic", "frontend-architecture-builder-lead", "frontend-architecture-builder-senior", "frontend-architecture-builder-principal", "frontend-architecture-builder-forensic", "frontend-architecture-builder-pragmatic", "frontend-architecture-reviewer-lead", "frontend-architecture-reviewer-senior", "frontend-architecture-reviewer-principal", "frontend-architecture-reviewer-forensic", "frontend-architecture-reviewer-pragmatic", "frontend-architecture-tester-lead", "frontend-architecture-tester-senior", "frontend-architecture-tester-principal", "frontend-architecture-tester-forensic", "frontend-architecture-tester-pragmatic", "frontend-architecture-debugger-lead", "frontend-architecture-debugger-senior", "frontend-architecture-debugger-principal", "frontend-architecture-debugger-forensic", "frontend-architecture-debugger-pragmatic", "frontend-architecture-optimizer-lead", "frontend-architecture-optimizer-senior", "frontend-architecture-optimizer-principal", "frontend-architecture-optimizer-forensic", "frontend-architecture-optimizer-pragmatic", "frontend-architecture-hardener-lead", "frontend-architecture-hardener-senior", "frontend-architecture-hardener-principal", "frontend-architecture-hardener-forensic", "frontend-architecture-hardener-pragmatic", "frontend-architecture-migrator-lead", "frontend-architecture-migrator-senior", "frontend-architecture-migrator-principal", "frontend-architecture-migrator-forensic", "frontend-architecture-migrator-pragmatic", "frontend-architecture-operator-lead", "frontend-architecture-operator-senior", "frontend-architecture-operator-principal", "frontend-architecture-operator-forensic", "frontend-architecture-operator-pragmatic", "frontend-architecture-auditor-lead", "frontend-architecture-auditor-senior", "frontend-architecture-auditor-principal", "frontend-architecture-auditor-forensic", "frontend-architecture-auditor-pragmatic", "frontend-architecture-automator-lead", "frontend-architecture-automator-senior", "frontend-architecture-automator-principal", "frontend-architecture-automator-forensic", "frontend-architecture-automator-pragmatic", "frontend-architecture-documenter-lead", "frontend-architecture-documenter-senior", "frontend-architecture-documenter-principal", "frontend-architecture-documenter-forensic", "frontend-architecture-documenter-pragmatic"]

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
