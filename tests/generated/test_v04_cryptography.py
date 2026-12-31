"""Generated schema/contract checks for the Cryptographic Engineering role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["cryptography-architect-lead", "cryptography-architect-senior", "cryptography-architect-principal", "cryptography-architect-forensic", "cryptography-architect-pragmatic", "cryptography-builder-lead", "cryptography-builder-senior", "cryptography-builder-principal", "cryptography-builder-forensic", "cryptography-builder-pragmatic", "cryptography-reviewer-lead", "cryptography-reviewer-senior", "cryptography-reviewer-principal", "cryptography-reviewer-forensic", "cryptography-reviewer-pragmatic", "cryptography-tester-lead", "cryptography-tester-senior", "cryptography-tester-principal", "cryptography-tester-forensic", "cryptography-tester-pragmatic", "cryptography-debugger-lead", "cryptography-debugger-senior", "cryptography-debugger-principal", "cryptography-debugger-forensic", "cryptography-debugger-pragmatic", "cryptography-optimizer-lead", "cryptography-optimizer-senior", "cryptography-optimizer-principal", "cryptography-optimizer-forensic", "cryptography-optimizer-pragmatic", "cryptography-hardener-lead", "cryptography-hardener-senior", "cryptography-hardener-principal", "cryptography-hardener-forensic", "cryptography-hardener-pragmatic", "cryptography-migrator-lead", "cryptography-migrator-senior", "cryptography-migrator-principal", "cryptography-migrator-forensic", "cryptography-migrator-pragmatic", "cryptography-operator-lead", "cryptography-operator-senior", "cryptography-operator-principal", "cryptography-operator-forensic", "cryptography-operator-pragmatic", "cryptography-auditor-lead", "cryptography-auditor-senior", "cryptography-auditor-principal", "cryptography-auditor-forensic", "cryptography-auditor-pragmatic", "cryptography-automator-lead", "cryptography-automator-senior", "cryptography-automator-principal", "cryptography-automator-forensic", "cryptography-automator-pragmatic", "cryptography-documenter-lead", "cryptography-documenter-senior", "cryptography-documenter-principal", "cryptography-documenter-forensic", "cryptography-documenter-pragmatic"]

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
