# ui-to-vue

> Role ID: `ui-to-vue` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Use when the user has UI screenshots or design exports that need batch conversion into Vue 3 components, especially with Vant, Element Plus, or Ant Design Vue. # UI To Vue Batch-convert UI design screenshots into Vue 3 Composition API component code. ## When to Use - The user provides a directory of design screenshots or design-export images. - The target application is Vue 3. - The user wants a first pass of page components, shared components, and router wiring. - The user specifies Vant, Element Plus, or Ant Design Vue as the component library. ## When Not to Use - The user has only one screenshot and wants a bespoke component. - The target project is not Vue. - The design requires detailed interaction logic, data flow, or accessibility review. - The screenshots contain private customer data that cannot be sent to an external model API. ## Inputs Use an input directory that groups screenshots by module and page state: ```text screenshots/ |-- HomePage/ | |-- List/ | | |-- HomePage-List-Default@3x.png | | `-- cut-images/ | |-- cut-images/ | `-- HomePage-Default@3x.png `-- cut-images/ ``` Supported cut-image directory names include `assets`, `icons`, `sprites`, `cut`, `images`, and `cut-images`. ## Conversion Model - Page grouping: combine related screenshots into one page component when they represent list, detail, form, loading, or empty states. - UI library mapping: map native visual elements to Vant, Element Plus, or Ant Design Vue components where practical. - Cut-image priority: prefer page-level assets, then module-level assets, then global shared assets. - Component extraction: extract repeated UI regions into shared components when they appear more than once. ## CLI Usage Run the converter with `npx` so the documented command works without relying on a global binary: ```bash export DASHSCOPE_API_KEY=your_key npx ui-to-vue-converter@1.0.2 --input ./screenshots --ui vant --output ./src ``` For desktop UI libraries: ```bash npx ui-to-vue-converter@1.0.2 --input ./designs --ui element-plus --output ./src npx ui-to-vue-converter@1.0.2 --input ./designs --ui antd-vue --output ./src ``` If the package is installed globally, the `ui-to-vue` binary can be used directly: ```bash npm install -g ui-to-vue-converter@1.0.2 ui-to-vue --input ./screenshots --ui vant --output ./src ``` ## Options | Option | Description | Default | | --- | --- | --- | | `--input` | Design image directory | `./screenshots` | | `--ui` | UI library: `vant`, `element-plus`, or `antd-vue` | `vant` | | `--output` | Output directory | `./src` | | `--config` | Config file path | `./.ui-to-vue.config.json` | ## API Key Handling The converter can read DashScope credentials from a config file or from the environment. Prefer an environment variable in repositories: ```bash export DASHSCOPE_API_KEY=your_key ``` If a local config file is required, keep it out of version control: ```json { "apiKey": "your_dashscope_key", "input": "./designs", "ui": "vant", "output": "./src" } ``` ```gitignore .ui-to-vue.config.json ``` ## Security and Privacy - Treat design screenshots as source material that may be sent to an external model API. - Do not run this flow on private customer designs without permission. - Pin the converter version in repeatable workflows instead of using `@latest`. - Review generated Vue code before committing it. - Do not commit `.ui-to-vue.config.json`, API keys, generated secrets, or customer screenshots. ## Output Review Checklist - [ ] Page components were generated under `views/` or the chosen output directory. - [ ] Repeated UI regions were extracted into `components/` only when reuse is clear. - [ ] Router output is compatible with the target project's router style. - [ ] Generated components use the requested UI library consistently. - [ ] Generated CSS units match the design baseline. - [ ] The code passes the project's formatter, linter, type checker, and build. - [ ] Placeholder copy, mock data, and generated assets were reviewed before commit. ## Troubleshooting | Issue | Check | | --- | --- | | `401` or authentication error | Confirm `DASHSCOPE_API_KEY` is set in the shell running the command. | | `command not found: ui-to-vue` | Use the `npx ui-to-vue-converter@1.0.2` form or install the package globally. | | Cut images are ignored | Confirm the asset directory name is supported and nested under the matching page or module. | | Components ignore the requested UI library | Re-run with an explicit `--ui` value and inspect the generated imports. | | Generated layout dimensions look wrong | Confirm the screenshot export width matches the target library baseline. | ## References - npm package: `ui-to-vue-converter`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: ui-to-vue, user, has, screenshots, design, exports।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ui-to-vue`
- `user`
- `has`
- `screenshots`
- `design`
- `exports`
- `need`
- `batch`
- `conversion`
- `vue`
- `components`
- `especially`
- `vant`
- `element`

### Invocation

```bash
nexus ask "<task>" --role ui-to-vue
nexus prompt --role ui-to-vue
nexus team role ui-to-vue
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ui-to-vue` | shapes design decisions in skills | audit log or reproducible transcript |
| `user` | shapes design decisions in skills | test report and reviewer sign-off |
| `has` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `screenshots` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `design` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `exports` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `need` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `batch` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ui-to-vue, user, has surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | verified both in CI and on a realistic sample |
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
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ui-to-vue` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ui-to-vue. Review the current state of ui-to-vue and list the top three risks ordered by task success.

Act as ui-to-vue. Produce a reversible plan to improve user with explicit verification commands and a rollback path.

Act as ui-to-vue. Explain to a newcomer in Bangla and English why has matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ui-to-vue without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ui-to-vue"
nexus vault bundle "ui-to-vue"
nexus routelearn record --task "..." --predicted general --actual ui-to-vue
nexus timeline add --role ui-to-vue --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ui-to-vue` | design constraint | `ui-to-vue` |
| `user` | measurement surface | `ui-to-vue` |
| `has` | core concept to verify | `ui-to-vue` |
| `screenshots` | measurement surface | `ui-to-vue` |
| `design` | design constraint | `ui-to-vue` |
| `exports` | operational boundary | `ui-to-vue` |
| `need` | review criterion | `ui-to-vue` |
| `batch` | core concept to verify | `ui-to-vue` |

### Search this handbook with the local vault

```bash
nexus vault search "ui-to-vue" --prefix playbooks/roles
nexus vault bundle "ui-to-vue ui-to-vue"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
