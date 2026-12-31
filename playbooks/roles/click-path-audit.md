# click-path-audit

> Role ID: `click-path-audit` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Trace every user-facing button/touchpoint through its full state change sequence to find bugs where functions individually work but cancel each other out, produce wrong final state, or leave the UI in an inconsistent state. Use when: systematic debugging found no bugs but users report broken buttons, or after any major refactor touching shared state stores. # /click-path-audit — Behavioural Flow Audit Find bugs that static code reading misses: state interaction side effects, race conditions between sequential calls, and handlers that silently undo each other. ## The Problem This Solves Traditional debugging checks: - Does the function exist? (missing wiring) - Does it crash? (runtime errors) - Does it return the right type? (data flow) But it does NOT check: - **Does the final UI state match what the button label promises?** - **Does function B silently undo what function A just did?** - **Does shared state (Zustand/Redux/context) have side effects that cancel the intended action?** Real example: A "New Email" button called `setComposeMode(true)` then `selectThread(null)`. Both worked individually. But `selectThread` had a side effect resetting `composeMode: false`. The button did nothing. 54 bugs were found by systematic debugging — this one was missed. --- ## How It Works For EVERY interactive touchpoint in the target area: ``` 1. IDENTIFY the handler (onClick, onSubmit, onChange, etc.) 2. TRACE every function call in the handler, IN ORDER 3. For EACH function call: a. What state does it READ? b. What state does it WRITE? c. Does it have SIDE EFFECTS on shared state? d. Does it reset/clear any state as a side effect? 4. CHECK: Does any later call UNDO a state change from an earlier call? 5. CHECK: Is the FINAL state what the user expects from the button label? 6. CHECK: Are there race conditions (async calls that resolve in wrong order)? ``` --- ## Execution Steps ### Step 1: Map State Stores Before auditing any touchpoint, build a side-effect map of every state store action: ``` For each Zustand store / React context in scope: For each action/setter: - What fields does it set? - Does it RESET other fields as a side effect? - Document: actionName → {sets: [...], resets: [...]} ``` This is the critical reference. The "New Email" bug was invisible without knowing that `selectThread` resets `composeMode`. **Output format:** ``` STORE: emailStore setComposeMode(bool) → sets: {composeMode} selectThread(thread|null) → sets: {selectedThread, selectedThreadId, messages, drafts, selectedDraft, summary} RESETS: {composeMode: false, composeData: null, redraftOpen: false} setDraftGenerating(bool) → sets: {draftGenerating} ... DANGEROUS RESETS (actions that clear state they don't own): selectThread → resets composeMode (owned by setComposeMode) reset → resets everything ``` ### Step 2: Audit Each Touchpoint For each button/toggle/form submit in the target area: ``` TOUCHPOINT: [Button label] in [Component:line] HANDLER: onClick → { call 1: functionA() → sets {X: true} call 2: functionB() → sets {Y: null} RESETS {X: false} ← CONFLICT } EXPECTED: User sees [description of what button label promises] ACTUAL: X is false because functionB reset it VERDICT: BUG — [description] ``` **Check each of these bug patterns:** #### Pattern 1: Sequential Undo ``` handler() { setState_A(true) // sets X = true setState_B(null) // side effect: resets X = false } // Result: X is false. First call was pointless. ``` #### Pattern 2: Async Race ``` handler() { fetchA().then(() => setState({ loading: false })) fetchB().then(() => setState({ loading: true })) } // Result: final loading state depends on which resolves first ``` #### Pattern 3: Stale Closure ``` const [count, setCount] = useState(0) const handler = useCallback(() => { setCount(count + 1) // captures stale count setCount(count + 1) // same stale count — increments by 1, not 2 }, [count]) ``` #### Pattern 4: Missing State Transition ``` // Button says "Save" but handler only validates, never actually saves // Button says "Delete" but handler sets a flag without calling the API // Button says "Send" but the API endpoint is removed/broken ``` #### Pattern 5: Conditional Dead Path ``` handler() { if (someState) { // someState is ALWAYS false at this point doTheActualThing() // never reached } } ``` #### Pattern 6: useEffect Interference ``` // Button sets stateX = true // A useEffect watches stateX and resets it to false // User sees nothing happen ``` ### Step 3: Report For each bug found: ``` CLICK-PATH-NNN: [severity: CRITICAL/HIGH/MEDIUM/LOW] Touchpoint: [Button label] in [file:line] Pattern: [Sequential Undo / Async Race / Stale Closure / Missing Transition / Dead Path / useEffect Interference] Handler: [function name or inline] Trace: 1. [call] → sets {field: value} 2. [call] → RESETS {field: value} ← CONFLICT Expected: [what user expects] Actual: [what actually happens] Fix: [specific fix] ``` --- ## Scope Control This audit is expensive. Scope it appropriately: - **Full app audit:** Use when launching or after major refactor. Launch parallel agents per page. - **Single page audit:** Use after building a new page or after a user reports a broken button. - **Store-focused audit:** Use after modifying a Zustand store — audit all consumers of the changed actions. ### Recommended agent split for full app: ``` Agent 1: Map ALL state stores (Step 1) — this is shared context for all other agents Agent 2: Dashboard (Tasks, Notes, Journal, Ideas) Agent 3: Chat (DanteChatColumn, JustChatPage) Agent 4: Emails (ThreadList, DraftArea, EmailsPage) Agent 5: Projects (ProjectsPage, ProjectOverviewTab, NewProjectWizard) Agent 6: CRM (all sub-tabs) Agent 7: Profile, Settings, Vault, Notifications Agent 8: Management Suite (all pages) ``` Agent 1 MUST complete first. Its output is input for all other agents. --- [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: click-path-audit, user-facing, trace, button, touchpoint, through।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `click-path-audit`
- `user-facing`
- `trace`
- `button`
- `touchpoint`
- `through`
- `full`
- `state`
- `change`
- `sequence`
- `find`
- `bugs`
- `where`
- `functions`

### Invocation

```bash
nexus ask "<task>" --role click-path-audit
nexus prompt --role click-path-audit
nexus team role click-path-audit
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `click-path-audit` | shapes design decisions in skills | configuration diff and validation output |
| `user-facing` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `trace` | shapes design decisions in skills | documented decision record |
| `button` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `touchpoint` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `through` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `full` | must be verified before promotion to production | configuration diff and validation output |
| `state` | must be verified before promotion to production | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected click-path-audit, user-facing, trace surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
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

Escalate when an irreversible action is requested without approval.
Primary teams: qa-testing-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role click-path-audit` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as click-path-audit. Review the current state of click-path-audit and list the top three risks ordered by task success.

Act as click-path-audit. Produce a reversible plan to improve user-facing with explicit verification commands and a rollback path.

Act as click-path-audit. Explain to a newcomer in Bangla and English why trace matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising click-path-audit without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "click-path-audit"
nexus vault bundle "click-path-audit"
nexus routelearn record --task "..." --predicted general --actual click-path-audit
nexus timeline add --role click-path-audit --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `click-path-audit` | review criterion | `click-path-audit` |
| `user-facing` | operational boundary | `click-path-audit` |
| `trace` | design constraint | `click-path-audit` |
| `button` | review criterion | `click-path-audit` |
| `touchpoint` | measurement surface | `click-path-audit` |
| `through` | review criterion | `click-path-audit` |
| `full` | core concept to verify | `click-path-audit` |
| `state` | core concept to verify | `click-path-audit` |

### Search this handbook with the local vault

```bash
nexus vault search "click-path-audit" --prefix playbooks/roles
nexus vault bundle "click-path-audit click-path-audit"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
