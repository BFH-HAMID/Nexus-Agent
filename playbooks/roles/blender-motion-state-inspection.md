# blender-motion-state-inspection

> Role ID: `blender-motion-state-inspection` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Use this skill when inspecting Blender characters, rigs, poses, animation retargeting, ground contact, facing direction, or model-vs-motion alignment where screenshots alone are not enough. # Blender Motion State Inspection ## When to Use - A Blender character looks twisted, mirrored, flattened, offset, or foot-sliding in an animation. - A user asks whether an imported avatar, armature, or retargeted motion matches an expected pose. - You need to compare rendered evidence with structured facts such as bones, bounding boxes, contacts, and facing vectors. - A workflow depends on deciding whether a model is a character, prop, proxy mesh, control rig, or broken import. ## Core Principle Do not judge animated 3D assets only from screenshots. Screenshots are review evidence, but they hide axis conventions, bone names, object scale, local transforms, parented meshes, material slots, and frame-by-frame contact state. First extract structured Blender state, then use viewport screenshots or renders to confirm what the facts imply. ## How It Works 1. Establish the clean scene and asset baseline before judging motion. 2. Extract structured facts from Blender using an exporter or Blender Python run inside Blender's own interpreter. 3. Sample the frames most likely to expose contact, orientation, scale, and retargeting errors. 4. Compare the measured facts against the user's expected pose, direction, ground plane, and render goal. 5. Return a concise report that separates confirmed facts, likely causes, and required fixes. ## Inspection Workflow 1. Inventory the scene. - List meshes, armatures, empties, cameras, lights, modifiers, parent relationships, and hidden objects. - Separate character meshes from helper/proxy geometry before judging the avatar. - Record object-space and world-space bounding boxes. 2. Identify the skeleton. - Capture armature names, pose bones, bone heads/tails, roll, parent chains, constraints, and rest-pose axes. - Map semantic bones such as hips, spine, neck, head, shoulders, elbows, hands, thighs, knees, ankles, and feet. - Flag missing left/right pairs and unusual naming schemes. 3. Determine forward, up, and side axes. - Use the pelvis, spine, shoulders, hips, head, and feet together; do not rely on a single mesh normal. - Compare local armature axes with world axes and imported file conventions such as glTF Y-up vs Blender Z-up. - Mark likely mirrored or backwards imports when face/head/feet direction conflicts with root motion. 4. Sample animation frames. - Inspect first, middle, contact, airborne, and extreme frames. - Record root location, root heading, pelvis height, torso lean, limb directions, foot clearance, and mesh bounds. - For long or fast motion, sample more densely around flips, landings, turns, collisions, and floor contacts. 5. Check model integrity before retargeting blame. - Confirm the clean baseline shape before applying animation. - Preserve original mesh, materials, armature, and skinning unless the user explicitly asks for repair. - Treat unexplained sphere-like blobs, giant proxy meshes, or crushed bodies as import/selection issues until proven otherwise. 6. Diagnose contact and motion issues. - Ground penetration: compare lowest foot or shoe vertices with floor height per frame. - Foot sliding: compare foot world positions across planted frames. - Leg crossover: compare left/right thigh, knee, ankle, and foot side ordering. - Twist damage: compare bone swing direction separately from roll/twist around the limb axis. - Scale drift: compare animated mesh bounds against the clean baseline bounds. 7. Report facts before opinions. - Include frame numbers, object names, bone names, world coordinates, and thresholds. - Separate confirmed failures from visual suspicions. - Attach screenshots only after the structured state explains what to look for. ## Recommended Report Shape ```markdown ## Blender Motion Inspection ### Scene Inventory - Character candidates: - Armatures: - Helper/proxy objects: - Cameras/lights: ### Orientation - World up: - Character forward: - Root heading: - Mirrored/backwards risk: ### Baseline Integrity - Clean mesh bounds: - Animated mesh bounds: - Materials/skin preserved: - Suspicious non-character meshes: ### Frame Findings | Frame | Finding | Evidence | | --- | --- | --- | | 1 | Clean baseline pose | hips/spine/feet aligned | | 96 | Foot penetrates floor | left_foot min_z = -0.04 | ### Verdict - Pass/fail: - Required fix: - Render readiness: ``` ## Examples ### Walk Cycle With Foot Sliding Scenario: a retargeted character appears to skate during a walk cycle, but the front camera angle makes the foot contact hard to judge. Apply the workflow: - Inventory the scene: character mesh `HeroBody`, armature `HeroRig`, ground plane `Floor`, no hidden proxy meshes. - Identify the skeleton: semantic feet are `foot.L` and `foot.R`; hips are `pelvis`; root bone is `root`. - Sample animation frames: inspect frames 1, 18, 24, 30, 42, and 48 around planted-foot moments. - Diagnose contact and motion issues: compare world-space foot locations during planted frames. Extracted facts: | Frame | Fact | Evidence | | --- | --- | --- | | 18 | Left foot is planted | `foot.L min_z = 0.004`, toe and heel both near floor | | 24 | Left foot slides while planted | `foot.L x = 0.21 -> 0.28` over six frames | | 30 | Pelvis keeps moving forward | `pelvis y = 1.14 -> 1.31` | Verdict: fail for render readiness. The motion needs foot-lock cleanup or retargeting constraint review; the body mesh does not need proportion changes. ### Backwards Imported Character Scenario: a character looks correct in a still frame, but the animation moves opposite the expected travel direction. Apply the workflow: - Determine forward, up, and side axes: compare head, chest, feet, and root motion. - Sample animation frames: inspect frame 1 and the midpoint of the travel path. [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: blender-motion-state-inspection, model-vs-motion, inspecting, blender, characters, rigs।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `blender-motion-state-inspection`
- `model-vs-motion`
- `inspecting`
- `blender`
- `characters`
- `rigs`
- `poses`
- `animation`
- `retargeting`
- `ground`
- `contact`
- `facing`
- `direction`
- `alignment`

### Invocation

```bash
nexus ask "<task>" --role blender-motion-state-inspection
nexus prompt --role blender-motion-state-inspection
nexus team role blender-motion-state-inspection
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `blender-motion-state-inspection` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `model-vs-motion` | must be verified before promotion to production | audit log or reproducible transcript |
| `inspecting` | a common source of silent regressions when changed | documented decision record |
| `blender` | must be verified before promotion to production | test report and reviewer sign-off |
| `characters` | a common source of silent regressions when changed | documented decision record |
| `rigs` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `poses` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `animation` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected blender-motion-state-inspection, model-vs-motion, inspecting surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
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

Escalate when an irreversible action is requested without approval.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role blender-motion-state-inspection` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as blender-motion-state-inspection. Review the current state of blender-motion-state-inspection and list the top three risks ordered by task success.

Act as blender-motion-state-inspection. Produce a reversible plan to improve model-vs-motion with explicit verification commands and a rollback path.

Act as blender-motion-state-inspection. Explain to a newcomer in Bangla and English why inspecting matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising blender-motion-state-inspection without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "blender-motion-state-inspection"
nexus vault bundle "blender-motion-state-inspection"
nexus routelearn record --task "..." --predicted general --actual blender-motion-state-inspection
nexus timeline add --role blender-motion-state-inspection --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `blender-motion-state-inspection` | measurement surface | `blender-motion-state-inspection` |
| `model-vs-motion` | core concept to verify | `blender-motion-state-inspection` |
| `inspecting` | design constraint | `blender-motion-state-inspection` |
| `blender` | core concept to verify | `blender-motion-state-inspection` |
| `characters` | design constraint | `blender-motion-state-inspection` |
| `rigs` | core concept to verify | `blender-motion-state-inspection` |
| `poses` | review criterion | `blender-motion-state-inspection` |
| `animation` | design constraint | `blender-motion-state-inspection` |

### Search this handbook with the local vault

```bash
nexus vault search "blender-motion-state-inspection" --prefix playbooks/roles
nexus vault bundle "blender-motion-state-inspection blender-motion-state-inspection"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
