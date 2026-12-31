# flutter-dart-code-review

> Role ID: `flutter-dart-code-review` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Library-agnostic Flutter/Dart code review checklist covering widget best practices, state management patterns (BLoC, Riverpod, Provider, GetX, MobX, Signals), Dart idioms, performance, accessibility, security, and clean architecture. Use when reviewing Flutter or Dart code, whatever state management library the project uses. # Flutter/Dart Code Review Best Practices Comprehensive, library-agnostic checklist for reviewing Flutter/Dart applications. These principles apply regardless of which state management solution, routing library, or DI framework is used. --- ## 1. General Project Health - [ ] Project follows consistent folder structure (feature-first or layer-first) - [ ] Proper separation of concerns: UI, business logic, data layers - [ ] No business logic in widgets; widgets are purely presentational - [ ] `pubspec.yaml` is clean — no unused dependencies, versions pinned appropriately - [ ] `analysis_options.yaml` includes a strict lint set with strict analyzer settings enabled - [ ] No `print()` statements in production code — use `dart:developer` `log()` or a logging package - [ ] Generated files (`.g.dart`, `.freezed.dart`, `.gr.dart`) are up-to-date or in `.gitignore` - [ ] Platform-specific code isolated behind abstractions --- ## 2. Dart Language Pitfalls - [ ] **Implicit dynamic**: Missing type annotations leading to `dynamic` — enable `strict-casts`, `strict-inference`, `strict-raw-types` - [ ] **Null safety misuse**: Excessive `!` (bang operator) instead of proper null checks or Dart 3 pattern matching (`if (value case var v?)`) - [ ] **Type promotion failures**: Using `this.field` where local variable promotion would work - [ ] **Catching too broadly**: `catch (e)` without `on` clause; always specify exception types - [ ] **Catching `Error`**: `Error` subtypes indicate bugs and should not be caught - [ ] **Unused `async`**: Functions marked `async` that never `await` — unnecessary overhead - [ ] **`late` overuse**: `late` used where nullable or constructor initialization would be safer; defers errors to runtime - [ ] **String concatenation in loops**: Use `StringBuffer` instead of `+` for iterative string building - [ ] **Mutable state in `const` contexts**: Fields in `const` constructor classes should not be mutable - [ ] **Ignoring `Future` return values**: Use `await` or explicitly call `unawaited()` to signal intent - [ ] **`var` where `final` works**: Prefer `final` for locals and `const` for compile-time constants - [ ] **Relative imports**: Use `package:` imports for consistency - [ ] **Mutable collections exposed**: Public APIs should return unmodifiable views, not raw `List`/`Map` - [ ] **Missing Dart 3 pattern matching**: Prefer switch expressions and `if-case` over verbose `is` checks and manual casting - [ ] **Throwaway classes for multiple returns**: Use Dart 3 records `(String, int)` instead of single-use DTOs - [ ] **`print()` in production code**: Use `dart:developer` `log()` or the project's logging package; `print()` has no log levels and cannot be filtered --- ## 3. Widget Best Practices ### Widget decomposition: - [ ] No single widget with a `build()` method exceeding ~80-100 lines - [ ] Widgets split by encapsulation AND by how they change (rebuild boundaries) - [ ] Private `_build*()` helper methods that return widgets are extracted to separate widget classes (enables element reuse, const propagation, and framework optimizations) - [ ] Stateless widgets preferred over Stateful where no mutable local state is needed - [ ] Extracted widgets are in separate files when reusable ### Const usage: - [ ] `const` constructors used wherever possible — prevents unnecessary rebuilds - [ ] `const` literals for collections that don't change (`const []`, `const {}`) - [ ] Constructor is declared `const` when all fields are final ### Key usage: - [ ] `ValueKey` used in lists/grids to preserve state across reorders - [ ] `GlobalKey` used sparingly — only when accessing state across the tree is truly needed - [ ] `UniqueKey` avoided in `build()` — it forces rebuild every frame - [ ] `ObjectKey` used when identity is based on a data object rather than a single value ### Theming & design system: - [ ] Colors come from `Theme.of(context).colorScheme` — no hardcoded `Colors.red` or hex values - [ ] Text styles come from `Theme.of(context).textTheme` — no inline `TextStyle` with raw font sizes - [ ] Dark mode compatibility verified — no assumptions about light background - [ ] Spacing and sizing use consistent design tokens or constants, not magic numbers ### Build method complexity: - [ ] No network calls, file I/O, or heavy computation in `build()` - [ ] No `Future.then()` or `async` work in `build()` - [ ] No subscription creation (`.listen()`) in `build()` - [ ] `setState()` localized to smallest possible subtree --- ## 4. State Management (Library-Agnostic) These principles apply to all Flutter state management solutions (BLoC, Riverpod, Provider, GetX, MobX, Signals, ValueNotifier, etc.). ### Architecture: - [ ] Business logic lives outside the widget layer — in a state management component (BLoC, Notifier, Controller, Store, ViewModel, etc.) - [ ] State managers receive dependencies via injection, not by constructing them internally - [ ] A service or repository layer abstracts data sources — widgets and state managers should not call APIs or databases directly - [ ] State managers have a single responsibility — no "god" managers handling unrelated concerns - [ ] Cross-component dependencies follow the solution's conventions: - In **Riverpod**: providers depending on providers via `ref.watch` is expected — flag only circular or overly tangled chains - In **BLoC**: blocs should not directly depend on other blocs — prefer shared repositories or presentation-layer coordination - In other solutions: follow the documented conventions for inter-component communication [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: deliberate; verification style: peer review before merge.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: flutter-dart-code-review, library-agnostic, flutter, dart, code, review।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: mobile-cross-platform-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `flutter-dart-code-review`
- `library-agnostic`
- `flutter`
- `dart`
- `code`
- `review`
- `checklist`
- `covering`
- `widget`
- `practices`
- `state`
- `management`
- `patterns`
- `bloc`

### Invocation

```bash
nexus ask "<task>" --role flutter-dart-code-review
nexus prompt --role flutter-dart-code-review
nexus team role flutter-dart-code-review
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `flutter-dart-code-review` | provides a measurable signal for acceptance criteria | documented decision record |
| `library-agnostic` | shapes design decisions in skills | configuration diff and validation output |
| `flutter` | must be verified before promotion to production | documented decision record |
| `dart` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `code` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `review` | directly affects reliability and user-visible behaviour | documented decision record |
| `checklist` | shapes design decisions in skills | configuration diff and validation output |
| `covering` | provides a measurable signal for acceptance criteria | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected flutter-dart-code-review, library-agnostic, flutter surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run peer review before merge.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | no regression versus the established baseline |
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

Escalate when an irreversible action is requested without approval.
Primary teams: mobile-cross-platform-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role flutter-dart-code-review` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as flutter-dart-code-review. Review the current state of flutter-dart-code-review and list the top three risks ordered by task success.

Act as flutter-dart-code-review. Produce a reversible plan to improve library-agnostic with explicit verification commands and a rollback path.

Act as flutter-dart-code-review. Explain to a newcomer in Bangla and English why flutter matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising flutter-dart-code-review without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "flutter-dart-code-review"
nexus vault bundle "flutter-dart-code-review"
nexus routelearn record --task "..." --predicted general --actual flutter-dart-code-review
nexus timeline add --role flutter-dart-code-review --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `flutter-dart-code-review` | measurement surface | `flutter-dart-code-review` |
| `library-agnostic` | operational boundary | `flutter-dart-code-review` |
| `flutter` | review criterion | `flutter-dart-code-review` |
| `dart` | review criterion | `flutter-dart-code-review` |
| `code` | measurement surface | `flutter-dart-code-review` |
| `review` | operational boundary | `flutter-dart-code-review` |
| `checklist` | design constraint | `flutter-dart-code-review` |
| `covering` | core concept to verify | `flutter-dart-code-review` |

### Search this handbook with the local vault

```bash
nexus vault search "flutter-dart-code-review" --prefix playbooks/roles
nexus vault bundle "flutter-dart-code-review flutter-dart-code-review"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
