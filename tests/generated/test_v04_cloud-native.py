"""Generated schema/contract checks for the Cloud Native role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["cloud-native-architect-lead", "cloud-native-architect-senior", "cloud-native-architect-principal", "cloud-native-architect-forensic", "cloud-native-architect-pragmatic", "cloud-native-builder-lead", "cloud-native-builder-senior", "cloud-native-builder-principal", "cloud-native-builder-forensic", "cloud-native-builder-pragmatic", "cloud-native-reviewer-lead", "cloud-native-reviewer-senior", "cloud-native-reviewer-principal", "cloud-native-reviewer-forensic", "cloud-native-reviewer-pragmatic", "cloud-native-tester-lead", "cloud-native-tester-senior", "cloud-native-tester-principal", "cloud-native-tester-forensic", "cloud-native-tester-pragmatic", "cloud-native-debugger-lead", "cloud-native-debugger-senior", "cloud-native-debugger-principal", "cloud-native-debugger-forensic", "cloud-native-debugger-pragmatic", "cloud-native-optimizer-lead", "cloud-native-optimizer-senior", "cloud-native-optimizer-principal", "cloud-native-optimizer-forensic", "cloud-native-optimizer-pragmatic", "cloud-native-hardener-lead", "cloud-native-hardener-senior", "cloud-native-hardener-principal", "cloud-native-hardener-forensic", "cloud-native-hardener-pragmatic", "cloud-native-migrator-lead", "cloud-native-migrator-senior", "cloud-native-migrator-principal", "cloud-native-migrator-forensic", "cloud-native-migrator-pragmatic", "cloud-native-operator-lead", "cloud-native-operator-senior", "cloud-native-operator-principal", "cloud-native-operator-forensic", "cloud-native-operator-pragmatic", "cloud-native-auditor-lead", "cloud-native-auditor-senior", "cloud-native-auditor-principal", "cloud-native-auditor-forensic", "cloud-native-auditor-pragmatic", "cloud-native-automator-lead", "cloud-native-automator-senior", "cloud-native-automator-principal", "cloud-native-automator-forensic", "cloud-native-automator-pragmatic", "cloud-native-documenter-lead", "cloud-native-documenter-senior", "cloud-native-documenter-principal", "cloud-native-documenter-forensic", "cloud-native-documenter-pragmatic"]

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
