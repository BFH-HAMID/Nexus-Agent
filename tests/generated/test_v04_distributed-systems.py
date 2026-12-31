"""Generated schema/contract checks for the Distributed Systems role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["distributed-systems-architect-lead", "distributed-systems-architect-senior", "distributed-systems-architect-principal", "distributed-systems-architect-forensic", "distributed-systems-architect-pragmatic", "distributed-systems-builder-lead", "distributed-systems-builder-senior", "distributed-systems-builder-principal", "distributed-systems-builder-forensic", "distributed-systems-builder-pragmatic", "distributed-systems-reviewer-lead", "distributed-systems-reviewer-senior", "distributed-systems-reviewer-principal", "distributed-systems-reviewer-forensic", "distributed-systems-reviewer-pragmatic", "distributed-systems-tester-lead", "distributed-systems-tester-senior", "distributed-systems-tester-principal", "distributed-systems-tester-forensic", "distributed-systems-tester-pragmatic", "distributed-systems-debugger-lead", "distributed-systems-debugger-senior", "distributed-systems-debugger-principal", "distributed-systems-debugger-forensic", "distributed-systems-debugger-pragmatic", "distributed-systems-optimizer-lead", "distributed-systems-optimizer-senior", "distributed-systems-optimizer-principal", "distributed-systems-optimizer-forensic", "distributed-systems-optimizer-pragmatic", "distributed-systems-hardener-lead", "distributed-systems-hardener-senior", "distributed-systems-hardener-principal", "distributed-systems-hardener-forensic", "distributed-systems-hardener-pragmatic", "distributed-systems-migrator-lead", "distributed-systems-migrator-senior", "distributed-systems-migrator-principal", "distributed-systems-migrator-forensic", "distributed-systems-migrator-pragmatic", "distributed-systems-operator-lead", "distributed-systems-operator-senior", "distributed-systems-operator-principal", "distributed-systems-operator-forensic", "distributed-systems-operator-pragmatic", "distributed-systems-auditor-lead", "distributed-systems-auditor-senior", "distributed-systems-auditor-principal", "distributed-systems-auditor-forensic", "distributed-systems-auditor-pragmatic", "distributed-systems-automator-lead", "distributed-systems-automator-senior", "distributed-systems-automator-principal", "distributed-systems-automator-forensic", "distributed-systems-automator-pragmatic", "distributed-systems-documenter-lead", "distributed-systems-documenter-senior", "distributed-systems-documenter-principal", "distributed-systems-documenter-forensic", "distributed-systems-documenter-pragmatic"]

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
