# loop-design-check

> Role ID: `loop-design-check` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Design a goal-oriented agent loop or review one for failure modes: spinning, Goodhart-gaming the verifier, or running a wrong answer to completion. Covers machine-decidable goals, loop types, plan/build/judge skeletons, and runaway prevention; mechanism wiring lives in autonomous-loops. Use when designing, writing, or checking an agent loop. 中文触发：写 loop、设计 loop、做一个 loop、检查 loop 对不对、loop 体检、loop 会不 [... truncated on import] # Loop Design + Review > **Premise.** An LLM is a feed-forward system: prompt in → tokens out, with no built-in "steer toward the goal" across turns. To make it *behave* like a goal-oriented system, you wrap a feedback loop around it. This skill helps you **write** that loop correctly and **review** it so it won't run away. ## When to use / not **Use it when:** - You want to hand a repeating task to an agent that runs over and over (write→test, test→fix, fix→verify…). - You already have a loop and worry it spins, cheats, or runs a wrong answer to completion. **Don't use it for:** - A one-off task → just do it; don't wrap a loop around it. - A plain timer / poll → use `/loop`; no design needed. - *How to wire the loop architecture* (pipelines → DAGs, long-run recovery) → that's the mechanism layer; see `autonomous-loops` / `continuous-agent-loop`. **This skill only covers "is the goal right, and will it run away" — it does not re-explain mechanism.** ## Red-line premise: two levels of feedback | Level | Who owns it | What it does | |---|---|---| | **Execution** (low) | machine / agent | Measures "how far from the literal goal" and grinds it to zero. The machine is strong here. | | **Judgment** (high) | **human** | Decides "is this goal itself right, should it change, should it stop." The machine can't step outside its own loop to question the goal. | > A thermostat can feed back "how far from 26°C," but when you have a fever and want 28°C it can't judge whether 26 is the *right* target — it just grinds toward 26. **"What to set today" is always the human's call.** > Handing judgment / sign-off / the last switch to the machine = removing the high-level feedback = it sprints, fast and hard, toward a goal no one questioned → wrong output. --- ## Action 1 — Write a loop (5 steps) ### Step 0 · Subtract first: should you even build it? (4-condition gate, any miss = veto) ① the task repeats weekly or more ② verification can be automated ③ the token budget can take it ④ the agent has tools that actually *run and see the result* Miss any one → **don't build a loop**; do it by hand or another way. > What stops most people isn't "can I write a loop," it's "does my repo deserve one." A repo that deserves a loop has a reconciliation baseline (golden sample / upstream total) + tests + a lint guard. **A repo that doesn't deserve a loop will only have its errors amplified by one.** ### Step 1 · Define a *machine-decidable* goal (the hard part — the loop lives or dies here) The whole loop rides on the comparator's "is it done yet?" **The comparator can only work if your exit condition can be judged yes/no by a machine.** - Bad: Vague ("make it good," "write it sharper") → the comparator can't judge → either it never passes (stuck retrying) or it guesses (passes/blocks at random). - Good: Decidable ("all 96 unit tests green AND a change-list is produced," "module-02 fields filled, pytest passes, business logic untouched") → one check settles it; the loop converges cleanly. **Five-point goal framework:** 1. **Done-criterion is machine-verifiable.** 2. **Boundary conditions defined alongside the done-criterion** ("what it must NOT do") — anti-Goodhart; missing boundaries = a license to cheat. 3. **Has a failure fallback** — retry cap N + escalate to a human when exceeded. 4. **Goal is layered.** 5. **Prefer reconciliation over assertion for the done-criterion** — anchor to external fact (golden sample / upstream total / financial tie-out / platform back-office numbers) before your own assertions. "All tests pass" can be gamed (loosen asserts, fake mocks, swallow exceptions); "diff vs the reference < 0.01" can't. > **Self-check:** read the goal to someone who doesn't know the domain — can they run one command and tell whether it's done? If not, it isn't decidable enough. Go back. ### Step 2 · Pick the loop type | Your task | Loop type (cybernetic) | How it stops | |---|---|---| | Has a clear "done" test (write to done / a batch of images processed) | **servo** (`/goal`-style closed-loop) | stops on reaching the goal | | No endpoint, must keep maintaining a state (inventory alert / scheduled health check) | **regulator** (`/loop`-style thermostat) | never stops; acts only on change (dead-band suppresses noise) | | Periodic sampling, stop on a condition (watch a PR until CI is green) | **regulator with an exit** | stops when the exit condition holds | | Must "ensure something happens on time" | wrap the above in `/schedule` | cron fires it | > Rule of thumb: clear "done" test → servo; must keep maintaining, no endpoint → regulator; must "happen on time" → wrap a regulator in schedule. ### Step 3 · Pick a skeleton **Maintenance type (tend something that exists) → document-driven dispatch.** The loop isn't "run a fixed check on a timer," it's **"read a doc on a timer, and dispatch only when the doc changed."** The doc is the task queue + state machine + human interface. Three disciplines: ① the problem column is human-write-only, the result column is loop-write-only, **state advances one-way and never rolls back**; ② **the exit code is final** (if the script says exit 1, the script wins); ③ state advances only as far as "awaiting verification" — **the "done" cell is flipped by a human only.** The loop is the worker, not the acceptance officer. **Greenfield type (build from scratch) → plan / build / judge, three roles.** | Role | Does | Key | |---|---|---| [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: loop-design-check, goal-oriented, goodhart-gaming, machine-decidable, autonomous-loops, design।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `loop-design-check`
- `goal-oriented`
- `goodhart-gaming`
- `machine-decidable`
- `autonomous-loops`
- `design`
- `loop`
- `review`
- `failure`
- `modes`
- `spinning`
- `verifier`
- `running`
- `wrong`

### Invocation

```bash
nexus ask "<task>" --role loop-design-check
nexus prompt --role loop-design-check
nexus team role loop-design-check
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `loop-design-check` | shapes design decisions in skills | test report and reviewer sign-off |
| `goal-oriented` | shapes design decisions in skills | audit log or reproducible transcript |
| `goodhart-gaming` | must be verified before promotion to production | audit log or reproducible transcript |
| `machine-decidable` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `autonomous-loops` | a common source of silent regressions when changed | documented decision record |
| `design` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `loop` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `review` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected loop-design-check, goal-oriented, goodhart-gaming surface and its owners.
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

Escalate when an assumption fails verification twice.
Primary teams: agent-orchestration-meta-ai-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role loop-design-check` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as loop-design-check. Review the current state of loop-design-check and list the top three risks ordered by task success.

Act as loop-design-check. Produce a reversible plan to improve goal-oriented with explicit verification commands and a rollback path.

Act as loop-design-check. Explain to a newcomer in Bangla and English why goodhart-gaming matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising loop-design-check without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "loop-design-check"
nexus vault bundle "loop-design-check"
nexus routelearn record --task "..." --predicted general --actual loop-design-check
nexus timeline add --role loop-design-check --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `loop-design-check` | design constraint | `loop-design-check` |
| `goal-oriented` | review criterion | `loop-design-check` |
| `goodhart-gaming` | core concept to verify | `loop-design-check` |
| `machine-decidable` | core concept to verify | `loop-design-check` |
| `autonomous-loops` | operational boundary | `loop-design-check` |
| `design` | operational boundary | `loop-design-check` |
| `loop` | design constraint | `loop-design-check` |
| `review` | operational boundary | `loop-design-check` |

### Search this handbook with the local vault

```bash
nexus vault search "loop-design-check" --prefix playbooks/roles
nexus vault bundle "loop-design-check loop-design-check"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
