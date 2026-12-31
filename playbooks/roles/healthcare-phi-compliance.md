# healthcare-phi-compliance

> Role ID: `healthcare-phi-compliance` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Protected Health Information (PHI) and PII compliance patterns for healthcare applications: data classification, row-level access control, tamper-proof audit trails, schema tagging, and common leak vectors such as logs, URLs, and browser storage. Use when code touches patient or clinician data, when implementing HIPAA or GDPR access controls, or when auditing a healthcare system for data exposure. # Healthcare PHI/PII Compliance Patterns Patterns for protecting patient data, clinician data, and financial data in healthcare applications. Applicable to HIPAA (US), DISHA (India), GDPR (EU), and general healthcare data protection. ## When to Use - Building any feature that touches patient records - Implementing access control or authentication for clinical systems - Designing database schemas for healthcare data - Building APIs that return patient or clinician data - Implementing audit trails or logging - Reviewing code for data exposure vulnerabilities - Setting up Row-Level Security (RLS) for multi-tenant healthcare systems ## How It Works Healthcare data protection operates on three layers: **classification** (what is sensitive), **access control** (who can see it), and **audit** (who did see it). ### Data Classification **PHI (Protected Health Information)** — any data that can identify a patient AND relates to their health: patient name, date of birth, address, phone, email, national ID numbers (SSN, Aadhaar, NHS number), medical record numbers, diagnoses, medications, lab results, imaging, insurance policy and claim details, appointment and admission records, or any combination of the above. **PII (Non-patient-sensitive data)** in healthcare systems: clinician/staff personal details, doctor fee structures and payout amounts, employee salary and bank details, vendor payment information. ### Access Control: Row-Level Security ```sql ALTER TABLE patients ENABLE ROW LEVEL SECURITY; -- Scope access by facility CREATE POLICY "staff_read_own_facility" ON patients FOR SELECT TO authenticated USING (facility_id IN ( SELECT facility_id FROM staff_assignments WHERE user_id = auth.uid() AND role IN ('doctor','nurse','lab_tech','admin') )); -- Audit log: insert-only (tamper-proof) CREATE POLICY "audit_insert_only" ON audit_log FOR INSERT TO authenticated WITH CHECK (user_id = auth.uid()); CREATE POLICY "audit_no_modify" ON audit_log FOR UPDATE USING (false); CREATE POLICY "audit_no_delete" ON audit_log FOR DELETE USING (false); ``` ### Audit Trail Every PHI access or modification must be logged: ```typescript interface AuditEntry { timestamp: string; user_id: string; patient_id: string; action: 'create' | 'read' | 'update' | 'delete' | 'print' | 'export'; resource_type: string; resource_id: string; changes?: { before: object; after: object }; ip_address: string; session_id: string; } ``` ### Common Leak Vectors **Error messages:** Never include patient-identifying data in error messages thrown to the client. Log details server-side only. **Console output:** Never log full patient objects. Use opaque internal record IDs (UUIDs) — not medical record numbers, national IDs, or names. **URL parameters:** Never put patient-identifying data in query strings or path segments that could appear in logs or browser history. Use opaque UUIDs only. **Browser storage:** Never store PHI in localStorage or sessionStorage. Keep PHI in memory only, fetch on demand. **Service role keys:** Never use the service_role key in client-side code. Always use the anon/publishable key and let RLS enforce access. **Logs and monitoring:** Never log full patient records. Use opaque record IDs only (not medical record numbers). Sanitize stack traces before sending to error tracking services. ### Database Schema Tagging Mark PHI/PII columns at the schema level: ```sql COMMENT ON COLUMN patients.name IS 'PHI: patient_name'; COMMENT ON COLUMN patients.dob IS 'PHI: date_of_birth'; COMMENT ON COLUMN patients.aadhaar IS 'PHI: national_id'; COMMENT ON COLUMN doctor_payouts.amount IS 'PII: financial'; ``` ### Deployment Checklist Before every deployment: - No PHI in error messages or stack traces - No PHI in console.log/console.error - No PHI in URL parameters - No PHI in browser storage - No service_role key in client code - RLS enabled on all PHI/PII tables - Audit trail for all data modifications - Session timeout configured - API authentication on all PHI endpoints - Cross-facility data isolation verified ## Examples ### Example 1: Safe vs Unsafe Error Handling ```typescript // BAD — leaks PHI in error throw new Error(`Patient ${patient.name} not found in ${patient.facility}`); // GOOD — generic error, details logged server-side with opaque IDs only logger.error('Patient lookup failed', { recordId: patient.id, facilityId }); throw new Error('Record not found'); ``` ### Example 2: RLS Policy for Multi-Facility Isolation ```sql -- Doctor at Facility A cannot see Facility B patients CREATE POLICY "facility_isolation" ON patients FOR SELECT TO authenticated USING (facility_id IN ( SELECT facility_id FROM staff_assignments WHERE user_id = auth.uid() )); -- Test: login as doctor-facility-a, query facility-b patients -- Expected: 0 rows returned ``` ### Example 3: Safe Logging ```typescript // BAD — logs identifiable patient data console.log('Processing patient:', patient); // GOOD — logs only opaque internal record ID console.log('Processing record:', patient.id); // Note: even patient.id should be an opaque UUID, not a medical record number ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: healthcare-phi-compliance, row-level, tamper-proof, protected, health, information।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: legal-compliance-team, healthcare-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `healthcare-phi-compliance`
- `row-level`
- `tamper-proof`
- `protected`
- `health`
- `information`
- `phi`
- `pii`
- `compliance`
- `patterns`
- `healthcare`
- `applications`
- `data`
- `classification`

### Invocation

```bash
nexus ask "<task>" --role healthcare-phi-compliance
nexus prompt --role healthcare-phi-compliance
nexus team role healthcare-phi-compliance
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `healthcare-phi-compliance` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `row-level` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `tamper-proof` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `protected` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `health` | provides a measurable signal for acceptance criteria | documented decision record |
| `information` | shapes design decisions in skills | audit log or reproducible transcript |
| `phi` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `pii` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected healthcare-phi-compliance, row-level, tamper-proof surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | within the team's error budget and SLO |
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

Escalate when an irreversible action is requested without approval.
Primary teams: legal-compliance-team, healthcare-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role healthcare-phi-compliance` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as healthcare-phi-compliance. Review the current state of healthcare-phi-compliance and list the top three risks ordered by task success.

Act as healthcare-phi-compliance. Produce a reversible plan to improve row-level with explicit verification commands and a rollback path.

Act as healthcare-phi-compliance. Explain to a newcomer in Bangla and English why tamper-proof matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising healthcare-phi-compliance without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "healthcare-phi-compliance"
nexus vault bundle "healthcare-phi-compliance"
nexus routelearn record --task "..." --predicted general --actual healthcare-phi-compliance
nexus timeline add --role healthcare-phi-compliance --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `healthcare-phi-compliance` | design constraint | `healthcare-phi-compliance` |
| `row-level` | review criterion | `healthcare-phi-compliance` |
| `tamper-proof` | design constraint | `healthcare-phi-compliance` |
| `protected` | design constraint | `healthcare-phi-compliance` |
| `health` | core concept to verify | `healthcare-phi-compliance` |
| `information` | core concept to verify | `healthcare-phi-compliance` |
| `phi` | core concept to verify | `healthcare-phi-compliance` |
| `pii` | operational boundary | `healthcare-phi-compliance` |

### Search this handbook with the local vault

```bash
nexus vault search "healthcare-phi-compliance" --prefix playbooks/roles
nexus vault bundle "healthcare-phi-compliance healthcare-phi-compliance"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
