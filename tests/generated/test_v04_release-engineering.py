"""Generated schema/contract checks for the Release Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["release-engineering-architect-lead", "release-engineering-architect-senior", "release-engineering-architect-principal", "release-engineering-architect-forensic", "release-engineering-architect-pragmatic", "release-engineering-builder-lead", "release-engineering-builder-senior", "release-engineering-builder-principal", "release-engineering-builder-forensic", "release-engineering-builder-pragmatic", "release-engineering-reviewer-lead", "release-engineering-reviewer-senior", "release-engineering-reviewer-principal", "release-engineering-reviewer-forensic", "release-engineering-reviewer-pragmatic", "release-engineering-tester-lead", "release-engineering-tester-senior", "release-engineering-tester-principal", "release-engineering-tester-forensic", "release-engineering-tester-pragmatic", "release-engineering-debugger-lead", "release-engineering-debugger-senior", "release-engineering-debugger-principal", "release-engineering-debugger-forensic", "release-engineering-debugger-pragmatic", "release-engineering-optimizer-lead", "release-engineering-optimizer-senior", "release-engineering-optimizer-principal", "release-engineering-optimizer-forensic", "release-engineering-optimizer-pragmatic", "release-engineering-hardener-lead", "release-engineering-hardener-senior", "release-engineering-hardener-principal", "release-engineering-hardener-forensic", "release-engineering-hardener-pragmatic", "release-engineering-migrator-lead", "release-engineering-migrator-senior", "release-engineering-migrator-principal", "release-engineering-migrator-forensic", "release-engineering-migrator-pragmatic", "release-engineering-operator-lead", "release-engineering-operator-senior", "release-engineering-operator-principal", "release-engineering-operator-forensic", "release-engineering-operator-pragmatic", "release-engineering-auditor-lead", "release-engineering-auditor-senior", "release-engineering-auditor-principal", "release-engineering-auditor-forensic", "release-engineering-auditor-pragmatic", "release-engineering-automator-lead", "release-engineering-automator-senior", "release-engineering-automator-principal", "release-engineering-automator-forensic", "release-engineering-automator-pragmatic", "release-engineering-documenter-lead", "release-engineering-documenter-senior", "release-engineering-documenter-principal", "release-engineering-documenter-forensic", "release-engineering-documenter-pragmatic"]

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
