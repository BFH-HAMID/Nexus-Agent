# fonts

> Role ID: `fonts` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Loading Google Fonts and local fonts in Remotion # Using fonts in Remotion ## Google Fonts with @remotion/google-fonts The recommended way to use Google Fonts. It's type-safe and automatically blocks rendering until the font is ready. ### Prerequisites First, the @remotion/google-fonts package needs to be installed. If it is not installed, use the following command: ```bash npx remotion add @remotion/google-fonts # If project uses npm bunx remotion add @remotion/google-fonts # If project uses bun yarn remotion add @remotion/google-fonts # If project uses yarn pnpm exec remotion add @remotion/google-fonts # If project uses pnpm ``` ```tsx import { loadFont } from "@remotion/google-fonts/Lobster"; const { fontFamily } = loadFont(); export const MyComposition = () => { return <div style={{ fontFamily }}>Hello World</div>; }; ``` Preferrably, specify only needed weights and subsets to reduce file size: ```tsx import { loadFont } from "@remotion/google-fonts/Roboto"; const { fontFamily } = loadFont("normal", { weights: ["400", "700"], subsets: ["latin"], }); ``` ### Waiting for font to load Use `waitUntilDone()` if you need to know when the font is ready: ```tsx import { loadFont } from "@remotion/google-fonts/Lobster"; const { fontFamily, waitUntilDone } = loadFont(); await waitUntilDone(); ``` ## Local fonts with @remotion/fonts For local font files, use the `@remotion/fonts` package. ### Prerequisites First, install @remotion/fonts: ```bash npx remotion add @remotion/fonts # If project uses npm bunx remotion add @remotion/fonts # If project uses bun yarn remotion add @remotion/fonts # If project uses yarn pnpm exec remotion add @remotion/fonts # If project uses pnpm ``` ### Loading a local font Place your font file in the `public/` folder and use `loadFont()`: ```tsx import { loadFont } from "@remotion/fonts"; import { staticFile } from "remotion"; await loadFont({ family: "MyFont", url: staticFile("MyFont-Regular.woff2"), }); export const MyComposition = () => { return <div style={{ fontFamily: "MyFont" }}>Hello World</div>; }; ``` ### Loading multiple weights Load each weight separately with the same family name: ```tsx import { loadFont } from "@remotion/fonts"; import { staticFile } from "remotion"; await Promise.all([ loadFont({ family: "Inter", url: staticFile("Inter-Regular.woff2"), weight: "400", }), loadFont({ family: "Inter", url: staticFile("Inter-Bold.woff2"), weight: "700", }), ]); ``` ### Available options ```tsx loadFont({ family: "MyFont", // Required: name to use in CSS url: staticFile("font.woff2"), // Required: font file URL format: "woff2", // Optional: auto-detected from extension weight: "400", // Optional: font weight style: "normal", // Optional: normal or italic display: "block", // Optional: font-display behavior }); ``` ## Using in components Call `loadFont()` at the top level of your component or in a separate file that's imported early: ```tsx import { loadFont } from "@remotion/google-fonts/Montserrat"; const { fontFamily } = loadFont("normal", { weights: ["400", "700"], subsets: ["latin"], }); export const Title: React.FC<{ text: string }> = ({ text }) => { return ( <h1 style={{ fontFamily, fontSize: 80, fontWeight: "bold", }} > {text} </h1> ); }; ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: fonts, loading, google, local, remotion, fonts loading।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `fonts`
- `loading`
- `google`
- `local`
- `remotion`
- `fonts loading`
- `loading google`
- `google fonts`
- `fonts local`
- `local fonts`
- `fonts remotion`

### Invocation

```bash
nexus ask "<task>" --role fonts
nexus prompt --role fonts
nexus team role fonts
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `fonts` | must be verified before promotion to production | documented decision record |
| `loading` | directly affects reliability and user-visible behaviour | documented decision record |
| `google` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `local` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `remotion` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `fonts loading` | shapes design decisions in skills | configuration diff and validation output |
| `loading google` | must be verified before promotion to production | test report and reviewer sign-off |
| `google fonts` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected fonts, loading, google surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | documented with a pass/fail artefact |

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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role fonts` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as fonts. Review the current state of fonts and list the top three risks ordered by task success.

Act as fonts. Produce a reversible plan to improve loading with explicit verification commands and a rollback path.

Act as fonts. Explain to a newcomer in Bangla and English why google matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising fonts without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "fonts"
nexus vault bundle "fonts"
nexus routelearn record --task "..." --predicted general --actual fonts
nexus timeline add --role fonts --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `fonts` | review criterion | `fonts` |
| `loading` | design constraint | `fonts` |
| `google` | design constraint | `fonts` |
| `local` | review criterion | `fonts` |
| `remotion` | review criterion | `fonts` |
| `fonts loading` | measurement surface | `fonts` |
| `loading google` | measurement surface | `fonts` |
| `google fonts` | review criterion | `fonts` |

### Search this handbook with the local vault

```bash
nexus vault search "fonts" --prefix playbooks/roles
nexus vault bundle "fonts fonts"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
