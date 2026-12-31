# measuring-dom-nodes

> Role ID: `measuring-dom-nodes` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Measuring DOM element dimensions in Remotion # Measuring DOM nodes in Remotion Remotion applies a `scale()` transform to the video container, which affects values from `getBoundingClientRect()`. Use `useCurrentScale()` to get correct measurements. ## Measuring element dimensions ```tsx import { useCurrentScale } from "remotion"; import { useRef, useEffect, useState } from "react"; export const MyComponent = () => { const ref = useRef<HTMLDivElement>(null); const scale = useCurrentScale(); const [dimensions, setDimensions] = useState({ width: 0, height: 0 }); useEffect(() => { if (!ref.current) return; const rect = ref.current.getBoundingClientRect(); setDimensions({ width: rect.width / scale, height: rect.height / scale, }); }, [scale]); return <div ref={ref}>Content to measure</div>; }; ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: measuring-dom-nodes, measuring, dom, element, dimensions, remotion।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `measuring-dom-nodes`
- `measuring`
- `dom`
- `element`
- `dimensions`
- `remotion`
- `measuring dom`
- `dom element`
- `element dimensions`
- `dimensions remotion`

### Invocation

```bash
nexus ask "<task>" --role measuring-dom-nodes
nexus prompt --role measuring-dom-nodes
nexus team role measuring-dom-nodes
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `measuring-dom-nodes` | must be verified before promotion to production | documented decision record |
| `measuring` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `dom` | shapes design decisions in skills | configuration diff and validation output |
| `element` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `dimensions` | must be verified before promotion to production | documented decision record |
| `remotion` | shapes design decisions in skills | documented decision record |
| `measuring dom` | shapes design decisions in skills | test report and reviewer sign-off |
| `dom element` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected measuring-dom-nodes, measuring, dom surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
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
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role measuring-dom-nodes` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as measuring-dom-nodes. Review the current state of measuring-dom-nodes and list the top three risks ordered by task success.

Act as measuring-dom-nodes. Produce a reversible plan to improve measuring with explicit verification commands and a rollback path.

Act as measuring-dom-nodes. Explain to a newcomer in Bangla and English why dom matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising measuring-dom-nodes without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "measuring-dom-nodes"
nexus vault bundle "measuring-dom-nodes"
nexus routelearn record --task "..." --predicted general --actual measuring-dom-nodes
nexus timeline add --role measuring-dom-nodes --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `measuring-dom-nodes` | measurement surface | `measuring-dom-nodes` |
| `measuring` | operational boundary | `measuring-dom-nodes` |
| `dom` | design constraint | `measuring-dom-nodes` |
| `element` | measurement surface | `measuring-dom-nodes` |
| `dimensions` | measurement surface | `measuring-dom-nodes` |
| `remotion` | design constraint | `measuring-dom-nodes` |
| `measuring dom` | review criterion | `measuring-dom-nodes` |
| `dom element` | design constraint | `measuring-dom-nodes` |

### Search this handbook with the local vault

```bash
nexus vault search "measuring-dom-nodes" --prefix playbooks/roles
nexus vault bundle "measuring-dom-nodes measuring-dom-nodes"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
