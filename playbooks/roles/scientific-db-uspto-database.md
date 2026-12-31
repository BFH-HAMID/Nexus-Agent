# scientific-db-uspto-database

> Role ID: `scientific-db-uspto-database` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

USPTO patent and trademark data workflow for official record lookup, PatentSearch queries, TSDR checks, assignment data, and reproducible IP research logs. Use when a task needs official United States patent or trademark records from USPTO systems. # USPTO Database Use this skill when a task needs official United States patent or trademark records from USPTO systems. ## When to Use - Searching granted patents or pre-grant publications. - Checking patent application status, file-wrapper data, assignments, or public prosecution history. - Looking up trademark status, documents, or assignment history. - Building reproducible prior-art, portfolio, or IP landscape research logs. - Comparing USPTO records with secondary tools such as Google Patents, Lens.org, Semantic Scholar, or company patent pages. Do not use this skill to give legal advice. Treat it as a data-gathering and record-verification workflow. ## Source Selection Prefer official USPTO or USPTO-supported surfaces first: - Open Data Portal (ODP): current home for migrated USPTO datasets and APIs. - Patent File Wrapper: public patent application bibliographic data and file wrapper records. - PatentSearch API: PatentsView search API for granted patents and pre-grant publication datasets. - TSDR Data API: trademark status and document retrieval. - Patent and Trademark Assignment Search: ownership transfer records. - PTAB data in ODP: Patent Trial and Appeal Board proceedings. Use secondary sources only as convenience indexes. When the answer matters, cross-check the official record. ## Authentication and Secrets Many USPTO API flows require an API key. Store keys in environment variables or a secret manager, never in committed files or pasted transcripts. Common environment names: ```bash export USPTO_API_KEY="..." export PATENTSVIEW_API_KEY="..." ``` For PatentSearch, send the key with the `X-Api-Key` header. For TSDR, follow the current USPTO API Manager instructions and rate-limit guidance. ## PatentSearch Workflow Use PatentSearch for broad patent and pre-grant publication search when the question is about trends, inventors, assignees, classifications, dates, or portfolio slices. Workflow: 1. Identify the endpoint from the current PatentSearch reference or Swagger UI. 2. Build a JSON query with explicit filters. 3. Request only the fields needed for the analysis. 4. Sort and paginate deterministically. 5. Record the endpoint, query body, date, data currency note, and result count. Python request skeleton: ```python import os import requests API_KEY = os.environ["PATENTSVIEW_API_KEY"] BASE = "https://search.patentsview.org/api/v1" payload = { "q": { "_and": [ {"patent_date": {"_gte": "2024-01-01"}}, {"assignees.assignee_organization": {"_text_any": ["Google", "Alphabet"]}}, ] }, "f": ["patent_id", "patent_title", "patent_date"], "s": [{"patent_date": "desc"}], "o": {"per_page": 100, "page": 1}, } response = requests.post( f"{BASE}/patent/", headers={"X-Api-Key": API_KEY, "Content-Type": "application/json"}, json=payload, timeout=30, ) response.raise_for_status() print(response.json()) ``` Before reusing a query, verify current endpoint names, field paths, request parameters, and API-key availability in the live PatentSearch docs. ## Trademark/TSDR Workflow Use TSDR when the task needs trademark case status, documents, images, owner history, or prosecution events. Workflow: 1. Normalize the serial number or registration number. 2. Check the current TSDR API instructions and required API-key header. 3. Fetch status first, then documents only if needed. 4. Respect the lower rate limit for PDF, ZIP, and multi-case downloads. 5. Capture retrieval date and serial/registration identifier in the output. For large trademark pulls, prefer documented bulk-data flows rather than screen-scraping public pages. ## File Wrapper and Prosecution History For application status, transaction history, and prosecution documents: - Start with ODP Patent File Wrapper search. - Use exact identifiers when available: application number, publication number, patent number, or party name. - Record whether the record is a granted patent, pre-grant publication, or pending application. - Cross-check document dates and status against the record detail page before citing them. ## Assignment Workflow For patent or trademark ownership: 1. Search official assignment data by patent/application/registration number, assignor, assignee, or reel/frame when available. 2. Record conveyance text, execution date, recordation date, and parties. 3. Distinguish assignment records from current legal ownership conclusions. 4. If ownership is material, flag the result for attorney or subject-matter review. ## Reproducible Output Every USPTO research pass should include a log table: ```markdown | Source | Date searched | Identifier/query | Filters | Results | Notes | | --- | --- | --- | --- | ---: | --- | | PatentSearch | 2026-05-11 | `assignee=Alphabet AND date>=2024` | patent endpoint | 118 | API docs checked before run | | TSDR | 2026-05-11 | `serial=90000000` | status only | 1 | API-key flow, no document bulk pull | ``` For final writeups, separate: - official record facts - inferred analysis - secondary-source convenience matches - unresolved gaps or records that require legal review ## Review Checklist - Did you use an official USPTO or USPTO-supported source first? - Did you verify current endpoint and field names before running code? - Are API keys kept out of files, shell history, and output logs? - Does the query log include the date searched and exact request shape? - Are rate limits respected? - Are legal conclusions avoided or explicitly escalated? - Are secondary sources labeled as secondary? ## References - [USPTO APIs catalog](https://developer.uspto.gov/api-catalog) - [USPTO Open Data Portal](https://data.uspto.gov/) [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: scientific-db-uspto-database, uspto, patent, trademark, data, workflow।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: nlp-computer-vision-team, research-academic-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `scientific-db-uspto-database`
- `uspto`
- `patent`
- `trademark`
- `data`
- `workflow`
- `official`
- `record`
- `lookup`
- `patentsearch`
- `queries`
- `tsdr`
- `checks`
- `assignment`

### Invocation

```bash
nexus ask "<task>" --role scientific-db-uspto-database
nexus prompt --role scientific-db-uspto-database
nexus team role scientific-db-uspto-database
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `scientific-db-uspto-database` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `uspto` | provides a measurable signal for acceptance criteria | documented decision record |
| `patent` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `trademark` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `data` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `workflow` | must be verified before promotion to production | test report and reviewer sign-off |
| `official` | shapes design decisions in skills | configuration diff and validation output |
| `record` | a common source of silent regressions when changed | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected scientific-db-uspto-database, uspto, patent surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: nlp-computer-vision-team, research-academic-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role scientific-db-uspto-database` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as scientific-db-uspto-database. Review the current state of scientific-db-uspto-database and list the top three risks ordered by task success.

Act as scientific-db-uspto-database. Produce a reversible plan to improve uspto with explicit verification commands and a rollback path.

Act as scientific-db-uspto-database. Explain to a newcomer in Bangla and English why patent matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising scientific-db-uspto-database without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "scientific-db-uspto-database"
nexus vault bundle "scientific-db-uspto-database"
nexus routelearn record --task "..." --predicted general --actual scientific-db-uspto-database
nexus timeline add --role scientific-db-uspto-database --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `scientific-db-uspto-database` | review criterion | `scientific-db-uspto-database` |
| `uspto` | core concept to verify | `scientific-db-uspto-database` |
| `patent` | design constraint | `scientific-db-uspto-database` |
| `trademark` | operational boundary | `scientific-db-uspto-database` |
| `data` | operational boundary | `scientific-db-uspto-database` |
| `workflow` | review criterion | `scientific-db-uspto-database` |
| `official` | operational boundary | `scientific-db-uspto-database` |
| `record` | design constraint | `scientific-db-uspto-database` |

### Search this handbook with the local vault

```bash
nexus vault search "scientific-db-uspto-database" --prefix playbooks/roles
nexus vault bundle "scientific-db-uspto-database scientific-db-uspto-database"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
