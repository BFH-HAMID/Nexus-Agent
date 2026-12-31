# cisco-ios-patterns

> Role ID: `cisco-ios-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Cisco IOS and IOS-XE review patterns for show commands, config hierarchy, wildcard masks, ACL placement, interface hygiene, and safe change-window verification. Use when reading, writing, or reviewing Cisco IOS / IOS-XE configuration or planning a change window. # Cisco IOS Patterns Use this skill when reviewing Cisco IOS or IOS-XE snippets, building a change-window checklist, or explaining how to collect evidence from a router or switch without making the incident worse. ## When to Use - Reviewing IOS or IOS-XE configuration before a planned change. - Choosing read-only `show` commands for troubleshooting. - Checking ACL wildcard masks and interface direction. - Explaining global, interface, routing process, and line configuration modes. - Verifying that a change landed in running config and was saved intentionally. ## Operating Rules Treat IOS examples as patterns, not paste-ready production changes. Confirm the platform, interface names, current config, rollback path, and out-of-band access before making changes on a real device. Prefer this workflow: 1. Capture current state with read-only commands. 2. Review the exact candidate config. 3. Confirm management access cannot be locked out. 4. Apply the smallest change in a maintenance window. 5. Re-read state, compare to the baseline, then save only after validation. ## Mode Reference ```text Router> enable Router# show running-config Router# configure terminal Router(config)# interface GigabitEthernet0/1 Router(config-if)# description UPLINK-TO-CORE Router(config-if)# no shutdown Router(config-if)# exit Router(config)# end Router# show running-config interface GigabitEthernet0/1 ``` `running-config` is active memory. `startup-config` is what survives reload. Do not save a change just because a command was accepted; validate behavior first, then use `copy running-config startup-config` if the change is approved. ## Read-Only Collection ```text show version show inventory show processes cpu sorted show memory statistics show logging show running-config | section line vty show running-config | section interface show running-config | section router bgp show ip interface brief show interfaces show interfaces status show vlan brief show mac address-table show spanning-tree show ip route show ip protocols show ip access-lists show route-map show ip prefix-list ``` Collect the specific section you need instead of dumping full config into a ticket when the config may contain secrets, customer names, or private topology. ## Wildcard Masks IOS ACL and many routing statements use wildcard masks, not subnet masks. ```text Subnet mask Wildcard mask 255.255.255.255 0.0.0.0 255.255.255.252 0.0.0.3 255.255.255.0 0.0.0.255 255.255.0.0 0.0.255.255 ``` Review wildcard masks before deployment. A subnet mask accidentally used as a wildcard can match far more traffic than intended. ```text ip access-list extended WEB-IN 10 permit tcp 192.0.2.0 0.0.0.255 any eq 443 999 deny ip any any log ``` Every ACL has an implicit deny at the end. Add an explicit logged deny when the operational goal includes observing misses, and confirm logging volume is safe. ## ACL Placement Review Before applying an ACL to an interface, answer these questions: - Which traffic direction is being filtered, `in` or `out`? - Is management traffic sourced from a known jump host or management subnet? - Is there an explicit permit for required routing, DNS, NTP, monitoring, or application traffic? - Are hit counters available from a safe test source? - Is there a rollback command and an active console or out-of-band path? Do not test reachability by removing firewall or ACL protections. Read counters, logs, and route state first. ## Interface Hygiene ```text interface GigabitEthernet0/1 description UPLINK-TO-CORE switchport mode trunk switchport trunk allowed vlan 10,20,30 switchport trunk native vlan 999 no shutdown ``` Use clear descriptions, explicit switchport mode, and documented native VLANs. On routed interfaces, confirm the mask, peer addressing, and routing process before assuming link state means forwarding is correct. ## Change-Window Verification Use before/after checks that match the actual change. ```text show running-config | section interface GigabitEthernet0/1 show interfaces GigabitEthernet0/1 show logging | include GigabitEthernet0/1|changed state|line protocol show ip route <prefix> show ip access-lists <name> ``` For routing changes, also capture neighbor state and route tables before and after the change. For ACL changes, compare hit counters from a planned test source rather than relying on a generic ping. ## Anti-Patterns - Applying a generated config without a device-specific diff. - Saving configuration before post-change checks pass. - Using a subnet mask where IOS expects a wildcard mask. - Applying an ACL to the wrong interface direction. - Troubleshooting by disabling ACLs, route policies, or authentication. - Pasting full configs into public tools without sanitizing secrets and topology. ## See Also - Agent: `network-config-reviewer` - Agent: `network-troubleshooter` - Skill: `network-config-validation` - Skill: `network-interface-health`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: cisco-ios-patterns, ios-xe, change-window, cisco, ios, review।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `cisco-ios-patterns`
- `ios-xe`
- `change-window`
- `cisco`
- `ios`
- `review`
- `patterns`
- `show`
- `commands`
- `config`
- `hierarchy`
- `wildcard`
- `masks`
- `acl`

### Invocation

```bash
nexus ask "<task>" --role cisco-ios-patterns
nexus prompt --role cisco-ios-patterns
nexus team role cisco-ios-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `cisco-ios-patterns` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `ios-xe` | provides a measurable signal for acceptance criteria | documented decision record |
| `change-window` | a common source of silent regressions when changed | documented decision record |
| `cisco` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `ios` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `review` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `patterns` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `show` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected cisco-ios-patterns, ios-xe, change-window surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | measured on a reproducible workload |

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

Escalate when an assumption fails verification twice.
Primary teams: platform-infrastructure-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role cisco-ios-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as cisco-ios-patterns. Review the current state of cisco-ios-patterns and list the top three risks ordered by task success.

Act as cisco-ios-patterns. Produce a reversible plan to improve ios-xe with explicit verification commands and a rollback path.

Act as cisco-ios-patterns. Explain to a newcomer in Bangla and English why change-window matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising cisco-ios-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "cisco-ios-patterns"
nexus vault bundle "cisco-ios-patterns"
nexus routelearn record --task "..." --predicted general --actual cisco-ios-patterns
nexus timeline add --role cisco-ios-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `cisco-ios-patterns` | design constraint | `cisco-ios-patterns` |
| `ios-xe` | design constraint | `cisco-ios-patterns` |
| `change-window` | design constraint | `cisco-ios-patterns` |
| `cisco` | review criterion | `cisco-ios-patterns` |
| `ios` | operational boundary | `cisco-ios-patterns` |
| `review` | core concept to verify | `cisco-ios-patterns` |
| `patterns` | measurement surface | `cisco-ios-patterns` |
| `show` | measurement surface | `cisco-ios-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "cisco-ios-patterns" --prefix playbooks/roles
nexus vault bundle "cisco-ios-patterns cisco-ios-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
