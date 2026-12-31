"""Generated schema/contract checks for the Security Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["security-engineering-architect-lead", "security-engineering-architect-senior", "security-engineering-architect-principal", "security-engineering-architect-forensic", "security-engineering-architect-pragmatic", "security-engineering-builder-lead", "security-engineering-builder-senior", "security-engineering-builder-principal", "security-engineering-builder-forensic", "security-engineering-builder-pragmatic", "security-engineering-reviewer-lead", "security-engineering-reviewer-senior", "security-engineering-reviewer-principal", "security-engineering-reviewer-forensic", "security-engineering-reviewer-pragmatic", "security-engineering-tester-lead", "security-engineering-tester-senior", "security-engineering-tester-principal", "security-engineering-tester-forensic", "security-engineering-tester-pragmatic", "security-engineering-debugger-lead", "security-engineering-debugger-senior", "security-engineering-debugger-principal", "security-engineering-debugger-forensic", "security-engineering-debugger-pragmatic", "security-engineering-optimizer-lead", "security-engineering-optimizer-senior", "security-engineering-optimizer-principal", "security-engineering-optimizer-forensic", "security-engineering-optimizer-pragmatic", "security-engineering-hardener-lead", "security-engineering-hardener-senior", "security-engineering-hardener-principal", "security-engineering-hardener-forensic", "security-engineering-hardener-pragmatic", "security-engineering-migrator-lead", "security-engineering-migrator-senior", "security-engineering-migrator-principal", "security-engineering-migrator-forensic", "security-engineering-migrator-pragmatic", "security-engineering-operator-lead", "security-engineering-operator-senior", "security-engineering-operator-principal", "security-engineering-operator-forensic", "security-engineering-operator-pragmatic", "security-engineering-auditor-lead", "security-engineering-auditor-senior", "security-engineering-auditor-principal", "security-engineering-auditor-forensic", "security-engineering-auditor-pragmatic", "security-engineering-automator-lead", "security-engineering-automator-senior", "security-engineering-automator-principal", "security-engineering-automator-forensic", "security-engineering-automator-pragmatic", "security-engineering-documenter-lead", "security-engineering-documenter-senior", "security-engineering-documenter-principal", "security-engineering-documenter-forensic", "security-engineering-documenter-pragmatic"]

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
