# swift-concurrency-6-2

> Role ID: `swift-concurrency-6-2` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Swift 6.2 Approachable Concurrency — single-threaded by default, @concurrent for explicit background offloading, isolated conformances for main actor types. Use when adopting Swift 6.2 concurrency — offloading with @concurrent or resolving main-actor isolation. # Swift 6.2 Approachable Concurrency Patterns for adopting Swift 6.2's concurrency model where code runs single-threaded by default and concurrency is introduced explicitly. Eliminates common data-race errors without sacrificing performance. ## When to Activate - Migrating Swift 5.x or 6.0/6.1 projects to Swift 6.2 - Resolving data-race safety compiler errors - Designing MainActor-based app architecture - Offloading CPU-intensive work to background threads - Implementing protocol conformances on MainActor-isolated types - Enabling Approachable Concurrency build settings in Xcode 26 ## Core Problem: Implicit Background Offloading In Swift 6.1 and earlier, async functions could be implicitly offloaded to background threads, causing data-race errors even in seemingly safe code: ```swift // Swift 6.1: ERROR @MainActor final class StickerModel { let photoProcessor = PhotoProcessor() func extractSticker(_ item: PhotosPickerItem) async throws -> Sticker? { guard let data = try await item.loadTransferable(type: Data.self) else { return nil } // Error: Sending 'self.photoProcessor' risks causing data races return await photoProcessor.extractSticker(data: data, with: item.itemIdentifier) } } ``` Swift 6.2 fixes this: async functions stay on the calling actor by default. ```swift // Swift 6.2: OK — async stays on MainActor, no data race @MainActor final class StickerModel { let photoProcessor = PhotoProcessor() func extractSticker(_ item: PhotosPickerItem) async throws -> Sticker? { guard let data = try await item.loadTransferable(type: Data.self) else { return nil } return await photoProcessor.extractSticker(data: data, with: item.itemIdentifier) } } ``` ## Core Pattern — Isolated Conformances MainActor types can now conform to non-isolated protocols safely: ```swift protocol Exportable { func export() } // Swift 6.1: ERROR — crosses into main actor-isolated code // Swift 6.2: OK with isolated conformance extension StickerModel: @MainActor Exportable { func export() { photoProcessor.exportAsPNG() } } ``` The compiler ensures the conformance is only used on the main actor: ```swift // OK — ImageExporter is also @MainActor @MainActor struct ImageExporter { var items: [any Exportable] mutating func add(_ item: StickerModel) { items.append(item) // Safe: same actor isolation } } // ERROR — nonisolated context can't use MainActor conformance nonisolated struct ImageExporter { var items: [any Exportable] mutating func add(_ item: StickerModel) { items.append(item) // Error: Main actor-isolated conformance cannot be used here } } ``` ## Core Pattern — Global and Static Variables Protect global/static state with MainActor: ```swift // Swift 6.1: ERROR — non-Sendable type may have shared mutable state final class StickerLibrary { static let shared: StickerLibrary = .init() // Error } // Fix: Annotate with @MainActor @MainActor final class StickerLibrary { static let shared: StickerLibrary = .init() // OK } ``` ### MainActor Default Inference Mode Swift 6.2 introduces a mode where MainActor is inferred by default — no manual annotations needed: ```swift // With MainActor default inference enabled: final class StickerLibrary { static let shared: StickerLibrary = .init() // Implicitly @MainActor } final class StickerModel { let photoProcessor: PhotoProcessor var selection: [PhotosPickerItem] // Implicitly @MainActor } extension StickerModel: Exportable { // Implicitly @MainActor conformance func export() { photoProcessor.exportAsPNG() } } ``` This mode is opt-in and recommended for apps, scripts, and other executable targets. ## Core Pattern — @concurrent for Background Work When you need actual parallelism, explicitly offload with `@concurrent`: > **Important:** This example requires Approachable Concurrency build settings — SE-0466 (MainActor default isolation) and SE-0461 (NonisolatedNonsendingByDefault). With these enabled, `extractSticker` stays on the caller's actor, making mutable state access safe. **Without these settings, this code has a data race** — the compiler will flag it. ```swift nonisolated final class PhotoProcessor { private var cachedStickers: [String: Sticker] = [:] func extractSticker(data: Data, with id: String) async -> Sticker { if let sticker = cachedStickers[id] { return sticker } let sticker = await Self.extractSubject(from: data) cachedStickers[id] = sticker return sticker } // Offload expensive work to concurrent thread pool @concurrent static func extractSubject(from data: Data) async -> Sticker { /* ... */ } } // Callers must await let processor = PhotoProcessor() processedPhotos[item.id] = await processor.extractSticker(data: data, with: item.id) ``` To use `@concurrent`: 1. Mark the containing type as `nonisolated` 2. Add `@concurrent` to the function 3. Add `async` if not already asynchronous 4. Add `await` at call sites ## Key Design Decisions | Decision | Rationale | |----------|-----------| | Single-threaded by default | Most natural code is data-race free; concurrency is opt-in | | Async stays on calling actor | Eliminates implicit offloading that caused data-race errors | | Isolated conformances | MainActor types can conform to protocols without unsafe workarounds | | `@concurrent` explicit opt-in | Background execution is a deliberate performance choice, not accidental | | MainActor default inference | Reduces boilerplate `@MainActor` annotations for app targets | [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: methodical; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: swift-concurrency-6-2, 6.2, single-threaded, main-actor, swift, approachable।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: mobile-cross-platform-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `swift-concurrency-6-2`
- `6.2`
- `single-threaded`
- `main-actor`
- `swift`
- `approachable`
- `concurrency`
- `default`
- `concurrent`
- `explicit`
- `background`
- `offloading`
- `isolated`
- `conformances`

### Invocation

```bash
nexus ask "<task>" --role swift-concurrency-6-2
nexus prompt --role swift-concurrency-6-2
nexus team role swift-concurrency-6-2
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `swift-concurrency-6-2` | directly affects reliability and user-visible behaviour | documented decision record |
| `6.2` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `single-threaded` | must be verified before promotion to production | audit log or reproducible transcript |
| `main-actor` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `swift` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `approachable` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `concurrency` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `default` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected swift-concurrency-6-2, 6.2, single-threaded surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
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
| Root cause crosses domain boundaries | `nexus teams role swift-concurrency-6-2` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as swift-concurrency-6-2. Review the current state of swift-concurrency-6-2 and list the top three risks ordered by task success.

Act as swift-concurrency-6-2. Produce a reversible plan to improve 6.2 with explicit verification commands and a rollback path.

Act as swift-concurrency-6-2. Explain to a newcomer in Bangla and English why single-threaded matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising swift-concurrency-6-2 without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "swift-concurrency-6-2"
nexus vault bundle "swift-concurrency-6-2"
nexus routelearn record --task "..." --predicted general --actual swift-concurrency-6-2
nexus timeline add --role swift-concurrency-6-2 --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `swift-concurrency-6-2` | review criterion | `swift-concurrency-6-2` |
| `6.2` | measurement surface | `swift-concurrency-6-2` |
| `single-threaded` | operational boundary | `swift-concurrency-6-2` |
| `main-actor` | design constraint | `swift-concurrency-6-2` |
| `swift` | core concept to verify | `swift-concurrency-6-2` |
| `approachable` | design constraint | `swift-concurrency-6-2` |
| `concurrency` | review criterion | `swift-concurrency-6-2` |
| `default` | measurement surface | `swift-concurrency-6-2` |

### Search this handbook with the local vault

```bash
nexus vault search "swift-concurrency-6-2" --prefix playbooks/roles
nexus vault bundle "swift-concurrency-6-2 swift-concurrency-6-2"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
