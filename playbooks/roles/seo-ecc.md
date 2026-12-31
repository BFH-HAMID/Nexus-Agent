# seo

> Role ID: `seo-ecc` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Audit, plan, and implement SEO improvements across technical SEO, on-page optimization, structured data, Core Web Vitals, and content strategy. Use when the user wants better search visibility, SEO remediation, schema markup, sitemap/robots work, or keyword mapping. # SEO Improve search visibility through technical correctness, performance, and content relevance, not gimmicks. ## When to Use Use this skill when: - auditing crawlability, indexability, canonicals, or redirects - improving title tags, meta descriptions, and heading structure - adding or validating structured data - improving Core Web Vitals - doing keyword research and mapping keywords to URLs - planning internal linking or sitemap / robots changes ## How It Works ### Principles 1. Fix technical blockers before content optimization. 2. One page should have one clear primary search intent. 3. Prefer long-term quality signals over manipulative patterns. 4. Mobile-first assumptions matter because indexing is mobile-first. 5. Recommendations should be page-specific and implementable. ### Technical SEO checklist #### Crawlability - `robots.txt` should allow important pages and block low-value surfaces - no important page should be unintentionally `noindex` - important pages should be reachable within a shallow click depth - avoid redirect chains longer than two hops - canonical tags should be self-consistent and non-looping #### Indexability - preferred URL format should be consistent - multilingual pages need correct hreflang if used - sitemaps should reflect the intended public surface - no duplicate URLs should compete without canonical control #### Performance - LCP < 2.5s - INP < 200ms - CLS < 0.1 - common fixes: preload hero assets, reduce render-blocking work, reserve layout space, trim heavy JS #### Structured data - homepage: organization or business schema where appropriate - editorial pages: `Article` / `BlogPosting` - product pages: `Product` and `Offer` - interior pages: `BreadcrumbList` - Q&A sections: `FAQPage` only when the content truly matches ### On-page rules #### Title tags - aim for roughly 50-60 characters - put the primary keyword or concept near the front - make the title legible to humans, not stuffed for bots #### Meta descriptions - aim for roughly 120-160 characters - describe the page honestly - include the main topic naturally #### Heading structure - one clear `H1` - `H2` and `H3` should reflect actual content hierarchy - do not skip structure just for visual styling ### Keyword mapping 1. define the search intent 2. gather realistic keyword variants 3. prioritize by intent match, likely value, and competition 4. map one primary keyword/theme to one URL 5. detect and avoid cannibalization ### Internal linking - link from strong pages to pages you want to rank - use descriptive anchor text - avoid generic anchors when a more specific one is possible - backfill links from new pages to relevant existing ones ## Examples ### Title formula ```text Primary Topic - Specific Modifier | Brand ``` ### Meta description formula ```text Action + topic + value proposition + one supporting detail ``` ### JSON-LD example ```json { "@context": "https://schema.org", "@type": "Article", "headline": "Page Title Here", "author": { "@type": "Person", "name": "Author Name" }, "publisher": { "@type": "Organization", "name": "Brand Name" } } ``` ### Audit output shape ```text [HIGH] Duplicate title tags on product pages Location: src/routes/products/[slug].tsx Issue: Dynamic titles collapse to the same default string, which weakens relevance and creates duplicate signals. Fix: Generate a unique title per product using the product name and primary category. ``` ## Anti-Patterns | Anti-pattern | Fix | | --- | --- | | keyword stuffing | write for users first | | thin near-duplicate pages | consolidate or differentiate them | | schema for content that is not actually present | match schema to reality | | content advice without checking the actual page | read the real page first | | generic “improve SEO” outputs | tie every recommendation to a page or asset | ## Related Skills - `seo-specialist` - `frontend-patterns` - `brand-voice` - `market-research`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: on-page, seo, audit, plan, implement, improvements।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: marketing-growth-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `on-page`
- `seo`
- `audit`
- `plan`
- `implement`
- `improvements`
- `across`
- `technical`
- `optimization`
- `structured`
- `data`
- `core`
- `web`
- `vitals`

Accepted aliases:

- `seo`

### Invocation

```bash
nexus ask "<task>" --role seo-ecc
nexus prompt --role seo-ecc
nexus team role seo-ecc
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `on-page` | must be verified before promotion to production | documented decision record |
| `seo` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `audit` | shapes design decisions in skills | audit log or reproducible transcript |
| `plan` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `implement` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `improvements` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `across` | shapes design decisions in skills | configuration diff and validation output |
| `technical` | must be verified before promotion to production | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected on-page, seo, audit surface and its owners.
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

Escalate when an assumption fails verification twice.
Primary teams: marketing-growth-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role seo-ecc` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as seo-ecc. Review the current state of on-page and list the top three risks ordered by task success.

Act as seo-ecc. Produce a reversible plan to improve seo with explicit verification commands and a rollback path.

Act as seo-ecc. Explain to a newcomer in Bangla and English why audit matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising on-page without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "seo-ecc"
nexus vault bundle "seo"
nexus routelearn record --task "..." --predicted general --actual seo-ecc
nexus timeline add --role seo-ecc --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `on-page` | review criterion | `seo-ecc` |
| `seo` | measurement surface | `seo-ecc` |
| `audit` | measurement surface | `seo-ecc` |
| `plan` | operational boundary | `seo-ecc` |
| `implement` | design constraint | `seo-ecc` |
| `improvements` | design constraint | `seo-ecc` |
| `across` | design constraint | `seo-ecc` |
| `technical` | review criterion | `seo-ecc` |

### Search this handbook with the local vault

```bash
nexus vault search "seo" --prefix playbooks/roles
nexus vault bundle "on-page on-page"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
