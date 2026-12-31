# swift-protocol-di-testing

> Role ID: `swift-protocol-di-testing` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Protocol-based dependency injection for testable Swift code — mock file system, network, and external APIs using focused protocols and Swift Testing. Use when Swift code needs testing and file system, network, or external APIs must be mocked. # Swift Protocol-Based Dependency Injection for Testing Patterns for making Swift code testable by abstracting external dependencies (file system, network, iCloud) behind small, focused protocols. Enables deterministic tests without I/O. ## When to Activate - Writing Swift code that accesses file system, network, or external APIs - Need to test error handling paths without triggering real failures - Building modules that work across environments (app, test, SwiftUI preview) - Designing testable architecture with Swift concurrency (actors, Sendable) ## Core Pattern ### 1. Define Small, Focused Protocols Each protocol handles exactly one external concern. ```swift // File system access public protocol FileSystemProviding: Sendable { func containerURL(for purpose: Purpose) -> URL? } // File read/write operations public protocol FileAccessorProviding: Sendable { func read(from url: URL) throws -> Data func write(_ data: Data, to url: URL) throws func fileExists(at url: URL) -> Bool } // Bookmark storage (e.g., for sandboxed apps) public protocol BookmarkStorageProviding: Sendable { func saveBookmark(_ data: Data, for key: String) throws func loadBookmark(for key: String) throws -> Data? } ``` ### 2. Create Default (Production) Implementations ```swift public struct DefaultFileSystemProvider: FileSystemProviding { public init() {} public func containerURL(for purpose: Purpose) -> URL? { FileManager.default.url(forUbiquityContainerIdentifier: nil) } } public struct DefaultFileAccessor: FileAccessorProviding { public init() {} public func read(from url: URL) throws -> Data { try Data(contentsOf: url) } public func write(_ data: Data, to url: URL) throws { try data.write(to: url, options: .atomic) } public func fileExists(at url: URL) -> Bool { FileManager.default.fileExists(atPath: url.path) } } ``` ### 3. Create Mock Implementations for Testing ```swift public final class MockFileAccessor: FileAccessorProviding, @unchecked Sendable { public var files: [URL: Data] = [:] public var readError: Error? public var writeError: Error? public init() {} public func read(from url: URL) throws -> Data { if let error = readError { throw error } guard let data = files[url] else { throw CocoaError(.fileReadNoSuchFile) } return data } public func write(_ data: Data, to url: URL) throws { if let error = writeError { throw error } files[url] = data } public func fileExists(at url: URL) -> Bool { files[url] != nil } } ``` ### 4. Inject Dependencies with Default Parameters Production code uses defaults; tests inject mocks. ```swift public actor SyncManager { private let fileSystem: FileSystemProviding private let fileAccessor: FileAccessorProviding public init( fileSystem: FileSystemProviding = DefaultFileSystemProvider(), fileAccessor: FileAccessorProviding = DefaultFileAccessor() ) { self.fileSystem = fileSystem self.fileAccessor = fileAccessor } public func sync() async throws { guard let containerURL = fileSystem.containerURL(for: .sync) else { throw SyncError.containerNotAvailable } let data = try fileAccessor.read( from: containerURL.appendingPathComponent("data.json") ) // Process data... } } ``` ### 5. Write Tests with Swift Testing ```swift import Testing @Test("Sync manager handles missing container") func testMissingContainer() async { let mockFileSystem = MockFileSystemProvider(containerURL: nil) let manager = SyncManager(fileSystem: mockFileSystem) await #expect(throws: SyncError.containerNotAvailable) { try await manager.sync() } } @Test("Sync manager reads data correctly") func testReadData() async throws { let mockFileAccessor = MockFileAccessor() mockFileAccessor.files[testURL] = testData let manager = SyncManager(fileAccessor: mockFileAccessor) let result = try await manager.loadData() #expect(result == expectedData) } @Test("Sync manager handles read errors gracefully") func testReadError() async { let mockFileAccessor = MockFileAccessor() mockFileAccessor.readError = CocoaError(.fileReadCorruptFile) let manager = SyncManager(fileAccessor: mockFileAccessor) await #expect(throws: SyncError.self) { try await manager.sync() } } ``` ## Best Practices - **Single Responsibility**: Each protocol should handle one concern — don't create "god protocols" with many methods - **Sendable conformance**: Required when protocols are used across actor boundaries - **Default parameters**: Let production code use real implementations by default; only tests need to specify mocks - **Error simulation**: Design mocks with configurable error properties for testing failure paths - **Only mock boundaries**: Mock external dependencies (file system, network, APIs), not internal types ## Anti-Patterns to Avoid - Creating a single large protocol that covers all external access - Mocking internal types that have no external dependencies - Using `#if DEBUG` conditionals instead of proper dependency injection - Forgetting `Sendable` conformance when used with actors - Over-engineering: if a type has no external dependencies, it doesn't need a protocol ## When to Use - Any Swift code that touches file system, network, or external APIs - Testing error handling paths that are hard to trigger in real environments - Building modules that need to work in app, test, and SwiftUI preview contexts [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: adversarial; verification style: red-team pass then sign-off.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: swift-protocol-di-testing, protocol-based, dependency, injection, testable, swift।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `swift-protocol-di-testing`
- `protocol-based`
- `dependency`
- `injection`
- `testable`
- `swift`
- `code`
- `mock`
- `file`
- `network`
- `external`
- `apis`
- `focused`
- `protocols`

### Invocation

```bash
nexus ask "<task>" --role swift-protocol-di-testing
nexus prompt --role swift-protocol-di-testing
nexus team role swift-protocol-di-testing
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `swift-protocol-di-testing` | must be verified before promotion to production | configuration diff and validation output |
| `protocol-based` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `dependency` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `injection` | a common source of silent regressions when changed | configuration diff and validation output |
| `testable` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `swift` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `code` | a common source of silent regressions when changed | configuration diff and validation output |
| `mock` | shapes design decisions in skills | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected swift-protocol-di-testing, protocol-based, dependency surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run red-team pass then sign-off.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
| G2 | safety | no regression versus the established baseline |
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
Primary teams: qa-testing-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role swift-protocol-di-testing` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as swift-protocol-di-testing. Review the current state of swift-protocol-di-testing and list the top three risks ordered by task success.

Act as swift-protocol-di-testing. Produce a reversible plan to improve protocol-based with explicit verification commands and a rollback path.

Act as swift-protocol-di-testing. Explain to a newcomer in Bangla and English why dependency matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising swift-protocol-di-testing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "swift-protocol-di-testing"
nexus vault bundle "swift-protocol-di-testing"
nexus routelearn record --task "..." --predicted general --actual swift-protocol-di-testing
nexus timeline add --role swift-protocol-di-testing --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `swift-protocol-di-testing` | design constraint | `swift-protocol-di-testing` |
| `protocol-based` | measurement surface | `swift-protocol-di-testing` |
| `dependency` | core concept to verify | `swift-protocol-di-testing` |
| `injection` | design constraint | `swift-protocol-di-testing` |
| `testable` | operational boundary | `swift-protocol-di-testing` |
| `swift` | measurement surface | `swift-protocol-di-testing` |
| `code` | measurement surface | `swift-protocol-di-testing` |
| `mock` | design constraint | `swift-protocol-di-testing` |

### Search this handbook with the local vault

```bash
nexus vault search "swift-protocol-di-testing" --prefix playbooks/roles
nexus vault bundle "swift-protocol-di-testing swift-protocol-di-testing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
