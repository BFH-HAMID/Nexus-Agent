"""Generated schema/contract checks for the Performance Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["performance-architect-lead", "performance-architect-senior", "performance-architect-principal", "performance-architect-forensic", "performance-architect-pragmatic", "performance-builder-lead", "performance-builder-senior", "performance-builder-principal", "performance-builder-forensic", "performance-builder-pragmatic", "performance-reviewer-lead", "performance-reviewer-senior", "performance-reviewer-principal", "performance-reviewer-forensic", "performance-reviewer-pragmatic", "performance-tester-lead", "performance-tester-senior", "performance-tester-principal", "performance-tester-forensic", "performance-tester-pragmatic", "performance-debugger-lead", "performance-debugger-senior", "performance-debugger-principal", "performance-debugger-forensic", "performance-debugger-pragmatic", "performance-optimizer-lead", "performance-optimizer-senior", "performance-optimizer-principal", "performance-optimizer-forensic", "performance-optimizer-pragmatic", "performance-hardener-lead", "performance-hardener-senior", "performance-hardener-principal", "performance-hardener-forensic", "performance-hardener-pragmatic", "performance-migrator-lead", "performance-migrator-senior", "performance-migrator-principal", "performance-migrator-forensic", "performance-migrator-pragmatic", "performance-operator-lead", "performance-operator-senior", "performance-operator-principal", "performance-operator-forensic", "performance-operator-pragmatic", "performance-auditor-lead", "performance-auditor-senior", "performance-auditor-principal", "performance-auditor-forensic", "performance-auditor-pragmatic", "performance-automator-lead", "performance-automator-senior", "performance-automator-principal", "performance-automator-forensic", "performance-automator-pragmatic", "performance-documenter-lead", "performance-documenter-senior", "performance-documenter-principal", "performance-documenter-forensic", "performance-documenter-pragmatic"]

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
