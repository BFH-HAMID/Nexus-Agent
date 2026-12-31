"""Generated schema/contract checks for the API Design role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["api-design-architect-lead", "api-design-architect-senior", "api-design-architect-principal", "api-design-architect-forensic", "api-design-architect-pragmatic", "api-design-builder-lead", "api-design-builder-senior", "api-design-builder-principal", "api-design-builder-forensic", "api-design-builder-pragmatic", "api-design-reviewer-lead", "api-design-reviewer-senior", "api-design-reviewer-principal", "api-design-reviewer-forensic", "api-design-reviewer-pragmatic", "api-design-tester-lead", "api-design-tester-senior", "api-design-tester-principal", "api-design-tester-forensic", "api-design-tester-pragmatic", "api-design-debugger-lead", "api-design-debugger-senior", "api-design-debugger-principal", "api-design-debugger-forensic", "api-design-debugger-pragmatic", "api-design-optimizer-lead", "api-design-optimizer-senior", "api-design-optimizer-principal", "api-design-optimizer-forensic", "api-design-optimizer-pragmatic", "api-design-hardener-lead", "api-design-hardener-senior", "api-design-hardener-principal", "api-design-hardener-forensic", "api-design-hardener-pragmatic", "api-design-migrator-lead", "api-design-migrator-senior", "api-design-migrator-principal", "api-design-migrator-forensic", "api-design-migrator-pragmatic", "api-design-operator-lead", "api-design-operator-senior", "api-design-operator-principal", "api-design-operator-forensic", "api-design-operator-pragmatic", "api-design-auditor-lead", "api-design-auditor-senior", "api-design-auditor-principal", "api-design-auditor-forensic", "api-design-auditor-pragmatic", "api-design-automator-lead", "api-design-automator-senior", "api-design-automator-principal", "api-design-automator-forensic", "api-design-automator-pragmatic", "api-design-documenter-lead", "api-design-documenter-senior", "api-design-documenter-principal", "api-design-documenter-forensic", "api-design-documenter-pragmatic"]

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
