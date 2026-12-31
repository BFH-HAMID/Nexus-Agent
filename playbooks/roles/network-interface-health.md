# network-interface-health

> Role ID: `network-interface-health` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Diagnose interface errors, drops, CRCs, duplex mismatches, flapping, speed negotiation issues, and counter trends on routers, switches, and Linux hosts. Use when an interface shows errors, drops, CRCs, flapping, or a duplex or speed mismatch. # Network Interface Health Use this skill when a network symptom might be caused by a physical link, switch port, cable, transceiver, duplex setting, or congested interface. ## When to Use - A host or VLAN has packet loss, latency spikes, or intermittent reachability. - A switch or router interface shows CRCs, runts, giants, drops, resets, or flaps. - You need to compare both ends of a link before replacing hardware. - A change window needs before/after interface counter evidence. - Monitoring reports rising `ifInErrors`, `ifOutErrors`, or `ifOutDiscards`. ## How It Works Interface counters are evidence, but the trend matters more than the absolute number. Capture a baseline, wait a measurement interval, capture again, then compare increments. ```text show interfaces <interface> show interfaces <interface> status show logging | include <interface>|changed state|line protocol ``` On Linux hosts: ```text ip -s link show <interface> ethtool <interface> ethtool -S <interface> ``` ## Counter Reference | Counter | Meaning | Common cause | | --- | --- | --- | | CRC | Received frame checksum failed | Bad cable, dirty fiber, bad optic, duplex mismatch | | input errors | Aggregate receive-side errors | Check sub-counters before concluding | | runts | Frames below minimum Ethernet size | Duplex mismatch, collision domain, faulty NIC | | giants | Frames larger than expected MTU | MTU mismatch or jumbo-frame boundary | | input drops | Device could not accept inbound packets | Burst, oversubscription, CPU path, queue pressure | | output drops | Egress queue discarded packets | Congestion, QoS policy, undersized uplink | | resets | Interface hardware reset | Flapping, keepalive, driver, optic, power | | collisions | Ethernet collision counter | Half duplex or negotiation mismatch | ## Diagnosis Flow ### CRCs Or Input Errors 1. Confirm counters are incrementing, not just historical. 2. Check both ends of the link. Receive-side errors usually point to the signal arriving on that side, not necessarily the port reporting the error. 3. Replace patch cable or clean/replace fiber and optics. 4. Confirm speed/duplex settings match on both sides. 5. Check logs for flap events around the same timestamp. ### Drops 1. Separate input drops from output drops. 2. Compare interface rate against capacity. 3. Check QoS policy, queue counters, and whether the link is an oversubscribed uplink. 4. Treat queue tuning as secondary. First prove whether the link is congested. ### Duplex And Speed Prefer auto-negotiation on modern Ethernet links when both sides support it. If one side must be fixed, configure both sides explicitly and document why. Never mix fixed speed/duplex on one side with auto on the other. ```text show interfaces <interface> | include duplex|speed ``` ## Safe Parser Example Slice each interface block from one header to the next. Do not use an arbitrary character window; large interface blocks can cause counters to be missed or assigned to the wrong port. ```python import re from typing import Any HEADER_RE = re.compile( r"^(?P<name>\S+) is (?P<status>(?:administratively )?down|up), " r"line protocol is (?P<protocol>up|down)", re.I | re.M, ) ERROR_RE = re.compile(r"(?P<input>\d+) input errors, (?P<crc>\d+) CRC", re.I) DROP_RE = re.compile(r"(?P<output>\d+) output errors", re.I) DUPLEX_RE = re.compile(r"(?P<duplex>Full|Half|Auto)-duplex,\s+(?P<speed>[^,]+)", re.I) def parse_show_interfaces(raw: str) -> list[dict[str, Any]]: headers = list(HEADER_RE.finditer(raw)) interfaces = [] for index, header in enumerate(headers): end = headers[index + 1].start() if index + 1 < len(headers) else len(raw) block = raw[header.start():end] errors = ERROR_RE.search(block) drops = DROP_RE.search(block) duplex = DUPLEX_RE.search(block) interfaces.append({ "name": header.group("name"), "status": header.group("status"), "protocol": header.group("protocol"), "duplex": duplex.group("duplex") if duplex else "unknown", "speed": duplex.group("speed").strip() if duplex else "unknown", "input_errors": int(errors.group("input")) if errors else 0, "crc_errors": int(errors.group("crc")) if errors else 0, "output_errors": int(drops.group("output")) if drops else 0, }) return interfaces ``` ## Examples ### CRCs On One Switch Port 1. Capture counters on the local port. 2. Capture counters on the connected remote port. 3. Replace the cable or optic before changing routing or firewall rules. 4. Clear counters only after recording the baseline. 5. Recheck after a fixed interval. ### Internet Slow But LAN Is Fine 1. Check WAN interface drops/errors. 2. Check LAN uplink utilization and output drops. 3. Check gateway CPU if the WAN link is clean but throughput is still low. 4. Compare wired and wireless tests before blaming upstream service. ## Anti-Patterns - Clearing counters before saving a baseline. - Looking at only one side of a link. - Assuming all historical CRCs are active problems without a time window. - Mixing auto-negotiation on one side with fixed speed/duplex on the other. - Treating output drops as a cable problem before checking congestion. ## See Also - Agent: `network-troubleshooter` - Skill: `network-config-validation` - Skill: `homelab-network-setup`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: network-interface-health, diagnose, interface, errors, drops, crcs।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `network-interface-health`
- `diagnose`
- `interface`
- `errors`
- `drops`
- `crcs`
- `duplex`
- `mismatches`
- `flapping`
- `speed`
- `negotiation`
- `issues`
- `counter`
- `trends`

### Invocation

```bash
nexus ask "<task>" --role network-interface-health
nexus prompt --role network-interface-health
nexus team role network-interface-health
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `network-interface-health` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `diagnose` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `interface` | must be verified before promotion to production | documented decision record |
| `errors` | a common source of silent regressions when changed | documented decision record |
| `drops` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `crcs` | must be verified before promotion to production | documented decision record |
| `duplex` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `mismatches` | a common source of silent regressions when changed | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected network-interface-health, diagnose, interface surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | no regression versus the established baseline |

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
| Root cause crosses domain boundaries | `nexus teams role network-interface-health` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as network-interface-health. Review the current state of network-interface-health and list the top three risks ordered by task success.

Act as network-interface-health. Produce a reversible plan to improve diagnose with explicit verification commands and a rollback path.

Act as network-interface-health. Explain to a newcomer in Bangla and English why interface matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising network-interface-health without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "network-interface-health"
nexus vault bundle "network-interface-health"
nexus routelearn record --task "..." --predicted general --actual network-interface-health
nexus timeline add --role network-interface-health --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `network-interface-health` | review criterion | `network-interface-health` |
| `diagnose` | measurement surface | `network-interface-health` |
| `interface` | design constraint | `network-interface-health` |
| `errors` | review criterion | `network-interface-health` |
| `drops` | measurement surface | `network-interface-health` |
| `crcs` | measurement surface | `network-interface-health` |
| `duplex` | measurement surface | `network-interface-health` |
| `mismatches` | core concept to verify | `network-interface-health` |

### Search this handbook with the local vault

```bash
nexus vault search "network-interface-health" --prefix playbooks/roles
nexus vault bundle "network-interface-health network-interface-health"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
