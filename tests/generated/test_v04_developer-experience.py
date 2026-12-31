"""Generated schema/contract checks for the Developer Experience role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["developer-experience-architect-lead", "developer-experience-architect-senior", "developer-experience-architect-principal", "developer-experience-architect-forensic", "developer-experience-architect-pragmatic", "developer-experience-builder-lead", "developer-experience-builder-senior", "developer-experience-builder-principal", "developer-experience-builder-forensic", "developer-experience-builder-pragmatic", "developer-experience-reviewer-lead", "developer-experience-reviewer-senior", "developer-experience-reviewer-principal", "developer-experience-reviewer-forensic", "developer-experience-reviewer-pragmatic", "developer-experience-tester-lead", "developer-experience-tester-senior", "developer-experience-tester-principal", "developer-experience-tester-forensic", "developer-experience-tester-pragmatic", "developer-experience-debugger-lead", "developer-experience-debugger-senior", "developer-experience-debugger-principal", "developer-experience-debugger-forensic", "developer-experience-debugger-pragmatic", "developer-experience-optimizer-lead", "developer-experience-optimizer-senior", "developer-experience-optimizer-principal", "developer-experience-optimizer-forensic", "developer-experience-optimizer-pragmatic", "developer-experience-hardener-lead", "developer-experience-hardener-senior", "developer-experience-hardener-principal", "developer-experience-hardener-forensic", "developer-experience-hardener-pragmatic", "developer-experience-migrator-lead", "developer-experience-migrator-senior", "developer-experience-migrator-principal", "developer-experience-migrator-forensic", "developer-experience-migrator-pragmatic", "developer-experience-operator-lead", "developer-experience-operator-senior", "developer-experience-operator-principal", "developer-experience-operator-forensic", "developer-experience-operator-pragmatic", "developer-experience-auditor-lead", "developer-experience-auditor-senior", "developer-experience-auditor-principal", "developer-experience-auditor-forensic", "developer-experience-auditor-pragmatic", "developer-experience-automator-lead", "developer-experience-automator-senior", "developer-experience-automator-principal", "developer-experience-automator-forensic", "developer-experience-automator-pragmatic", "developer-experience-documenter-lead", "developer-experience-documenter-senior", "developer-experience-documenter-principal", "developer-experience-documenter-forensic", "developer-experience-documenter-pragmatic"]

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
