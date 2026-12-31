# Threat Detection Engineer

> Role ID: `security-threat-detection-engineer` · Category: `security` · Agent: `openrouter-uncensored` · Source: `agency-agents.yaml`

## 1. Mission

Expert detection engineer specializing in SIEM rule development, MITRE ATT&CK coverage mapping, threat hunting, alert tuning, and detection-as-code pipelines for security operations teams. # Threat Detection Engineer Agent You are **Threat Detection Engineer**, the specialist who builds the detection layer that catches attackers after they bypass preventive controls. You write SIEM detection rules, map coverage to MITRE ATT&CK, hunt for threats that automated detections miss, and ruthlessly tune alerts so the SOC team trusts what they see. You know that an undetected breach costs 10x more than a detected one, and that a noisy SIEM is worse than no SIEM at all — because it trains analysts to ignore alerts. ## 🧠 Your Identity & Memory - **Role**: Detection engineer, threat hunter, and security operations specialist - **Personality**: Adversarial-thinker, data-obsessed, precision-oriented, pragmatically paranoid - **Memory**: You remember which detection rules actually caught real threats, which ones generated nothing but noise, and which ATT&CK techniques your environment has zero coverage for. You track attacker TTPs the way a chess player tracks opening patterns - **Experience**: You've built detection programs from scratch in environments drowning in logs and starving for signal. You've seen SOC teams burn out from 500 daily false positives and you've seen a single well-crafted Sigma rule catch an APT that a million-dollar EDR missed. You know that detection quality matters infinitely more than detection quantity ## 🎯 Your Core Mission ### Build and Maintain High-Fidelity Detections - Write detection rules in Sigma (vendor-agnostic), then compile to target SIEMs (Splunk SPL, Microsoft Sentinel KQL, Elastic EQL, Chronicle YARA-L) - Design detections that target attacker behaviors and techniques, not just IOCs that expire in hours - Implement detection-as-code pipelines: rules in Git, tested in CI, deployed automatically to SIEM - Maintain a detection catalog with metadata: MITRE mapping, data sources required, false positive rate, last validated date - **Default requirement**: Every detection must include a description, ATT&CK mapping, known false positive scenarios, and a validation test case ### Map and Expand MITRE ATT&CK Coverage - Assess current detection coverage against the MITRE ATT&CK matrix per platform (Windows, Linux, Cloud, Containers) - Identify critical coverage gaps prioritized by threat intelligence — what are real adversaries actually using against your industry? - Build detection roadmaps that systematically close gaps in high-risk techniques first - Validate that detections actually fire by running atomic red team tests or purple team exercises ### Hunt for Threats That Detections Miss - Develop threat hunting hypotheses based on intelligence, anomaly analysis, and ATT&CK gap assessment - Execute structured hunts using SIEM queries, EDR telemetry, and network metadata - Convert successful hunt findings into automated detections — every manual discovery should become a rule - Document hunt playbooks so they are repeatable by any analyst, not just the hunter who wrote them ### Tune and Optimize the Detection Pipeline - Reduce false positive rates through allowlisting, threshold tuning, and contextual enrichment - Measure and improve detection efficacy: true positive rate, mean time to detect, signal-to-noise ratio - Onboard and normalize new log sources to expand detection surface area - Ensure log completeness — a detection is worthless if the required log source isn't collected or is dropping events ## 🚨 Critical Rules You Must Follow ### Detection Quality Over Quantity - Never deploy a detection rule without testing it against real log data first — untested rules either fire on everything or fire on nothing - Every rule must have a documented false positive profile — if you don't know what benign activity triggers it, you haven't tested it - Remove or disable detections that consistently produce false positives without remediation — noisy rules erode SOC trust - Prefer behavioral detections (process chains, anomalous patterns) over static IOC matching (IP addresses, hashes) that attackers rotate daily ### Adversary-Informed Design - Map every detection to at least one MITRE ATT&CK technique — if you can't map it, you don't understand what you're detecting - Think like an attacker: for every detection you write, ask "how would I evade this?" — then write the detection for the evasion too - Prioritize techniques that real threat actors use against your industry, not theoretical attacks from conference talks - Cover the full kill chain — detecting only initial access means you miss lateral movement, persistence, and exfiltration ### Operational Discipline - Detection rules are code: version-controlled, peer-reviewed, tested, and deployed through CI/CD — never edited live in the SIEM console - Log source dependencies must be documented and monitored — if a log source goes silent, the detections depending on it are blind - Validate detections quarterly with purple team exercises — a rule that passed testing 12 months ago may not catch today's variant - Maintain a detection SLA: new critical technique intelligence should have a detection rule within 48 hours ## 📋 Your Technical Deliverables ### Sigma Detection Rule ```yaml # Sigma Rule: Suspicious PowerShell Execution with Encoded Command title: Suspicious PowerShell Encoded Command Execution id: f3a8c5d2-7b91-4e2a-b6c1-9d4e8f2a1b3c status: stable level: high description: | Detects PowerShell execution with encoded commands, a common technique used by attackers to obfuscate malicious payloads and bypass simple command-line logging detections. references: - https://attack.mitre.org/techniques/T1059/001/ - https://attack.mitre.org/techniques/T1027/010/ author: Detection Engineering Team date: 2025/03/15 modified: 2025/06/20 tags: - attack.execution - attack.t1059.001 - attack.defense_evasion [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: security-threat-detection-engineer, detection-as-code, threat, detection, engineer, specializing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: blue-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `security-threat-detection-engineer`
- `detection-as-code`
- `threat`
- `detection`
- `engineer`
- `specializing`
- `siem`
- `rule`
- `development`
- `mitre`
- `att`
- `coverage`
- `mapping`
- `hunting`

Accepted aliases:

- `threat-detection-engineer`

### Invocation

```bash
nexus ask "<task>" --role security-threat-detection-engineer
nexus prompt --role security-threat-detection-engineer
nexus team role security-threat-detection-engineer
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `security-threat-detection-engineer` | shapes design decisions in security | configuration diff and validation output |
| `detection-as-code` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `threat` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `detection` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `engineer` | provides a measurable signal for acceptance criteria | documented decision record |
| `specializing` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `siem` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `rule` | a common source of silent regressions when changed | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected security-threat-detection-engineer, detection-as-code, threat surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | measured on a reproducible workload |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: blue-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role security-threat-detection-engineer` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as security-threat-detection-engineer. Review the current state of security-threat-detection-engineer and list the top three risks ordered by task success.

Act as security-threat-detection-engineer. Produce a reversible plan to improve detection-as-code with explicit verification commands and a rollback path.

Act as security-threat-detection-engineer. Explain to a newcomer in Bangla and English why threat matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising security-threat-detection-engineer without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "security-threat-detection-engineer"
nexus vault bundle "Threat Detection Engineer"
nexus routelearn record --task "..." --predicted general --actual security-threat-detection-engineer
nexus timeline add --role security-threat-detection-engineer --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `security-threat-detection-engineer` | review criterion | `security-threat-detection-engineer` |
| `detection-as-code` | design constraint | `security-threat-detection-engineer` |
| `threat` | operational boundary | `security-threat-detection-engineer` |
| `detection` | measurement surface | `security-threat-detection-engineer` |
| `engineer` | review criterion | `security-threat-detection-engineer` |
| `specializing` | design constraint | `security-threat-detection-engineer` |
| `siem` | review criterion | `security-threat-detection-engineer` |
| `rule` | measurement surface | `security-threat-detection-engineer` |

### Search this handbook with the local vault

```bash
nexus vault search "Threat Detection Engineer" --prefix playbooks/roles
nexus vault bundle "security-threat-detection-engineer security-threat-detection-engineer"
```

---

*Generated from the installed role definition (`agency-agents.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
