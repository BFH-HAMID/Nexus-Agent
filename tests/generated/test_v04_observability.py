"""Generated schema/contract checks for the Observability Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["observability-architect-lead", "observability-architect-senior", "observability-architect-principal", "observability-architect-forensic", "observability-architect-pragmatic", "observability-builder-lead", "observability-builder-senior", "observability-builder-principal", "observability-builder-forensic", "observability-builder-pragmatic", "observability-reviewer-lead", "observability-reviewer-senior", "observability-reviewer-principal", "observability-reviewer-forensic", "observability-reviewer-pragmatic", "observability-tester-lead", "observability-tester-senior", "observability-tester-principal", "observability-tester-forensic", "observability-tester-pragmatic", "observability-debugger-lead", "observability-debugger-senior", "observability-debugger-principal", "observability-debugger-forensic", "observability-debugger-pragmatic", "observability-optimizer-lead", "observability-optimizer-senior", "observability-optimizer-principal", "observability-optimizer-forensic", "observability-optimizer-pragmatic", "observability-hardener-lead", "observability-hardener-senior", "observability-hardener-principal", "observability-hardener-forensic", "observability-hardener-pragmatic", "observability-migrator-lead", "observability-migrator-senior", "observability-migrator-principal", "observability-migrator-forensic", "observability-migrator-pragmatic", "observability-operator-lead", "observability-operator-senior", "observability-operator-principal", "observability-operator-forensic", "observability-operator-pragmatic", "observability-auditor-lead", "observability-auditor-senior", "observability-auditor-principal", "observability-auditor-forensic", "observability-auditor-pragmatic", "observability-automator-lead", "observability-automator-senior", "observability-automator-principal", "observability-automator-forensic", "observability-automator-pragmatic", "observability-documenter-lead", "observability-documenter-senior", "observability-documenter-principal", "observability-documenter-forensic", "observability-documenter-pragmatic"]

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
