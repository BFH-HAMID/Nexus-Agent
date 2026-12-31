# import-srt-captions

> Role ID: `import-srt-captions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Importing .srt subtitle files into Remotion using @remotion/captions # Importing .srt subtitles into Remotion If you have an existing `.srt` subtitle file, you can import it into Remotion using `parseSrt()` from `@remotion/captions`. ## Prerequisites First, the @remotion/captions package needs to be installed. If it is not installed, use the following command: ```bash npx remotion add @remotion/captions # If project uses npm bunx remotion add @remotion/captions # If project uses bun yarn remotion add @remotion/captions # If project uses yarn pnpm exec remotion add @remotion/captions # If project uses pnpm ``` ## Reading an .srt file Use `staticFile()` to reference an `.srt` file in your `public` folder, then fetch and parse it: ```tsx import {useState, useEffect, useCallback} from 'react'; import {AbsoluteFill, staticFile, useDelayRender} from 'remotion'; import {parseSrt} from '@remotion/captions'; import type {Caption} from '@remotion/captions'; export const MyComponent: React.FC = () => { const [captions, setCaptions] = useState<Caption[] | null>(null); const {delayRender, continueRender, cancelRender} = useDelayRender(); const [handle] = useState(() => delayRender()); const fetchCaptions = useCallback(async () => { try { const response = await fetch(staticFile('subtitles.srt')); const text = await response.text(); const {captions: parsed} = parseSrt({input: text}); setCaptions(parsed); continueRender(handle); } catch (e) { cancelRender(e); } }, [continueRender, cancelRender, handle]); useEffect(() => { fetchCaptions(); }, [fetchCaptions]); if (!captions) { return null; } return <AbsoluteFill>{/* Use captions here */}</AbsoluteFill>; }; ``` Remote URLs are also supported - you can `fetch()` a remote file via URL instead of using `staticFile()`. ## Using imported captions Once parsed, the captions are in the `Caption` format and can be used with all `@remotion/captions` utilities.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: import-srt-captions, importing, srt, subtitle, files, remotion।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `import-srt-captions`
- `importing`
- `srt`
- `subtitle`
- `files`
- `remotion`
- `captions`
- `importing subtitle`
- `subtitle files`
- `files remotion`
- `remotion captions`

### Invocation

```bash
nexus ask "<task>" --role import-srt-captions
nexus prompt --role import-srt-captions
nexus team role import-srt-captions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `import-srt-captions` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `importing` | a common source of silent regressions when changed | documented decision record |
| `srt` | must be verified before promotion to production | test report and reviewer sign-off |
| `subtitle` | shapes design decisions in skills | test report and reviewer sign-off |
| `files` | shapes design decisions in skills | audit log or reproducible transcript |
| `remotion` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `captions` | directly affects reliability and user-visible behaviour | documented decision record |
| `importing subtitle` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected import-srt-captions, importing, srt surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role import-srt-captions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as import-srt-captions. Review the current state of import-srt-captions and list the top three risks ordered by task success.

Act as import-srt-captions. Produce a reversible plan to improve importing with explicit verification commands and a rollback path.

Act as import-srt-captions. Explain to a newcomer in Bangla and English why srt matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising import-srt-captions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "import-srt-captions"
nexus vault bundle "import-srt-captions"
nexus routelearn record --task "..." --predicted general --actual import-srt-captions
nexus timeline add --role import-srt-captions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `import-srt-captions` | review criterion | `import-srt-captions` |
| `importing` | core concept to verify | `import-srt-captions` |
| `srt` | core concept to verify | `import-srt-captions` |
| `subtitle` | measurement surface | `import-srt-captions` |
| `files` | operational boundary | `import-srt-captions` |
| `remotion` | operational boundary | `import-srt-captions` |
| `captions` | core concept to verify | `import-srt-captions` |
| `importing subtitle` | measurement surface | `import-srt-captions` |

### Search this handbook with the local vault

```bash
nexus vault search "import-srt-captions" --prefix playbooks/roles
nexus vault bundle "import-srt-captions import-srt-captions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
