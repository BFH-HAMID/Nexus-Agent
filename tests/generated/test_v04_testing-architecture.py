"""Generated schema/contract checks for the Testing Architecture role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["testing-architecture-architect-lead", "testing-architecture-architect-senior", "testing-architecture-architect-principal", "testing-architecture-architect-forensic", "testing-architecture-architect-pragmatic", "testing-architecture-builder-lead", "testing-architecture-builder-senior", "testing-architecture-builder-principal", "testing-architecture-builder-forensic", "testing-architecture-builder-pragmatic", "testing-architecture-reviewer-lead", "testing-architecture-reviewer-senior", "testing-architecture-reviewer-principal", "testing-architecture-reviewer-forensic", "testing-architecture-reviewer-pragmatic", "testing-architecture-tester-lead", "testing-architecture-tester-senior", "testing-architecture-tester-principal", "testing-architecture-tester-forensic", "testing-architecture-tester-pragmatic", "testing-architecture-debugger-lead", "testing-architecture-debugger-senior", "testing-architecture-debugger-principal", "testing-architecture-debugger-forensic", "testing-architecture-debugger-pragmatic", "testing-architecture-optimizer-lead", "testing-architecture-optimizer-senior", "testing-architecture-optimizer-principal", "testing-architecture-optimizer-forensic", "testing-architecture-optimizer-pragmatic", "testing-architecture-hardener-lead", "testing-architecture-hardener-senior", "testing-architecture-hardener-principal", "testing-architecture-hardener-forensic", "testing-architecture-hardener-pragmatic", "testing-architecture-migrator-lead", "testing-architecture-migrator-senior", "testing-architecture-migrator-principal", "testing-architecture-migrator-forensic", "testing-architecture-migrator-pragmatic", "testing-architecture-operator-lead", "testing-architecture-operator-senior", "testing-architecture-operator-principal", "testing-architecture-operator-forensic", "testing-architecture-operator-pragmatic", "testing-architecture-auditor-lead", "testing-architecture-auditor-senior", "testing-architecture-auditor-principal", "testing-architecture-auditor-forensic", "testing-architecture-auditor-pragmatic", "testing-architecture-automator-lead", "testing-architecture-automator-senior", "testing-architecture-automator-principal", "testing-architecture-automator-forensic", "testing-architecture-automator-pragmatic", "testing-architecture-documenter-lead", "testing-architecture-documenter-senior", "testing-architecture-documenter-principal", "testing-architecture-documenter-forensic", "testing-architecture-documenter-pragmatic"]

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
