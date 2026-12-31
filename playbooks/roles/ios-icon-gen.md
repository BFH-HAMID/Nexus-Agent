# ios-icon-gen

> Role ID: `ios-icon-gen` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Generate iOS app icons as PNG imagesets for Xcode asset catalogs from SF Symbols (5000+ Apple-native) or Iconify API (275k+ open source icons from 200+ collections). Use when generating icons, creating icon assets, adding icons to asset catalog, or searching for icons for iOS projects. # iOS Icon Generator Generate PNG icon imagesets for Xcode asset catalogs from two sources. ## When to Activate - Generating icon assets for an iOS/macOS Xcode project - Searching for icons across open source collections - Creating PNG imagesets (1x, 2x, 3x) for asset catalogs - Replacing placeholder icons with production-quality assets - Matching existing icon styles in an Xcode project ## Core Principles ### 1. Two Sources, One Output Format Both sources produce identical Xcode-compatible imagesets. Choose based on need: | Source | Icons | Requires | Best for | |--------|-------|----------|----------| | **Iconify API** | 275,000+ from 200+ collections | Internet | Wide selection, specific styles, open source icons | | **SF Symbols** | 5,000+ Apple symbols | macOS only | Apple-native style, offline use | ### 2. Always Match Existing Style Before generating, check the project's existing icons for size, color, and weight consistency. ### 3. Output Structure Both methods produce a complete Xcode imageset: ``` <output-dir>/<asset-name>.imageset/ Contents.json <asset-name>.png # 1x (68px default) <asset-name>@2x.png # 2x (136px default) <asset-name>@3x.png # 3x (204px default) ``` ## Examples ### Step 1: Assess Requirements Determine icon needs: what the icon represents, preferred style, target color, and size. If the project already has icons, check existing style: ```bash # Check dimensions of existing icon sips -g pixelWidth -g pixelHeight path/to/existing@2x.png ``` ### Step 2: Search for Icons **Iconify API (recommended for wide selection):** ```bash # Search all collections $SKILL_DIR/scripts/iconify_gen.sh search "receipt" # Search within a specific collection $SKILL_DIR/scripts/iconify_gen.sh search "business card" --prefix mdi # List available collections $SKILL_DIR/scripts/iconify_gen.sh collections ``` **SF Symbols (for Apple-native style):** Browse the SF Symbols app or reference common names: | Use Case | Symbol Name | |----------|-------------| | Document | `doc.text`, `doc.fill` | | Receipt | `doc.text.below.ecg`, `receipt` | | Person | `person.crop.rectangle`, `person.text.rectangle` | | Camera | `camera`, `camera.fill` | | Scan | `doc.viewfinder`, `qrcode.viewfinder` | | Settings | `gearshape`, `slider.horizontal.3` | ### Step 3: Preview (Optional) ```bash # Iconify preview $SKILL_DIR/scripts/iconify_gen.sh preview mdi:receipt-text-outline ``` ### Step 4: Generate **Iconify API:** ```bash # Basic generation $SKILL_DIR/scripts/iconify_gen.sh mdi:receipt-text-outline editTool_expenseReport # Custom color and output location $SKILL_DIR/scripts/iconify_gen.sh mdi:receipt-text-outline myIcon --color 007AFF --output ./Assets.xcassets/icons ``` Options: `--size <pt>` (default: 68), `--color <hex>` (default: 8E8E93), `--output <dir>` (default: /tmp/icons) **SF Symbols:** ```bash # Basic generation swift $SKILL_DIR/scripts/generate_icons.swift doc.text.below.ecg editTool_expenseReport # Custom color, weight, and output swift $SKILL_DIR/scripts/generate_icons.swift person.crop.rectangle myIcon --color 007AFF --weight regular --output ./Assets.xcassets/icons ``` Options: `--size <pt>` (default: 68), `--color <hex>` (default: 8E8E93), `--weight <name>` (default: thin), `--output <dir>` (default: /tmp/icons) ### Step 5: Verify and Integrate 1. Read the generated @2x PNG to verify visually 2. Copy to asset catalog if not output there directly: ```bash cp -r /tmp/icons/<name>.imageset path/to/Assets.xcassets/<group>/ ``` 3. Build the project to verify Xcode picks up the new assets ## Popular Iconify Collections | Prefix | Name | Count | Style | |--------|------|-------|-------| | `mdi` | Material Design Icons | 7400+ | Filled + outline variants | | `ph` | Phosphor | 9000+ | 6 weights per icon | | `solar` | Solar | 7400+ | Bold, linear, outline | | `tabler` | Tabler Icons | 6000+ | Consistent stroke width | | `lucide` | Lucide | 1700+ | Clean, minimal | | `ri` | Remix Icon | 3100+ | Filled + line variants | | `carbon` | Carbon | 2400+ | IBM design language | | `heroicons` | HeroIcons | 1200+ | Tailwind CSS companion | Browse all: <https://icon-sets.iconify.design/> ## Scripts Reference | Script | Source | Path | |--------|--------|------| | `iconify_gen.sh` | Iconify API (275k+ icons) | `$SKILL_DIR/scripts/iconify_gen.sh` | | `generate_icons.swift` | SF Symbols (5k+ icons) | `$SKILL_DIR/scripts/generate_icons.swift` | ## Best Practices - **Search before generating** -- browse available icons to find the best match - **Match existing project style** -- check dimensions, color, and weight of existing icons before generating new ones - **Use Iconify for variety** -- 200+ collections means you can find the exact style you need - **Use SF Symbols for Apple consistency** -- they match system UI perfectly - **Generate directly to asset catalog** -- use `--output ./Assets.xcassets/icons` to skip manual copying - **Verify visually** -- always preview the @2x PNG before committing ## Anti-Patterns - Generating icons without checking existing project icon style - Using default colors when the project has a defined color palette - Generating at wrong sizes (check existing icons first) - Committing generated icons without visual verification

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: ios-icon-gen, apple-native, generate, ios, icons, png।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: design-creative-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ios-icon-gen`
- `apple-native`
- `generate`
- `ios`
- `icons`
- `png`
- `imagesets`
- `xcode`
- `asset`
- `catalogs`
- `symbols`
- `5000+`
- `iconify`
- `api`

### Invocation

```bash
nexus ask "<task>" --role ios-icon-gen
nexus prompt --role ios-icon-gen
nexus team role ios-icon-gen
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ios-icon-gen` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `apple-native` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `generate` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `ios` | shapes design decisions in skills | audit log or reproducible transcript |
| `icons` | provides a measurable signal for acceptance criteria | documented decision record |
| `png` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `imagesets` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `xcode` | a common source of silent regressions when changed | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ios-icon-gen, apple-native, generate surface and its owners.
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

Escalate when an irreversible action is requested without approval.
Primary teams: design-creative-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ios-icon-gen` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ios-icon-gen. Review the current state of ios-icon-gen and list the top three risks ordered by task success.

Act as ios-icon-gen. Produce a reversible plan to improve apple-native with explicit verification commands and a rollback path.

Act as ios-icon-gen. Explain to a newcomer in Bangla and English why generate matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ios-icon-gen without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ios-icon-gen"
nexus vault bundle "ios-icon-gen"
nexus routelearn record --task "..." --predicted general --actual ios-icon-gen
nexus timeline add --role ios-icon-gen --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ios-icon-gen` | operational boundary | `ios-icon-gen` |
| `apple-native` | measurement surface | `ios-icon-gen` |
| `generate` | review criterion | `ios-icon-gen` |
| `ios` | measurement surface | `ios-icon-gen` |
| `icons` | measurement surface | `ios-icon-gen` |
| `png` | core concept to verify | `ios-icon-gen` |
| `imagesets` | measurement surface | `ios-icon-gen` |
| `xcode` | design constraint | `ios-icon-gen` |

### Search this handbook with the local vault

```bash
nexus vault search "ios-icon-gen" --prefix playbooks/roles
nexus vault bundle "ios-icon-gen ios-icon-gen"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
