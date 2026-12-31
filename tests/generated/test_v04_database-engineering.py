"""Generated schema/contract checks for the Database Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["database-engineering-architect-lead", "database-engineering-architect-senior", "database-engineering-architect-principal", "database-engineering-architect-forensic", "database-engineering-architect-pragmatic", "database-engineering-builder-lead", "database-engineering-builder-senior", "database-engineering-builder-principal", "database-engineering-builder-forensic", "database-engineering-builder-pragmatic", "database-engineering-reviewer-lead", "database-engineering-reviewer-senior", "database-engineering-reviewer-principal", "database-engineering-reviewer-forensic", "database-engineering-reviewer-pragmatic", "database-engineering-tester-lead", "database-engineering-tester-senior", "database-engineering-tester-principal", "database-engineering-tester-forensic", "database-engineering-tester-pragmatic", "database-engineering-debugger-lead", "database-engineering-debugger-senior", "database-engineering-debugger-principal", "database-engineering-debugger-forensic", "database-engineering-debugger-pragmatic", "database-engineering-optimizer-lead", "database-engineering-optimizer-senior", "database-engineering-optimizer-principal", "database-engineering-optimizer-forensic", "database-engineering-optimizer-pragmatic", "database-engineering-hardener-lead", "database-engineering-hardener-senior", "database-engineering-hardener-principal", "database-engineering-hardener-forensic", "database-engineering-hardener-pragmatic", "database-engineering-migrator-lead", "database-engineering-migrator-senior", "database-engineering-migrator-principal", "database-engineering-migrator-forensic", "database-engineering-migrator-pragmatic", "database-engineering-operator-lead", "database-engineering-operator-senior", "database-engineering-operator-principal", "database-engineering-operator-forensic", "database-engineering-operator-pragmatic", "database-engineering-auditor-lead", "database-engineering-auditor-senior", "database-engineering-auditor-principal", "database-engineering-auditor-forensic", "database-engineering-auditor-pragmatic", "database-engineering-automator-lead", "database-engineering-automator-senior", "database-engineering-automator-principal", "database-engineering-automator-forensic", "database-engineering-automator-pragmatic", "database-engineering-documenter-lead", "database-engineering-documenter-senior", "database-engineering-documenter-principal", "database-engineering-documenter-forensic", "database-engineering-documenter-pragmatic"]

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
