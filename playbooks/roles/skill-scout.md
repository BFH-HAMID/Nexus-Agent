# skill-scout

> Role ID: `skill-scout` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Search existing local, marketplace, GitHub, and web skill sources before creating a new skill. Use when the user wants to create, build, fork, or find a skill for a workflow. # Skill Scout Use this skill before creating a new skill. The goal is to avoid duplicating existing community or marketplace work, while still vetting anything external before adoption. Source: salvaged from stale community PR #1232 by `redminwang`. ## When to Use - The user says "create a skill", "build a skill", "make a skill", or "new skill". - The user asks "is there a skill for X?" or "does a skill exist that does Y?" - The user describes a workflow and you are about to suggest creating a new skill. - The user wants to fork or extend an existing skill. If the user explicitly says to skip search or create from scratch, acknowledge that and proceed with the requested creation workflow. ## How It Works ### Step 1 - Capture Intent Extract: - The task the skill should perform. - The trigger conditions for using it. - The domain, tools, frameworks, or data sources involved. - Three to five search keywords plus useful synonyms. ### Step 2 - Search Local Sources Search installed and marketplace skill names first. Local sources are preferred because they are already part of the user's environment. ```bash find ~/.claude/skills -maxdepth 2 -name SKILL.md 2>/dev/null | grep -iE "keyword|synonym" find ~/.claude/plugins/marketplaces -path '*/skills/*/SKILL.md' 2>/dev/null | grep -iE "keyword|synonym" ``` Then search frontmatter descriptions: ```bash grep -RilE "keyword|synonym" ~/.claude/skills ~/.claude/plugins/marketplaces 2>/dev/null ``` ### Step 3 - Search Remote Sources Use available GitHub and web search tools. Prefer concise queries: ```bash gh search repos "claude code skill keyword" --limit 10 --sort stars gh search code "name: keyword" --filename SKILL.md --limit 10 ``` For web search, use at most three targeted queries such as: ```text "claude code skill" keyword "SKILL.md" keyword "affaan-m/ECC" keyword ``` ### Step 4 - Vet External Matches Before recommending any external skill for adoption or forking: - Read the `SKILL.md` frontmatter and instructions. - Look for unexpected shell commands, file writes, network calls, credential handling, or package installs. - Check whether the repository appears maintained. - Prefer copying into a fresh local branch and reviewing the diff over editing marketplace originals. ### Step 5 - Rank Results Rank candidates by: 1. Exact keyword match in the skill name. 2. Keyword or synonym match in description. 3. Local installed or marketplace source. 4. Maintained GitHub source with recent activity. 5. Web-only mention. Cap the final list at 10 results. ### Step 6 - Present Decision Options Give the user a short table: | Option | Meaning | | --- | --- | | Use existing | Invoke or install a matching skill as-is. | | Fork or extend | Copy the closest skill and modify it. | | Create fresh | Build a new skill after confirming no close match exists. | Only create a new skill after the user chooses that path or after the search finds no close match. ## Examples ### Result Table ```markdown | # | Skill | Source | Why it matches | Gap | | --- | --- | --- | --- | --- | | 1 | article-writing | Local ECC | Drafts articles and guides | Not focused on release notes | | 2 | content-engine | Local ECC | Multi-format content workflow | Heavier than needed | | 3 | blog-writer | GitHub | Blog writing skill with recent commits | Needs security review | ``` ### User-Facing Summary ```markdown I found two close local matches and one external candidate. The closest fit is `article-writing`; it covers drafting and revision, but it does not include the release-note checklist you asked for. I can either use it as-is, fork it into a release-note variant, or create a fresh skill. ``` ## Anti-Patterns - Do not jump directly to new skill creation when a search is reasonable. - Do not install external skills without reading them first. - Do not present a long unranked list of weak matches. - Do not treat web-only mentions as trusted sources. - Do not edit installed marketplace originals in place. ## Related - `search-first` - General search-before-building workflow. - `skill-stocktake` - Audit installed skills for health, duplicates, and gaps. - `agent-sort` - Categorize and organize existing agents and skills.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: methodical; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: skill-scout, search, existing, local, marketplace, github।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: agent-orchestration-meta-ai-team, open-source-community-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `skill-scout`
- `search`
- `existing`
- `local`
- `marketplace`
- `github`
- `web`
- `sources`
- `before`
- `user`
- `wants`
- `fork`
- `find`
- `workflow`

### Invocation

```bash
nexus ask "<task>" --role skill-scout
nexus prompt --role skill-scout
nexus team role skill-scout
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `skill-scout` | directly affects reliability and user-visible behaviour | documented decision record |
| `search` | provides a measurable signal for acceptance criteria | documented decision record |
| `existing` | a common source of silent regressions when changed | configuration diff and validation output |
| `local` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `marketplace` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `github` | provides a measurable signal for acceptance criteria | documented decision record |
| `web` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `sources` | a common source of silent regressions when changed | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected skill-scout, search, existing surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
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

Escalate when an irreversible action is requested without approval.
Primary teams: agent-orchestration-meta-ai-team, open-source-community-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role skill-scout` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as skill-scout. Review the current state of skill-scout and list the top three risks ordered by task success.

Act as skill-scout. Produce a reversible plan to improve search with explicit verification commands and a rollback path.

Act as skill-scout. Explain to a newcomer in Bangla and English why existing matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising skill-scout without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "skill-scout"
nexus vault bundle "skill-scout"
nexus routelearn record --task "..." --predicted general --actual skill-scout
nexus timeline add --role skill-scout --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `skill-scout` | core concept to verify | `skill-scout` |
| `search` | review criterion | `skill-scout` |
| `existing` | measurement surface | `skill-scout` |
| `local` | review criterion | `skill-scout` |
| `marketplace` | core concept to verify | `skill-scout` |
| `github` | review criterion | `skill-scout` |
| `web` | measurement surface | `skill-scout` |
| `sources` | operational boundary | `skill-scout` |

### Search this handbook with the local vault

```bash
nexus vault search "skill-scout" --prefix playbooks/roles
nexus vault bundle "skill-scout skill-scout"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
