"""Generated schema/contract checks for the Bangla AI & Localization role pack."""
from __future__ import annotations

import re
import yaml
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROLES = ["bengali-ai-architect-lead", "bengali-ai-architect-senior", "bengali-ai-architect-principal", "bengali-ai-architect-forensic", "bengali-ai-architect-pragmatic", "bengali-ai-builder-lead", "bengali-ai-builder-senior", "bengali-ai-builder-principal", "bengali-ai-builder-forensic", "bengali-ai-builder-pragmatic", "bengali-ai-reviewer-lead", "bengali-ai-reviewer-senior", "bengali-ai-reviewer-principal", "bengali-ai-reviewer-forensic", "bengali-ai-reviewer-pragmatic", "bengali-ai-tester-lead", "bengali-ai-tester-senior", "bengali-ai-tester-principal", "bengali-ai-tester-forensic", "bengali-ai-tester-pragmatic", "bengali-ai-debugger-lead", "bengali-ai-debugger-senior", "bengali-ai-debugger-principal", "bengali-ai-debugger-forensic", "bengali-ai-debugger-pragmatic", "bengali-ai-optimizer-lead", "bengali-ai-optimizer-senior", "bengali-ai-optimizer-principal", "bengali-ai-optimizer-forensic", "bengali-ai-optimizer-pragmatic", "bengali-ai-hardener-lead", "bengali-ai-hardener-senior", "bengali-ai-hardener-principal", "bengali-ai-hardener-forensic", "bengali-ai-hardener-pragmatic", "bengali-ai-migrator-lead", "bengali-ai-migrator-senior", "bengali-ai-migrator-principal", "bengali-ai-migrator-forensic", "bengali-ai-migrator-pragmatic", "bengali-ai-operator-lead", "bengali-ai-operator-senior", "bengali-ai-operator-principal", "bengali-ai-operator-forensic", "bengali-ai-operator-pragmatic", "bengali-ai-auditor-lead", "bengali-ai-auditor-senior", "bengali-ai-auditor-principal", "bengali-ai-auditor-forensic", "bengali-ai-auditor-pragmatic", "bengali-ai-automator-lead", "bengali-ai-automator-senior", "bengali-ai-automator-principal", "bengali-ai-automator-forensic", "bengali-ai-automator-pragmatic", "bengali-ai-documenter-lead", "bengali-ai-documenter-senior", "bengali-ai-documenter-principal", "bengali-ai-documenter-forensic", "bengali-ai-documenter-pragmatic"]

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
