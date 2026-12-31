# network-config-validation

> Role ID: `network-config-validation` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Pre-deployment checks for router and switch configuration, including dangerous commands, duplicate addresses, subnet overlaps, stale references, management-plane risk, and IOS-style security hygiene. Use when reviewing a router or switch configuration before deployment. # Network Config Validation Use this skill to review network configuration before a change window or before an automation run touches production devices. ## When to Use - Reviewing Cisco IOS or IOS-XE style snippets before deployment. - Auditing generated config from scripts or templates. - Looking for dangerous commands, duplicate IP addresses, or subnet overlaps. - Checking whether ACLs, route-maps, prefix-lists, or line policies are referenced but not defined. - Building lightweight pre-flight scripts for network automation. ## How It Works Treat config validation as layered evidence, not as a complete parser. Regex checks are useful for pre-flight warnings, but final approval still needs a network engineer to review intent, platform syntax, and rollback steps. Validate in this order: 1. Destructive commands. 2. Credential and management-plane exposure. 3. Duplicate addresses and overlapping subnets. 4. Stale references to ACLs, route-maps, prefix-lists, and interfaces. 5. Operational hygiene such as NTP, timestamps, remote logging, and banners. ## Dangerous Command Detection ```python import re DANGEROUS_PATTERNS: list[tuple[re.Pattern[str], str]] = [ (re.compile(r"\breload\b", re.I), "reload causes downtime"), (re.compile(r"\berase\s+(startup|nvram|flash)", re.I), "erases persistent storage"), (re.compile(r"\bformat\b", re.I), "formats a device filesystem"), (re.compile(r"\bno\s+router\s+(bgp|ospf|eigrp)\b", re.I), "removes a routing process"), (re.compile(r"\bno\s+interface\s+\S+", re.I), "removes interface configuration"), (re.compile(r"\baaa\s+new-model\b", re.I), "changes authentication behavior"), (re.compile(r"\bcrypto\s+key\s+(zeroize|generate)\b", re.I), "changes device SSH keys"), ] def find_dangerous_commands(lines: list[str]) -> list[dict[str, str | int]]: findings = [] for line_number, line in enumerate(lines, start=1): stripped = line.strip() for pattern, reason in DANGEROUS_PATTERNS: if pattern.search(stripped): findings.append({ "line": line_number, "command": stripped, "reason": reason, }) return findings ``` ## Duplicate IPs And Subnet Overlaps ```python import ipaddress import re from collections import Counter IP_ADDRESS_RE = re.compile( r"^\s*ip address\s+" r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+" r"(?P<mask>\d{1,3}(?:\.\d{1,3}){3})\b", re.I | re.M, ) def extract_interfaces(config: str) -> list[dict[str, str]]: results = [] current = None for line in config.splitlines(): if line.startswith("interface "): current = line.split(maxsplit=1)[1] continue match = IP_ADDRESS_RE.match(line) if current and match: ip = match.group("ip") mask = match.group("mask") network = ipaddress.ip_interface(f"{ip}/{mask}").network results.append({"interface": current, "ip": ip, "network": str(network)}) return results def find_duplicate_ips(config: str) -> list[str]: ips = [entry["ip"] for entry in extract_interfaces(config)] counts = Counter(ips) return sorted(ip for ip, count in counts.items() if count > 1) def find_subnet_overlaps(config: str) -> list[tuple[str, str]]: networks = [ipaddress.ip_network(entry["network"]) for entry in extract_interfaces(config)] overlaps = [] for index, left in enumerate(networks): for right in networks[index + 1:]: if left.overlaps(right): overlaps.append((str(left), str(right))) return overlaps ``` ## Management-Plane Checks Parse VTY blocks by section so access-class checks do not spill across unrelated lines. ```python import re def iter_blocks(config: str, starts_with: str) -> list[str]: blocks = [] current: list[str] = [] for line in config.splitlines(): if line.startswith(starts_with): if current: blocks.append("\n".join(current)) current = [line] continue if current: if line and not line.startswith(" "): blocks.append("\n".join(current)) current = [] else: current.append(line) if current: blocks.append("\n".join(current)) return blocks def check_vty_blocks(config: str) -> list[str]: issues = [] for block in iter_blocks(config, "line vty"): if re.search(r"transport\s+input\s+.*telnet", block, re.I): issues.append("VTY allows Telnet; require SSH only.") if not re.search(r"\baccess-class\s+\S+\s+in\b", block, re.I): issues.append("VTY block has no inbound access-class source restriction.") if not re.search(r"\bexec-timeout\s+\d+\s+\d+\b", block, re.I): issues.append("VTY block has no explicit exec-timeout.") return issues ``` ## Security Hygiene Checks ```python SECURITY_PATTERNS = [ (re.compile(r"\bsnmp-server community\s+(public|private)\b", re.I), "default SNMP community configured"), (re.compile(r"\bsnmp-server community\s+\S+", re.I), "SNMPv2 community string configured; prefer SNMPv3 authPriv"), (re.compile(r"\bip ssh version 1\b", re.I), "SSH version 1 enabled"), (re.compile(r"\benable password\b", re.I), "enable password is present; use enable secret"), (re.compile(r"\busername\s+\S+\s+password\b", re.I), "local username uses password instead of secret"), ] BEST_PRACTICE_PATTERNS = [ (re.compile(r"\bntp server\b", re.I), "NTP server"), (re.compile(r"\bservice timestamps\b", re.I), "log timestamps"), [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: network-config-validation, pre-deployment, management-plane, ios-style, checks, router।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `network-config-validation`
- `pre-deployment`
- `management-plane`
- `ios-style`
- `checks`
- `router`
- `switch`
- `configuration`
- `including`
- `dangerous`
- `commands`
- `duplicate`
- `addresses`
- `subnet`

### Invocation

```bash
nexus ask "<task>" --role network-config-validation
nexus prompt --role network-config-validation
nexus team role network-config-validation
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `network-config-validation` | shapes design decisions in skills | audit log or reproducible transcript |
| `pre-deployment` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `management-plane` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `ios-style` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `checks` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `router` | shapes design decisions in skills | documented decision record |
| `switch` | provides a measurable signal for acceptance criteria | documented decision record |
| `configuration` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected network-config-validation, pre-deployment, management-plane surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | no regression versus the established baseline |
| G3 | clarity | documented with a pass/fail artefact |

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
| Root cause crosses domain boundaries | `nexus teams role network-config-validation` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as network-config-validation. Review the current state of network-config-validation and list the top three risks ordered by task success.

Act as network-config-validation. Produce a reversible plan to improve pre-deployment with explicit verification commands and a rollback path.

Act as network-config-validation. Explain to a newcomer in Bangla and English why management-plane matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising network-config-validation without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "network-config-validation"
nexus vault bundle "network-config-validation"
nexus routelearn record --task "..." --predicted general --actual network-config-validation
nexus timeline add --role network-config-validation --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `network-config-validation` | review criterion | `network-config-validation` |
| `pre-deployment` | design constraint | `network-config-validation` |
| `management-plane` | operational boundary | `network-config-validation` |
| `ios-style` | operational boundary | `network-config-validation` |
| `checks` | core concept to verify | `network-config-validation` |
| `router` | measurement surface | `network-config-validation` |
| `switch` | measurement surface | `network-config-validation` |
| `configuration` | design constraint | `network-config-validation` |

### Search this handbook with the local vault

```bash
nexus vault search "network-config-validation" --prefix playbooks/roles
nexus vault bundle "network-config-validation network-config-validation"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
