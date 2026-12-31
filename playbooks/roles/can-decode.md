# can-decode

> Role ID: `can-decode` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Check if a video can be decoded by the browser using Mediabunny # Checking if a video can be decoded Use Mediabunny to check if a video can be decoded by the browser before attempting to play it. ## The `canDecode()` function This function can be copy-pasted into any project. ```tsx import { Input, ALL_FORMATS, UrlSource } from "mediabunny"; export const canDecode = async (src: string) => { const input = new Input({ formats: ALL_FORMATS, source: new UrlSource(src, { getRetryDelay: () => null, }), }); try { await input.getFormat(); } catch { return false; } const videoTrack = await input.getPrimaryVideoTrack(); if (videoTrack && !(await videoTrack.canDecode())) { return false; } const audioTrack = await input.getPrimaryAudioTrack(); if (audioTrack && !(await audioTrack.canDecode())) { return false; } return true; }; ``` ## Usage ```tsx const src = "https://remotion.media/video.mp4"; const isDecodable = await canDecode(src); if (isDecodable) { console.log("Video can be decoded"); } else { console.log("Video cannot be decoded by this browser"); } ``` ## Using with Blob For file uploads or drag-and-drop, use `BlobSource`: ```tsx import { Input, ALL_FORMATS, BlobSource } from "mediabunny"; export const canDecodeBlob = async (blob: Blob) => { const input = new Input({ formats: ALL_FORMATS, source: new BlobSource(blob), }); // Same validation logic as above }; ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: can-decode, check, video, decoded, browser, mediabunny।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `can-decode`
- `check`
- `video`
- `decoded`
- `browser`
- `mediabunny`
- `check video`
- `video decoded`
- `decoded browser`
- `browser mediabunny`

### Invocation

```bash
nexus ask "<task>" --role can-decode
nexus prompt --role can-decode
nexus team role can-decode
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `can-decode` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `check` | shapes design decisions in skills | documented decision record |
| `video` | shapes design decisions in skills | configuration diff and validation output |
| `decoded` | shapes design decisions in skills | audit log or reproducible transcript |
| `browser` | must be verified before promotion to production | audit log or reproducible transcript |
| `mediabunny` | a common source of silent regressions when changed | documented decision record |
| `check video` | must be verified before promotion to production | audit log or reproducible transcript |
| `video decoded` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected can-decode, check, video surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | within the team's error budget and SLO |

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
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role can-decode` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as can-decode. Review the current state of can-decode and list the top three risks ordered by task success.

Act as can-decode. Produce a reversible plan to improve check with explicit verification commands and a rollback path.

Act as can-decode. Explain to a newcomer in Bangla and English why video matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising can-decode without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "can-decode"
nexus vault bundle "can-decode"
nexus routelearn record --task "..." --predicted general --actual can-decode
nexus timeline add --role can-decode --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `can-decode` | review criterion | `can-decode` |
| `check` | design constraint | `can-decode` |
| `video` | design constraint | `can-decode` |
| `decoded` | core concept to verify | `can-decode` |
| `browser` | review criterion | `can-decode` |
| `mediabunny` | operational boundary | `can-decode` |
| `check video` | measurement surface | `can-decode` |
| `video decoded` | core concept to verify | `can-decode` |

### Search this handbook with the local vault

```bash
nexus vault search "can-decode" --prefix playbooks/roles
nexus vault bundle "can-decode can-decode"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
