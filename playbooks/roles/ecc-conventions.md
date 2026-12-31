# ecc-conventions

> Role ID: `ecc-conventions` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Development conventions and patterns for ECC. JavaScript project with conventional commits. # ECC Conventions > Generated from [affaan-m/ECC](https://github.com/affaan-m/ECC) on 2026-03-20 ## Overview This skill teaches Claude the development patterns and conventions used in ECC. ## Tech Stack - **Primary Language**: JavaScript - **Architecture**: hybrid module organization - **Test Location**: separate ## When to Use This Skill Activate this skill when: - Making changes to this repository - Adding new features following established patterns - Writing tests that match project conventions - Creating commits with proper message format ## Commit Conventions Follow these commit message conventions based on 500 analyzed commits. ### Commit Style: Conventional Commits ### Prefixes Used - `fix` - `test` - `feat` - `docs` ### Message Guidelines - Average message length: ~65 characters - Keep first line concise and descriptive - Use imperative mood ("Add feature" not "Added feature") *Commit message example* ```text feat(rules): add C# language support ``` *Commit message example* ```text chore(deps-dev): bump flatted (#675) ``` *Commit message example* ```text fix: auto-detect ECC root from plugin cache when CLAUDE_PLUGIN_ROOT is unset (#547) (#691) ``` *Commit message example* ```text docs: add Antigravity setup and usage guide (#552) ``` *Commit message example* ```text merge: PR #529 — feat(skills): add documentation-lookup, bun-runtime, nextjs-turbopack; feat(agents): add rust-reviewer ``` *Commit message example* ```text Revert "Add Kiro IDE support (.kiro/) (#548)" ``` *Commit message example* ```text Add Kiro IDE support (.kiro/) (#548) ``` *Commit message example* ```text feat: add block-no-verify hook for Claude Code and Cursor (#649) ``` ## Architecture ### Project Structure: Single Package This project uses **hybrid** module organization. ### Configuration Files - `.github/workflows/ci.yml` - `.github/workflows/maintenance.yml` - `.github/workflows/monthly-metrics.yml` - `.github/workflows/release.yml` - `.github/workflows/reusable-release.yml` - `.github/workflows/reusable-test.yml` - `.github/workflows/reusable-validate.yml` - `.opencode/package.json` - `.opencode/tsconfig.json` - `.prettierrc` - `eslint.config.js` - `package.json` ### Guidelines - This project uses a hybrid organization - Follow existing patterns when adding new code ## Code Style ### Language: JavaScript ### Naming Conventions | Element | Convention | |---------|------------| | Files | camelCase | | Functions | camelCase | | Classes | PascalCase | | Constants | SCREAMING_SNAKE_CASE | ### Import Style: Relative Imports ### Export Style: Mixed Style *Preferred import style* ```typescript // Use relative imports import { Button } from '../components/Button' import { useAuth } from './hooks/useAuth' ``` ## Testing ### Test Framework No specific test framework detected — use the repository's existing test patterns. ### File Pattern: `*.test.js` ### Test Types - **Unit tests**: Test individual functions and components in isolation - **Integration tests**: Test interactions between multiple components/services ### Coverage This project has coverage reporting configured. Aim for 80%+ coverage. ## Error Handling ### Error Handling Style: Try-Catch Blocks *Standard error handling pattern* ```typescript try { const result = await riskyOperation() return result } catch (error) { console.error('Operation failed:', error) throw new Error('User-friendly message') } ``` ## Common Workflows These workflows were detected from analyzing commit patterns. ### Database Migration Database schema changes with migration files **Frequency**: ~2 times per month **Steps**: 1. Create migration file 2. Update schema definitions 3. Generate/update types **Files typically involved**: - `**/schema.*` - `migrations/*` **Example commit sequence**: ``` feat: implement --with/--without selective install flags (#679) fix: sync catalog counts with filesystem (27 agents, 113 skills, 58 commands) (#693) feat(rules): add Rust language rules (rebased #660) (#686) ``` ### Feature Development Standard feature implementation workflow **Frequency**: ~22 times per month **Steps**: 1. Add feature implementation 2. Add tests for feature 3. Update documentation **Files typically involved**: - `manifests/*` - `schemas/*` - `**/*.test.*` - `**/api/**` **Example commit sequence**: ``` feat(skills): add documentation-lookup, bun-runtime, nextjs-turbopack; feat(agents): add rust-reviewer docs(skills): align documentation-lookup with CONTRIBUTING template; add cross-harness (Codex/Cursor) skill copies fix: address PR review — skill template (When to use, How it works, Examples), bun.lock, next build note, rust-reviewer CI note, doc-lookup privacy/uncertainty ``` ### Add Language Rules Adds a new programming language to the rules system, including coding style, hooks, patterns, security, and testing guidelines. **Frequency**: ~2 times per month **Steps**: 1. Create a new directory under rules/{language}/ 2. Add coding-style.md, hooks.md, patterns.md, security.md, and testing.md files with language-specific content 3. Optionally reference or link to related skills **Files typically involved**: - `rules/*/coding-style.md` - `rules/*/hooks.md` - `rules/*/patterns.md` - `rules/*/security.md` - `rules/*/testing.md` **Example commit sequence**: ``` Create a new directory under rules/{language}/ Add coding-style.md, hooks.md, patterns.md, security.md, and testing.md files with language-specific content Optionally reference or link to related skills ``` ### Add New Skill Adds a new skill to the system, documenting its workflow, triggers, and usage, often with supporting scripts. **Frequency**: ~4 times per month **Steps**: 1. Create a new directory under skills/{skill-name}/ 2. Add SKILL.md with documentation (When to Use, How It Works, Examples, etc.) [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: ecc-conventions, development, conventions, patterns, ecc, javascript।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team, ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `ecc-conventions`
- `development`
- `conventions`
- `patterns`
- `ecc`
- `javascript`
- `project`
- `conventional`
- `commits`
- `development conventions`
- `conventions patterns`
- `patterns javascript`
- `javascript project`
- `project conventional`

### Invocation

```bash
nexus ask "<task>" --role ecc-conventions
nexus prompt --role ecc-conventions
nexus team role ecc-conventions
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `ecc-conventions` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `development` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `conventions` | must be verified before promotion to production | configuration diff and validation output |
| `patterns` | shapes design decisions in skills | audit log or reproducible transcript |
| `ecc` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `javascript` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `project` | a common source of silent regressions when changed | configuration diff and validation output |
| `conventional` | shapes design decisions in skills | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected ecc-conventions, development, conventions surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | no regression versus the established baseline |
| G2 | safety | no regression versus the established baseline |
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

Escalate when an irreversible action is requested without approval.
Primary teams: agent-orchestration-meta-ai-team, ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role ecc-conventions` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as ecc-conventions. Review the current state of ecc-conventions and list the top three risks ordered by task success.

Act as ecc-conventions. Produce a reversible plan to improve development with explicit verification commands and a rollback path.

Act as ecc-conventions. Explain to a newcomer in Bangla and English why conventions matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising ecc-conventions without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "ecc-conventions"
nexus vault bundle "ecc-conventions"
nexus routelearn record --task "..." --predicted general --actual ecc-conventions
nexus timeline add --role ecc-conventions --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `ecc-conventions` | operational boundary | `ecc-conventions` |
| `development` | measurement surface | `ecc-conventions` |
| `conventions` | review criterion | `ecc-conventions` |
| `patterns` | measurement surface | `ecc-conventions` |
| `ecc` | operational boundary | `ecc-conventions` |
| `javascript` | review criterion | `ecc-conventions` |
| `project` | core concept to verify | `ecc-conventions` |
| `conventional` | operational boundary | `ecc-conventions` |

### Search this handbook with the local vault

```bash
nexus vault search "ecc-conventions" --prefix playbooks/roles
nexus vault bundle "ecc-conventions ecc-conventions"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
