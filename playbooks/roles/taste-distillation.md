# taste-distillation

> Role ID: `taste-distillation` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Measure a set of reference videos into a reusable style pack - colour grade as a 3D LUT, cut rhythm as a shot-length distribution, hero stills, screen-blend overlay plates, and a text spec for a generative model. Use when the user wants to capture the look of reference footage, build a repeatable look, mint assets from references, or reproduce someone's grade and pacing. # Taste Distillation This standalone skill ships its implementation in `scripts/`; use `taste-application` for the subsequent generated or local-take edit. Keep each named genre in its own pack. Measurements from Flash Ethereal must not be silently reused for Fluid Sketch or 3D Cyber Glitch. A measured zero is valid data; distinguish it from an absent field. Local dependencies are in `scripts/requirements.txt`. Separately authorized provider work also needs `scripts/requirements-live.txt`, credentials and explicit `TASTE_FORGE_ALLOW_LIVE=1`. `--dry-run` does not read credentials or submit jobs. Never infer that a workflow was saved from a local endpoint name; use the actual provider-side workflow or request evidence. Turn reference videos into a **style pack**: a folder of measurements and assets that later stages consume deterministically. ## When to Activate - "capture the look of these clips" / "distill the vibe" / "make this repeatable" - User has reference footage and wants a LUT, a grade, or matching pacing - Building a library of looks partitioned by genre - Any request where the answer would otherwise be "describe the style in a prompt" ## The Core Finding **Prompting cannot deliver a grade. Measurement can.** Measured on real footage: three paid generations with escalating colour direction moved midtone a\* from +1.9 → +2.8 → +0.3 against a **+24.9** target, and contrast never left ~19 against a **34.7** target. Applying a measured pack to the same footage hit chroma MAE **1.88** and contrast **33.7** in one deterministic pass, for free. So the split is: **the model supplies content, motion and lighting structure; the pack supplies the look.** Colour words in a generation prompt are worse than useless — they cost money and push the render away from the neutral base the LUT wants. Say so explicitly in the prompt: *"Colour: none. Render neutral. Grading is applied afterwards."* ## What a Pack Contains ``` stylepacks/<genre>/ grade.json measured colour statistics (see below) cadence.json every detected shot boundary + the derived distribution look.cube 33^3 LUT, drag straight into Resolve as a node LUT spec.json VLM description, grounded in the measurements grounding.txt the measured facts fed to the VLM stills/ full-res frames from the longest shots (conditioning images) plates/ screen-blend overlay elements lifted onto black props/ minted GLB meshes pack.json manifest ``` ## Running It ```bash python mint.py --genre <name> --refs a.mov b.mov c.mov # offline, no API key python distill.py --genre <name> # one VLM call ``` `mint.py` is pure numeric analysis — no network, no key, deterministic, so a pack can be regenerated rather than backed up. ## The Measurements That Matter ### Chroma by luminance zone, not globally Colour identity usually lives in **one luminance band**. A global a\*/b\* offset mathematically cannot represent split-toning. Measure chroma inside zones (`L* edges [0,15,35,55,75,100]`). A real signature: violet at L\*25 (a\* +24.9, b\* −17.5), near-neutral at both ends. Reporting only the darkest and lightest zones calls that "uniform cast" — **always print the whole curve.** ### Median + MAD, never mean + std Chroma in real reference sets is strongly right-skewed. On one measured reel the mean midtone chroma was 36.9 against a median of 17.5, so a mean-based LUT pushed colour ~3x harder than the material warranted. ### Contrast is std(L\*), not white minus black The white−black range is ~100 on almost any real footage and discriminates nothing. ### Background share is a first-class statistic Record the share of pixels below L\*10. No moment of the distribution can see it: a clip can hold the right mean, std and chroma while its blacks have been lifted into grey. This is exactly how a grade once scored MAE 1.88 / contrast 33.7 while the actual frame was a muddy purple mess. ### Mask the interface before measuring Screen-recorded references carry static furniture — letterbox bars, a status bar, a like icon, caption text. All of it lands in the statistics as if it were the look: black bars inflate shadow weight, a red heart skews a\* toward magenta. **Temporal variance separates them cleanly** — the footage moves, the interface does not — so no hand-tuned crop is needed. On real material this keeps ~65% of pixels. ### Cadence needs an adaptive threshold The right content-detector threshold is material-dependent: a high-contrast action reference cuts hard enough for 30, a moody one hides its cuts under it. Sweep descending thresholds and take the **highest** one that still recovers ≥90% of the shots the most sensitive setting finds — that biases toward real cuts over noise. Reject thresholds implying an absurd cut rate (>100/min); continuous camera moves trip the detector every frame. Run the whole sweep in **one decode pass** with a shared `StatsManager`. The naive version re-decodes per threshold, which on 60fps source is the difference between seconds and minutes. ## Overlay Plates: Assets, Not Screenshots A still is a whole frame — compositing one just puts a second picture on top. A **plate** is the reference's graphic vocabulary (flares, streaks, glitch fragments) lifted onto black so it screen-blends with no keying. Two traps, both hit on real material: 1. **Absolute thresholds fail.** On a bright reference an `L>55 AND chroma>12` selection takes ~90% of frame, and the "plate" is the picture — including a [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: taste-distillation, shot-length, screen-blend, measure, set, reference।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `taste-distillation`
- `shot-length`
- `screen-blend`
- `measure`
- `set`
- `reference`
- `videos`
- `reusable`
- `style`
- `pack`
- `colour`
- `grade`
- `lut`
- `cut`

### Invocation

```bash
nexus ask "<task>" --role taste-distillation
nexus prompt --role taste-distillation
nexus team role taste-distillation
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `taste-distillation` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `shot-length` | a common source of silent regressions when changed | documented decision record |
| `screen-blend` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `measure` | must be verified before promotion to production | configuration diff and validation output |
| `set` | shapes design decisions in skills | test report and reviewer sign-off |
| `reference` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `videos` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `reusable` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected taste-distillation, shot-length, screen-blend surface and its owners.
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
| G2 | safety | measured on a reproducible workload |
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
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role taste-distillation` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as taste-distillation. Review the current state of taste-distillation and list the top three risks ordered by task success.

Act as taste-distillation. Produce a reversible plan to improve shot-length with explicit verification commands and a rollback path.

Act as taste-distillation. Explain to a newcomer in Bangla and English why screen-blend matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising taste-distillation without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "taste-distillation"
nexus vault bundle "taste-distillation"
nexus routelearn record --task "..." --predicted general --actual taste-distillation
nexus timeline add --role taste-distillation --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `taste-distillation` | design constraint | `taste-distillation` |
| `shot-length` | review criterion | `taste-distillation` |
| `screen-blend` | review criterion | `taste-distillation` |
| `measure` | review criterion | `taste-distillation` |
| `set` | design constraint | `taste-distillation` |
| `reference` | design constraint | `taste-distillation` |
| `videos` | review criterion | `taste-distillation` |
| `reusable` | operational boundary | `taste-distillation` |

### Search this handbook with the local vault

```bash
nexus vault search "taste-distillation" --prefix playbooks/roles
nexus vault bundle "taste-distillation taste-distillation"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
