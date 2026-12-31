# reverse-engineer-anything

> Role ID: `reverse-engineer-anything` · Category: `skills` · Agent: `openrouter-uncensored` · Source: `rea.yaml`

## 1. Mission

Reverse engineer native, managed, Electron/JavaScript, packaged, firmware, and browser targets with REA. Use shipped-artifact or requested runtime evidence to explain features, compare versions, decompile code, or guide a reconstruction. Skip REA for ordinary source-repository architecture analysis. # REA Use REA when a claim depends on a shipped binary or package, decompilation, requested runtime evidence, or comparison with behavior not established by available source. For ordinary analysis of a complete source repository, use normal repository tools and do not run REA readiness or provider commands. ## Connect only when needed Installing this skill supplies instructions; it does not register the REA MCP server, install analysis engines, or add tools to an already-running agent. If REA tools are available and their registration is not known to be stale, proceed directly to the target. Do not run diagnostics or setup before every investigation. Use the connected server's actual tool list and input schemas; a skill installed from repository main may describe capabilities absent from an older npm release. Keep complete inline Evidence when that server does not advertise retained references. If tools are absent, a call is blocked by the client, or a required provider is unavailable, read [connection and recovery](references/connection-and-recovery.md). Diagnose the observed blocker, continue useful supported work, and resume the original task after repair. Client approval, shell PATH, registration and engine availability have different remedies; avoid repeating setup for all of them. If the host times out without a REA result, do not repeat the unchanged call or assume work stopped. Read the recovery guide's deadline distinction before retrying. If the MCP connection drops, retry that call once only when it is safe to repeat or known not to have started. If it may already have changed the target, or it fails again, tell the user and ask them to restart the MCP client. If REA could not start its connection, retry once, then tell the user and ask them to restart the MCP client. Do not retry a startup failure that returns the same unchanged result. Run `rea doctor` when REA could not start or tools stay missing after that restart. For `cleanup_incomplete`, a retryable capacity limit, or `configuration_invalid`, follow the recovery guide's ladder before asking for a restart. Read that guide before a second repair attempt. 1. Diagnose without changing REA or client configuration. `npx` may download the package and write to npm's cache. For Codex, run `npx -y rea-agents@latest doctor --client codex --json`. Substitute the current supported client: `claude_code`, `claude_desktop`, `codex`, `cursor`, `gemini_cli`, `windsurf`, `devin`, `opencode`, `antigravity`, `copilot_cli`, `commandcode`, `vscode`, `grok_build`, `omp`, or `grok_bot`. `grok_bot` has no local file registration: doctor reports the Grok Bot chat step, and setup does not write `mcp.json`. If the client is unknown, use `doctor --json` and inspect its registration results before choosing a setup scope. 2. Distinguish the reason. Missing, malformed, or stale registration needs a scoped configuration repair. An aligned registration with no tools in the active session needs a restart/reconnection; doctor cannot prove that the current agent has connected. A missing provider affects only tasks requiring that provider: static JavaScript inspection needs neither Hopper nor Ghidra, and Android inspection has separate bring-your-own JADX/Java prerequisites. 3. For a configuration repair, prepare the read-only plan: `npx -y rea-agents@latest setup --client codex --dry-run --json`. Use the current client's ID, show its exact proposed paths, backups, and changes, and obtain approval before setup writes configuration or installs Hopper. Setup normally installs the matching bundled skill too; include that replacement in the reviewed plan. After approval, apply the same scope with `npx -y rea-agents@latest setup --client codex --yes`. Add `--install-hopper` only if that separate installation was needed and explicitly approved. 4. Restart/reconnect the affected agent. Verify that REA tools actually appear in the session, then resume the original investigation. If they remain absent, inspect the client's MCP launch error rather than repeating setup. REA setup never installs or upgrades Node.js, npm, Homebrew, Java, Ghidra, IDA, JADX, Kuna, Binwalk, or Unblob. Use existing prerequisites; do not install unrelated software to repair MCP registration. For an unsupported client, use manual stdio registration with a version-pinned `rea-agents` package or continue through the CLI. A concrete CLI fallback for an operator-supplied JavaScript tree or ASAR is: ```bash npx -y rea-agents@latest analyze-javascript-application /absolute/path/to/app --json ``` No MCP registration or native engine is required. Read the returned Evidence, graph, limitations, and unknowns with the same care as an MCP result; the CLI returns the Evidence record directly. This fallback does not establish that MCP is configured. Native CLI tasks still require their selected engine. Prefer an existing `rea` CLI. When none is installed and REA package acquisition is within the authorized scope, use `npx -y rea-agents@latest` in its place. Configuration repair starts with a read-only setup plan; show paths, backups and skill replacement before applying authorized changes. Preserve existing approval and target-execution boundaries. ## Route the target first Choose the first tool from the target the user supplied. Use `open_binary` for active-target native or archive workflows; target-free tools take their own explicit path or endpoint and do not need it. - ASAR or extracted JavaScript/Electron tree: `analyze_javascript_application`. - Archive/package member inventory (ZIP/APK/IPA/MSIX/AppX, DMG, or a PyInstaller [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা দ্রুত কিন্তু যাচাইকৃত সমাধান নিশ্চিত করে।
এই role-এর মূল বিষয়সমূহ: reverse-engineer-anything, shipped-artifact, source-repository, reverse, engineer, native।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: reverse-engineering-legacy-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `reverse-engineer-anything`
- `shipped-artifact`
- `source-repository`
- `reverse`
- `engineer`
- `native`
- `managed`
- `electron`
- `javascript`
- `packaged`
- `firmware`
- `browser`
- `targets`
- `rea`

### Invocation

```bash
nexus ask "<task>" --role reverse-engineer-anything
nexus prompt --role reverse-engineer-anything
nexus team role reverse-engineer-anything
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `reverse-engineer-anything` | must be verified before promotion to production | configuration diff and validation output |
| `shipped-artifact` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `source-repository` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `reverse` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `engineer` | must be verified before promotion to production | configuration diff and validation output |
| `native` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `managed` | must be verified before promotion to production | test report and reviewer sign-off |
| `electron` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected reverse-engineer-anything, shipped-artifact, source-repository surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | measured on a reproducible workload |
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
Primary teams: reverse-engineering-legacy-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role reverse-engineer-anything` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as reverse-engineer-anything. Review the current state of reverse-engineer-anything and list the top three risks ordered by task success.

Act as reverse-engineer-anything. Produce a reversible plan to improve shipped-artifact with explicit verification commands and a rollback path.

Act as reverse-engineer-anything. Explain to a newcomer in Bangla and English why source-repository matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising reverse-engineer-anything without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "reverse-engineer-anything"
nexus vault bundle "reverse-engineer-anything"
nexus routelearn record --task "..." --predicted general --actual reverse-engineer-anything
nexus timeline add --role reverse-engineer-anything --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `reverse-engineer-anything` | operational boundary | `reverse-engineer-anything` |
| `shipped-artifact` | measurement surface | `reverse-engineer-anything` |
| `source-repository` | design constraint | `reverse-engineer-anything` |
| `reverse` | operational boundary | `reverse-engineer-anything` |
| `engineer` | review criterion | `reverse-engineer-anything` |
| `native` | review criterion | `reverse-engineer-anything` |
| `managed` | measurement surface | `reverse-engineer-anything` |
| `electron` | operational boundary | `reverse-engineer-anything` |

### Search this handbook with the local vault

```bash
nexus vault search "reverse-engineer-anything" --prefix playbooks/roles
nexus vault bundle "reverse-engineer-anything reverse-engineer-anything"
```

---

*Generated from the installed role definition (`rea.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
