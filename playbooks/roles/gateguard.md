# gateguard

> Role ID: `gateguard` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

PreToolUse fact-forcing gate that denies the first Edit/Write/Bash (including MultiEdit and NotebookEdit) attempt until the agent presents concrete facts (importers, data schemas, verbatim user instruction), then allows retry; A/B-tested at +2.25 quality points. Use when enabling or configuring the GateGuard hook, exempting paths via env vars, or handling first-touch denials. # GateGuard — Fact-Forcing Pre-Action Gate A PreToolUse hook that forces Claude to investigate before editing. Instead of self-evaluation ("are you sure?"), it demands concrete facts. The act of investigation creates awareness that self-evaluation never did. ## When to Activate - Working on any codebase where file edits affect multiple modules - Projects with data files that have specific schemas or date formats - Teams where AI-generated code must match existing patterns - Any workflow where Claude tends to guess instead of investigating ## Core Concept LLM self-evaluation doesn't work. Ask "did you violate any policies?" and the answer is always "no." This is verified experimentally. But asking "list every file that imports this module" forces the LLM to run Grep and Read. The investigation itself creates context that changes the output. **Three-stage gate:** ``` 1. DENY — block the first Edit/Write/Bash attempt 2. FORCE — tell the model exactly which facts to gather 3. ALLOW — permit retry after facts are presented ``` No competitor does all three. Most stop at deny. ## Evidence Two independent A/B tests, identical agents, same task: | Task | Gated | Ungated | Gap | | --- | --- | --- | --- | | Analytics module | 8.0/10 | 6.5/10 | +1.5 | | Webhook validator | 10.0/10 | 7.0/10 | +3.0 | | **Average** | **9.0** | **6.75** | **+2.25** | Both agents produce code that runs and passes tests. The difference is design depth. ## Gate Types ### Edit / MultiEdit Gate (first edit per file) MultiEdit is handled identically — each file in the batch is gated individually; entries without their own `file_path` are gated as the call's `file_path`. NotebookEdit is gated as an Edit of its `notebook_path`: same class, checked key, credit and cap rules, the full questions (the cell change is not read), and never a comment-only pass. The questions depend on the target's class (see [Questions by target class](#questions-by-target-class)). For **code** targets the Edit gate asks: ``` Before editing {file_path}, present these facts: 1. List ALL files that import/require this file (search the tree — Glob/Grep, or find/grep via Bash) 2. List the public functions/classes affected by this change 3. If this file reads/writes data files, show field names, structure, and date format (use redacted or synthetic values, not raw production data) 4. Quote the user's current instruction verbatim ``` These four are the full set, asked whenever the change cannot be read with confidence. When it can (see [Questions fit the change](#questions-fit-the-change)), an edit that touches no public declaration asks instead for the call sites in the file or its module that rely on the changed behaviour, and item 3 is dropped when the change handles no data. ### Write Gate (first new file creation) For **code** targets the Write gate asks: ``` Before creating {file_path}, present these facts: 1. Name the file(s) and line(s) that will call this new file 2. Confirm no existing file serves the same purpose (search the tree — Glob/Grep, or find/grep via Bash) 3. If this file reads/writes data files, show field names, structure, and date format (use redacted or synthetic values, not raw production data) 4. Quote the user's current instruction verbatim ``` Item 3 is dropped when the new content handles no data. ### Questions fit the change For **code** targets the gate reads the change it is about to allow (Edit `old_string`/`new_string`, every MultiEdit entry for the file, Write `content`) and decides three things: - **Public surface:** a line on either side declares or exposes a public name. JS/TS: `export`, `exports`, `public`, `declare` (`.d.ts` files always); Python: `def`/`class` not starting with `_`, dunders, `__all__`, a module-level public assignment such as `BASE_URL = ...` (`__init__.py` always); Go: capitalised `func`/`type`/`var`/`const` names, `package`, lines starting with a capital; Rust: `pub`, `impl`, `trait`, `extern`, `#[macro_export]`, `#[derive]`, `#[repr]`, `#[no_mangle]`; shell: function definitions, `export`, `declare -x`; PowerShell: `function`, `filter`, `param`, `Export-ModuleMember`, `[CmdletBinding`. A member of an exported container counts too, judged from the file: lines inside an exported interface, enum, type, object or export list, member declarations of an exported class, `__all__` entries, public class attributes and dataclass fields, and members of a `pub` enum, struct, trait or `use` list. Java, Kotlin, C#, C, C++ and batch files, and every Write, always count as touching it. Touching it keeps questions 1 and 2; otherwise both are replaced by "List the call sites in this file or its module that rely on the changed behaviour". - **Data:** words for file I/O, formats (`json`, `csv`, `yaml`, …), serialisation, encodings, schemas, SQL, data stores, browser storage, dates and clock reads on either side; in shell scripts also redirection to a file, `curl`, `wget`, `jq` and PowerShell file and web cmdlets. Without them the data question is dropped. With `GATEGUARD_EXTERNAL_CONTRACT_QUESTION` on, a change that keeps the data question is also asked what outside the repository decides its format or semantics. - **Trivial:** see [Comment and whitespace-only edits](#comment-and-whitespace-only-edits). Supported extensions: `.js .mjs .cjs .jsx .ts .tsx .mts .cts .py .pyi .go .rs .java .kt .kts .cs .c .h .cc .cpp .cxx .hpp .hh .hxx .sh .bash .zsh .ps1 .psm1 .bat .cmd`. Any other extension, a missing or non-string field, more than 64 MultiEdit entries, a side over [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: fact-forcing, b-tested, +2.25, first-touch, gateguard, pretooluse।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: devsecops-pipeline-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `fact-forcing`
- `b-tested`
- `+2.25`
- `first-touch`
- `gateguard`
- `pretooluse`
- `gate`
- `denies`
- `first`
- `edit`
- `write`
- `bash`
- `including`
- `multiedit`

### Invocation

```bash
nexus ask "<task>" --role gateguard
nexus prompt --role gateguard
nexus team role gateguard
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `fact-forcing` | must be verified before promotion to production | test report and reviewer sign-off |
| `b-tested` | must be verified before promotion to production | configuration diff and validation output |
| `+2.25` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `first-touch` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `gateguard` | shapes design decisions in skills | audit log or reproducible transcript |
| `pretooluse` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `gate` | a common source of silent regressions when changed | configuration diff and validation output |
| `denies` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected fact-forcing, b-tested, +2.25 surface and its owners.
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: devsecops-pipeline-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role gateguard` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as gateguard. Review the current state of fact-forcing and list the top three risks ordered by task success.

Act as gateguard. Produce a reversible plan to improve b-tested with explicit verification commands and a rollback path.

Act as gateguard. Explain to a newcomer in Bangla and English why +2.25 matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising fact-forcing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "gateguard"
nexus vault bundle "gateguard"
nexus routelearn record --task "..." --predicted general --actual gateguard
nexus timeline add --role gateguard --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `fact-forcing` | design constraint | `gateguard` |
| `b-tested` | measurement surface | `gateguard` |
| `+2.25` | design constraint | `gateguard` |
| `first-touch` | review criterion | `gateguard` |
| `gateguard` | design constraint | `gateguard` |
| `pretooluse` | design constraint | `gateguard` |
| `gate` | review criterion | `gateguard` |
| `denies` | review criterion | `gateguard` |

### Search this handbook with the local vault

```bash
nexus vault search "gateguard" --prefix playbooks/roles
nexus vault bundle "fact-forcing fact-forcing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
