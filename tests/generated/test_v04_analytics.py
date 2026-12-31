"""Generated schema/contract checks for the Analytics Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["analytics-architect-lead", "analytics-architect-senior", "analytics-architect-principal", "analytics-architect-forensic", "analytics-architect-pragmatic", "analytics-builder-lead", "analytics-builder-senior", "analytics-builder-principal", "analytics-builder-forensic", "analytics-builder-pragmatic", "analytics-reviewer-lead", "analytics-reviewer-senior", "analytics-reviewer-principal", "analytics-reviewer-forensic", "analytics-reviewer-pragmatic", "analytics-tester-lead", "analytics-tester-senior", "analytics-tester-principal", "analytics-tester-forensic", "analytics-tester-pragmatic", "analytics-debugger-lead", "analytics-debugger-senior", "analytics-debugger-principal", "analytics-debugger-forensic", "analytics-debugger-pragmatic", "analytics-optimizer-lead", "analytics-optimizer-senior", "analytics-optimizer-principal", "analytics-optimizer-forensic", "analytics-optimizer-pragmatic", "analytics-hardener-lead", "analytics-hardener-senior", "analytics-hardener-principal", "analytics-hardener-forensic", "analytics-hardener-pragmatic", "analytics-migrator-lead", "analytics-migrator-senior", "analytics-migrator-principal", "analytics-migrator-forensic", "analytics-migrator-pragmatic", "analytics-operator-lead", "analytics-operator-senior", "analytics-operator-principal", "analytics-operator-forensic", "analytics-operator-pragmatic", "analytics-auditor-lead", "analytics-auditor-senior", "analytics-auditor-principal", "analytics-auditor-forensic", "analytics-auditor-pragmatic", "analytics-automator-lead", "analytics-automator-senior", "analytics-automator-principal", "analytics-automator-forensic", "analytics-automator-pragmatic", "analytics-documenter-lead", "analytics-documenter-senior", "analytics-documenter-principal", "analytics-documenter-forensic", "analytics-documenter-pragmatic"]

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
