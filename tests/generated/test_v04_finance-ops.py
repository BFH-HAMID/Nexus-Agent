"""Generated schema/contract checks for the FinTech & Finance Ops role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["finance-ops-architect-lead", "finance-ops-architect-senior", "finance-ops-architect-principal", "finance-ops-architect-forensic", "finance-ops-architect-pragmatic", "finance-ops-builder-lead", "finance-ops-builder-senior", "finance-ops-builder-principal", "finance-ops-builder-forensic", "finance-ops-builder-pragmatic", "finance-ops-reviewer-lead", "finance-ops-reviewer-senior", "finance-ops-reviewer-principal", "finance-ops-reviewer-forensic", "finance-ops-reviewer-pragmatic", "finance-ops-tester-lead", "finance-ops-tester-senior", "finance-ops-tester-principal", "finance-ops-tester-forensic", "finance-ops-tester-pragmatic", "finance-ops-debugger-lead", "finance-ops-debugger-senior", "finance-ops-debugger-principal", "finance-ops-debugger-forensic", "finance-ops-debugger-pragmatic", "finance-ops-optimizer-lead", "finance-ops-optimizer-senior", "finance-ops-optimizer-principal", "finance-ops-optimizer-forensic", "finance-ops-optimizer-pragmatic", "finance-ops-hardener-lead", "finance-ops-hardener-senior", "finance-ops-hardener-principal", "finance-ops-hardener-forensic", "finance-ops-hardener-pragmatic", "finance-ops-migrator-lead", "finance-ops-migrator-senior", "finance-ops-migrator-principal", "finance-ops-migrator-forensic", "finance-ops-migrator-pragmatic", "finance-ops-operator-lead", "finance-ops-operator-senior", "finance-ops-operator-principal", "finance-ops-operator-forensic", "finance-ops-operator-pragmatic", "finance-ops-auditor-lead", "finance-ops-auditor-senior", "finance-ops-auditor-principal", "finance-ops-auditor-forensic", "finance-ops-auditor-pragmatic", "finance-ops-automator-lead", "finance-ops-automator-senior", "finance-ops-automator-principal", "finance-ops-automator-forensic", "finance-ops-automator-pragmatic", "finance-ops-documenter-lead", "finance-ops-documenter-senior", "finance-ops-documenter-principal", "finance-ops-documenter-forensic", "finance-ops-documenter-pragmatic"]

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
