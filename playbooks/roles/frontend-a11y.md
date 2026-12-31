# frontend-a11y

> Role ID: `frontend-a11y` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Accessibility patterns for React and Next.js — semantic HTML, ARIA attributes, form labeling, keyboard navigation, focus management, and screen reader support. Use when building or reviewing forms, modals, dropdowns, tooltips, or tabs, fixing a11y lint or code-review findings, or wiring up keyboard navigation and focus management. # Frontend Accessibility Patterns Practical accessibility patterns for React and Next.js. Covers the issues most commonly flagged in code review: missing form labels, incorrect ARIA usage, non-semantic interactive elements, and broken keyboard navigation. ## When to Activate - Building or reviewing form components (`<input>`, `<select>`, `<textarea>`) - Creating interactive elements (modals, dropdowns, tooltips, tabs) - Using `<div>` or `<span>` with `onClick` - Adding `aria-*` attributes to any element - Implementing keyboard navigation or focus management - Receiving accessibility feedback from code review tools (CodeRabbit, ESLint a11y) - Building components that must support screen readers ## Form Accessibility Missing `htmlFor` / `id` pairing and disconnected error messages are the most common issues flagged in code review. ### Label Connection ```tsx // BAD: label has no connection to input — screen readers cannot associate them <label>Email</label> <input type="email" /> // GOOD: htmlFor matches input id <label htmlFor="email">Email</label> <input id="email" type="email" /> ``` ### Required Fields ```tsx // BAD: visual-only asterisk conveys nothing to screen readers <label htmlFor="email">Email *</label> <input id="email" type="email" /> // GOOD: required enables native browser validation; aria-required signals it to screen readers <label htmlFor="email"> Email <span aria-hidden="true">*</span> </label> <input id="email" type="email" required aria-required="true" /> ``` ### Error Messages ```tsx // BAD: error text exists visually but is not linked to the input <input id="email" type="email" /> <span className="error">Invalid email address</span> // GOOD: aria-describedby connects input to its error message // aria-invalid signals the invalid state to screen readers <input id="email" type="email" aria-describedby="email-error" aria-invalid={!!error} /> {error && ( <span id="email-error" role="alert"> {error} </span> )} ``` ### Complete Accessible Form ```tsx interface LoginFormProps { onSubmit: (email: string, password: string) => void; } export function LoginForm({ onSubmit }: LoginFormProps) { const [email, setEmail] = useState(''); const [password, setPassword] = useState(''); const [errors, setErrors] = useState<{ email?: string; password?: string }>({}); const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); const newErrors: typeof errors = {}; if (!email) newErrors.email = 'Email is required'; if (!password) newErrors.password = 'Password is required'; if (Object.keys(newErrors).length) { setErrors(newErrors); return; } onSubmit(email, password); }; return ( <form onSubmit={handleSubmit} noValidate> <div> <label htmlFor="email"> Email <span aria-hidden="true">*</span> </label> <input id="email" type="email" value={email} onChange={e => setEmail(e.target.value)} aria-required="true" aria-describedby={errors.email ? 'email-error' : undefined} aria-invalid={!!errors.email} autoComplete="email" /> {errors.email && ( <span id="email-error" role="alert"> {errors.email} </span> )} </div> <div> <label htmlFor="password"> Password <span aria-hidden="true">*</span> </label> <input id="password" type="password" value={password} onChange={e => setPassword(e.target.value)} aria-required="true" aria-describedby={errors.password ? 'password-error' : undefined} aria-invalid={!!errors.password} autoComplete="current-password" /> {errors.password && ( <span id="password-error" role="alert"> {errors.password} </span> )} </div> <button type="submit">Log in</button> </form> ); } ``` ## Semantic HTML Use the element that matches the intent. Screen readers and keyboard users depend on native semantics. ```tsx // BAD: div has no role, no keyboard support, no accessible name <div onClick={handleClick}>Submit</div> // GOOD: button is focusable, activates on Enter/Space, announces as "button" <button type="button" onClick={handleClick}>Submit</button> ``` ```tsx // BAD: non-semantic navigation <div onClick={() => navigate('/home')}>Home</div> // GOOD: anchor supports right-click, middle-click, and keyboard navigation <a href="/home">Home</a> ``` ```tsx // BAD: heading hierarchy skipped (h1 to h4) <h1>Dashboard</h1> <h4>Recent Activity</h4> // GOOD: sequential heading levels <h1>Dashboard</h1> <h2>Recent Activity</h2> ``` ## ARIA Attributes Use ARIA only when native HTML semantics are insufficient. Wrong ARIA is worse than no ARIA. ### aria-label vs aria-labelledby ```tsx // aria-label: inline string label — use when no visible label text exists <button aria-label="Close modal"> <XIcon /> </button> // aria-labelledby: references another element's text — use when a visible label exists <section aria-labelledby="section-title"> <h2 id="section-title">Recent Orders</h2> {/* content */} </section> ``` ### aria-describedby ```tsx // Provides supplementary description beyond the label <button aria-describedby="delete-warning" onClick={handleDelete} > Delete account </button> <p id="delete-warning">This action cannot be undone.</p> ``` ### aria-live for Dynamic Content ```tsx // Use aria-live to announce content that updates without a page reload [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: frontend-a11y, next.js, code-review, accessibility, patterns, react।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `frontend-a11y`
- `next.js`
- `code-review`
- `accessibility`
- `patterns`
- `react`
- `semantic`
- `html`
- `aria`
- `attributes`
- `form`
- `labeling`
- `keyboard`
- `navigation`

### Invocation

```bash
nexus ask "<task>" --role frontend-a11y
nexus prompt --role frontend-a11y
nexus team role frontend-a11y
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `frontend-a11y` | a common source of silent regressions when changed | documented decision record |
| `next.js` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `code-review` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `accessibility` | shapes design decisions in skills | audit log or reproducible transcript |
| `patterns` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `react` | must be verified before promotion to production | test report and reviewer sign-off |
| `semantic` | must be verified before promotion to production | documented decision record |
| `html` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected frontend-a11y, next.js, code-review surface and its owners.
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
Primary teams: qa-testing-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role frontend-a11y` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as frontend-a11y. Review the current state of frontend-a11y and list the top three risks ordered by task success.

Act as frontend-a11y. Produce a reversible plan to improve next.js with explicit verification commands and a rollback path.

Act as frontend-a11y. Explain to a newcomer in Bangla and English why code-review matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising frontend-a11y without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "frontend-a11y"
nexus vault bundle "frontend-a11y"
nexus routelearn record --task "..." --predicted general --actual frontend-a11y
nexus timeline add --role frontend-a11y --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `frontend-a11y` | design constraint | `frontend-a11y` |
| `next.js` | operational boundary | `frontend-a11y` |
| `code-review` | measurement surface | `frontend-a11y` |
| `accessibility` | core concept to verify | `frontend-a11y` |
| `patterns` | core concept to verify | `frontend-a11y` |
| `react` | operational boundary | `frontend-a11y` |
| `semantic` | review criterion | `frontend-a11y` |
| `html` | measurement surface | `frontend-a11y` |

### Search this handbook with the local vault

```bash
nexus vault search "frontend-a11y" --prefix playbooks/roles
nexus vault bundle "frontend-a11y frontend-a11y"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
