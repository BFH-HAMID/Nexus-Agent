# tinystruct-patterns

> Role ID: `tinystruct-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Expert guidance for developing with the tinystruct Java framework. Use when working on the tinystruct codebase or any project built on tinystruct — including generating the bin/dispatcher and bin/dispatcher.cmd launcher scripts when a project lacks them, creating Application classes, @Action-mapped routes, unit tests, ActionRegistry, HTTP/CLI dual-mode handling, the built-in HTTP server, the event [... truncated on import] # tinystruct Development Patterns Architecture and implementation patterns for building modules with the **tinystruct** Java framework – a lightweight, high-performance framework that treats CLI and HTTP as equal citizens, requiring no `main()` method and minimal configuration. ## Core Principle **CLI and HTTP are equal citizens.** Every method annotated with `@Action` should ideally be runnable from both a terminal and a web browser without modification. This "dual-mode" capability is the core design philosophy of tinystruct. ## Primary Development Tool: `bin/dispatcher` **`bin/dispatcher` is the default, highest-priority tool for developing, running, testing, and debugging a tinystruct application — reach for it before an IDE run configuration, a hand-written `main()`, curl, or a browser.** Because every `@Action` is dual-mode by design, `bin/dispatcher` lets you exercise routing, argument binding, and business logic directly from the terminal, with the fastest possible feedback loop and no server/browser required. ```bash # Run any @Action directly - the fastest way to verify a new action works # (the class must be imported; see --import or default.import.applications in application.properties) bin/dispatcher greet/James --import com.example.MyService bin/dispatcher echo --words "Praise the Lord" # Start the HTTP server when you need the web-facing counterpart bin/dispatcher start --import org.tinystruct.system.HttpServer # Import additional Application/MCP classes for the current run # (one --import per class; a comma-separated list fails with ClassNotFoundException) bin/dispatcher start --import org.tinystruct.system.HttpServer --import com.example.MyService # Discover what's available bin/dispatcher --help bin/dispatcher --version ``` Default to this workflow: implement the `@Action`, run it immediately via `bin/dispatcher <action>` to confirm it behaves correctly in CLI mode, and only start the HTTP server (also via `bin/dispatcher start ...`) once you need to verify the web-facing path (e.g. `mode = Mode.HTTP_POST`, sessions, file uploads). Never hardcode a `main(String[] args)` as an app's entry point — `bin/dispatcher` (or `bin/dispatcher.cmd` on Windows) is the one entry point for every module. ### Generating `bin/dispatcher` and `bin/dispatcher.cmd` Every tinystruct project needs its launcher in `bin/`. **The framework generates it — never write it by hand, and never copy it from another project or substitute a `main()`.** `ApplicationManager.init()` writes the launcher for the current operating system into `bin/` under the working directory whenever it is missing, from templates inside the tinystruct jar, with that jar's version filled in. Line endings and the executable bit are already right. **1. Find the tinystruct version** the project builds against: the `<tinystruct.version>` property or the `org.tinystruct:tinystruct` dependency in `pom.xml`. The jar must be reachable, in `~/.m2/repository/org/tinystruct/tinystruct/<version>/` (run `mvn dependency:resolve` if it is not) or in the project's `lib/`. **2. From the project root, run the framework once:** ```bash java -cp ~/.m2/repository/org/tinystruct/tinystruct/<version>/tinystruct-<version>.jar \ org.tinystruct.system.Dispatcher --version ``` Replace `<version>` with the version found in step 1. On Windows use `%USERPROFILE%\.m2\repository\org\tinystruct\tinystruct\<version>\tinystruct-<version>.jar` and the same class. This creates **only the script for the OS you ran it on**, and only if it is not already there: | Run on | Creates | |---|---| | Linux, macOS | `bin/dispatcher` (executable, LF) | | Windows | `bin\dispatcher.cmd` (CRLF) | **3. Verify.** From the project root run `bin/dispatcher --version` (Windows: `bin\dispatcher.cmd --version`). It prints `Dispatcher (cli) (built on tinystruct-<version>)`, and the `VERSION` inside the script equals the jar's version. Then `bin/dispatcher --help` lists the commands and every imported action. Show the user the file you created. **4. Get both scripts by running step 2 on each OS**, or let a teammate or CI on the other OS run it and commit the result. Commit both, so a checkout on either OS works. Do not try to fake the other OS with `-Dos.name=…`: on Windows it fails (`UnsupportedOperationException` from `setPosixFilePermissions`) and leaves an empty `bin/dispatcher`. Recommended `.gitattributes`, so a checkout does not corrupt the line endings: ``` bin/dispatcher text eol=lf bin/dispatcher.cmd text eol=crlf ``` **Upgrading tinystruct:** change the version in `pom.xml`, delete the old script, and repeat step 2 with the new jar. Alternatively `bin/dispatcher update` checks Maven Central for the latest release, upgrades the project's dependency and regenerates the script with force; it needs the network, edits the `pom.xml`, and goes to the *latest* version, not a chosen one. **It also happens implicitly.** Any code that reaches `ApplicationManager.init()` (the dispatcher itself, or `ApplicationManager.install(app, config)` in a unit test) creates the script in the *current directory* if it is missing. If unit tests scatter `bin/dispatcher.cmd` into module directories, run them from the build directory: in the surefire configuration set `<workingDirectory>${project.build.directory}</workingDirectory>`. **What the scripts do**, which explains most problems: - Run them **from the project root**: the shell script takes the current directory as the root, the `.cmd` takes the parent of `bin/`. [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: tinystruct-patterns, dispatcher.cmd, action-mapped, dual-mode, built-in, guidance।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: specialized-platform-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `tinystruct-patterns`
- `dispatcher.cmd`
- `action-mapped`
- `dual-mode`
- `built-in`
- `guidance`
- `developing`
- `tinystruct`
- `java`
- `framework`
- `working`
- `codebase`
- `project`
- `built`

### Invocation

```bash
nexus ask "<task>" --role tinystruct-patterns
nexus prompt --role tinystruct-patterns
nexus team role tinystruct-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `tinystruct-patterns` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `dispatcher.cmd` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `action-mapped` | shapes design decisions in skills | audit log or reproducible transcript |
| `dual-mode` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `built-in` | shapes design decisions in skills | test report and reviewer sign-off |
| `guidance` | shapes design decisions in skills | documented decision record |
| `developing` | a common source of silent regressions when changed | documented decision record |
| `tinystruct` | shapes design decisions in skills | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected tinystruct-patterns, dispatcher.cmd, action-mapped surface and its owners.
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
| G2 | safety | verified both in CI and on a realistic sample |
| G3 | clarity | within the team's error budget and SLO |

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
Primary teams: specialized-platform-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role tinystruct-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as tinystruct-patterns. Review the current state of tinystruct-patterns and list the top three risks ordered by task success.

Act as tinystruct-patterns. Produce a reversible plan to improve dispatcher.cmd with explicit verification commands and a rollback path.

Act as tinystruct-patterns. Explain to a newcomer in Bangla and English why action-mapped matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising tinystruct-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "tinystruct-patterns"
nexus vault bundle "tinystruct-patterns"
nexus routelearn record --task "..." --predicted general --actual tinystruct-patterns
nexus timeline add --role tinystruct-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `tinystruct-patterns` | design constraint | `tinystruct-patterns` |
| `dispatcher.cmd` | measurement surface | `tinystruct-patterns` |
| `action-mapped` | core concept to verify | `tinystruct-patterns` |
| `dual-mode` | review criterion | `tinystruct-patterns` |
| `built-in` | design constraint | `tinystruct-patterns` |
| `guidance` | core concept to verify | `tinystruct-patterns` |
| `developing` | review criterion | `tinystruct-patterns` |
| `tinystruct` | design constraint | `tinystruct-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "tinystruct-patterns" --prefix playbooks/roles
nexus vault bundle "tinystruct-patterns tinystruct-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
