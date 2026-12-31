# nasiko-control-plane

> Role ID: `nasiko-control-plane` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Manage the experimental Nasiko CLI lifecycle through ECC — read-only status checks, consent-gated install of the pinned qualified version with dry-run preview, and ownership-checked uninstall, under explicit telemetry and secrets boundaries. Use when the user asks to install, inspect, or remove the Nasiko CLI or check whether it is present. # Nasiko CLI Lifecycle Bridge Use this skill when a user explicitly asks ECC to install, inspect, or remove the qualified Nasiko CLI. This skill does not operate a Nasiko control plane. ## Safety contract - Begin with `ecc nasiko status --json`. Status is read-only. - Installation always requires explicit user consent and `--yes`. - Install only an ECC-qualified pinned version, currently `v0.1.0`. - Preview first with `ecc nasiko install --version v0.1.0 --dry-run --json`. - Install with `ecc nasiko install --version v0.1.0 --yes --json` only after the user reviews the version, registry origin, digest, and destination. - Remove only a still-qualified ECC-managed binary with `ecc nasiko uninstall --version v0.1.0 --yes --json`. Preview removal with `--dry-run` first. - The qualified source is `https://github.com/Nasiko-Labs/nasiko`, licensed under Apache-2.0; artifact and extracted-binary SHA-256 values are pinned. - Never replace the qualified command with a downloaded shell or PowerShell bootstrap script. - Never put secrets or credentials in command arguments, logs, skill output, install metadata, or ECC state. - Nasiko telemetry and any sharing with Nasiko or Ito must be opt-in and separately disclosed. Installation is not telemetry consent. ## Lifecycle boundary The initial ECC bridge supports qualified installation, read-only status, and ownership-checked uninstall. Use the canonical Nasiko CLI directly for connection, authentication, launch, deployment, or shutdown until those verbs have their own verified ECC contracts. Do not guess CLI verbs. Installing the CLI does not prove that a control-plane server is running, an agent is governed, routing or ACLs work, observability is complete, telemetry was enabled, or Ito compute is connected. Report each state separately. ## Failure behavior - If the platform, architecture, version, manifest, digest, archive, binary, or destination fails validation, stop without executing the artifact. - Do not fall back to `latest`. - Do not search arbitrary `PATH` entries. Use ECC's qualified location or an explicit absolute `ECC_NASIKO_CLI_EXECUTABLE` for development verification. - Do not treat a partial or ambiguous installation as success.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: nasiko-control-plane, read-only, consent-gated, dry-run, ownership-checked, manage।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `nasiko-control-plane`
- `read-only`
- `consent-gated`
- `dry-run`
- `ownership-checked`
- `manage`
- `experimental`
- `nasiko`
- `cli`
- `lifecycle`
- `through`
- `ecc`
- `status`
- `checks`

### Invocation

```bash
nexus ask "<task>" --role nasiko-control-plane
nexus prompt --role nasiko-control-plane
nexus team role nasiko-control-plane
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `nasiko-control-plane` | shapes design decisions in skills | test report and reviewer sign-off |
| `read-only` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `consent-gated` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `dry-run` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `ownership-checked` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `manage` | must be verified before promotion to production | configuration diff and validation output |
| `experimental` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `nasiko` | a common source of silent regressions when changed | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected nasiko-control-plane, read-only, consent-gated surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role nasiko-control-plane` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as nasiko-control-plane. Review the current state of nasiko-control-plane and list the top three risks ordered by task success.

Act as nasiko-control-plane. Produce a reversible plan to improve read-only with explicit verification commands and a rollback path.

Act as nasiko-control-plane. Explain to a newcomer in Bangla and English why consent-gated matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising nasiko-control-plane without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "nasiko-control-plane"
nexus vault bundle "nasiko-control-plane"
nexus routelearn record --task "..." --predicted general --actual nasiko-control-plane
nexus timeline add --role nasiko-control-plane --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `nasiko-control-plane` | design constraint | `nasiko-control-plane` |
| `read-only` | design constraint | `nasiko-control-plane` |
| `consent-gated` | design constraint | `nasiko-control-plane` |
| `dry-run` | core concept to verify | `nasiko-control-plane` |
| `ownership-checked` | measurement surface | `nasiko-control-plane` |
| `manage` | review criterion | `nasiko-control-plane` |
| `experimental` | review criterion | `nasiko-control-plane` |
| `nasiko` | core concept to verify | `nasiko-control-plane` |

### Search this handbook with the local vault

```bash
nexus vault search "nasiko-control-plane" --prefix playbooks/roles
nexus vault bundle "nasiko-control-plane nasiko-control-plane"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
