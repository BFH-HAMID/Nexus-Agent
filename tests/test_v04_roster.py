"""Offline tests for the v0.4.0 typed roster catalogue (nexus/roster)."""

from __future__ import annotations

from nexus.roster import DOMAINS, all_entries, get, handbook_path, load_domain, search


def test_roster_has_25_domains_and_1500_entries():
    assert len(DOMAINS) == 25
    assert len(all_entries()) == 1500


def test_each_domain_has_60_entries():
    for domain in DOMAINS:
        assert len(load_domain(domain)) == 60, domain


def test_get_resolves_hyphenated_domain_keys():
    entry = get("cloud-native-architect-lead")
    assert entry is not None
    assert entry.domain == "cloud-native"
    assert entry.handbook == "playbooks/roles/cloud-native-architect-lead.md"
    assert entry.teams, "every elite role should be placed in at least one team"


def test_unknown_role_returns_none():
    assert get("does-not-exist") is None
    assert load_domain("not-a-domain") == {}


def test_search_is_bounded_and_case_insensitive():
    hits = search("KUBERNETES", limit=10)
    assert 0 < len(hits) <= 10
    assert all("kubernetes" in (h.title + " ".join(h.keywords)).lower() or
               "kubernetes" in h.name for h in hits)


def test_handbooks_exist_on_disk():
    entry = get("cloud-native-architect-lead")
    path = handbook_path(entry.name)
    assert path is not None and path.is_file()
    assert "Glossary" in path.read_text(encoding="utf-8")
