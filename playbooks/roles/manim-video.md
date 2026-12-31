# manim-video

> Role ID: `manim-video` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Build reusable Manim explainers for technical concepts, graphs, system diagrams, and product walkthroughs, then hand off to the wider ECC video stack if needed. Use when the user wants a clean animated explainer rather than a generic talking-head script. # Manim Video Use Manim for technical explainers where motion, structure, and clarity matter more than photorealism. ## When to Activate - the user wants a technical explainer animation - the concept is a graph, workflow, architecture, metric progression, or system diagram - the user wants a short product or launch explainer for X or a landing page - the visual should feel precise instead of generically cinematic ## Tool Requirements - `manim` CLI for scene rendering - `ffmpeg` for post-processing if needed - `video-editing` for final assembly or polish - `remotion-video-creation` when the final package needs composited UI, captions, or additional motion layers ## Default Output - short 16:9 MP4 - one thumbnail or poster frame - storyboard plus scene plan ## Workflow 1. Define the core visual thesis in one sentence. 2. Break the concept into 3 to 6 scenes. 3. Decide what each scene proves. 4. Write the scene outline before writing Manim code. 5. Render the smallest working version first. 6. Tighten typography, spacing, color, and pacing after the render works. 7. Hand off to the wider video stack only if it adds value. ## Scene Planning Rules - each scene should prove one thing - avoid overstuffed diagrams - prefer progressive reveal over full-screen clutter - use motion to explain state change, not just to keep the screen busy - title cards should be short and loaded with meaning ## Network Graph Default For social-graph and network-optimization explainers: - show the current graph before showing the optimized graph - distinguish low-signal follow clutter from high-signal bridges - highlight warm-path nodes and target clusters - if useful, add a final scene showing the self-improvement lineage that informed the skill ## Render Conventions - default to 16:9 landscape unless the user asks for vertical - start with a low-quality smoke test render - only push to higher quality after composition and timing are stable - export one clean thumbnail frame that reads at social size ## Reusable Starter Use [assets/network_graph_scene.py](assets/network_graph_scene.py) as a starting point for network-graph explainers. Example smoke test: ```bash manim -ql assets/network_graph_scene.py NetworkGraphExplainer ``` ## Output Format Return: - core visual thesis - storyboard - scene outline - render plan - any follow-on polish recommendations ## Related Skills - `video-editing` for final polish - `remotion-video-creation` for motion-heavy post-processing or compositing - `content-engine` when the animation is part of a broader launch

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: manim-video, talking-head, reusable, manim, explainers, technical।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `manim-video`
- `talking-head`
- `reusable`
- `manim`
- `explainers`
- `technical`
- `concepts`
- `graphs`
- `diagrams`
- `product`
- `walkthroughs`
- `then`
- `hand`
- `off`

### Invocation

```bash
nexus ask "<task>" --role manim-video
nexus prompt --role manim-video
nexus team role manim-video
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `manim-video` | provides a measurable signal for acceptance criteria | documented decision record |
| `talking-head` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `reusable` | shapes design decisions in skills | configuration diff and validation output |
| `manim` | shapes design decisions in skills | test report and reviewer sign-off |
| `explainers` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `technical` | provides a measurable signal for acceptance criteria | documented decision record |
| `concepts` | shapes design decisions in skills | documented decision record |
| `graphs` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected manim-video, talking-head, reusable surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | measured on a reproducible workload |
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
| Root cause crosses domain boundaries | `nexus teams role manim-video` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as manim-video. Review the current state of manim-video and list the top three risks ordered by task success.

Act as manim-video. Produce a reversible plan to improve talking-head with explicit verification commands and a rollback path.

Act as manim-video. Explain to a newcomer in Bangla and English why reusable matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising manim-video without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "manim-video"
nexus vault bundle "manim-video"
nexus routelearn record --task "..." --predicted general --actual manim-video
nexus timeline add --role manim-video --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `manim-video` | review criterion | `manim-video` |
| `talking-head` | review criterion | `manim-video` |
| `reusable` | core concept to verify | `manim-video` |
| `manim` | review criterion | `manim-video` |
| `explainers` | design constraint | `manim-video` |
| `technical` | core concept to verify | `manim-video` |
| `concepts` | measurement surface | `manim-video` |
| `graphs` | measurement surface | `manim-video` |

### Search this handbook with the local vault

```bash
nexus vault search "manim-video" --prefix playbooks/roles
nexus vault bundle "manim-video manim-video"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
