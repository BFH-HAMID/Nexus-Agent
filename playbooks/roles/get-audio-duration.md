# get-audio-duration

> Role ID: `get-audio-duration` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Getting the duration of an audio file in seconds with Mediabunny # Getting audio duration with Mediabunny Mediabunny can extract the duration of an audio file. It works in browser, Node.js, and Bun environments. ## Getting audio duration ```tsx import { Input, ALL_FORMATS, UrlSource } from "mediabunny"; export const getAudioDuration = async (src: string) => { const input = new Input({ formats: ALL_FORMATS, source: new UrlSource(src, { getRetryDelay: () => null, }), }); const durationInSeconds = await input.computeDuration(); return durationInSeconds; }; ``` ## Usage ```tsx const duration = await getAudioDuration("https://remotion.media/audio.mp3"); console.log(duration); // e.g. 180.5 (seconds) ``` ## Using with local files For local files, use `FileSource` instead of `UrlSource`: ```tsx import { Input, ALL_FORMATS, FileSource } from "mediabunny"; const input = new Input({ formats: ALL_FORMATS, source: new FileSource(file), // File object from input or drag-drop }); const durationInSeconds = await input.computeDuration(); ``` ## Using with staticFile in Remotion ```tsx import { staticFile } from "remotion"; const duration = await getAudioDuration(staticFile("audio.mp3")); ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: get-audio-duration, duration, audio, file, seconds, mediabunny।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `get-audio-duration`
- `duration`
- `audio`
- `file`
- `seconds`
- `mediabunny`
- `duration audio`
- `audio file`
- `file seconds`
- `seconds mediabunny`

### Invocation

```bash
nexus ask "<task>" --role get-audio-duration
nexus prompt --role get-audio-duration
nexus team role get-audio-duration
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `get-audio-duration` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `duration` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `audio` | must be verified before promotion to production | configuration diff and validation output |
| `file` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `seconds` | provides a measurable signal for acceptance criteria | documented decision record |
| `mediabunny` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `duration audio` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `audio file` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected get-audio-duration, duration, audio surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role get-audio-duration` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as get-audio-duration. Review the current state of get-audio-duration and list the top three risks ordered by task success.

Act as get-audio-duration. Produce a reversible plan to improve duration with explicit verification commands and a rollback path.

Act as get-audio-duration. Explain to a newcomer in Bangla and English why audio matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising get-audio-duration without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "get-audio-duration"
nexus vault bundle "get-audio-duration"
nexus routelearn record --task "..." --predicted general --actual get-audio-duration
nexus timeline add --role get-audio-duration --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `get-audio-duration` | operational boundary | `get-audio-duration` |
| `duration` | design constraint | `get-audio-duration` |
| `audio` | review criterion | `get-audio-duration` |
| `file` | operational boundary | `get-audio-duration` |
| `seconds` | core concept to verify | `get-audio-duration` |
| `mediabunny` | review criterion | `get-audio-duration` |
| `duration audio` | operational boundary | `get-audio-duration` |
| `audio file` | measurement surface | `get-audio-duration` |

### Search this handbook with the local vault

```bash
nexus vault search "get-audio-duration" --prefix playbooks/roles
nexus vault bundle "get-audio-duration get-audio-duration"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
