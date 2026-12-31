"""Generated schema/contract checks for the Edge & IoT role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["edge-iot-architect-lead", "edge-iot-architect-senior", "edge-iot-architect-principal", "edge-iot-architect-forensic", "edge-iot-architect-pragmatic", "edge-iot-builder-lead", "edge-iot-builder-senior", "edge-iot-builder-principal", "edge-iot-builder-forensic", "edge-iot-builder-pragmatic", "edge-iot-reviewer-lead", "edge-iot-reviewer-senior", "edge-iot-reviewer-principal", "edge-iot-reviewer-forensic", "edge-iot-reviewer-pragmatic", "edge-iot-tester-lead", "edge-iot-tester-senior", "edge-iot-tester-principal", "edge-iot-tester-forensic", "edge-iot-tester-pragmatic", "edge-iot-debugger-lead", "edge-iot-debugger-senior", "edge-iot-debugger-principal", "edge-iot-debugger-forensic", "edge-iot-debugger-pragmatic", "edge-iot-optimizer-lead", "edge-iot-optimizer-senior", "edge-iot-optimizer-principal", "edge-iot-optimizer-forensic", "edge-iot-optimizer-pragmatic", "edge-iot-hardener-lead", "edge-iot-hardener-senior", "edge-iot-hardener-principal", "edge-iot-hardener-forensic", "edge-iot-hardener-pragmatic", "edge-iot-migrator-lead", "edge-iot-migrator-senior", "edge-iot-migrator-principal", "edge-iot-migrator-forensic", "edge-iot-migrator-pragmatic", "edge-iot-operator-lead", "edge-iot-operator-senior", "edge-iot-operator-principal", "edge-iot-operator-forensic", "edge-iot-operator-pragmatic", "edge-iot-auditor-lead", "edge-iot-auditor-senior", "edge-iot-auditor-principal", "edge-iot-auditor-forensic", "edge-iot-auditor-pragmatic", "edge-iot-automator-lead", "edge-iot-automator-senior", "edge-iot-automator-principal", "edge-iot-automator-forensic", "edge-iot-automator-pragmatic", "edge-iot-documenter-lead", "edge-iot-documenter-senior", "edge-iot-documenter-principal", "edge-iot-documenter-forensic", "edge-iot-documenter-pragmatic"]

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
