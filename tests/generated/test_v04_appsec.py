"""Generated schema/contract checks for the Application Security role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["appsec-architect-lead", "appsec-architect-senior", "appsec-architect-principal", "appsec-architect-forensic", "appsec-architect-pragmatic", "appsec-builder-lead", "appsec-builder-senior", "appsec-builder-principal", "appsec-builder-forensic", "appsec-builder-pragmatic", "appsec-reviewer-lead", "appsec-reviewer-senior", "appsec-reviewer-principal", "appsec-reviewer-forensic", "appsec-reviewer-pragmatic", "appsec-tester-lead", "appsec-tester-senior", "appsec-tester-principal", "appsec-tester-forensic", "appsec-tester-pragmatic", "appsec-debugger-lead", "appsec-debugger-senior", "appsec-debugger-principal", "appsec-debugger-forensic", "appsec-debugger-pragmatic", "appsec-optimizer-lead", "appsec-optimizer-senior", "appsec-optimizer-principal", "appsec-optimizer-forensic", "appsec-optimizer-pragmatic", "appsec-hardener-lead", "appsec-hardener-senior", "appsec-hardener-principal", "appsec-hardener-forensic", "appsec-hardener-pragmatic", "appsec-migrator-lead", "appsec-migrator-senior", "appsec-migrator-principal", "appsec-migrator-forensic", "appsec-migrator-pragmatic", "appsec-operator-lead", "appsec-operator-senior", "appsec-operator-principal", "appsec-operator-forensic", "appsec-operator-pragmatic", "appsec-auditor-lead", "appsec-auditor-senior", "appsec-auditor-principal", "appsec-auditor-forensic", "appsec-auditor-pragmatic", "appsec-automator-lead", "appsec-automator-senior", "appsec-automator-principal", "appsec-automator-forensic", "appsec-automator-pragmatic", "appsec-documenter-lead", "appsec-documenter-senior", "appsec-documenter-principal", "appsec-documenter-forensic", "appsec-documenter-pragmatic"]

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
