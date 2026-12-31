# dependency-doctor

> Role ID: `dependency-doctor` · Category: `agent-skills` · Agent: `default` · Source: `awesome-llm-apps.yaml`

## 1. Mission

Checks requirements.txt, pyproject.toml, and package.json dependency manifests for surface-level direct-dependency footguns: standard-library shadowing pins, abandoned backports, unpinned dependencies, and obvious intra-manifest conflicts, plus opt-in PyPI yanked releases. Use when the user asks to check a manifest for dependency problems, asks why dependencies won't install or whether anything is [... truncated on import] # Dependency Doctor Inspect one dependency manifest on the user's machine for direct, surface-level footguns. Explain each finding in plain language, then offer a small, reviewable fix. This does not diagnose a failed pip or uv resolution. This is a local developer tool for a project the user chooses. It is not a repository-wide lint rule, a CI gate, or a proposal to enforce dependency policy across unrelated apps. ## When to use - The user asks to check, audit, diagnose, or autopsy a dependency manifest - The user wants to rule out direct-manifest issues before deeper install debugging - The user suspects stale pins, backports, duplicate entries, or dependency rot - The user asks whether anything looks wrong with their dependencies ## When not to use - Installing the current dependencies without diagnosing them - Upgrading every package or adding a new package - A full vulnerability audit. Use `pip-audit`, `npm audit`, or the project's approved security scanner for CVE coverage - Creating a repo-wide CI check. This skill is user-invoked and local ## Choose the manifest Use the path the user names. If no path is given and several manifests exist, ask which one to inspect. Do not sweep the repository or edit anything merely because the skill was triggered. Supported inputs: - `requirements.txt` - `pyproject.toml` using PEP 621 or common Poetry dependency tables - `package.json` dependency sections ## Run the offline diagnosis From this skill directory: ```bash python3 scripts/dep_doctor.py /path/to/requirements.txt --json ``` The default path is fully offline. It reads only the selected manifest. The report shape is: ```json { "file": "/path/to/requirements.txt", "findings": [ { "severity": "high", "kind": "stdlib-shadowing", "package": "pathlib", "line": 4, "why": "...", "fix": "..." } ], "summary": { "total": 1, "by_severity": {"high": 1}, "by_kind": {"stdlib-shadowing": 1}, "online": false } } ``` The offline checks cover: - Python standard-library names published as packages - Known backports that should not be installed on supported Python versions - Dependencies without a usable version constraint - Repeated package entries - Conflicting exact pins for the same package For `package.json`, Python-specific standard-library and backport checks do not apply. The doctor still checks unpinned values and repeated dependency entries. ## Explain the diagnosis Read `references/dependency-pitfalls.md` before presenting findings. Lead with high severity items, then medium and low. For each finding, include: 1. Package and source line 2. What can break 3. The suggested fix Do not call every range a conflict. The deterministic core reports conflicting constraints only when exact pins disagree. Compatible constraints split across multiple lines are duplicate entries that should be combined. If there are no findings, say what was checked and note the limits. A clean report is not a CVE audit or a full dependency resolver. ## Optional PyPI yank check The online check sends package names and exact pinned versions to `pypi.org`. Ask for permission before enabling it, even if the user previously requested an offline diagnosis. ```bash python3 scripts/dep_doctor.py /path/to/requirements.txt --json --online ``` It reports an exact Python release only when every file for that release is marked yanked. Network failures become low-severity findings instead of hiding the offline diagnosis. ## Offer fixes, do not apply them silently After explaining the report, offer a focused edit. Wait for approval before changing the manifest. - Remove standard-library packages from supported Python projects - Remove obsolete backports, or add a Python-version marker when an old runtime genuinely needs one - For an unpinned dependency, inspect the working environment's installed version, confirm it is intended, and propose an exact reviewed pin - Keep one entry for duplicates and combine compatible constraints - For conflicting exact pins, inspect dependents before choosing a version - Replace a yanked pin with a tested, non-yanked release After any approved edit, rerun the offline diagnosis and the project's existing install or test command. Do not introduce a new CI gate. ## Files - `scripts/dep_doctor.py`: stdlib-only manifest parser and diagnosis engine - `references/dependency-pitfalls.md`: reasoning guide for the reported risks

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: dependency-doctor, requirements.txt, pyproject.toml, package.json, surface-level, direct-dependency।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: devsecops-pipeline-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `dependency-doctor`
- `requirements.txt`
- `pyproject.toml`
- `package.json`
- `surface-level`
- `direct-dependency`
- `standard-library`
- `intra-manifest`
- `opt-in`
- `checks`
- `dependency`
- `manifests`
- `footguns`
- `shadowing`

### Invocation

```bash
nexus ask "<task>" --role dependency-doctor
nexus prompt --role dependency-doctor
nexus team role dependency-doctor
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `dependency-doctor` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `requirements.txt` | must be verified before promotion to production | test report and reviewer sign-off |
| `pyproject.toml` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `package.json` | shapes design decisions in agent-skills | configuration diff and validation output |
| `surface-level` | shapes design decisions in agent-skills | benchmark or telemetry snapshot |
| `direct-dependency` | shapes design decisions in agent-skills | benchmark or telemetry snapshot |
| `standard-library` | provides a measurable signal for acceptance criteria | documented decision record |
| `intra-manifest` | shapes design decisions in agent-skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected dependency-doctor, requirements.txt, pyproject.toml surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | no regression versus the established baseline |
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
Primary teams: devsecops-pipeline-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role dependency-doctor` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as dependency-doctor. Review the current state of dependency-doctor and list the top three risks ordered by task success.

Act as dependency-doctor. Produce a reversible plan to improve requirements.txt with explicit verification commands and a rollback path.

Act as dependency-doctor. Explain to a newcomer in Bangla and English why pyproject.toml matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising dependency-doctor without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "dependency-doctor"
nexus vault bundle "dependency-doctor"
nexus routelearn record --task "..." --predicted general --actual dependency-doctor
nexus timeline add --role dependency-doctor --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `dependency-doctor` | measurement surface | `dependency-doctor` |
| `requirements.txt` | design constraint | `dependency-doctor` |
| `pyproject.toml` | measurement surface | `dependency-doctor` |
| `package.json` | core concept to verify | `dependency-doctor` |
| `surface-level` | review criterion | `dependency-doctor` |
| `direct-dependency` | measurement surface | `dependency-doctor` |
| `standard-library` | operational boundary | `dependency-doctor` |
| `intra-manifest` | design constraint | `dependency-doctor` |

### Search this handbook with the local vault

```bash
nexus vault search "dependency-doctor" --prefix playbooks/roles
nexus vault bundle "dependency-doctor dependency-doctor"
```

---

*Generated from the installed role definition (`awesome-llm-apps.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
