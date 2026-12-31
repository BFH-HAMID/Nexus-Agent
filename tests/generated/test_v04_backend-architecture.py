"""Generated schema/contract checks for the Backend Architecture role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["backend-architecture-architect-lead", "backend-architecture-architect-senior", "backend-architecture-architect-principal", "backend-architecture-architect-forensic", "backend-architecture-architect-pragmatic", "backend-architecture-builder-lead", "backend-architecture-builder-senior", "backend-architecture-builder-principal", "backend-architecture-builder-forensic", "backend-architecture-builder-pragmatic", "backend-architecture-reviewer-lead", "backend-architecture-reviewer-senior", "backend-architecture-reviewer-principal", "backend-architecture-reviewer-forensic", "backend-architecture-reviewer-pragmatic", "backend-architecture-tester-lead", "backend-architecture-tester-senior", "backend-architecture-tester-principal", "backend-architecture-tester-forensic", "backend-architecture-tester-pragmatic", "backend-architecture-debugger-lead", "backend-architecture-debugger-senior", "backend-architecture-debugger-principal", "backend-architecture-debugger-forensic", "backend-architecture-debugger-pragmatic", "backend-architecture-optimizer-lead", "backend-architecture-optimizer-senior", "backend-architecture-optimizer-principal", "backend-architecture-optimizer-forensic", "backend-architecture-optimizer-pragmatic", "backend-architecture-hardener-lead", "backend-architecture-hardener-senior", "backend-architecture-hardener-principal", "backend-architecture-hardener-forensic", "backend-architecture-hardener-pragmatic", "backend-architecture-migrator-lead", "backend-architecture-migrator-senior", "backend-architecture-migrator-principal", "backend-architecture-migrator-forensic", "backend-architecture-migrator-pragmatic", "backend-architecture-operator-lead", "backend-architecture-operator-senior", "backend-architecture-operator-principal", "backend-architecture-operator-forensic", "backend-architecture-operator-pragmatic", "backend-architecture-auditor-lead", "backend-architecture-auditor-senior", "backend-architecture-auditor-principal", "backend-architecture-auditor-forensic", "backend-architecture-auditor-pragmatic", "backend-architecture-automator-lead", "backend-architecture-automator-senior", "backend-architecture-automator-principal", "backend-architecture-automator-forensic", "backend-architecture-automator-pragmatic", "backend-architecture-documenter-lead", "backend-architecture-documenter-senior", "backend-architecture-documenter-principal", "backend-architecture-documenter-forensic", "backend-architecture-documenter-pragmatic"]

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
