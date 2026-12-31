# taste-application

> Role ID: `taste-application` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Generate new video against a distilled style pack and cut it into a finished piece - plan takes from the reference's cut rhythm, generate on fal, grade with the pack's measured LUT, cut at the measured cadence, weave in existing footage, composite overlay plates, mint 3D props, and verify the result numerically. Use when the user wants to make a video in a captured style, supplement existing foota [... truncated on import] # Taste Application The second half of the pipeline. **taste-distillation** measures references into a style pack; this generates against that pack and cuts the result. ## Execution and Delivery Contract The original implementation ships here in `scripts/`; no separate `ito-video` checkout is required. Install `scripts/requirements.txt` for local processing. Install `scripts/requirements-live.txt` only for provider execution. Live uploads, submissions and downloads require explicit `TASTE_FORGE_ALLOW_LIVE=1` in addition to credentials; set it only for the user's authorized run. `--dry-run` remains credential-free and produces labelled placeholders. An ambiguous provider timeout is not retried as a new paid job. Inspect the provider request before deciding whether another submission is warranted. Use existing completed takes without any provider calls: ```bash python scripts/pipeline.py --genre example --root stylepacks \ --takes media/take-a.mp4 media/take-b.mp4 --duration 12 --fps 30 \ --out out/review-v1.mp4 ``` `--duration` is a **best-effort cadence target**, not an exact runtime. Complete shots may produce a shorter or longer edit; the assembler does not duplicate clips or add padding to meet the target. The output manifest retains actual `duration` and adds `duration_contract` with requested and actual seconds, shortfall, overrun, and the `cadence_target` policy. Differences of at least one output frame are warned explicitly. No exact-duration mode is provided; when an exact runtime is required, inspect the receipt and revise or reject the cut before delivery. The pipeline keeps each run's graded shot files because the editable FCPXML and EDL reference them. It refuses output collisions and reports timeline export failures. A completed render is not a saved editor project or creative approval. Preserve source assets and versioned project checkpoints before and after live edits; record the saved path and digest separately from the in-memory timeline receipt. Clone-ready Fal graphs and their offline input compiler are documented in `workflows/README.md`. Compile brief and style direction before submission; do not assume a disconnected schema field affects a model prompt. Validate current endpoint fields against the actual provider before a paid run. For Blender, use the full textured source GLB; retopology is a separately named derivative and never replaces that source. `blender_prop.py` supports explicit `--width 1920 --height 1080 --fps 30 --receipt receipt.json` and preserves pack-derived rim lighting and material textures. Saving a scene is distinct from rendering it; inspect the receipt's state and packed images. For Resolve overlays, use `taste.resolve.apply_placements` with injected objects from an explicitly selected, versioned target. Set `source_end_mode` to the convention verified on that host. Do not assume an inclusive source end across Resolve versions. The adapter allocates overlapping effects above preserved tracks and checks every placement immediately and again after all appends. Composite integers must match the installed API; for the verified Studio 21 host, Screen is 5, not the historical builder's incorrect 22. The receipt proves in-memory placement only. Save the project, verify its checkpoint, then inspect the exact rendered output before reporting delivery. ## When to Activate - "make a video in this style" / "apply the pack" / "supplement this footage" - Assembling generated clips into something with real edit rhythm - Minting 3D props from a look and getting them back into the video - Verifying that a finished piece actually matches its reference ## Division of Labour **The model supplies content, motion, framing and lighting structure. The pack supplies colour and rhythm.** This is measured, not stylistic preference — see taste-distillation for the numbers. Practical consequences: - The generation prompt contains **zero colour language**. Add *"Colour: none. Render neutral. Grading is applied afterwards."* - Keep **two separate flags**: `--brief` (what HAPPENS: subject, action, place) and `--style-steer` (how it LOOKS). Merging them leaks style words into the scene ("teal" becomes a teal object) and subject words into the grade. - The model responds to **local, checkable rules** far better than global ones. "Backgrounds pure black and unlit; subjects blowing toward white" works; "extreme contrast" does not. ## Generate TAKES, Not Shots The obvious reading of "match the cadence" is one generation per shot. It is economically absurd. A reference averaging 0.78s/shot against an endpoint with a 4-second floor turns a 10s piece into **12 calls, 48 generated seconds for 10 used (21% efficiency)**, and twelve unrelated clips stitched into what should read as continuous. Editors roll a longer take and cut inside it. Grouping shots into ~5s takes: **3 calls, 13 generated seconds, 77% efficiency**, and consecutive shots that actually belong to each other because they came from the same generation. Tell the model what shape you want, or it renders a slow locked-off push and six cuts inside it read as a stutter: > "Filmed as ONE continuous take with no hard cuts inside it. It will be cut into > 6 pieces of roughly 0.8s in the edit, so the framing, subject and light must > keep changing throughout — any 0.8s window has to stand alone as its own shot." ## Cutting Rules - **Re-encode, never stream-copy.** Stream copy only cuts on keyframes, which at [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: taste-application, generate, video, against, distilled, style।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `taste-application`
- `generate`
- `video`
- `against`
- `distilled`
- `style`
- `pack`
- `cut`
- `finished`
- `piece`
- `plan`
- `takes`
- `reference`
- `rhythm`

### Invocation

```bash
nexus ask "<task>" --role taste-application
nexus prompt --role taste-application
nexus team role taste-application
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `taste-application` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `generate` | must be verified before promotion to production | audit log or reproducible transcript |
| `video` | shapes design decisions in skills | test report and reviewer sign-off |
| `against` | must be verified before promotion to production | configuration diff and validation output |
| `distilled` | shapes design decisions in skills | configuration diff and validation output |
| `style` | must be verified before promotion to production | documented decision record |
| `pack` | must be verified before promotion to production | configuration diff and validation output |
| `cut` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected taste-application, generate, video surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role taste-application` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as taste-application. Review the current state of taste-application and list the top three risks ordered by task success.

Act as taste-application. Produce a reversible plan to improve generate with explicit verification commands and a rollback path.

Act as taste-application. Explain to a newcomer in Bangla and English why video matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising taste-application without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "taste-application"
nexus vault bundle "taste-application"
nexus routelearn record --task "..." --predicted general --actual taste-application
nexus timeline add --role taste-application --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `taste-application` | core concept to verify | `taste-application` |
| `generate` | core concept to verify | `taste-application` |
| `video` | measurement surface | `taste-application` |
| `against` | core concept to verify | `taste-application` |
| `distilled` | measurement surface | `taste-application` |
| `style` | design constraint | `taste-application` |
| `pack` | design constraint | `taste-application` |
| `cut` | measurement surface | `taste-application` |

### Search this handbook with the local vault

```bash
nexus vault search "taste-application" --prefix playbooks/roles
nexus vault bundle "taste-application taste-application"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
