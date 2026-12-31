"""Generated schema/contract checks for the Platform Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["platform-engineering-architect-lead", "platform-engineering-architect-senior", "platform-engineering-architect-principal", "platform-engineering-architect-forensic", "platform-engineering-architect-pragmatic", "platform-engineering-builder-lead", "platform-engineering-builder-senior", "platform-engineering-builder-principal", "platform-engineering-builder-forensic", "platform-engineering-builder-pragmatic", "platform-engineering-reviewer-lead", "platform-engineering-reviewer-senior", "platform-engineering-reviewer-principal", "platform-engineering-reviewer-forensic", "platform-engineering-reviewer-pragmatic", "platform-engineering-tester-lead", "platform-engineering-tester-senior", "platform-engineering-tester-principal", "platform-engineering-tester-forensic", "platform-engineering-tester-pragmatic", "platform-engineering-debugger-lead", "platform-engineering-debugger-senior", "platform-engineering-debugger-principal", "platform-engineering-debugger-forensic", "platform-engineering-debugger-pragmatic", "platform-engineering-optimizer-lead", "platform-engineering-optimizer-senior", "platform-engineering-optimizer-principal", "platform-engineering-optimizer-forensic", "platform-engineering-optimizer-pragmatic", "platform-engineering-hardener-lead", "platform-engineering-hardener-senior", "platform-engineering-hardener-principal", "platform-engineering-hardener-forensic", "platform-engineering-hardener-pragmatic", "platform-engineering-migrator-lead", "platform-engineering-migrator-senior", "platform-engineering-migrator-principal", "platform-engineering-migrator-forensic", "platform-engineering-migrator-pragmatic", "platform-engineering-operator-lead", "platform-engineering-operator-senior", "platform-engineering-operator-principal", "platform-engineering-operator-forensic", "platform-engineering-operator-pragmatic", "platform-engineering-auditor-lead", "platform-engineering-auditor-senior", "platform-engineering-auditor-principal", "platform-engineering-auditor-forensic", "platform-engineering-auditor-pragmatic", "platform-engineering-automator-lead", "platform-engineering-automator-senior", "platform-engineering-automator-principal", "platform-engineering-automator-forensic", "platform-engineering-automator-pragmatic", "platform-engineering-documenter-lead", "platform-engineering-documenter-senior", "platform-engineering-documenter-principal", "platform-engineering-documenter-forensic", "platform-engineering-documenter-pragmatic"]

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
