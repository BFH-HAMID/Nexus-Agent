# healthcare-emr-patterns

> Role ID: `healthcare-emr-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

EMR/EHR development patterns for healthcare applications. Clinical safety, encounter workflows, prescription generation, clinical decision support integration, and accessibility-first UI for medical data entry. Use when building EMR or EHR features such as encounter workflows, prescription generation, or clinical data entry UI. # Healthcare EMR Development Patterns Patterns for building Electronic Medical Record (EMR) and Electronic Health Record (EHR) systems. Prioritizes patient safety, clinical accuracy, and practitioner efficiency. ## When to Use - Building patient encounter workflows (complaint, exam, diagnosis, prescription) - Implementing clinical note-taking (structured + free text + voice-to-text) - Designing prescription/medication modules with drug interaction checking - Integrating Clinical Decision Support Systems (CDSS) - Building lab result displays with reference range highlighting - Implementing audit trails for clinical data - Designing healthcare-accessible UIs for clinical data entry ## How It Works ### Patient Safety First Every design decision must be evaluated against: "Could this harm a patient?" - Drug interactions MUST alert, not silently pass - Abnormal lab values MUST be visually flagged - Critical vitals MUST trigger escalation workflows - No clinical data modification without audit trail ### Single-Page Encounter Flow Clinical encounters should flow vertically on a single page — no tab switching: ``` Patient Header (sticky — always visible) ├── Demographics, allergies, active medications │ Encounter Flow (vertical scroll) ├── 1. Chief Complaint (structured templates + free text) ├── 2. History of Present Illness ├── 3. Physical Examination (system-wise) ├── 4. Vitals (auto-trigger clinical scoring) ├── 5. Diagnosis (ICD-10/SNOMED search) ├── 6. Medications (drug DB + interaction check) ├── 7. Investigations (lab/radiology orders) ├── 8. Plan & Follow-up └── 9. Sign / Lock / Print ``` ### Smart Template System ```typescript interface ClinicalTemplate { id: string; name: string; // e.g., "Chest Pain" chips: string[]; // clickable symptom chips requiredFields: string[]; // mandatory data points redFlags: string[]; // triggers non-dismissable alert icdSuggestions: string[]; // pre-mapped diagnosis codes } ``` Red flags in any template must trigger a visible, non-dismissable alert — NOT a toast notification. ### Medication Safety Pattern ``` User selects drug → Check current medications for interactions → Check encounter medications for interactions → Check patient allergies → Validate dose against weight/age/renal function → If CRITICAL interaction: BLOCK prescribing entirely → Clinician must document override reason to proceed past a block → If MAJOR interaction: display warning, require acknowledgment → Log all alerts and override reasons in audit trail ``` Critical interactions **block prescribing by default**. The clinician must explicitly override with a documented reason stored in the audit trail. The system never silently allows a critical interaction. ### Locked Encounter Pattern Once a clinical encounter is signed: - No edits allowed — only an addendum (a separate linked record) - Both original and addendum appear in the patient timeline - Audit trail captures who signed, when, and any addendum records ### UI Patterns for Clinical Data **Vitals Display:** Current values with normal range highlighting (green/yellow/red), trend arrows vs previous, clinical scoring auto-calculated (NEWS2, qSOFA), escalation guidance inline. **Lab Results Display:** Normal range highlighting, previous value comparison, critical values with non-dismissable alert, collection/analysis timestamps, pending orders with expected turnaround. **Prescription PDF:** One-click generation with patient demographics, allergies, diagnosis, drug details (generic + brand, dose, route, frequency, duration), clinician signature block. ### Accessibility for Healthcare Healthcare UIs have stricter requirements than typical web apps: - 4.5:1 minimum contrast (WCAG AA) — clinicians work in varied lighting - Large touch targets (44x44px minimum) — for gloved/rushed interaction - Keyboard navigation — for power users entering data rapidly - No color-only indicators — always pair color with text/icon (colorblind clinicians) - Screen reader labels on all form fields - No auto-dismissing toasts for clinical alerts — clinician must actively acknowledge ### Anti-Patterns - Storing clinical data in browser localStorage - Silent failures in drug interaction checking - Dismissable toasts for critical clinical alerts - Tab-based encounter UIs that fragment the clinical workflow - Allowing edits to signed/locked encounters - Displaying clinical data without audit trail - Using `any` type for clinical data structures ## Examples ### Example 1: Patient Encounter Flow ``` Doctor opens encounter for Patient #4521 → Sticky header shows: "Rajesh M, 58M, Allergies: Penicillin, Active Meds: Metformin 500mg" → Chief Complaint: selects "Chest Pain" template → Clicks chips: "substernal", "radiating to left arm", "crushing" → Red flag "crushing substernal chest pain" triggers non-dismissable alert → Examination: CVS system — "S1 S2 normal, no murmur" → Vitals: HR 110, BP 90/60, SpO2 94% → NEWS2 auto-calculates: score 8, risk HIGH, escalation alert shown → Diagnosis: searches "ACS" → selects ICD-10 I21.9 → Medications: selects Aspirin 300mg → CDSS checks against Metformin: no interaction → Signs encounter → locked, addendum-only from this point ``` ### Example 2: Medication Safety Workflow ``` Doctor prescribes Warfarin for Patient #4521 → CDSS detects: Warfarin + Aspirin = CRITICAL interaction → UI: red non-dismissable modal blocks prescribing → Doctor clicks "Override with reason" → Types: "Benefits outweigh risks — monitored INR protocol" → Override reason + alert stored in audit trail [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: healthcare-emr-patterns, accessibility-first, emr, ehr, development, patterns।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: healthcare-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `healthcare-emr-patterns`
- `accessibility-first`
- `emr`
- `ehr`
- `development`
- `patterns`
- `healthcare`
- `applications`
- `clinical`
- `safety`
- `encounter`
- `workflows`
- `prescription`
- `generation`

### Invocation

```bash
nexus ask "<task>" --role healthcare-emr-patterns
nexus prompt --role healthcare-emr-patterns
nexus team role healthcare-emr-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `healthcare-emr-patterns` | must be verified before promotion to production | audit log or reproducible transcript |
| `accessibility-first` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `emr` | directly affects reliability and user-visible behaviour | documented decision record |
| `ehr` | a common source of silent regressions when changed | configuration diff and validation output |
| `development` | must be verified before promotion to production | test report and reviewer sign-off |
| `patterns` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `healthcare` | shapes design decisions in skills | audit log or reproducible transcript |
| `applications` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected healthcare-emr-patterns, accessibility-first, emr surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: healthcare-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role healthcare-emr-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as healthcare-emr-patterns. Review the current state of healthcare-emr-patterns and list the top three risks ordered by task success.

Act as healthcare-emr-patterns. Produce a reversible plan to improve accessibility-first with explicit verification commands and a rollback path.

Act as healthcare-emr-patterns. Explain to a newcomer in Bangla and English why emr matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising healthcare-emr-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "healthcare-emr-patterns"
nexus vault bundle "healthcare-emr-patterns"
nexus routelearn record --task "..." --predicted general --actual healthcare-emr-patterns
nexus timeline add --role healthcare-emr-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `healthcare-emr-patterns` | design constraint | `healthcare-emr-patterns` |
| `accessibility-first` | review criterion | `healthcare-emr-patterns` |
| `emr` | review criterion | `healthcare-emr-patterns` |
| `ehr` | operational boundary | `healthcare-emr-patterns` |
| `development` | core concept to verify | `healthcare-emr-patterns` |
| `patterns` | measurement surface | `healthcare-emr-patterns` |
| `healthcare` | operational boundary | `healthcare-emr-patterns` |
| `applications` | measurement surface | `healthcare-emr-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "healthcare-emr-patterns" --prefix playbooks/roles
nexus vault bundle "healthcare-emr-patterns healthcare-emr-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
