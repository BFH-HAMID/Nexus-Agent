# accessibility

> Role ID: `accessibility-ecc` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Design, implement, and audit accessible UI to WCAG 2.2 Level AA across Web, iOS, and Android — semantic ARIA roles and labels, accessibility traits and hints, focus management, contrast, target size, and screen-reader support. Use when building or auditing UI for accessibility compliance, keyboard navigation, or screen-reader support. # Accessibility (WCAG 2.2) This skill ensures that digital interfaces are Perceivable, Operable, Understandable, and Robust (POUR) for all users, including those using screen readers, switch controls, or keyboard navigation. It focuses on the technical implementation of WCAG 2.2 success criteria. ## When to Use - Defining UI component specifications for Web, iOS, or Android. - Auditing existing code for accessibility barriers or compliance gaps. - Implementing new WCAG 2.2 standards like Target Size (Minimum) and Focus Appearance. - Mapping high-level design requirements to technical attributes (ARIA roles, traits, hints). ## Core Concepts - **POUR Principles**: The foundation of WCAG (Perceivable, Operable, Understandable, Robust). - **Semantic Mapping**: Using native elements over generic containers to provide built-in accessibility. - **Accessibility Tree**: The representation of the UI that assistive technologies actually "read." - **Focus Management**: Controlling the order and visibility of the keyboard/screen reader cursor. - **Labeling & Hints**: Providing context through `aria-label`, `accessibilityLabel`, and `contentDescription`. ## How It Works ### Step 1: Identify the Component Role Determine the functional purpose (e.g., Is this a button, a link, or a tab?). Use the most semantic native element available before resorting to custom roles. ### Step 2: Define Perceivable Attributes - Ensure text contrast meets **4.5:1** (normal) or **3:1** (large/UI). - Add text alternatives for non-text content (images, icons). - Implement responsive reflow (up to 400% zoom without loss of function). ### Step 3: Implement Operable Controls - Ensure a minimum **24x24 CSS pixel** target size (WCAG 2.2 SC 2.5.8). - Verify all interactive elements are reachable via keyboard and have a visible focus indicator (SC 2.4.11). - Provide single-pointer alternatives for dragging movements. ### Step 4: Ensure Understandable Logic - Use consistent navigation patterns. - Provide descriptive error messages and suggestions for correction (SC 3.3.3). - Implement "Redundant Entry" (SC 3.3.7) to prevent asking for the same data twice. ### Step 5: Verify Robust Compatibility - Use correct `Name, Role, Value` patterns. - Implement `aria-live` or live regions for dynamic status updates. ## Accessibility Architecture Diagram ```mermaid flowchart TD UI["UI Component"] --> Platform{Platform?} Platform -->|Web| ARIA["WAI-ARIA + HTML5"] Platform -->|iOS| SwiftUI["Accessibility Traits + Labels"] Platform -->|Android| Compose["Semantics + ContentDesc"] ARIA --> AT["Assistive Technology (Screen Readers, Switches)"] SwiftUI --> AT Compose --> AT ``` ## Cross-Platform Mapping | Feature | Web (HTML/ARIA) | iOS (SwiftUI) | Android (Compose) | | :----------------- | :----------------------- | :----------------------------------- | :---------------------------------------------------------- | | **Primary Label** | `aria-label` / `<label>` | `.accessibilityLabel()` | `contentDescription` | | **Secondary Hint** | `aria-describedby` | `.accessibilityHint()` | `Modifier.semantics { stateDescription = ... }` | | **Action Role** | `role="button"` | `.accessibilityAddTraits(.isButton)` | `Modifier.semantics { role = Role.Button }` | | **Live Updates** | `aria-live="polite"` | `.accessibilityLiveRegion(.polite)` | `Modifier.semantics { liveRegion = LiveRegionMode.Polite }` | ## Examples ### Web: Accessible Search ```html <form role="search"> <label for="search-input" class="sr-only">Search products</label> <input type="search" id="search-input" placeholder="Search..." /> <button type="submit" aria-label="Submit Search"> <svg aria-hidden="true">...</svg> </button> </form> ``` ### iOS: Accessible Action Button ```swift Button(action: deleteItem) { Image(systemName: "trash") } .accessibilityLabel("Delete item") .accessibilityHint("Permanently removes this item from your list") .accessibilityAddTraits(.isButton) ``` ### Android: Accessible Toggle ```kotlin Switch( checked = isEnabled, onCheckedChange = { onToggle() }, modifier = Modifier.semantics { contentDescription = "Enable notifications" } ) ``` ## Anti-Patterns to Avoid - **Div-Buttons**: Using a `<div>` or `<span>` for a click event without adding a role and keyboard support. - **Color-Only Meaning**: Indicating an error or status _only_ with a color change (e.g., turning a border red). - **Uncontained Modal Focus**: Modals that don't trap focus, allowing keyboard users to navigate background content while the modal is open. Focus must be contained _and_ escapable via the `Escape` key or an explicit close button (WCAG SC 2.1.2). - **Redundant Alt Text**: Using "Image of..." or "Picture of..." in alt text (screen readers already announce the role "Image"). ## Best Practices Checklist - [ ] Interactive elements meet the **24x24px** (Web) or **44x44pt** (Native) target size. - [ ] Focus indicators are clearly visible and high-contrast. - [ ] Modals **contain focus** while open, and release it cleanly on close (`Escape` key or close button). - [ ] Dropdowns and menus restore focus to the trigger element on close. - [ ] Forms provide text-based error suggestions. - [ ] All icon-only buttons have a descriptive text label. - [ ] Content reflows properly when text is scaled. ## References - [WCAG 2.2 Guidelines](https://www.w3.org/TR/WCAG22/) [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: 2.2, screen-reader, accessibility, design, implement, audit।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `2.2`
- `screen-reader`
- `accessibility`
- `design`
- `implement`
- `audit`
- `accessible`
- `wcag`
- `level`
- `across`
- `web`
- `ios`
- `android`
- `semantic`

Accepted aliases:

- `accessibility`

### Invocation

```bash
nexus ask "<task>" --role accessibility-ecc
nexus prompt --role accessibility-ecc
nexus team role accessibility-ecc
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `2.2` | must be verified before promotion to production | documented decision record |
| `screen-reader` | must be verified before promotion to production | test report and reviewer sign-off |
| `accessibility` | directly affects reliability and user-visible behaviour | documented decision record |
| `design` | shapes design decisions in skills | configuration diff and validation output |
| `implement` | must be verified before promotion to production | audit log or reproducible transcript |
| `audit` | must be verified before promotion to production | test report and reviewer sign-off |
| `accessible` | must be verified before promotion to production | test report and reviewer sign-off |
| `wcag` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected 2.2, screen-reader, accessibility surface and its owners.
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

Escalate when an irreversible action is requested without approval.
Primary teams: qa-testing-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role accessibility-ecc` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as accessibility-ecc. Review the current state of 2.2 and list the top three risks ordered by task success.

Act as accessibility-ecc. Produce a reversible plan to improve screen-reader with explicit verification commands and a rollback path.

Act as accessibility-ecc. Explain to a newcomer in Bangla and English why accessibility matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising 2.2 without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "accessibility-ecc"
nexus vault bundle "accessibility"
nexus routelearn record --task "..." --predicted general --actual accessibility-ecc
nexus timeline add --role accessibility-ecc --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `2.2` | review criterion | `accessibility-ecc` |
| `screen-reader` | review criterion | `accessibility-ecc` |
| `accessibility` | operational boundary | `accessibility-ecc` |
| `design` | measurement surface | `accessibility-ecc` |
| `implement` | measurement surface | `accessibility-ecc` |
| `audit` | operational boundary | `accessibility-ecc` |
| `accessible` | core concept to verify | `accessibility-ecc` |
| `wcag` | design constraint | `accessibility-ecc` |

### Search this handbook with the local vault

```bash
nexus vault search "accessibility" --prefix playbooks/roles
nexus vault bundle "2.2 2.2"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
