# code-tour

> Role ID: `code-tour` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Create CodeTour `.tour` files — persona-targeted, step-by-step walkthroughs with real file and line anchors. Use for onboarding tours, architecture walkthroughs, PR tours, RCA tours, and structured "explain how this works" requests. Use when the user asks for a code tour, onboarding walkthrough, PR tour, or an explanation of how a subsystem works. # Code Tour Create **CodeTour** `.tour` files for codebase walkthroughs that open directly to real files and line ranges. Tours live in `.tours/` and are meant for the CodeTour format, not ad hoc Markdown notes. A good tour is a narrative for a specific reader: - what they are looking at - why it matters - what path they should follow next Only create `.tour` JSON files. Do not modify source code as part of this skill. ## When to Use Use this skill when: - the user asks for a code tour, onboarding tour, architecture walkthrough, or PR tour - the user says "explain how X works" and wants a reusable guided artifact - the user wants a ramp-up path for a new engineer or reviewer - the task is better served by a guided sequence than a flat summary Examples: - onboarding a new maintainer - architecture tour for one service or package - PR-review walk-through anchored to changed files - RCA tour showing the failure path - security review tour of trust boundaries and key checks ## When NOT to Use | Instead of code-tour | Use | | --- | --- | | A one-off explanation in chat is enough | answer directly | | The user wants prose docs, not a `.tour` artifact | `documentation-lookup` or repo docs editing | | The task is implementation or refactoring | do the implementation work | | The task is broad codebase onboarding without a tour artifact | `codebase-onboarding` | ## Workflow ### 1. Discover Explore the repo before writing anything: - README and package/app entry points - folder structure - relevant config files - the changed files if the tour is PR-focused Do not start writing steps before you understand the shape of the code. ### 2. Infer the reader Decide the persona and depth from the request. | Request shape | Persona | Suggested depth | | --- | --- | --- | | "onboarding", "new joiner" | `new-joiner` | 9-13 steps | | "quick tour", "vibe check" | `vibecoder` | 5-8 steps | | "architecture" | `architect` | 14-18 steps | | "tour this PR" | `pr-reviewer` | 7-11 steps | | "why did this break" | `rca-investigator` | 7-11 steps | | "security review" | `security-reviewer` | 7-11 steps | | "explain how this feature works" | `feature-explainer` | 7-11 steps | | "debug this path" | `bug-fixer` | 7-11 steps | ### 3. Read and verify anchors Every file path and line anchor must be real: - confirm the file exists - confirm the line numbers are in range - if using a selection, verify the exact block - if the file is volatile, prefer a pattern-based anchor Never guess line numbers. ### 4. Write the `.tour` Write to: ```text .tours/<persona>-<focus>.tour ``` Keep the path deterministic and readable. ### 5. Validate Before finishing: - every referenced path exists - every line or selection is valid - the first step is anchored to a real file or directory - the `ref` points at a branch or commit that actually has every file the tour references (see below) - the tour tells a coherent story rather than listing files ## The `ref` Field `ref` ties the tour to a git branch or commit. It matters more than it looks: when `ref` is not the branch the reader has checked out, CodeTour opens each step's file from that revision in git, not from the files on disk. If a file is not in that revision, the step will not open — the reader sees *"The editor could not be opened because the file was not found"* even though the file is sitting right there. The tour and its comments still show, so the real cause is easy to miss. Pick `ref` by tour type: | Tour type | Set `ref` to | | --- | --- | | PR tour | the PR branch — never the base branch | | Onboarding / architecture | the branch the reader will be on (often `main`), or leave it out | | Not sure | leave `ref` out, so CodeTour reads files straight from disk | The PR case is the common trap: a PR usually adds new files, and new files do not exist on the base branch yet. Point `ref` at the base (e.g. `develop`) and every step on a new file fails to open. Before finishing, confirm each step's file actually exists at the `ref` you chose. ## Step Types ### Content Use sparingly, usually only for a closing step: ```json { "title": "Next Steps", "description": "You can now trace the request path end to end." } ``` Do not make the first step content-only. ### Directory Use to orient the reader to a module: ```json { "directory": "src/services", "title": "Service Layer", "description": "The core orchestration logic lives here." } ``` ### File + line This is the default step type: ```json { "file": "src/auth/middleware.ts", "line": 42, "title": "Auth Gate", "description": "Every protected request passes here first." } ``` ### Selection Use when one code block matters more than the whole file: ```json { "file": "src/core/pipeline.ts", "selection": { "start": { "line": 15, "character": 0 }, "end": { "line": 34, "character": 0 } }, "title": "Request Pipeline", "description": "This block wires validation, auth, and downstream execution." } ``` ### Pattern Use when exact lines may drift: ```json { "file": "src/app.ts", "pattern": "export default class App", "title": "Application Entry" } ``` ### URI Use for PRs, issues, or docs when helpful: ```json { "uri": "https://github.com/org/repo/pull/456", "title": "The PR" } ``` ## Writing Rule: SMIG Each description should answer: - **Situation**: what the reader is looking at - **Mechanism**: how it works - **Implication**: why it matters for this persona - **Gotcha**: what a smart reader might miss Keep descriptions compact, specific, and grounded in the actual code. ## Narrative Shape [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: code-tour, persona-targeted, step-by-step, codetour, tour, files।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: documentation-developer-experience-team, reverse-engineering-legacy-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `code-tour`
- `persona-targeted`
- `step-by-step`
- `codetour`
- `tour`
- `files`
- `walkthroughs`
- `real`
- `file`
- `line`
- `anchors`
- `onboarding`
- `tours`
- `architecture`

### Invocation

```bash
nexus ask "<task>" --role code-tour
nexus prompt --role code-tour
nexus team role code-tour
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `code-tour` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `persona-targeted` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `step-by-step` | shapes design decisions in skills | audit log or reproducible transcript |
| `codetour` | a common source of silent regressions when changed | configuration diff and validation output |
| `tour` | must be verified before promotion to production | test report and reviewer sign-off |
| `files` | shapes design decisions in skills | documented decision record |
| `walkthroughs` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `real` | must be verified before promotion to production | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected code-tour, persona-targeted, step-by-step surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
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
Primary teams: documentation-developer-experience-team, reverse-engineering-legacy-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role code-tour` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as code-tour. Review the current state of code-tour and list the top three risks ordered by task success.

Act as code-tour. Produce a reversible plan to improve persona-targeted with explicit verification commands and a rollback path.

Act as code-tour. Explain to a newcomer in Bangla and English why step-by-step matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising code-tour without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "code-tour"
nexus vault bundle "code-tour"
nexus routelearn record --task "..." --predicted general --actual code-tour
nexus timeline add --role code-tour --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `code-tour` | design constraint | `code-tour` |
| `persona-targeted` | measurement surface | `code-tour` |
| `step-by-step` | measurement surface | `code-tour` |
| `codetour` | operational boundary | `code-tour` |
| `tour` | design constraint | `code-tour` |
| `files` | design constraint | `code-tour` |
| `walkthroughs` | core concept to verify | `code-tour` |
| `real` | operational boundary | `code-tour` |

### Search this handbook with the local vault

```bash
nexus vault search "code-tour" --prefix playbooks/roles
nexus vault bundle "code-tour code-tour"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
