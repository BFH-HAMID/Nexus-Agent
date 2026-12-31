# scientific-db-pubmed-database

> Role ID: `scientific-db-pubmed-database` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Direct PubMed and NCBI E-utilities search workflows for biomedical literature, MeSH queries, PMID lookup, citation retrieval, and API-backed literature monitoring. Use when a task needs biomedical literature from PubMed rather than general web search. # PubMed Database Use this skill when a task needs biomedical literature from PubMed rather than general web search. ## When to Use - Searching MEDLINE or life-sciences literature. - Building PubMed queries with MeSH terms, field tags, dates, or article types. - Looking up PMIDs, abstracts, publication metadata, or related citations. - Running systematic-review search passes that need repeatable search strings. - Using NCBI E-utilities directly from Python, shell, or another HTTP client. ## Query Construction Start with the research question, split it into concepts, then combine concepts with Boolean operators. ```text concept_1 AND concept_2 AND filter synonym_a OR synonym_b NOT exclusion_term ``` Useful PubMed field tags: - `[ti]`: title - `[ab]`: abstract - `[tiab]`: title or abstract - `[au]`: author - `[ta]`: journal title abbreviation - `[mh]`: MeSH term - `[majr]`: major MeSH topic - `[pt]`: publication type - `[dp]`: date of publication - `[la]`: language Examples: ```text diabetes mellitus[mh] AND treatment[tiab] AND systematic review[pt] AND 2023:2026[dp] (metformin[nm] OR insulin[nm]) AND diabetes mellitus, type 2[mh] AND randomized controlled trial[pt] smith ja[au] AND cancer[tiab] AND 2026[dp] AND english[la] ``` ## MeSH and Subheadings Prefer MeSH when the concept has a stable controlled-vocabulary term. Combine MeSH with title/abstract terms when the topic is new or terminology varies. Correct subheading syntax puts the subheading before the field tag: ```text diabetes mellitus, type 2/drug therapy[mh] cardiovascular diseases/prevention & control[mh] ``` Use `[majr]` only when the topic must be central to the paper. It can improve precision but may miss relevant work. ## Filters Publication types: - `clinical trial[pt]` - `meta-analysis[pt]` - `randomized controlled trial[pt]` - `review[pt]` - `systematic review[pt]` - `guideline[pt]` Date filters: ```text 2026[dp] 2020:2026[dp] 2026/03/15[dp] ``` Availability filters: ```text free full text[sb] hasabstract[text] ``` ## E-utilities Workflow NCBI E-utilities supports repeatable API workflows: 1. `esearch.fcgi`: search and return PMIDs. 2. `esummary.fcgi`: return lightweight article metadata. 3. `efetch.fcgi`: fetch abstracts or full records in XML, MEDLINE, or text. 4. `elink.fcgi`: find related articles and linked resources. Use an email and API key for production scripts. Store API keys in environment variables, never in committed files or command history. ```python import os import time import requests BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils" def esearch(query: str, retmax: int = 20) -> list[str]: params = { "db": "pubmed", "term": query, "retmode": "json", "retmax": retmax, "tool": "ecc-pubmed-search", "email": os.environ.get("NCBI_EMAIL", ""), } api_key = os.environ.get("NCBI_API_KEY") if api_key: params["api_key"] = api_key response = requests.get(f"{BASE}/esearch.fcgi", params=params, timeout=30) response.raise_for_status() time.sleep(0.35) return response.json()["esearchresult"]["idlist"] pmids = esearch("hypertension[mh] AND randomized controlled trial[pt] AND 2024:2026[dp]") print(pmids) ``` For batches, prefer NCBI history server parameters (`usehistory=y`, `WebEnv`, `query_key`) instead of passing very long PMID lists through URLs. ## Output Discipline For each search pass, record: - exact search string - database searched - date searched - filters used - result count - export format - any manual exclusions Example: ```markdown | Database | Date searched | Query | Filters | Results | | --- | --- | --- | --- | ---: | | PubMed | 2026-05-11 | `sickle cell disease[mh] AND CRISPR[tiab]` | 2020:2026[dp], English | 42 | ``` ## Review Checklist - Are field tags valid PubMed tags? - Are MeSH terms paired with free-text synonyms for newer topics? - Is the date range explicit and appropriate? - Does the search log include enough detail to reproduce the query? - Are API keys loaded from the environment? - Does HTTP code call `raise_for_status()` or otherwise handle non-200 responses before parsing? - Are rate limits respected? ## References - [PubMed help](https://pubmed.ncbi.nlm.nih.gov/help/) - [NCBI E-utilities documentation](https://www.ncbi.nlm.nih.gov/books/NBK25501/) - [NCBI API key guidance](https://support.nlm.nih.gov/kbArticle/?pn=KA-05317) - NCBI support: <eutilities@ncbi.nlm.nih.gov>

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: scientific-db-pubmed-database, e-utilities, api-backed, direct, pubmed, ncbi।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: nlp-computer-vision-team, research-academic-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `scientific-db-pubmed-database`
- `e-utilities`
- `api-backed`
- `direct`
- `pubmed`
- `ncbi`
- `search`
- `workflows`
- `biomedical`
- `literature`
- `mesh`
- `queries`
- `pmid`
- `lookup`

### Invocation

```bash
nexus ask "<task>" --role scientific-db-pubmed-database
nexus prompt --role scientific-db-pubmed-database
nexus team role scientific-db-pubmed-database
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `scientific-db-pubmed-database` | shapes design decisions in skills | test report and reviewer sign-off |
| `e-utilities` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `api-backed` | must be verified before promotion to production | configuration diff and validation output |
| `direct` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `pubmed` | must be verified before promotion to production | configuration diff and validation output |
| `ncbi` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `search` | a common source of silent regressions when changed | configuration diff and validation output |
| `workflows` | directly affects reliability and user-visible behaviour | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected scientific-db-pubmed-database, e-utilities, api-backed surface and its owners.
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
Primary teams: nlp-computer-vision-team, research-academic-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role scientific-db-pubmed-database` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as scientific-db-pubmed-database. Review the current state of scientific-db-pubmed-database and list the top three risks ordered by task success.

Act as scientific-db-pubmed-database. Produce a reversible plan to improve e-utilities with explicit verification commands and a rollback path.

Act as scientific-db-pubmed-database. Explain to a newcomer in Bangla and English why api-backed matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising scientific-db-pubmed-database without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "scientific-db-pubmed-database"
nexus vault bundle "scientific-db-pubmed-database"
nexus routelearn record --task "..." --predicted general --actual scientific-db-pubmed-database
nexus timeline add --role scientific-db-pubmed-database --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `scientific-db-pubmed-database` | measurement surface | `scientific-db-pubmed-database` |
| `e-utilities` | core concept to verify | `scientific-db-pubmed-database` |
| `api-backed` | measurement surface | `scientific-db-pubmed-database` |
| `direct` | core concept to verify | `scientific-db-pubmed-database` |
| `pubmed` | core concept to verify | `scientific-db-pubmed-database` |
| `ncbi` | review criterion | `scientific-db-pubmed-database` |
| `search` | core concept to verify | `scientific-db-pubmed-database` |
| `workflows` | measurement surface | `scientific-db-pubmed-database` |

### Search this handbook with the local vault

```bash
nexus vault search "scientific-db-pubmed-database" --prefix playbooks/roles
nexus vault bundle "scientific-db-pubmed-database scientific-db-pubmed-database"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
