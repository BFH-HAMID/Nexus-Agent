"""Generated schema/contract checks for the Data Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["data-engineering-architect-lead", "data-engineering-architect-senior", "data-engineering-architect-principal", "data-engineering-architect-forensic", "data-engineering-architect-pragmatic", "data-engineering-builder-lead", "data-engineering-builder-senior", "data-engineering-builder-principal", "data-engineering-builder-forensic", "data-engineering-builder-pragmatic", "data-engineering-reviewer-lead", "data-engineering-reviewer-senior", "data-engineering-reviewer-principal", "data-engineering-reviewer-forensic", "data-engineering-reviewer-pragmatic", "data-engineering-tester-lead", "data-engineering-tester-senior", "data-engineering-tester-principal", "data-engineering-tester-forensic", "data-engineering-tester-pragmatic", "data-engineering-debugger-lead", "data-engineering-debugger-senior", "data-engineering-debugger-principal", "data-engineering-debugger-forensic", "data-engineering-debugger-pragmatic", "data-engineering-optimizer-lead", "data-engineering-optimizer-senior", "data-engineering-optimizer-principal", "data-engineering-optimizer-forensic", "data-engineering-optimizer-pragmatic", "data-engineering-hardener-lead", "data-engineering-hardener-senior", "data-engineering-hardener-principal", "data-engineering-hardener-forensic", "data-engineering-hardener-pragmatic", "data-engineering-migrator-lead", "data-engineering-migrator-senior", "data-engineering-migrator-principal", "data-engineering-migrator-forensic", "data-engineering-migrator-pragmatic", "data-engineering-operator-lead", "data-engineering-operator-senior", "data-engineering-operator-principal", "data-engineering-operator-forensic", "data-engineering-operator-pragmatic", "data-engineering-auditor-lead", "data-engineering-auditor-senior", "data-engineering-auditor-principal", "data-engineering-auditor-forensic", "data-engineering-auditor-pragmatic", "data-engineering-automator-lead", "data-engineering-automator-senior", "data-engineering-automator-principal", "data-engineering-automator-forensic", "data-engineering-automator-pragmatic", "data-engineering-documenter-lead", "data-engineering-documenter-senior", "data-engineering-documenter-principal", "data-engineering-documenter-forensic", "data-engineering-documenter-pragmatic"]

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
