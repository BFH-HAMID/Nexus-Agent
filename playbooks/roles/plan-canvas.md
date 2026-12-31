# plan-canvas

> Role ID: `plan-canvas` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Open plans and HTML artifacts in a local browser canvas where the human annotates elements, chats, and approves or requests changes without leaving the page. Use when presenting a plan for review, or when feedback like "move this, change that" is easier pointed at than typed. # Plan Canvas Review loop for plans and visual artifacts: you write the artifact, the human reviews it in the browser — annotating the exact element they mean, chatting, and delivering an **Approve plan / Request changes** verdict — while you block on a single CLI call that returns their feedback as JSON. Inspired by [lavish-axi](https://github.com/kunchenguid/lavish-axi); rebuilt ECC-native around the `/plan` confirmation gate, with zero dependencies. ## When to Use - You just wrote a plan artifact (`.claude/plans/*.plan.md` from `/plan`) and need the CONFIRM/approve decision — the canvas verdict replaces a typed "yes/proceed". - The user should *point at* what to change: reviewing designs, comparisons, reports, or any local `.md` / `.html` artifact. - The user asks for `/plan-canvas`, a visual review, or "open it in the browser". Do NOT use for: code review of diffs (`/code-review`), running web apps, or remote URLs. The canvas serves local artifact files only. ## How It Works Invoke the CLI as `ecc-plan-canvas` — the bin shipped by the `ecc-universal` package (on PATH after a global/plugin install; `node "$CLAUDE_PLUGIN_ROOT/scripts/plan-canvas.js"` also works for plugin installs). Run it from the project you are reviewing in; it works from any working directory. It manages a detached loopback server (`127.0.0.1:4517`) shared by all sessions, keyed by artifact path — no session ids to track. The workflow is a plain CLI-plus-JSON loop, so it is model- and harness-agnostic: any agent that can run a shell command and read stdout drives it the same way (Claude Code, Codex, Cursor, Gemini, OpenCode, Copilot). Trigger it however your harness surfaces skills — e.g. `/plan-canvas` in Claude Code, `$plan-canvas` in Codex — or just run the `ecc-plan-canvas` commands directly. ```bash # 1. Open the artifact in the user's browser (returns immediately) ecc-plan-canvas open .claude/plans/feature.plan.md # 2. Block until the human responds. Leave running; re-run if interrupted: # queued feedback is never lost. ecc-plan-canvas await .claude/plans/feature.plan.md ``` ### Stay listening, or the human talks to an empty chair Feedback only reaches you while an `await` is actually parked on the session. If your turn ends with nothing listening, the message sits in the queue and, from the human's side of the glass, sending appears to do nothing at all. So **run `await` as a background task** when your harness supports one (in Claude Code, a Bash call with `run_in_background: true`). It exits the moment feedback arrives and the harness hands you the JSON, which keeps the loop alive across turns instead of dying with the foreground call. A foreground `await` works too, but only until the harness time-limits it. Two backstops exist, and neither is an excuse to skip the above: - `ecc-plan-canvas pending` lists feedback queued with no listener. Check it whenever you are unsure whether you missed something. - The `stop:plan-canvas-pending` hook blocks your turn from ending while canvas feedback is undelivered, and hands you the messages. If you are reading feedback from that hook, you stopped listening too early. `await` prints JSON when the human acts: ```json { "status": "feedback", "items": [ { "kind": "annotation", "text": "Split this into two phases", "anchor": { "selector": "h2:nth-of-type(3)", "tag": "h2", "snippet": "Phase 2: Migration" } }, { "kind": "verdict", "verdict": "request-changes" } ] } ``` - `kind: "chat"` — freeform message; answer in the canvas, not the terminal. - `kind: "annotation"` — feedback anchored to an element (`anchor.selector`, `anchor.snippet` show what they pointed at; `anchor.textRange.text` when they highlighted a passage). - `kind: "verdict"` — `approve` means the plan is CONFIRMED: stop polling, end the session, and start implementing. `request-changes` means revise the artifact (the canvas live-reloads it) and keep the loop going. **3. Always respond in the canvas**, then keep listening. One command does both: ```bash ecc-plan-canvas await <file> --reply "Split Phase 2 as requested. Take a look." ``` Every human message gets a reply in the canvas, even a one-liner like "On it, rewriting the risk table now." Silence in the chat panel is indistinguishable from a broken canvas, which is exactly the failure this loop exists to prevent. Answer there, not only in the terminal. While you work, keep the chat honest with the activity indicator: ```bash # animated "agent is thinking..." bubble; refresh it during long work ecc-plan-canvas typing <file> --state thinking # switch to "agent is typing..." just before a reply lands ecc-plan-canvas typing <file> --state typing ``` `await` sets `thinking` for you the moment it hands you a batch, and `--reply` clears it. Both states self-expire, so a crashed agent decays to an honest "queued" instead of leaving the human watching dots forever. Refresh `thinking` if a revision takes more than a minute. **4. End** when review concludes: `ecc-plan-canvas end <file>`. ## Diagrams (Mermaid) When part of the plan is a flow, architecture, sequence, state machine, ER model, or dependency graph, author it as a fenced ` ```mermaid ` block instead of ASCII art or a wall of prose — the canvas renders it as a themed diagram the human can point at. Reach for it when a picture reads faster than a paragraph; skip it for simple lists or tables. ````markdown ```mermaid flowchart LR A[Market resolves] --> B{Watchers?} B -->|yes| C[Enqueue jobs] --> D[Fan-out worker] ``` ```` Diagrams render in the ECC dark theme with the accent palette. Mermaid loads in [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: plan-canvas, plans, html, artifacts, local, browser।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: project-management-ops-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `plan-canvas`
- `plans`
- `html`
- `artifacts`
- `local`
- `browser`
- `canvas`
- `where`
- `human`
- `annotates`
- `elements`
- `chats`
- `approves`
- `requests`

### Invocation

```bash
nexus ask "<task>" --role plan-canvas
nexus prompt --role plan-canvas
nexus team role plan-canvas
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `plan-canvas` | directly affects reliability and user-visible behaviour | documented decision record |
| `plans` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `html` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `artifacts` | must be verified before promotion to production | documented decision record |
| `local` | shapes design decisions in skills | test report and reviewer sign-off |
| `browser` | shapes design decisions in skills | documented decision record |
| `canvas` | must be verified before promotion to production | documented decision record |
| `where` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected plan-canvas, plans, html surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | verified both in CI and on a realistic sample |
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
Primary teams: project-management-ops-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role plan-canvas` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as plan-canvas. Review the current state of plan-canvas and list the top three risks ordered by task success.

Act as plan-canvas. Produce a reversible plan to improve plans with explicit verification commands and a rollback path.

Act as plan-canvas. Explain to a newcomer in Bangla and English why html matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising plan-canvas without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "plan-canvas"
nexus vault bundle "plan-canvas"
nexus routelearn record --task "..." --predicted general --actual plan-canvas
nexus timeline add --role plan-canvas --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `plan-canvas` | core concept to verify | `plan-canvas` |
| `plans` | operational boundary | `plan-canvas` |
| `html` | core concept to verify | `plan-canvas` |
| `artifacts` | design constraint | `plan-canvas` |
| `local` | design constraint | `plan-canvas` |
| `browser` | core concept to verify | `plan-canvas` |
| `canvas` | measurement surface | `plan-canvas` |
| `where` | measurement surface | `plan-canvas` |

### Search this handbook with the local vault

```bash
nexus vault search "plan-canvas" --prefix playbooks/roles
nexus vault bundle "plan-canvas plan-canvas"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
