# git-workflow

> Role ID: `git-workflow` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Git workflow patterns including branching strategies, commit conventions, keeping history clean and readable, tidying local commits before merging, merge vs rebase, conflict resolution, and collaborative development best practices for teams of all sizes. Use when choosing a branching strategy, writing commit conventions, cleaning up history before a pull request, deciding merge versus rebase, or r [... truncated on import] # Git Workflow Patterns Best practices for Git version control, branching strategies, and collaborative development. ## When to Activate - Setting up Git workflow for a new project - Deciding on branching strategy (GitFlow, trunk-based, GitHub flow) - Writing commit messages and PR descriptions - Resolving merge conflicts - Managing releases and version tags - Onboarding new team members to Git practices ## Branching Strategies ### GitHub Flow (Simple, Recommended for Most) Best for continuous deployment and small-to-medium teams. ``` main (protected, always deployable) │ ├── feature/user-auth → PR → merge to main ├── feature/payment-flow → PR → merge to main └── fix/login-bug → PR → merge to main ``` **Rules:** - `main` is always deployable - Create feature branches from `main` - Open Pull Request when ready for review - After approval and CI passes, merge to `main` - Deploy immediately after merge ### Trunk-Based Development (High-Velocity Teams) Best for teams with strong CI/CD and feature flags. ``` main (trunk) │ ├── short-lived feature (1-2 days max) ├── short-lived feature └── short-lived feature ``` **Rules:** - Everyone commits to `main` or very short-lived branches - Feature flags hide incomplete work - CI must pass before merge - Deploy multiple times per day ### GitFlow (Complex, Release-Cycle Driven) Best for scheduled releases and enterprise projects. ``` main (production releases) │ └── develop (integration branch) │ ├── feature/user-auth ├── feature/payment │ ├── release/1.0.0 → merge to main and develop │ └── hotfix/critical → merge to main and develop ``` **Rules:** - `main` contains production-ready code only - `develop` is the integration branch - Feature branches from `develop`, merge back to `develop` - Release branches from `develop`, merge to `main` and `develop` - Hotfix branches from `main`, merge to both `main` and `develop` ### When to Use Which | Strategy | Team Size | Release Cadence | Best For | |----------|-----------|-----------------|----------| | GitHub Flow | Any | Continuous | SaaS, web apps, startups | | Trunk-Based | 5+ experienced | Multiple/day | High-velocity teams, feature flags | | GitFlow | 10+ | Scheduled | Enterprise, regulated industries | ## Commit Messages ### Conventional Commits Format ``` <type>(<scope>): <subject> [optional body] [optional footer(s)] ``` ### Types | Type | Use For | Example | |------|---------|---------| | `feat` | New feature | `feat(auth): add OAuth2 login` | | `fix` | Bug fix | `fix(api): handle null response in user endpoint` | | `docs` | Documentation | `docs(readme): update installation instructions` | | `style` | Formatting, no code change | `style: fix indentation in login component` | | `refactor` | Code refactoring | `refactor(db): extract connection pool to module` | | `test` | Adding/updating tests | `test(auth): add unit tests for token validation` | | `chore` | Maintenance tasks | `chore(deps): update dependencies` | | `perf` | Performance improvement | `perf(query): add index to users table` | | `ci` | CI/CD changes | `ci: add PostgreSQL service to test workflow` | | `revert` | Revert previous commit | `revert: revert "feat(auth): add OAuth2 login"` | ### Good vs Bad Examples ``` # BAD: Vague, no context git commit -m "fixed stuff" git commit -m "updates" git commit -m "WIP" # GOOD: Clear, specific, explains why git commit -m "fix(api): retry requests on 503 Service Unavailable The external API occasionally returns 503 errors during peak hours. Added exponential backoff retry logic with max 3 attempts. Closes #123" ``` ### Commit Message Template Create `.gitmessage` in repo root: ``` # <type>(<scope>): <subject> # # Types: feat, fix, docs, style, refactor, test, chore, perf, ci, revert # Scope: api, ui, db, auth, etc. # Subject: imperative mood, no period, max 50 chars # # [optional body] - explain why, not what # [optional footer] - Breaking changes, closes #issue ``` Enable with: `git config commit.template .gitmessage` ## Merge vs Rebase ### Merge (Preserves History) ```bash # Creates a merge commit git checkout main git merge feature/user-auth # Result: # * merge commit # |\ # | * feature commits # |/ # * main commits ``` **Use when:** - Merging feature branches into `main` - You want to preserve exact history - Multiple people worked on the branch - The branch has been pushed and others may have based work on it ### Rebase (Linear History) ```bash # Rewrites feature commits onto target branch git checkout feature/user-auth git rebase main # Result: # * feature commits (rewritten) # * main commits ``` **Use when:** - Updating your local feature branch with latest `main` - You want a linear, clean history - The branch is local-only (not pushed) - You're the only one working on the branch ### Rebase Workflow ```bash # Update feature branch with latest main (before PR) git checkout feature/user-auth git fetch origin git rebase origin/main # Fix any conflicts # Tests should still pass # Force push (only if you're the only contributor) git push --force-with-lease origin feature/user-auth ``` ### When NOT to Rebase ``` # NEVER rebase branches that: - Have been pushed to a shared repository - Other people have based work on - Are protected branches (main, develop) - Are already merged # Why: Rebase rewrites history, breaking others' work ``` ## Pull Request Workflow ### PR Title Format ``` <type>(<scope>): <description> Examples: [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: git-workflow, git, workflow, patterns, including, branching।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: devsecops-pipeline-team, dev-workflow-superpowers-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `git-workflow`
- `git`
- `workflow`
- `patterns`
- `including`
- `branching`
- `strategies`
- `commit`
- `conventions`
- `keeping`
- `history`
- `clean`
- `readable`
- `tidying`

### Invocation

```bash
nexus ask "<task>" --role git-workflow
nexus prompt --role git-workflow
nexus team role git-workflow
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `git-workflow` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `git` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `workflow` | shapes design decisions in skills | documented decision record |
| `patterns` | shapes design decisions in skills | test report and reviewer sign-off |
| `including` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `branching` | a common source of silent regressions when changed | documented decision record |
| `strategies` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `commit` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected git-workflow, git, workflow surface and its owners.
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
Primary teams: devsecops-pipeline-team, dev-workflow-superpowers-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role git-workflow` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as git-workflow. Review the current state of git-workflow and list the top three risks ordered by task success.

Act as git-workflow. Produce a reversible plan to improve git with explicit verification commands and a rollback path.

Act as git-workflow. Explain to a newcomer in Bangla and English why workflow matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising git-workflow without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "git-workflow"
nexus vault bundle "git-workflow"
nexus routelearn record --task "..." --predicted general --actual git-workflow
nexus timeline add --role git-workflow --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `git-workflow` | operational boundary | `git-workflow` |
| `git` | review criterion | `git-workflow` |
| `workflow` | operational boundary | `git-workflow` |
| `patterns` | design constraint | `git-workflow` |
| `including` | review criterion | `git-workflow` |
| `branching` | measurement surface | `git-workflow` |
| `strategies` | review criterion | `git-workflow` |
| `commit` | design constraint | `git-workflow` |

### Search this handbook with the local vault

```bash
nexus vault search "git-workflow" --prefix playbooks/roles
nexus vault bundle "git-workflow git-workflow"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
