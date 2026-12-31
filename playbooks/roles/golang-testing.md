# golang-testing

> Role ID: `golang-testing` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Go testing patterns including table-driven tests, subtests, benchmarks, fuzzing, and test coverage. Follows TDD methodology with idiomatic Go practices. Use when writing Go tests — table-driven cases, subtests, benchmarks, fuzzing, or coverage. # Go Testing Patterns Comprehensive Go testing patterns for writing reliable, maintainable tests following TDD methodology. ## When to Activate - Writing new Go functions or methods - Adding test coverage to existing code - Creating benchmarks for performance-critical code - Implementing fuzz tests for input validation - Following TDD workflow in Go projects ## TDD Workflow for Go ### The RED-GREEN-REFACTOR Cycle ``` RED → Write a failing test first GREEN → Write minimal code to pass the test REFACTOR → Improve code while keeping tests green REPEAT → Continue with next requirement ``` ### Step-by-Step TDD in Go ```go // Step 1: Define the interface/signature // calculator.go package calculator func Add(a, b int) int { panic("not implemented") // Placeholder } // Step 2: Write failing test (RED) // calculator_test.go package calculator import "testing" func TestAdd(t *testing.T) { got := Add(2, 3) want := 5 if got != want { t.Errorf("Add(2, 3) = %d; want %d", got, want) } } // Step 3: Run test - verify FAIL // $ go test // --- FAIL: TestAdd (0.00s) // panic: not implemented // Step 4: Implement minimal code (GREEN) func Add(a, b int) int { return a + b } // Step 5: Run test - verify PASS // $ go test // PASS // Step 6: Refactor if needed, verify tests still pass ``` ## Table-Driven Tests The standard pattern for Go tests. Enables comprehensive coverage with minimal code. ```go func TestAdd(t *testing.T) { tests := []struct { name string a, b int expected int }{ {"positive numbers", 2, 3, 5}, {"negative numbers", -1, -2, -3}, {"zero values", 0, 0, 0}, {"mixed signs", -1, 1, 0}, {"large numbers", 1000000, 2000000, 3000000}, } for _, tt := range tests { t.Run(tt.name, func(t *testing.T) { got := Add(tt.a, tt.b) if got != tt.expected { t.Errorf("Add(%d, %d) = %d; want %d", tt.a, tt.b, got, tt.expected) } }) } } ``` ### Table-Driven Tests with Error Cases ```go func TestParseConfig(t *testing.T) { tests := []struct { name string input string want *Config wantErr bool }{ { name: "valid config", input: `{"host": "localhost", "port": 8080}`, want: &Config{Host: "localhost", Port: 8080}, }, { name: "invalid JSON", input: `{invalid}`, wantErr: true, }, { name: "empty input", input: "", wantErr: true, }, { name: "minimal config", input: `{}`, want: &Config{}, // Zero value config }, } for _, tt := range tests { t.Run(tt.name, func(t *testing.T) { got, err := ParseConfig(tt.input) if tt.wantErr { if err == nil { t.Error("expected error, got nil") } return } if err != nil { t.Fatalf("unexpected error: %v", err) } if !reflect.DeepEqual(got, tt.want) { t.Errorf("got %+v; want %+v", got, tt.want) } }) } } ``` ## Subtests and Sub-benchmarks ### Organizing Related Tests ```go func TestUser(t *testing.T) { // Setup shared by all subtests db := setupTestDB(t) t.Run("Create", func(t *testing.T) { user := &User{Name: "Alice"} err := db.CreateUser(user) if err != nil { t.Fatalf("CreateUser failed: %v", err) } if user.ID == "" { t.Error("expected user ID to be set") } }) t.Run("Get", func(t *testing.T) { user, err := db.GetUser("alice-id") if err != nil { t.Fatalf("GetUser failed: %v", err) } if user.Name != "Alice" { t.Errorf("got name %q; want %q", user.Name, "Alice") } }) t.Run("Update", func(t *testing.T) { // ... }) t.Run("Delete", func(t *testing.T) { // ... }) } ``` ### Parallel Subtests ```go func TestParallel(t *testing.T) { tests := []struct { name string input string }{ {"case1", "input1"}, {"case2", "input2"}, {"case3", "input3"}, } for _, tt := range tests { tt := tt // Capture range variable t.Run(tt.name, func(t *testing.T) { t.Parallel() // Run subtests in parallel result := Process(tt.input) // assertions... _ = result }) } } ``` ## Test Helpers ### Helper Functions ```go func setupTestDB(t *testing.T) *sql.DB { t.Helper() // Marks this as a helper function db, err := sql.Open("sqlite3", ":memory:") if err != nil { t.Fatalf("failed to open database: %v", err) } // Cleanup when test finishes t.Cleanup(func() { db.Close() }) // Run migrations if _, err := db.Exec(schema); err != nil { t.Fatalf("failed to create schema: %v", err) } return db } func assertNoError(t *testing.T, err error) { t.Helper() if err != nil { t.Fatalf("unexpected error: %v", err) } } func assertEqual[T comparable](t *testing.T, got, want T) { t.Helper() if got != want { t.Errorf("got %v; want %v", got, want) } } ``` ### Temporary Files and Directories ```go func TestFileProcessing(t *testing.T) { // Create temp directory - automatically cleaned up tmpDir := t.TempDir() // Create test file [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: golang-testing, table-driven, testing, patterns, including, tests।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team, go-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `golang-testing`
- `table-driven`
- `testing`
- `patterns`
- `including`
- `tests`
- `subtests`
- `benchmarks`
- `fuzzing`
- `test`
- `coverage`
- `follows`
- `tdd`
- `methodology`

### Invocation

```bash
nexus ask "<task>" --role golang-testing
nexus prompt --role golang-testing
nexus team role golang-testing
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `golang-testing` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `table-driven` | provides a measurable signal for acceptance criteria | benchmark or telemetry snapshot |
| `testing` | shapes design decisions in skills | configuration diff and validation output |
| `patterns` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `including` | a common source of silent regressions when changed | configuration diff and validation output |
| `tests` | a common source of silent regressions when changed | configuration diff and validation output |
| `subtests` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `benchmarks` | a common source of silent regressions when changed | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — inspect current state before proposing changes.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected golang-testing, table-driven, testing surface and its owners.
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
Primary teams: qa-testing-team, go-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role golang-testing` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as golang-testing. Review the current state of golang-testing and list the top three risks ordered by task success.

Act as golang-testing. Produce a reversible plan to improve table-driven with explicit verification commands and a rollback path.

Act as golang-testing. Explain to a newcomer in Bangla and English why testing matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising golang-testing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "golang-testing"
nexus vault bundle "golang-testing"
nexus routelearn record --task "..." --predicted general --actual golang-testing
nexus timeline add --role golang-testing --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `golang-testing` | measurement surface | `golang-testing` |
| `table-driven` | review criterion | `golang-testing` |
| `testing` | operational boundary | `golang-testing` |
| `patterns` | operational boundary | `golang-testing` |
| `including` | measurement surface | `golang-testing` |
| `tests` | operational boundary | `golang-testing` |
| `subtests` | design constraint | `golang-testing` |
| `benchmarks` | review criterion | `golang-testing` |

### Search this handbook with the local vault

```bash
nexus vault search "golang-testing" --prefix playbooks/roles
nexus vault bundle "golang-testing golang-testing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
