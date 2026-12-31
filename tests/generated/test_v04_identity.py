"""Generated schema/contract checks for the Identity & Access role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["identity-architect-lead", "identity-architect-senior", "identity-architect-principal", "identity-architect-forensic", "identity-architect-pragmatic", "identity-builder-lead", "identity-builder-senior", "identity-builder-principal", "identity-builder-forensic", "identity-builder-pragmatic", "identity-reviewer-lead", "identity-reviewer-senior", "identity-reviewer-principal", "identity-reviewer-forensic", "identity-reviewer-pragmatic", "identity-tester-lead", "identity-tester-senior", "identity-tester-principal", "identity-tester-forensic", "identity-tester-pragmatic", "identity-debugger-lead", "identity-debugger-senior", "identity-debugger-principal", "identity-debugger-forensic", "identity-debugger-pragmatic", "identity-optimizer-lead", "identity-optimizer-senior", "identity-optimizer-principal", "identity-optimizer-forensic", "identity-optimizer-pragmatic", "identity-hardener-lead", "identity-hardener-senior", "identity-hardener-principal", "identity-hardener-forensic", "identity-hardener-pragmatic", "identity-migrator-lead", "identity-migrator-senior", "identity-migrator-principal", "identity-migrator-forensic", "identity-migrator-pragmatic", "identity-operator-lead", "identity-operator-senior", "identity-operator-principal", "identity-operator-forensic", "identity-operator-pragmatic", "identity-auditor-lead", "identity-auditor-senior", "identity-auditor-principal", "identity-auditor-forensic", "identity-auditor-pragmatic", "identity-automator-lead", "identity-automator-senior", "identity-automator-principal", "identity-automator-forensic", "identity-automator-pragmatic", "identity-documenter-lead", "identity-documenter-senior", "identity-documenter-principal", "identity-documenter-forensic", "identity-documenter-pragmatic"]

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
