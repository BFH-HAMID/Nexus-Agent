# transcribe-captions

> Role ID: `transcribe-captions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Transcribing audio to generate captions in Remotion # Transcribing audio Remotion provides several built-in options for transcribing audio to generate captions: - `@remotion/install-whisper-cpp` - Transcribe locally on a server using Whisper.cpp. Fast and free, but requires server infrastructure. <https://remotion.dev/docs/install-whisper-cpp> - `@remotion/whisper-web` - Transcribe in the browser using WebAssembly. No server needed and free, but slower due to WASM overhead. <https://remotion.dev/docs/whisper-web> - `@remotion/openai-whisper` - Use OpenAI Whisper API for cloud-based transcription. Fast and no server needed, but requires payment. <https://remotion.dev/docs/openai-whisper/openai-whisper-api-to-captions>

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: transcribe-captions, transcribing, audio, generate, captions, remotion।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `transcribe-captions`
- `transcribing`
- `audio`
- `generate`
- `captions`
- `remotion`
- `transcribing audio`
- `audio generate`
- `generate captions`
- `captions remotion`

### Invocation

```bash
nexus ask "<task>" --role transcribe-captions
nexus prompt --role transcribe-captions
nexus team role transcribe-captions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `transcribe-captions` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `transcribing` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `audio` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `generate` | shapes design decisions in skills | audit log or reproducible transcript |
| `captions` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `remotion` | a common source of silent regressions when changed | configuration diff and validation output |
| `transcribing audio` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `audio generate` | must be verified before promotion to production | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected transcribe-captions, transcribing, audio surface and its owners.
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

Escalate when an irreversible action is requested without approval.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role transcribe-captions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as transcribe-captions. Review the current state of transcribe-captions and list the top three risks ordered by task success.

Act as transcribe-captions. Produce a reversible plan to improve transcribing with explicit verification commands and a rollback path.

Act as transcribe-captions. Explain to a newcomer in Bangla and English why audio matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising transcribe-captions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "transcribe-captions"
nexus vault bundle "transcribe-captions"
nexus routelearn record --task "..." --predicted general --actual transcribe-captions
nexus timeline add --role transcribe-captions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `transcribe-captions` | core concept to verify | `transcribe-captions` |
| `transcribing` | operational boundary | `transcribe-captions` |
| `audio` | core concept to verify | `transcribe-captions` |
| `generate` | design constraint | `transcribe-captions` |
| `captions` | review criterion | `transcribe-captions` |
| `remotion` | design constraint | `transcribe-captions` |
| `transcribing audio` | design constraint | `transcribe-captions` |
| `audio generate` | core concept to verify | `transcribe-captions` |

### Search this handbook with the local vault

```bash
nexus vault search "transcribe-captions" --prefix playbooks/roles
nexus vault bundle "transcribe-captions transcribe-captions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
