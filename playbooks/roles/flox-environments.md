# flox-environments

> Role ID: `flox-environments` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Create reproducible, cross-platform (macOS/Linux) development environments with Flox, a declarative Nix-based environment manager. Use when setting up project toolchains, installing system-level dependencies (compilers, databases, native libs), pinning exact package versions for a team, onboarding developers, running local services (PostgreSQL, Redis, Kafka), or solving 'works on my machine' probl [... truncated on import] # Flox Environments Flox creates reproducible development environments defined in a single TOML manifest. Every developer on the team gets identical packages, tools, and configuration — across macOS and Linux — without containers or VMs. Built on Nix with access to over 150,000 packages. ## When to Activate Use this skill when the user has an environment management problem — even if they haven't mentioned Flox. Flox is the right tool when: - The project needs **system-level packages** (compilers, databases, CLI tools) alongside language-specific dependencies - **Reproducibility matters** — the setup should work identically on a teammate's machine, in CI, or on a fresh laptop - The user needs **multiple tools to coexist** — e.g., Python 3.11 + PostgreSQL 16 + Redis + Node.js in one environment - **Cross-platform support** is needed (macOS and Linux from the same config) - **AI agents need to install tools** — Flox lets agents add packages to a project-scoped environment without sudo, system pollution, or sandbox restrictions If the user just needs a single language runtime with no system dependencies, standard tooling (nvm, pyenv, rustup alone) may suffice. If they need full OS-level isolation, containers might be more appropriate. Flox sits in the sweet spot: declarative, reproducible environments without container overhead. **Prerequisite:** Flox must be installed first — see [flox.dev/docs](https://flox.dev/docs/install-flox/install/) for macOS, Linux, and Docker. ## Core Concepts Flox environments are defined in `.flox/env/manifest.toml` and activated with `flox activate`. The manifest declares packages, environment variables, setup hooks, and shell configuration — everything needed to reproduce the environment anywhere. **Key paths:** - `.flox/env/manifest.toml` — Environment definition (commit this) - `$FLOX_ENV` — Runtime path to installed packages (like `/usr` — contains `bin/`, `lib/`, `include/`) - `$FLOX_ENV_CACHE` — Persistent local storage for caches, venvs, data (survives rebuilds) - `$FLOX_ENV_PROJECT` — Project root directory (where `.flox/` lives) ## Essential Commands ```bash flox init # Create new environment flox search <package> [--all] # Search for packages flox show <package> # Show available versions flox install <package> # Add a package flox list # List installed packages flox activate # Enter environment flox activate -- <cmd> # Run a command in the environment without a subshell flox edit # Edit manifest interactively ``` ## Manifest Structure ```toml # .flox/env/manifest.toml [install] # Packages to install — the core of the environment ripgrep.pkg-path = "ripgrep" jq.pkg-path = "jq" [vars] # Static environment variables DATABASE_URL = "postgres://localhost:5432/myapp" [hook] # Non-interactive setup scripts (run every activation) on-activate = """ echo "Environment ready" """ [profile] # Shell functions and aliases (available in interactive shell) common = """ alias dev="npm run dev" """ [options] # Supported platforms systems = ["x86_64-linux", "aarch64-linux", "x86_64-darwin", "aarch64-darwin"] ``` ## Package Installation Patterns ### Basic Installation ```toml [install] nodejs.pkg-path = "nodejs" python.pkg-path = "python311" rustup.pkg-path = "rustup" ``` ### Version Pinning ```toml [install] nodejs.pkg-path = "nodejs" nodejs.version = "^20.0" # Semver range: latest 20.x postgres.pkg-path = "postgresql" postgres.version = "16.2" # Exact version ``` ### Platform-Specific Packages ```toml [install] # Linux-only tools valgrind.pkg-path = "valgrind" valgrind.systems = ["x86_64-linux", "aarch64-linux"] # macOS frameworks Security.pkg-path = "darwin.apple_sdk.frameworks.Security" Security.systems = ["x86_64-darwin", "aarch64-darwin"] # GNU tools on macOS (where BSD defaults differ) coreutils.pkg-path = "coreutils" coreutils.systems = ["x86_64-darwin", "aarch64-darwin"] ``` ### Resolving Package Conflicts When two packages install the same binary, use `priority` (lower number wins): ```toml [install] gcc.pkg-path = "gcc12" gcc.priority = 3 clang.pkg-path = "clang_18" clang.priority = 5 # gcc wins file conflicts ``` Use `pkg-group` to group packages that should resolve versions together: ```toml [install] python.pkg-path = "python311" python.pkg-group = "python-stack" pip.pkg-path = "python311Packages.pip" pip.pkg-group = "python-stack" # Resolves together with python ``` ## Language-Specific Recipes ### Python with uv ```toml [install] python.pkg-path = "python311" uv.pkg-path = "uv" [vars] UV_CACHE_DIR = "$FLOX_ENV_CACHE/uv-cache" PIP_CACHE_DIR = "$FLOX_ENV_CACHE/pip-cache" [hook] on-activate = """ venv="$FLOX_ENV_CACHE/venv" if [ ! -d "$venv" ]; then uv venv "$venv" --python python3 fi if [ -f "$venv/bin/activate" ]; then source "$venv/bin/activate" fi if [ -f requirements.txt ] && [ ! -f "$FLOX_ENV_CACHE/.deps_installed" ]; then uv pip install --python "$venv/bin/python" -r requirements.txt --quiet touch "$FLOX_ENV_CACHE/.deps_installed" fi """ ``` ### Node.js ```toml [install] nodejs.pkg-path = "nodejs" nodejs.version = "^20.0" [hook] on-activate = """ if [ -f package.json ] && [ ! -d node_modules ]; then npm install --silent fi """ ``` ### Rust ```toml [install] rustup.pkg-path = "rustup" pkg-config.pkg-path = "pkg-config" openssl.pkg-path = "openssl" [vars] RUSTUP_HOME = "$FLOX_ENV_CACHE/rustup" [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: adversarial; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: flox-environments, cross-platform, nix-based, system-level, reproducible, macos।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `flox-environments`
- `cross-platform`
- `nix-based`
- `system-level`
- `reproducible`
- `macos`
- `linux`
- `development`
- `environments`
- `flox`
- `declarative`
- `environment`
- `manager`
- `setting`

### Invocation

```bash
nexus ask "<task>" --role flox-environments
nexus prompt --role flox-environments
nexus team role flox-environments
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `flox-environments` | a common source of silent regressions when changed | configuration diff and validation output |
| `cross-platform` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `nix-based` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `system-level` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `reproducible` | directly affects reliability and user-visible behaviour | documented decision record |
| `macos` | shapes design decisions in skills | audit log or reproducible transcript |
| `linux` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `development` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected flox-environments, cross-platform, nix-based surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | within the team's error budget and SLO |
| G3 | clarity | verified both in CI and on a realistic sample |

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
Primary teams: platform-infrastructure-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role flox-environments` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as flox-environments. Review the current state of flox-environments and list the top three risks ordered by task success.

Act as flox-environments. Produce a reversible plan to improve cross-platform with explicit verification commands and a rollback path.

Act as flox-environments. Explain to a newcomer in Bangla and English why nix-based matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising flox-environments without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "flox-environments"
nexus vault bundle "flox-environments"
nexus routelearn record --task "..." --predicted general --actual flox-environments
nexus timeline add --role flox-environments --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `flox-environments` | measurement surface | `flox-environments` |
| `cross-platform` | measurement surface | `flox-environments` |
| `nix-based` | core concept to verify | `flox-environments` |
| `system-level` | core concept to verify | `flox-environments` |
| `reproducible` | core concept to verify | `flox-environments` |
| `macos` | operational boundary | `flox-environments` |
| `linux` | review criterion | `flox-environments` |
| `development` | measurement surface | `flox-environments` |

### Search this handbook with the local vault

```bash
nexus vault search "flox-environments" --prefix playbooks/roles
nexus vault bundle "flox-environments flox-environments"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
