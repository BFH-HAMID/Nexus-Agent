# network-bgp-diagnostics

> Role ID: `network-bgp-diagnostics` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Diagnostics-only BGP troubleshooting patterns for neighbor state, route exchange, prefix policy, AS path inspection, and safe evidence collection. Use when a BGP neighbor is down, routes are missing, or prefix policy and AS path need inspection. # Network BGP Diagnostics Use this skill when a BGP session is down, flapping, established with missing routes, or advertising unexpected prefixes. The default workflow is read-only evidence collection; policy and reset actions belong in a reviewed change window. ## When to Use - BGP neighbors are stuck in Idle, Connect, Active, OpenSent, or OpenConfirm. - A session is Established but expected prefixes are missing. - A route-map, prefix-list, max-prefix limit, or AS path policy may be filtering routes. - You need before/after evidence for a BGP change. - You are reviewing automation that parses BGP summary output. ## Read-Only Triage Flow 1. Identify the exact neighbor, address family, VRF, and local/remote ASNs. 2. Capture summary state and last reset reason. 3. Prove reachability to the peer source address. 4. Check route policy references before assuming transport failure. 5. Compare advertised, received, and installed routes where the platform supports those commands. ```text show bgp summary show bgp neighbors <peer> show ip route <peer> show tcp brief | include <peer>|:179 show logging | include BGP|<peer> show running-config | section router bgp show ip prefix-list show route-map ``` Use platform-specific address-family commands when the device uses VRFs, IPv6, VPNv4, or EVPN. Do not assume global IPv4 unicast. ## State Interpretation | State | First checks | | --- | --- | | Established with prefix count | Route exchange is up; inspect policy and table selection | | Established with zero prefixes | Check inbound policy, max-prefix, advertised routes, and AFI/SAFI | | Active | TCP session is not completing; check routing, source, ACLs, and peer reachability | | Connect | TCP connection is in progress; check path and remote listener | | OpenSent/OpenConfirm | TCP works; check ASN, authentication, timers, capabilities, and logs | | Idle | Neighbor may be disabled, missing config, blocked by policy, or backoff timer | ## Transport Checks ```text ping <peer> source <local-source> traceroute <peer> source <local-source> show ip route <peer> show bgp neighbors <peer> | include BGP state|Last reset|Local host|Foreign host ``` If the peer is sourced from a loopback, confirm both directions route to the loopback addresses and that the neighbor config uses the expected update source. Avoid disabling ACLs or firewall policy as a diagnostic shortcut. Read hit counters, logs, and path state first. ## Route Policy Checks ```text show bgp neighbors <peer> advertised-routes show bgp neighbors <peer> routes show ip prefix-list <name> show route-map <name> show bgp <prefix> ``` Some platforms require additional configuration before `received-routes` is available. Do not add that configuration during incident triage unless the operator approves the change. ## AS Path And Prefix Review ```text show bgp regexp _65001_ show bgp regexp ^65001$ show bgp <prefix> show bgp neighbors <peer> advertised-routes | include Network|Path|<prefix> ``` Use AS-path regex carefully. `_65001_` matches AS 65001 as a token. Plain `65001` can match longer ASNs or unrelated text. ## Parser Pattern ```python import re from typing import Any BGP_SUMMARY_RE = re.compile( r"^(?P<neighbor>\d{1,3}(?:\.\d{1,3}){3})\s+" r"(?P<version>\d+)\s+" r"(?P<remote_as>\d+)\s+" r"(?P<msg_rcvd>\d+)\s+" r"(?P<msg_sent>\d+)\s+" r"(?P<table_version>\d+)\s+" r"(?P<input_queue>\d+)\s+" r"(?P<output_queue>\d+)\s+" r"(?P<uptime>\S+)\s+" r"(?P<state_or_prefixes>\S+)$", re.M, ) def parse_bgp_summary(raw: str) -> list[dict[str, Any]]: rows = [] for match in BGP_SUMMARY_RE.finditer(raw): state_or_prefixes = match.group("state_or_prefixes") if state_or_prefixes.isdigit(): state = "Established" prefixes_received = int(state_or_prefixes) else: state = state_or_prefixes prefixes_received = None rows.append({ "neighbor": match.group("neighbor"), "remote_as": int(match.group("remote_as")), "state": state, "prefixes_received": prefixes_received, "uptime": match.group("uptime"), }) return rows ``` Prefer structured parser output when available, but store raw output with the incident record because BGP summary formats vary by platform and address family. ## Change-Window Only These actions can affect routing and should not be suggested as automatic diagnostics: - Clearing a BGP session. - Changing neighbor authentication, timers, update source, route-maps, or prefix-lists. - Enabling additional received-route storage. - Relaxing firewall, ACL, or control-plane policy. If a reset is approved, prefer the least disruptive soft or route-refresh option supported by the platform and document exactly why it is safe. ## Anti-Patterns - Assuming `Active` always means the remote side is down. - Ignoring VRF, address family, or update-source differences. - Using broad AS-path regex without token boundaries. - Hard-resetting a peer before reading last reset reason and logs. - Treating missing `received-routes` output as proof that no routes arrived. ## See Also - Skill: `cisco-ios-patterns` - Skill: `network-config-validation` - Skill: `network-interface-health`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: network-bgp-diagnostics, diagnostics-only, bgp, troubleshooting, patterns, neighbor।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `network-bgp-diagnostics`
- `diagnostics-only`
- `bgp`
- `troubleshooting`
- `patterns`
- `neighbor`
- `state`
- `route`
- `exchange`
- `prefix`
- `policy`
- `path`
- `inspection`
- `safe`

### Invocation

```bash
nexus ask "<task>" --role network-bgp-diagnostics
nexus prompt --role network-bgp-diagnostics
nexus team role network-bgp-diagnostics
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `network-bgp-diagnostics` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `diagnostics-only` | must be verified before promotion to production | configuration diff and validation output |
| `bgp` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `troubleshooting` | shapes design decisions in skills | test report and reviewer sign-off |
| `patterns` | provides a measurable signal for acceptance criteria | documented decision record |
| `neighbor` | provides a measurable signal for acceptance criteria | documented decision record |
| `state` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `route` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected network-bgp-diagnostics, diagnostics-only, bgp surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | verified both in CI and on a realistic sample |

## 8. Focus Areas (from the role definition)


## 9. Operating Instructions


## 10. Practices for this Discipline

- Clarify the objective.
- Inspect existing context.
- Deliver verifiable work.

### Checklist

- [ ] Clarify the objective and attach evidence
- [ ] Inspect existing context and attach evidence
- [ ] Deliver verifiable work and attach evidence
- [ ] Confirm `task success` and `safety` did not regress
- [ ] Check for secret leakage, scope creep and irreversible side effects
- [ ] Summarise remaining risk in two sentences or fewer

## 11. Escalation & Handoff

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: platform-infrastructure-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role network-bgp-diagnostics` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as network-bgp-diagnostics. Review the current state of network-bgp-diagnostics and list the top three risks ordered by task success.

Act as network-bgp-diagnostics. Produce a reversible plan to improve diagnostics-only with explicit verification commands and a rollback path.

Act as network-bgp-diagnostics. Explain to a newcomer in Bangla and English why bgp matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising network-bgp-diagnostics without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "network-bgp-diagnostics"
nexus vault bundle "network-bgp-diagnostics"
nexus routelearn record --task "..." --predicted general --actual network-bgp-diagnostics
nexus timeline add --role network-bgp-diagnostics --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `network-bgp-diagnostics` | core concept to verify | `network-bgp-diagnostics` |
| `diagnostics-only` | operational boundary | `network-bgp-diagnostics` |
| `bgp` | core concept to verify | `network-bgp-diagnostics` |
| `troubleshooting` | measurement surface | `network-bgp-diagnostics` |
| `patterns` | measurement surface | `network-bgp-diagnostics` |
| `neighbor` | core concept to verify | `network-bgp-diagnostics` |
| `state` | operational boundary | `network-bgp-diagnostics` |
| `route` | review criterion | `network-bgp-diagnostics` |

### Search this handbook with the local vault

```bash
nexus vault search "network-bgp-diagnostics" --prefix playbooks/roles
nexus vault bundle "network-bgp-diagnostics network-bgp-diagnostics"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
