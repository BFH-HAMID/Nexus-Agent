# rea-changelog-update

> Role ID: `rea-changelog-update` · Category: `skills` · Agent: `default` · Source: `rea.yaml`

## 1. Mission

Prepare or rewrite REA release changelogs and GitHub release notes from pinned Git history, with verified contributor thanks and Release Please synchronization. # REA changelog update Use this for release-note preparation and contributor attribution. Read [docs/releasing.md](../../../docs/releasing.md) from the repository root for publication authority and the existing checkpoint checks. This skill prepares notes; it does not authorize merging, tagging, or publishing. ## Inventory before prose Fetch complete history and tags. Select the published baseline tag from `.release-please-manifest.json` on the release PR's **base branch**, and pin that branch's exact SHA as the editorial target. REA tags are `rea-agents-VERSION`. Use the proposed version, including its prerelease suffix; do not change the `always-bump-minor` strategy to imitate OpenClaw's calendar versions. ```bash node scripts/release-notes.mjs inventory \ --repository morluto/rea --base rea-agents-PREVIOUS \ --target FULL_BASE_BRANCH_SHA --version VERSION \ --manifest /tmp/rea-VERSION.contributions.json node scripts/release-notes.mjs record \ --manifest /tmp/rea-VERSION.contributions.json \ --summary \ --output /tmp/rea-VERSION.record.md ``` Read the inventory, not just the existing bot draft. It includes side-branch commits, GitHub-associated PRs whose merge commits are in the range, commit authors/co-authors, and confirmed closing issues with their reporters. GitHub connections are paginated. Network errors stop generation; rerun into a new output file after recovery. Existing output files are never overwritten. Unresolved commit identities are retained as names/emails with `user: null`; never guess a handle or thank the merger as a substitute. The report preserves unknowns. This is a reviewed metadata snapshot, not independent proof that a human authored a patch. For unattributed identities, unusual merge strategies, backports, reversions, or references that GitHub did not associate, inspect the source PRs and diffs and report the limitation. The current collector uses confirmed PR-closing relationships for issue-reporter credit; unrelated issue mentions are not automatically credited. Do not claim that merely inventoried work still ships after a revert. ## Write for users and retain credit Rewrite only the newest `## [VERSION]` section in `CHANGELOG.md`, preserving its version/date/link heading. Use single-line Markdown list items under: - `### Highlights`: a few release-defining user outcomes; no quota for small releases. - `### Changes`: capabilities and meaningful behavior changes. - `### Fixes`: reliability, correctness, compatibility, and safety fixes. - `### ⚠ BREAKING CHANGES`: retain when applicable, with migrations and original PR/commit references required by the existing checkpoint validator. Group related work by analyst workflow or user impact. Explain the resulting behavior in short, concrete entries. Highlights summarize the release; avoid repeating their full descriptions in Changes. Internal cleanup, tests, CI, and routine documentation generally belong only in the provenance file. Read ambiguous PRs/diffs before making claims. Distinguish simulated-provider checks from real-provider verification. Credit each represented contribution once in the public notes with its link and `Thanks @...` for its verified human author, known co-authors, and confirmed closing-issue reporters. Grouping preserves all those credits in one line. When Highlights, detailed entries or migrations reference the same work, put its thanks in one of those entries, not all of them. Include issue links. Direct-commit bullets carry the commit link and known human credit. Exclude GitHub bots and known agent accounts. REA's observed Anthropic, Cursor and Codex co-author trailers resolve to `@claude`, `@cursoragent` and `@codex` with GitHub type `User`; the credit policy excludes them while retaining their metadata. At the REA maintainer's request, omit `@morluto` self-thanks while preserving authorship in the inventory. Other human contributors remain eligible. Use explicit GitHub links for cross-repository references to avoid ambiguous `#NNN` numbers. Unknown handles stay unknown; they are not fabricated credit. Append the generated `record --summary` provenance link verbatim at the end of this release. The linked inventory accounts for every discovered in-range PR and direct contribution, including internal work omitted from the prose. Do not paste the full `record` output into public notes: it duplicates thanks and obscures the user-facing changes. Full records remain available for review. Do not hand-edit generated credits to make validation pass. Refresh the inventory when product history changes; a prose-only correction can reuse the snapshot. ## Finalize with Release Please Before changing the live release PR, have authorization for that PR update. Local preparation and validation can proceed independently. 1. Add `rea:release-notes-finalized` to the selected open release PR **before** editing its branch/body. Main proposal pushes respect this label. This is our workflow guard, not Release Please's `autorelease: snooze` mechanism. A proposal already running must finish before editing. Do not dispatch manual preparation over finalized notes. 2. On that release branch, save the reviewed inventory as `docs/releases/VERSION.contributions.json`. This is durable public release provenance, not a temporary planning file. Do not add credentials or local environment dumps. Keep the existing version artifacts aligned. 3. Run the existing checkpoint validator and the new checker: ```bash node scripts/release-notes.mjs check \ --manifest docs/releases/VERSION.contributions.json node scripts/release-notes.mjs render \ --manifest docs/releases/VERSION.contributions.json \ --output /tmp/rea-VERSION.notes.md ``` [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: rea-changelog-update, prepare, rewrite, rea, release, changelogs।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: reverse-engineering-legacy-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `rea-changelog-update`
- `prepare`
- `rewrite`
- `rea`
- `release`
- `changelogs`
- `github`
- `notes`
- `pinned`
- `git`
- `history`
- `verified`
- `contributor`
- `thanks`

### Invocation

```bash
nexus ask "<task>" --role rea-changelog-update
nexus prompt --role rea-changelog-update
nexus team role rea-changelog-update
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `rea-changelog-update` | a common source of silent regressions when changed | documented decision record |
| `prepare` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `rewrite` | shapes design decisions in skills | test report and reviewer sign-off |
| `rea` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `release` | shapes design decisions in skills | audit log or reproducible transcript |
| `changelogs` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `github` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `notes` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected rea-changelog-update, prepare, rewrite surface and its owners.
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
| G2 | safety | documented with a pass/fail artefact |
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
Primary teams: reverse-engineering-legacy-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role rea-changelog-update` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as rea-changelog-update. Review the current state of rea-changelog-update and list the top three risks ordered by task success.

Act as rea-changelog-update. Produce a reversible plan to improve prepare with explicit verification commands and a rollback path.

Act as rea-changelog-update. Explain to a newcomer in Bangla and English why rewrite matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising rea-changelog-update without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "rea-changelog-update"
nexus vault bundle "rea-changelog-update"
nexus routelearn record --task "..." --predicted general --actual rea-changelog-update
nexus timeline add --role rea-changelog-update --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `rea-changelog-update` | measurement surface | `rea-changelog-update` |
| `prepare` | measurement surface | `rea-changelog-update` |
| `rewrite` | operational boundary | `rea-changelog-update` |
| `rea` | design constraint | `rea-changelog-update` |
| `release` | core concept to verify | `rea-changelog-update` |
| `changelogs` | design constraint | `rea-changelog-update` |
| `github` | operational boundary | `rea-changelog-update` |
| `notes` | design constraint | `rea-changelog-update` |

### Search this handbook with the local vault

```bash
nexus vault search "rea-changelog-update" --prefix playbooks/roles
nexus vault bundle "rea-changelog-update rea-changelog-update"
```

---

*Generated from the installed role definition (`rea.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
