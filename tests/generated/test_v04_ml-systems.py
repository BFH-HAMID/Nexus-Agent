"""Generated schema/contract checks for the ML Systems role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["ml-systems-architect-lead", "ml-systems-architect-senior", "ml-systems-architect-principal", "ml-systems-architect-forensic", "ml-systems-architect-pragmatic", "ml-systems-builder-lead", "ml-systems-builder-senior", "ml-systems-builder-principal", "ml-systems-builder-forensic", "ml-systems-builder-pragmatic", "ml-systems-reviewer-lead", "ml-systems-reviewer-senior", "ml-systems-reviewer-principal", "ml-systems-reviewer-forensic", "ml-systems-reviewer-pragmatic", "ml-systems-tester-lead", "ml-systems-tester-senior", "ml-systems-tester-principal", "ml-systems-tester-forensic", "ml-systems-tester-pragmatic", "ml-systems-debugger-lead", "ml-systems-debugger-senior", "ml-systems-debugger-principal", "ml-systems-debugger-forensic", "ml-systems-debugger-pragmatic", "ml-systems-optimizer-lead", "ml-systems-optimizer-senior", "ml-systems-optimizer-principal", "ml-systems-optimizer-forensic", "ml-systems-optimizer-pragmatic", "ml-systems-hardener-lead", "ml-systems-hardener-senior", "ml-systems-hardener-principal", "ml-systems-hardener-forensic", "ml-systems-hardener-pragmatic", "ml-systems-migrator-lead", "ml-systems-migrator-senior", "ml-systems-migrator-principal", "ml-systems-migrator-forensic", "ml-systems-migrator-pragmatic", "ml-systems-operator-lead", "ml-systems-operator-senior", "ml-systems-operator-principal", "ml-systems-operator-forensic", "ml-systems-operator-pragmatic", "ml-systems-auditor-lead", "ml-systems-auditor-senior", "ml-systems-auditor-principal", "ml-systems-auditor-forensic", "ml-systems-auditor-pragmatic", "ml-systems-automator-lead", "ml-systems-automator-senior", "ml-systems-automator-principal", "ml-systems-automator-forensic", "ml-systems-automator-pragmatic", "ml-systems-documenter-lead", "ml-systems-documenter-senior", "ml-systems-documenter-principal", "ml-systems-documenter-forensic", "ml-systems-documenter-pragmatic"]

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
