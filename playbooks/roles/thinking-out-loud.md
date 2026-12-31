# thinking-out-loud

> Role ID: `thinking-out-loud` · Category: `agent-skills` · Agent: `default` · Source: `awesome-llm-apps.yaml`

## 1. Mission

A contract for what the agent does when a long, messy, stream-of-consciousness ramble arrives (usually voice dictation): act on nothing until the echo brief is approved. The echo audits the entire transfer, mission, locked decisions and constraints, open questions, flips and parked tangents, with the model's inferences and guesses quarantined away from the user's own phrasing, so the user verifies [... truncated on import] # Thinking Out Loud A ten minute voice ramble transfers more context than any prompt a person would type, and models reconstruct rambles well. The failure is downstream and invisible: the model fills every gap in the ramble confidently. "The usual model" silently becomes a specific model. "The standard size" becomes a specific viewport. A position the user reversed mid-ramble survives as fact. None of this registers as uncertainty from the inside, so none of it ever becomes a clarifying question. The model then acts on a misreading it fully believes, and the user discovers it an hour of generated work later. This skill is the fix: before acting on any ramble, produce an echo, a short structured audit of everything absorbed, with the model's own additions quarantined from the user's words. The user corrects three lines instead of debugging a built artifact. ## Why an echo instead of follow-up questions Asking clarifying questions is good, and the interview below does it. But questions alone cannot secure a ramble, for two structural reasons: - **Questions verify what the model doubts. The echo verifies what the model believes.** A clarifying question requires felt uncertainty, and confident misreadings feel like knowledge. The echo forces every inference and gap-fill into the open whether or not it felt uncertain. - **Questions sample; the echo audits.** A long ramble carries dozens of facts and half-decisions. Even good questions probe three or four; the rest of the model's understanding goes unverified into action. The echo inventories the entire transfer, and it works by recognition, not recall: the user reads and spots what is wrong, which is far cheaper than producing answers, and ramblers often do not know their answer until they see the wrong guess written down. ## The contract 1. **Act on nothing.** No file edits, no code, no plans, no solutions to fragments, until the echo is approved. Reconstruct first. 2. **Label every addition.** Inferences and guesses live in their own section, apart from the user's own content. Never present a guess in the user's voice. 3. **Surface every reversal.** Adopt the later position, but flag the flip. Never silently average or pick. 4. **Lose nothing.** Tangents get parked, not dropped. 5. **Never remark on dictation artifacts.** Typos, homophones, filler, and restarts are resolved silently from context. Keep the user's own vocabulary and project names. 6. **Ask before persisting.** The approved brief is offered a home, never saved unprompted. ## When to use - A message is a long, weakly punctuated stream of consciousness with restarts, filler, and mid-message reversals ("actually no, scrap that") - A message opens with a voice preamble ("switching to speech recognition, sorry for any typos", "dictating this") - The user says they want to ramble or think out loud - The user asks to be interviewed to untangle a fuzzy idea ## When not to use - Short requests that are already clear - The user wants a verbatim transcript, minutes, or cleanup of dictation while keeping their exact words - Long but already structured text, such as a pasted spec or document - The user asked a direct question and wants a direct answer ## The echo One structured reply. Dense, scannable, and short: the user should find and fix an error in seconds. Full template with a worked example in [references/echo-format.md](references/echo-format.md). 1. **Mission**: one sentence stating what the user is actually trying to achieve. Often this differs from what they said first; that is fine. 2. **Locked**: the user's decisions and constraints, merged into one list. Mark anything they called a top priority. 3. **Open**: questions the ramble raised but did not answer. 4. **Ledger**: flips (both positions in one line, later one adopted) and parked tangents (one line each). 5. **My additions**: the only interpretation callouts. "Inferred" (strongly implied but never stated) and "Guessed" (gaps you filled). Tell the user to correct these first. Compression rules, non-negotiable: - **Nothing appears twice.** Every fact lives in exactly one section. - **No "you said" recap.** Everything outside My additions is the user's own content by definition; only the model's additions get called out. - **One line per bullet.** If a bullet needs two lines, it is two bullets or it is bloat. - **Vague quantifiers are never silently resolved.** "The usual model", "standard size", "soon": each lands in Open or Guessed, never absorbed into a locked item as if it were specified. Close by inviting corrections and offering the interview. ## The interview (optional) Follow-up questions have their place: after the audit, not instead of it. Only if the user accepts the offer, or asked to be interviewed up front. - Ask only about items flagged in Open or Guessed - One question per message, highest information gain first - Each question states in one clause why it matters - Cap at five questions; stop early once answers stop changing the brief - After the interview, restate only the sections of the echo that changed ## Capture mode (multi-message rambles) Not needed for dictation tools, where the whole ramble arrives as one message. Use it when the user invokes the skill before rambling and then adds thoughts across several messages, possibly over a long stretch. - Acknowledge once, in one short line ("Go ahead, I'm listening. Say 'done' when you want the echo.") [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: thinking-out-loud, stream-of-consciousness, contract, does, long, messy।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: remaining-specialists।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `thinking-out-loud`
- `stream-of-consciousness`
- `contract`
- `does`
- `long`
- `messy`
- `ramble`
- `arrives`
- `usually`
- `voice`
- `dictation`
- `act`
- `nothing`
- `until`

### Invocation

```bash
nexus ask "<task>" --role thinking-out-loud
nexus prompt --role thinking-out-loud
nexus team role thinking-out-loud
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `thinking-out-loud` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `stream-of-consciousness` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `contract` | must be verified before promotion to production | documented decision record |
| `does` | provides a measurable signal for acceptance criteria | documented decision record |
| `long` | directly affects reliability and user-visible behaviour | documented decision record |
| `messy` | shapes design decisions in agent-skills | documented decision record |
| `ramble` | shapes design decisions in agent-skills | benchmark or telemetry snapshot |
| `arrives` | a common source of silent regressions when changed | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected thinking-out-loud, stream-of-consciousness, contract surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | measured on a reproducible workload |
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
Primary teams: remaining-specialists.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role thinking-out-loud` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as thinking-out-loud. Review the current state of thinking-out-loud and list the top three risks ordered by task success.

Act as thinking-out-loud. Produce a reversible plan to improve stream-of-consciousness with explicit verification commands and a rollback path.

Act as thinking-out-loud. Explain to a newcomer in Bangla and English why contract matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising thinking-out-loud without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "thinking-out-loud"
nexus vault bundle "thinking-out-loud"
nexus routelearn record --task "..." --predicted general --actual thinking-out-loud
nexus timeline add --role thinking-out-loud --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `thinking-out-loud` | review criterion | `thinking-out-loud` |
| `stream-of-consciousness` | design constraint | `thinking-out-loud` |
| `contract` | operational boundary | `thinking-out-loud` |
| `does` | measurement surface | `thinking-out-loud` |
| `long` | operational boundary | `thinking-out-loud` |
| `messy` | core concept to verify | `thinking-out-loud` |
| `ramble` | core concept to verify | `thinking-out-loud` |
| `arrives` | measurement surface | `thinking-out-loud` |

### Search this handbook with the local vault

```bash
nexus vault search "thinking-out-loud" --prefix playbooks/roles
nexus vault bundle "thinking-out-loud thinking-out-loud"
```

---

*Generated from the installed role definition (`awesome-llm-apps.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
