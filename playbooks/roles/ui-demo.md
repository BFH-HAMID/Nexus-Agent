# ui-demo

> Role ID: `ui-demo` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Record polished UI demo videos using Playwright. Use when the user asks to create a demo, walkthrough, screen recording, or tutorial video of a web application. Produces WebM videos with visible cursor, natural pacing, and professional feel. # UI Demo Video Recorder Record polished demo videos of web applications using Playwright's video recording with an injected cursor overlay, natural pacing, and storytelling flow. ## When to Use - User asks for a "demo video", "screen recording", "walkthrough", or "tutorial" - User wants to showcase a feature or workflow visually - User needs a video for documentation, onboarding, or stakeholder presentation ## Three-Phase Process Every demo goes through three phases: **Discover -> Rehearse -> Record**. Never skip straight to recording. --- ## Phase 1: Discover Before writing any script, explore the target pages to understand what is actually there. ### Why You cannot script what you have not seen. Fields may be `<input>` not `<textarea>`, dropdowns may be custom components not `<select>`, and comment boxes may support `@mentions` or `#tags`. Assumptions break recordings silently. ### How Navigate to each page in the flow and dump its interactive elements: ```javascript // Run this for each page in the flow BEFORE writing the demo script const fields = await page.evaluate(() => { const els = []; document.querySelectorAll('input, select, textarea, button, [contenteditable]').forEach(el => { if (el.offsetParent !== null) { els.push({ tag: el.tagName, type: el.type || '', name: el.name || '', placeholder: el.placeholder || '', text: el.textContent?.trim().substring(0, 40) || '', contentEditable: el.contentEditable === 'true', role: el.getAttribute('role') || '', }); } }); return els; }); console.log(JSON.stringify(fields, null, 2)); ``` ### What to look for - **Form fields**: Are they `<select>`, `<input>`, custom dropdowns, or comboboxes? - **Select options**: Dump option values AND text. Placeholders often have `value="0"` or `value=""` which looks non-empty. Use `Array.from(el.options).map(o => ({ value: o.value, text: o.text }))`. Skip options where text includes "Select" or value is `"0"`. - **Rich text**: Does the comment box support `@mentions`, `#tags`, markdown, or emoji? Check placeholder text. - **Required fields**: Which fields block form submission? Check `required`, `*` in labels, and try submitting empty to see validation errors. - **Dynamic content**: Do fields appear after other fields are filled? - **Button labels**: Exact text such as `"Submit"`, `"Submit Request"`, or `"Send"`. - **Table column headers**: For table-driven modals, map each `input[type="number"]` to its column header instead of assuming all numeric inputs mean the same thing. ### Output A field map for each page, used to write correct selectors in the script. Example: ```text /purchase-requests/new: - Budget Code: <select> (first select on page, 4 options) - Desired Delivery: <input type="date"> - Context: <textarea> (not input) - BOM table: inline-editable cells with span.cursor-pointer -> input pattern - Submit: <button> text="Submit" /purchase-requests/N (detail): - Comment: <input placeholder="Type a message..."> supports @user and #PR tags - Send: <button> text="Send" (disabled until input has content) ``` --- ## Phase 2: Rehearse Run through all steps without recording. Verify every selector resolves. ### Why Silent selector failures are the main reason demo recordings break. Rehearsal catches them before you waste a recording. ### How Use `ensureVisible`, a wrapper that logs and fails loudly: ```javascript async function ensureVisible(page, locator, label) { const el = typeof locator === 'string' ? page.locator(locator).first() : locator; const visible = await el.isVisible().catch(() => false); if (!visible) { const msg = `REHEARSAL FAIL: "${label}" not found - selector: ${typeof locator === 'string' ? locator : '(locator object)'}`; console.error(msg); const found = await page.evaluate(() => { return Array.from(document.querySelectorAll('button, input, select, textarea, a')) .filter(el => el.offsetParent !== null) .map(el => `${el.tagName}[${el.type || ''}] "${el.textContent?.trim().substring(0, 30)}"`) .join('\n '); }); console.error(' Visible elements:\n ' + found); return false; } console.log(`REHEARSAL OK: "${label}"`); return true; } ``` ### Rehearsal script structure ```javascript const steps = [ { label: 'Login email field', selector: '#email' }, { label: 'Login submit', selector: 'button[type="submit"]' }, { label: 'New Request button', selector: 'button:has-text("New Request")' }, { label: 'Budget Code select', selector: 'select' }, { label: 'Delivery date', selector: 'input[type="date"]:visible' }, { label: 'Description field', selector: 'textarea:visible' }, { label: 'Add Item button', selector: 'button:has-text("Add Item")' }, { label: 'Submit button', selector: 'button:has-text("Submit")' }, ]; let allOk = true; for (const step of steps) { if (!await ensureVisible(page, step.selector, step.label)) { allOk = false; } } if (!allOk) { console.error('REHEARSAL FAILED - fix selectors before recording'); process.exit(1); } console.log('REHEARSAL PASSED - all selectors verified'); ``` ### When rehearsal fails 1. Read the visible-element dump. 2. Find the correct selector. 3. Update the script. 4. Re-run rehearsal. 5. Only proceed when every selector passes. --- ## Phase 3: Record Only after discovery and rehearsal pass should you create the recording. ### Recording Principles #### 1. Storytelling Flow Plan the video as a story. Follow user-specified order, or use this default: - **Entry**: Login or navigate to the starting point - **Context**: Pan the surroundings so viewers orient themselves [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: ui-demo, record, polished, demo, videos, playwright।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: video-media-production-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ui-demo`
- `record`
- `polished`
- `demo`
- `videos`
- `playwright`
- `user`
- `asks`
- `walkthrough`
- `screen`
- `recording`
- `tutorial`
- `video`
- `web`

### Invocation

```bash
nexus ask "<task>" --role ui-demo
nexus prompt --role ui-demo
nexus team role ui-demo
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ui-demo` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `record` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `polished` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `demo` | shapes design decisions in skills | audit log or reproducible transcript |
| `videos` | provides a measurable signal for acceptance criteria | documented decision record |
| `playwright` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `user` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `asks` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ui-demo, record, polished surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | measured on a reproducible workload |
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

Escalate when an assumption fails verification twice.
Primary teams: video-media-production-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ui-demo` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ui-demo. Review the current state of ui-demo and list the top three risks ordered by task success.

Act as ui-demo. Produce a reversible plan to improve record with explicit verification commands and a rollback path.

Act as ui-demo. Explain to a newcomer in Bangla and English why polished matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ui-demo without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ui-demo"
nexus vault bundle "ui-demo"
nexus routelearn record --task "..." --predicted general --actual ui-demo
nexus timeline add --role ui-demo --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ui-demo` | design constraint | `ui-demo` |
| `record` | operational boundary | `ui-demo` |
| `polished` | measurement surface | `ui-demo` |
| `demo` | design constraint | `ui-demo` |
| `videos` | review criterion | `ui-demo` |
| `playwright` | measurement surface | `ui-demo` |
| `user` | measurement surface | `ui-demo` |
| `asks` | review criterion | `ui-demo` |

### Search this handbook with the local vault

```bash
nexus vault search "ui-demo" --prefix playbooks/roles
nexus vault bundle "ui-demo ui-demo"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
