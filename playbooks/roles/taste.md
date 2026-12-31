# taste

> Role ID: `taste` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Creative-direction layer for music videos and short-form edits in the angelcore / cloud-trance / hyperpop family — a named-genre aesthetic vocabulary, mood + color + light system, beat-synced editing grammar, and a pipeline chaining ECC's video skills from b-roll generation to distribution. Use when a video must feel intentional rather than merely functional — music videos, fancams, moodboard-driv [... truncated on import] # Taste Most AI video advice stops at *how to render frames*. This skill is the layer above that: **what the frames should look like, in what order, cut to what rhythm, so the result reads as one intentional thing instead of a pile of generations.** It encodes a specific taste — the **angelcore / cloud-trance / hyperpop** family (Bladee "Silver Surfer"-era ethereal trance crossed with heavy angelcore) — distilled from a corpus of saved Reels and a tour through a ~70-entry visual-genre library. It is opinionated on purpose. Taste is a point of view, not a menu. > The companion file `references/genre-taxonomy.md` holds the full named-genre catalog. > This file is the actionable layer: mood, grammar, pipeline, and a beat-mapped shot plan. ## When to Activate - Building a **music video**, lyric video, fancam, or visualizer. - Making a short-form **edit / reel** where the *feel* matters more than the information. - Driving **AI b-roll generation** (fal.ai, Veo, Kling, etc.) and the prompts need a coherent direction instead of one-off vibes. - Assembling a **moodboard** or choosing a visual genre before any rendering. - The user says "taste", "make it feel like X", "give it a direction", "angelcore", "cloud trance", "hyperpop edit", "Bladee", "dreamcore", or names a saved reference. - The current edit works but reads as flat, generic, AI-slop, or stylistically incoherent. This skill sits **on top of** `video-editing` (the mechanics) and `remotion-video-creation` (the renderer). Use those for *how*. Use this for *what and why*. ## Core Thesis 1. **Taste is the last layer, and it must be decided first.** `video-editing` correctly says taste is the final human pass. The trap: if you only decide taste at the end, every generation and cut upstream was a guess. Pick the direction *before* the first prompt, then let it constrain everything. 2. **Coherence beats novelty.** One look executed across 30 shots beats 30 looks. A named genre (below) is a constraint that buys coherence for free. 3. **Cut to the song, not to the footage.** In a music video the timeline is the waveform. Every hard cut lands on a beat or a transient. Frame math is in the pipeline section. 4. **Generate selectively, edit ruthlessly.** AI makes b-roll that does not exist; it does not make taste. You still throw away 80%. ## The Aesthetic Vocabulary (distilled) The reference corpus tours a large library of *named* visual genres. The full list lives in `references/genre-taxonomy.md`. The useful move is not memorizing 70 names — it is seeing that **a genre name is a complete prompt-and-grade preset.** When you pick one, you inherit its palette, texture, lighting, and subject matter as a unit. The genres cluster into families. Pick a **primary** family and at most **one accent**: | Family | Genres in it | Reads as | |--------|-------------|----------| | **Ethereal / divine** | spiritualism, glacial folk, beacons, zen core, fairy tale | weightless, holy, glowing, soft | | **Hyperpop / Y2K-cyber** | cyberdelia, acid house, acid nora, neo aggressano, new liquid | glossy, chrome, neon, kawaii-cyber | | **Dark / occult** | dark academia, smoke nostalgia, communist core, abstract tech | high-contrast, ominous, grain | | **Retro / print** | retro surfers, art deco, adventure pulp, classic advertising, magazine collage, bumper stickers | flat, graphic, halftone, nostalgic | | **Organic / textural** | microbiology core, weaving patterns, fruitage retro, cozy blanket, pacific punk wave | tactile, macro, woven, wet | | **Systemic / data** | numbers, mazes, code web, heatmap, pixel, 8-bit | gridded, generative, schematic | **For the current project**, the primary is **Ethereal / divine** with a **Hyperpop / Y2K-cyber** accent — i.e. holy light and crystalline bloom, punctuated by chrome and neon. That pairing *is* the angelcore × cloud-trance brief. ## The Mood System — angelcore × cloud-trance Distilled directly from the strongest reference reels. This is the concrete grade. ### Palette - **Base:** near-black void (#05060a) and bone white (#f4f1ea). Most frames are one or the other. - **Divine accent:** molten gold / ember orange (#ffb24d → #ff7a18) — the *one warm light* in the dark. - **Crystalline accent:** iridescent violet→cyan→magenta bokeh (#8a6bff, #4fc3ff, #ff6ad5) — the hyperpop bloom, used in bright frames. - **Danger accent (sparingly):** a single glowing red (#ff2a2a) on monochrome — for one or two shock cuts only. - **Hyperpop subject:** candy pink hair / chrome / glossy white against blue sky. Rule: **one accent per shot.** Gold lives in dark frames; iridescence lives in light frames; never both in one shot. ### Light & texture - Darkness pierced by a single warm source (ember bloom, divine shaft). High contrast, deep blacks. - Crystalline / glitter bokeh, lens flares, bloom, light leaks — *heavenly*, not dirty. - Film grain + subtle chromatic aberration on the dark frames; clean gloss on the bright frames. - Macro detail on negative space: a hero object centered on black (key, eye, gear, petal, water). - Subjects: winged figures, clouds, halos, angels, crystalline structures, candy-cyber portraits. ### Motion - Slow, floating, weightless camera (drift, slow push, slow orbit) — *cloud* trance. - Bursts of speed only at the drop. Otherwise everything breathes. - Particles rising (embers, dust, glitter) — upward motion = ascension. ## The Editing Grammar (distilled) From the reference edits, the techniques that recur and define the style: [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: creative-direction, short-form, cloud-trance, named-genre, beat-synced, b-roll।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `creative-direction`
- `short-form`
- `cloud-trance`
- `named-genre`
- `beat-synced`
- `b-roll`
- `moodboard-driv`
- `taste`
- `layer`
- `music`
- `videos`
- `edits`
- `angelcore`
- `hyperpop`

### Invocation

```bash
nexus ask "<task>" --role taste
nexus prompt --role taste
nexus team role taste
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `creative-direction` | shapes design decisions in skills | audit log or reproducible transcript |
| `short-form` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `cloud-trance` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `named-genre` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `beat-synced` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `b-roll` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `moodboard-driv` | shapes design decisions in skills | audit log or reproducible transcript |
| `taste` | a common source of silent regressions when changed | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected creative-direction, short-form, cloud-trance surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | no regression versus the established baseline |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role taste` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as taste. Review the current state of creative-direction and list the top three risks ordered by task success.

Act as taste. Produce a reversible plan to improve short-form with explicit verification commands and a rollback path.

Act as taste. Explain to a newcomer in Bangla and English why cloud-trance matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising creative-direction without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "taste"
nexus vault bundle "taste"
nexus routelearn record --task "..." --predicted general --actual taste
nexus timeline add --role taste --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `creative-direction` | review criterion | `taste` |
| `short-form` | measurement surface | `taste` |
| `cloud-trance` | operational boundary | `taste` |
| `named-genre` | review criterion | `taste` |
| `beat-synced` | design constraint | `taste` |
| `b-roll` | design constraint | `taste` |
| `moodboard-driv` | design constraint | `taste` |
| `taste` | core concept to verify | `taste` |

### Search this handbook with the local vault

```bash
nexus vault search "taste" --prefix playbooks/roles
nexus vault bundle "creative-direction creative-direction"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
