"""Generated schema/contract checks for the Site Reliability role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["reliability-architect-lead", "reliability-architect-senior", "reliability-architect-principal", "reliability-architect-forensic", "reliability-architect-pragmatic", "reliability-builder-lead", "reliability-builder-senior", "reliability-builder-principal", "reliability-builder-forensic", "reliability-builder-pragmatic", "reliability-reviewer-lead", "reliability-reviewer-senior", "reliability-reviewer-principal", "reliability-reviewer-forensic", "reliability-reviewer-pragmatic", "reliability-tester-lead", "reliability-tester-senior", "reliability-tester-principal", "reliability-tester-forensic", "reliability-tester-pragmatic", "reliability-debugger-lead", "reliability-debugger-senior", "reliability-debugger-principal", "reliability-debugger-forensic", "reliability-debugger-pragmatic", "reliability-optimizer-lead", "reliability-optimizer-senior", "reliability-optimizer-principal", "reliability-optimizer-forensic", "reliability-optimizer-pragmatic", "reliability-hardener-lead", "reliability-hardener-senior", "reliability-hardener-principal", "reliability-hardener-forensic", "reliability-hardener-pragmatic", "reliability-migrator-lead", "reliability-migrator-senior", "reliability-migrator-principal", "reliability-migrator-forensic", "reliability-migrator-pragmatic", "reliability-operator-lead", "reliability-operator-senior", "reliability-operator-principal", "reliability-operator-forensic", "reliability-operator-pragmatic", "reliability-auditor-lead", "reliability-auditor-senior", "reliability-auditor-principal", "reliability-auditor-forensic", "reliability-auditor-pragmatic", "reliability-automator-lead", "reliability-automator-senior", "reliability-automator-principal", "reliability-automator-forensic", "reliability-automator-pragmatic", "reliability-documenter-lead", "reliability-documenter-senior", "reliability-documenter-principal", "reliability-documenter-forensic", "reliability-documenter-pragmatic"]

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
