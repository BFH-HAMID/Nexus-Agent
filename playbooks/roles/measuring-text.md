# measuring-text

> Role ID: `measuring-text` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Measuring text dimensions, fitting text to containers, and checking overflow # Measuring text in Remotion ## Prerequisites Install @remotion/layout-utils if it is not already installed: ```bash npx remotion add @remotion/layout-utils # If project uses npm bunx remotion add @remotion/layout-utils # If project uses bun yarn remotion add @remotion/layout-utils # If project uses yarn pnpm exec remotion add @remotion/layout-utils # If project uses pnpm ``` ## Measuring text dimensions Use `measureText()` to calculate the width and height of text: ```tsx import { measureText } from "@remotion/layout-utils"; const { width, height } = measureText({ text: "Hello World", fontFamily: "Arial", fontSize: 32, fontWeight: "bold", }); ``` Results are cached - duplicate calls return the cached result. ## Fitting text to a width Use `fitText()` to find the optimal font size for a container: ```tsx import { fitText } from "@remotion/layout-utils"; const { fontSize } = fitText({ text: "Hello World", withinWidth: 600, fontFamily: "Inter", fontWeight: "bold", }); return ( <div style={{ fontSize: Math.min(fontSize, 80), // Cap at 80px fontFamily: "Inter", fontWeight: "bold", }} > Hello World </div> ); ``` ## Checking text overflow Use `fillTextBox()` to check if text exceeds a box: ```tsx import { fillTextBox } from "@remotion/layout-utils"; const box = fillTextBox({ maxBoxWidth: 400, maxLines: 3 }); const words = ["Hello", "World", "This", "is", "a", "test"]; for (const word of words) { const { exceedsBox } = box.add({ text: word + " ", fontFamily: "Arial", fontSize: 24, }); if (exceedsBox) { // Text would overflow, handle accordingly break; } } ``` ## Best practices **Load fonts first:** Only call measurement functions after fonts are loaded. ```tsx import { loadFont } from "@remotion/google-fonts/Inter"; const { fontFamily, waitUntilDone } = loadFont("normal", { weights: ["400"], subsets: ["latin"], }); waitUntilDone().then(() => { // Now safe to measure const { width } = measureText({ text: "Hello", fontFamily, fontSize: 32, }); }) ``` **Use validateFontIsLoaded:** Catch font loading issues early: ```tsx measureText({ text: "Hello", fontFamily: "MyCustomFont", fontSize: 32, validateFontIsLoaded: true, // Throws if font not loaded }); ``` **Match font properties:** Use the same properties for measurement and rendering: ```tsx const fontStyle = { fontFamily: "Inter", fontSize: 32, fontWeight: "bold" as const, letterSpacing: "0.5px", }; const { width } = measureText({ text: "Hello", ...fontStyle, }); return <div style={fontStyle}>Hello</div>; ``` **Avoid padding and border:** Use `outline` instead of `border` to prevent layout differences: ```tsx <div style={{ outline: "2px solid red" }}>Text</div> ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: evidence-first; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: measuring-text, measuring, text, dimensions, fitting, containers।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `measuring-text`
- `measuring`
- `text`
- `dimensions`
- `fitting`
- `containers`
- `checking`
- `overflow`
- `measuring text`
- `text dimensions`
- `dimensions fitting`
- `fitting text`
- `text containers`
- `containers checking`

### Invocation

```bash
nexus ask "<task>" --role measuring-text
nexus prompt --role measuring-text
nexus team role measuring-text
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `measuring-text` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `measuring` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `text` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `dimensions` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `fitting` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `containers` | a common source of silent regressions when changed | configuration diff and validation output |
| `checking` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `overflow` | must be verified before promotion to production | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected measuring-text, measuring, text surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role measuring-text` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as measuring-text. Review the current state of measuring-text and list the top three risks ordered by task success.

Act as measuring-text. Produce a reversible plan to improve measuring with explicit verification commands and a rollback path.

Act as measuring-text. Explain to a newcomer in Bangla and English why text matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising measuring-text without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "measuring-text"
nexus vault bundle "measuring-text"
nexus routelearn record --task "..." --predicted general --actual measuring-text
nexus timeline add --role measuring-text --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `measuring-text` | measurement surface | `measuring-text` |
| `measuring` | design constraint | `measuring-text` |
| `text` | operational boundary | `measuring-text` |
| `dimensions` | operational boundary | `measuring-text` |
| `fitting` | design constraint | `measuring-text` |
| `containers` | core concept to verify | `measuring-text` |
| `checking` | review criterion | `measuring-text` |
| `overflow` | design constraint | `measuring-text` |

### Search this handbook with the local vault

```bash
nexus vault search "measuring-text" --prefix playbooks/roles
nexus vault bundle "measuring-text measuring-text"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
