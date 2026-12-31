# instinct-status

> Role ID: `instinct-status` · Category: `commands` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Show learned instincts (project + global) with confidence # Instinct Status Command Shows learned instincts for the current project plus global instincts, grouped by domain. ## Implementation Run the instinct CLI, resolving the active ECC plugin root the same way `hooks/hooks.json` and the other slash commands (`/sessions`, `/skill-health`) do — env var → standard install → known plugin roots → plugin cache → fallback. This avoids the divergence that happens when `CLAUDE_PLUGIN_ROOT` is unset while a legacy `~/.claude/skills/continuous-learning-v2/` directory still exists (#2037). ```bash ECC_ROOT="$(node -e "var r=(function(){var p=require('path'),f=require('fs'),o=require('os');var e=process.env.CLAUDE_PLUGIN_ROOT;if(e&&e.trim())return e.trim();var d=(process.env.CLAUDE_CONFIG_DIR||'').trim()||p.join(o.homedir(),'.claude');if(d==='~')d=o.homedir();else if(d.charAt(0)==='~'&&(d.charAt(1)==='/'||d.charCodeAt(1)===92))d=p.join(o.homedir(),d.slice(2));d=p.resolve(d);function L(x){try{return require(p.join(x,'scripts','lib','resolve-ecc-root')).resolveEccRoot()}catch(_){return null}}var r=L(d);if(r)return r;var s=['ecc','ecc@ecc','marketplaces/ecc','everything-claude-code','everything-claude-code@everything-claude-code','marketplaces/everything-claude-code'];for(var i=0;i<s.length;i++){r=L(p.join(d,'plugins',s[i]));if(r)return r}function D(x){try{return f.readdirSync(x,{withFileTypes:true}).filter(function(z){return z.isDirectory()}).map(function(z){return z.name})}catch(e){if(e.code==='ENOENT')return [];throw e}}var g=['ecc','everything-claude-code'];for(var j=0;j<g.length;j++){var c=p.join(d,'plugins','cache',g[j]);var O=D(c);for(var k=0;k<O.length;k++){var q=p.join(c,O[k]);var V=D(q);for(var m=0;m<V.length;m++){r=L(p.join(q,V[m]));if(r)return r}}}return d})();console.log(r)")" && python3 "$ECC_ROOT/skills/continuous-learning-v2/scripts/instinct-cli.py" status ``` ## Usage ``` /instinct-status ``` ## What to Do 1. Detect current project context (git remote/path hash) 2. Read project instincts from `~/.claude/homunculus/projects/<project-id>/instincts/` 3. Read global instincts from `~/.claude/homunculus/instincts/` 4. Merge with precedence rules (project overrides global when IDs collide) 5. Display grouped by domain with confidence bars and observation stats ## Output Format ``` ============================================================ INSTINCT STATUS - 12 total ============================================================ Project: my-app (a1b2c3d4e5f6) Project instincts: 8 Global instincts: 4 ## PROJECT-SCOPED (my-app) ### WORKFLOW (3) ███████░░░ 70% grep-before-edit [project] trigger: when modifying code ## GLOBAL (apply to all projects) ### SECURITY (2) █████████░ 85% validate-user-input [global] trigger: when handling user input ```

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: instinct-status, show, learned, instincts, project, global।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: ecc-command-evolution-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `instinct-status`
- `show`
- `learned`
- `instincts`
- `project`
- `global`
- `confidence`
- `show learned`
- `learned instincts`
- `instincts project`
- `project global`
- `global confidence`

### Invocation

```bash
nexus ask "<task>" --role instinct-status
nexus prompt --role instinct-status
nexus team role instinct-status
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `instinct-status` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `show` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `learned` | shapes design decisions in commands | test report and reviewer sign-off |
| `instincts` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `project` | must be verified before promotion to production | configuration diff and validation output |
| `global` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `confidence` | provides a measurable signal for acceptance criteria | documented decision record |
| `show learned` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected instinct-status, show, learned surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | measured on a reproducible workload |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: ecc-command-evolution-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role instinct-status` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as instinct-status. Review the current state of instinct-status and list the top three risks ordered by task success.

Act as instinct-status. Produce a reversible plan to improve show with explicit verification commands and a rollback path.

Act as instinct-status. Explain to a newcomer in Bangla and English why learned matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising instinct-status without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "instinct-status"
nexus vault bundle "instinct-status"
nexus routelearn record --task "..." --predicted general --actual instinct-status
nexus timeline add --role instinct-status --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `instinct-status` | design constraint | `instinct-status` |
| `show` | review criterion | `instinct-status` |
| `learned` | core concept to verify | `instinct-status` |
| `instincts` | core concept to verify | `instinct-status` |
| `project` | design constraint | `instinct-status` |
| `global` | core concept to verify | `instinct-status` |
| `confidence` | operational boundary | `instinct-status` |
| `show learned` | review criterion | `instinct-status` |

### Search this handbook with the local vault

```bash
nexus vault search "instinct-status" --prefix playbooks/roles
nexus vault bundle "instinct-status instinct-status"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
