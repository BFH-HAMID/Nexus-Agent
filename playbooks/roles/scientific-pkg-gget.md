# scientific-pkg-gget

> Role ID: `scientific-pkg-gget` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

gget CLI and Python workflow for quick genomic database queries, sequence lookup, BLAST-style searches, enrichment checks, and reproducible bioinformatics evidence logs. Use when a task needs quick bioinformatics lookup across genomic reference databases with the gget CLI or Python package. # gget Use this skill when a task needs quick bioinformatics lookup across genomic reference databases with the `gget` CLI or Python package. ## When to Use - Finding Ensembl IDs, gene metadata, transcript details, or sequences. - Running quick BLAST or BLAT lookups without building a full local pipeline. - Fetching reference genome links and annotations from Ensembl. - Querying protein structure, pathway, cancer, expression, or disease-association modules through a single interface. - Creating a reproducible first-pass evidence log before moving to heavier tools such as Biopython, Snakemake, Nextflow, BLAST+, or database-specific clients. Use a dedicated workflow instead of `gget` when the task requires regulated clinical interpretation, high-throughput production pipelines, or fine-grained control over database versions and local indexes. ## Installation Use a clean Python environment. ```bash python -m venv .venv . .venv/bin/activate python -m pip install --upgrade pip python -m pip install --upgrade gget gget --help ``` If `uv` is available: ```bash uv venv . .venv/bin/activate uv pip install gget ``` Before relying on an older environment, upgrade `gget` and re-check the module docs. The upstream databases queried by `gget` change over time. ## Basic Patterns CLI shape: ```bash gget <module> [arguments] [options] ``` Python shape: ```python import gget result = gget.search(["BRCA1"], species="human") print(result) ``` Common workflow: 1. Identify the species, assembly, gene ID type, and database needed. 2. Check the current module documentation for arguments. 3. Run a small query first. 4. Save output with an explicit filename and date. 5. Record module name, version, arguments, and database assumptions. ## Common Modules Use current upstream docs for exact arguments. These modules are common first choices: - `gget search`: find Ensembl IDs from search terms. - `gget info`: retrieve metadata for Ensembl, UniProt, or related IDs. - `gget seq`: fetch nucleotide or amino-acid sequences. - `gget ref`: retrieve reference genome download links. - `gget blast`: run a quick BLAST query. - `gget blat`: locate a sequence against supported genome assemblies. - `gget muscle`: run multiple sequence alignment. - `gget diamond`: run local sequence alignment against reference sequences. - `gget alphafold` and `gget pdb`: inspect protein-structure references. - `gget enrichr`, `gget opentargets`, `gget archs4`, `gget bgee`, `gget cbio`, and `gget cosmic`: explore enrichment, target, expression, cancer, and disease association data. Do not assume every module supports every Python version or dependency set. Some optional scientific dependencies have narrower version support than the core package. ## Quick Examples Find genes: ```bash gget search -s human brca1 dna repair -o brca1-search.json ``` Fetch gene metadata: ```bash gget info ENSG00000012048 -o brca1-info.json ``` Fetch a sequence: ```bash gget seq ENSG00000012048 -o brca1-seq.fa ``` Run a small BLAST query: ```bash gget blast "MEEPQSDPSVEPPLSQETFSDLWKLLPEN" -l 10 -o blast-results.json ``` Python example: ```python import gget genes = gget.search(["BRCA1", "DNA repair"], species="human") info = gget.info(["ENSG00000012048"]) sequence = gget.seq("ENSG00000012048") ``` ## Reproducibility Log For scientific outputs, include enough metadata to replay the query. ```markdown | Date | gget version | Module | Query | Species/assembly | Output | Notes | | --- | --- | --- | --- | --- | --- | --- | | 2026-05-11 | `gget --version` | search | `BRCA1 DNA repair` | human | `brca1-search.json` | Docs checked before run | ``` Also record: - Python version and environment manager. - Any optional dependency installed through `gget setup`. - Database-specific identifiers returned by the query. - Whether output is JSON, CSV, FASTA, or a DataFrame export. - Any failures that were resolved by upgrading `gget`. ## Review Checklist - Did you upgrade or verify the installed `gget` version? - Did you check the current upstream module docs before using arguments? - Is the species or assembly explicit? - Are identifiers preserved exactly, including Ensembl/UniProt prefixes? - Is the result labeled as database output rather than clinical interpretation? - Is the query reproducible from the saved command or Python snippet? - Are optional dependencies installed in an isolated environment? ## References - [gget documentation](https://pachterlab.github.io/gget/) - [gget updates](https://pachterlab.github.io/gget/en/updates.html) - [gget GitHub repository](https://github.com/pachterlab/gget) - [gget Bioinformatics paper](https://doi.org/10.1093/bioinformatics/btac836)

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: methodical; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: scientific-pkg-gget, blast-style, gget, cli, python, workflow।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: research-academic-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `scientific-pkg-gget`
- `blast-style`
- `gget`
- `cli`
- `python`
- `workflow`
- `quick`
- `genomic`
- `database`
- `queries`
- `sequence`
- `lookup`
- `searches`
- `enrichment`

### Invocation

```bash
nexus ask "<task>" --role scientific-pkg-gget
nexus prompt --role scientific-pkg-gget
nexus team role scientific-pkg-gget
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `scientific-pkg-gget` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `blast-style` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `gget` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `cli` | directly affects reliability and user-visible behaviour | documented decision record |
| `python` | must be verified before promotion to production | test report and reviewer sign-off |
| `workflow` | must be verified before promotion to production | audit log or reproducible transcript |
| `quick` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `genomic` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected scientific-pkg-gget, blast-style, gget surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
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
Primary teams: research-academic-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role scientific-pkg-gget` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as scientific-pkg-gget. Review the current state of scientific-pkg-gget and list the top three risks ordered by task success.

Act as scientific-pkg-gget. Produce a reversible plan to improve blast-style with explicit verification commands and a rollback path.

Act as scientific-pkg-gget. Explain to a newcomer in Bangla and English why gget matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising scientific-pkg-gget without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "scientific-pkg-gget"
nexus vault bundle "scientific-pkg-gget"
nexus routelearn record --task "..." --predicted general --actual scientific-pkg-gget
nexus timeline add --role scientific-pkg-gget --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `scientific-pkg-gget` | operational boundary | `scientific-pkg-gget` |
| `blast-style` | review criterion | `scientific-pkg-gget` |
| `gget` | design constraint | `scientific-pkg-gget` |
| `cli` | measurement surface | `scientific-pkg-gget` |
| `python` | review criterion | `scientific-pkg-gget` |
| `workflow` | review criterion | `scientific-pkg-gget` |
| `quick` | measurement surface | `scientific-pkg-gget` |
| `genomic` | core concept to verify | `scientific-pkg-gget` |

### Search this handbook with the local vault

```bash
nexus vault search "scientific-pkg-gget" --prefix playbooks/roles
nexus vault bundle "scientific-pkg-gget scientific-pkg-gget"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
