# swift-actor-persistence

> Role ID: `swift-actor-persistence` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Thread-safe data persistence in Swift using actors — in-memory cache with file-backed storage, eliminating data races by design. Use when persisting data in Swift and a data race or thread-safety problem needs designing out. # Swift Actors for Thread-Safe Persistence Patterns for building thread-safe data persistence layers using Swift actors. Combines in-memory caching with file-backed storage, leveraging the actor model to eliminate data races at compile time. ## When to Activate - Building a data persistence layer in Swift 5.5+ - Need thread-safe access to shared mutable state - Want to eliminate manual synchronization (locks, DispatchQueues) - Building offline-first apps with local storage ## Core Pattern ### Actor-Based Repository The actor model guarantees serialized access — no data races, enforced by the compiler. ```swift public actor LocalRepository<T: Codable & Identifiable> where T.ID == String { private var cache: [String: T] = [:] private let fileURL: URL public init(directory: URL = .documentsDirectory, filename: String = "data.json") { self.fileURL = directory.appendingPathComponent(filename) // Synchronous load during init (actor isolation not yet active) self.cache = Self.loadSynchronously(from: fileURL) } // MARK: - Public API public func save(_ item: T) throws { cache[item.id] = item try persistToFile() } public func delete(_ id: String) throws { cache[id] = nil try persistToFile() } public func find(by id: String) -> T? { cache[id] } public func loadAll() -> [T] { Array(cache.values) } // MARK: - Private private func persistToFile() throws { let data = try JSONEncoder().encode(Array(cache.values)) try data.write(to: fileURL, options: .atomic) } private static func loadSynchronously(from url: URL) -> [String: T] { guard let data = try? Data(contentsOf: url), let items = try? JSONDecoder().decode([T].self, from: data) else { return [:] } return Dictionary(uniqueKeysWithValues: items.map { ($0.id, $0) }) } } ``` ### Usage All calls are automatically async due to actor isolation: ```swift let repository = LocalRepository<Question>() // Read — fast O(1) lookup from in-memory cache let question = await repository.find(by: "q-001") let allQuestions = await repository.loadAll() // Write — updates cache and persists to file atomically try await repository.save(newQuestion) try await repository.delete("q-001") ``` ### Combining with @Observable ViewModel ```swift @Observable final class QuestionListViewModel { private(set) var questions: [Question] = [] private let repository: LocalRepository<Question> init(repository: LocalRepository<Question> = LocalRepository()) { self.repository = repository } func load() async { questions = await repository.loadAll() } func add(_ question: Question) async throws { try await repository.save(question) questions = await repository.loadAll() } } ``` ## Key Design Decisions | Decision | Rationale | |----------|-----------| | Actor (not class + lock) | Compiler-enforced thread safety, no manual synchronization | | In-memory cache + file persistence | Fast reads from cache, durable writes to disk | | Synchronous init loading | Avoids async initialization complexity | | Dictionary keyed by ID | O(1) lookups by identifier | | Generic over `Codable & Identifiable` | Reusable across any model type | | Atomic file writes (`.atomic`) | Prevents partial writes on crash | ## Best Practices - **Use `Sendable` types** for all data crossing actor boundaries - **Keep the actor's public API minimal** — only expose domain operations, not persistence details - **Use `.atomic` writes** to prevent data corruption if the app crashes mid-write - **Load synchronously in `init`** — async initializers add complexity with minimal benefit for local files - **Combine with `@Observable`** ViewModels for reactive UI updates ## Anti-Patterns to Avoid - Using `DispatchQueue` or `NSLock` instead of actors for new Swift concurrency code - Exposing the internal cache dictionary to external callers - Making the file URL configurable without validation - Forgetting that all actor method calls are `await` — callers must handle async context - Using `nonisolated` to bypass actor isolation (defeats the purpose) ## When to Use - Local data storage in iOS/macOS apps (user data, settings, cached content) - Offline-first architectures that sync to a server later - Any shared mutable state that multiple parts of the app access concurrently - Replacing legacy `DispatchQueue`-based thread safety with modern Swift concurrency

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — written decision records.
Reasoning tone: evidence-first; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: swift-actor-persistence, thread-safe, in-memory, file-backed, thread-safety, data।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: mobile-cross-platform-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `swift-actor-persistence`
- `thread-safe`
- `in-memory`
- `file-backed`
- `thread-safety`
- `data`
- `persistence`
- `swift`
- `actors`
- `cache`
- `storage`
- `eliminating`
- `races`
- `design`

### Invocation

```bash
nexus ask "<task>" --role swift-actor-persistence
nexus prompt --role swift-actor-persistence
nexus team role swift-actor-persistence
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `swift-actor-persistence` | shapes design decisions in skills | configuration diff and validation output |
| `thread-safe` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `in-memory` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `file-backed` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `thread-safety` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `data` | must be verified before promotion to production | documented decision record |
| `persistence` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `swift` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected swift-actor-persistence, thread-safe, in-memory surface and its owners.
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
| G2 | safety | within the team's error budget and SLO |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: mobile-cross-platform-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role swift-actor-persistence` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as swift-actor-persistence. Review the current state of swift-actor-persistence and list the top three risks ordered by task success.

Act as swift-actor-persistence. Produce a reversible plan to improve thread-safe with explicit verification commands and a rollback path.

Act as swift-actor-persistence. Explain to a newcomer in Bangla and English why in-memory matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising swift-actor-persistence without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "swift-actor-persistence"
nexus vault bundle "swift-actor-persistence"
nexus routelearn record --task "..." --predicted general --actual swift-actor-persistence
nexus timeline add --role swift-actor-persistence --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `swift-actor-persistence` | core concept to verify | `swift-actor-persistence` |
| `thread-safe` | operational boundary | `swift-actor-persistence` |
| `in-memory` | core concept to verify | `swift-actor-persistence` |
| `file-backed` | operational boundary | `swift-actor-persistence` |
| `thread-safety` | review criterion | `swift-actor-persistence` |
| `data` | core concept to verify | `swift-actor-persistence` |
| `persistence` | measurement surface | `swift-actor-persistence` |
| `swift` | operational boundary | `swift-actor-persistence` |

### Search this handbook with the local vault

```bash
nexus vault search "swift-actor-persistence" --prefix playbooks/roles
nexus vault bundle "swift-actor-persistence swift-actor-persistence"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
