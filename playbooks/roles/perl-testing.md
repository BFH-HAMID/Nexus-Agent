# perl-testing

> Role ID: `perl-testing` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Perl testing patterns using Test2::V0, Test::More, prove runner, mocking, coverage with Devel::Cover, and TDD methodology. Use when writing Perl tests with Test2::V0 or Test::More, or measuring coverage. # Perl Testing Patterns Comprehensive testing strategies for Perl applications using Test2::V0, Test::More, prove, and TDD methodology. ## When to Activate - Writing new Perl code (follow TDD: red, green, refactor) - Designing test suites for Perl modules or applications - Reviewing Perl test coverage - Setting up Perl testing infrastructure - Migrating tests from Test::More to Test2::V0 - Debugging failing Perl tests ## TDD Workflow Always follow the RED-GREEN-REFACTOR cycle. ```perl # Step 1: RED — Write a failing test # t/unit/calculator.t use v5.36; use Test2::V0; use lib 'lib'; use Calculator; subtest 'addition' => sub { my $calc = Calculator->new; is($calc->add(2, 3), 5, 'adds two numbers'); is($calc->add(-1, 1), 0, 'handles negatives'); }; done_testing; # Step 2: GREEN — Write minimal implementation # lib/Calculator.pm package Calculator; use v5.36; use Moo; sub add($self, $a, $b) { return $a + $b; } 1; # Step 3: REFACTOR — Improve while tests stay green # Run: prove -lv t/unit/calculator.t ``` ## Test::More Fundamentals The standard Perl testing module — widely used, ships with core. ### Basic Assertions ```perl use v5.36; use Test::More; # Plan upfront or use done_testing # plan tests => 5; # Fixed plan (optional) # Equality is($result, 42, 'returns correct value'); isnt($result, 0, 'not zero'); # Boolean ok($user->is_active, 'user is active'); ok(!$user->is_banned, 'user is not banned'); # Deep comparison is_deeply( $got, { name => 'Alice', roles => ['admin'] }, 'returns expected structure' ); # Pattern matching like($error, qr/not found/i, 'error mentions not found'); unlike($output, qr/password/, 'output hides password'); # Type check isa_ok($obj, 'MyApp::User'); can_ok($obj, 'save', 'delete'); done_testing; ``` ### SKIP and TODO ```perl use v5.36; use Test::More; # Skip tests conditionally SKIP: { skip 'No database configured', 2 unless $ENV{TEST_DB}; my $db = connect_db(); ok($db->ping, 'database is reachable'); is($db->version, '15', 'correct PostgreSQL version'); } # Mark expected failures TODO: { local $TODO = 'Caching not yet implemented'; is($cache->get('key'), 'value', 'cache returns value'); } done_testing; ``` ## Test2::V0 Modern Framework Test2::V0 is the modern replacement for Test::More — richer assertions, better diagnostics, and extensible. ### Why Test2? - Superior deep comparison with hash/array builders - Better diagnostic output on failures - Subtests with cleaner scoping - Extensible via Test2::Tools::* plugins - Backward-compatible with Test::More tests ### Deep Comparison with Builders ```perl use v5.36; use Test2::V0; # Hash builder — check partial structure is( $user->to_hash, hash { field name => 'Alice'; field email => match(qr/\@example\.com$/); field age => validator(sub { $_ >= 18 }); # Ignore other fields etc(); }, 'user has expected fields' ); # Array builder is( $result, array { item 'first'; item match(qr/^second/); item DNE(); # Does Not Exist — verify no extra items }, 'result matches expected list' ); # Bag — order-independent comparison is( $tags, bag { item 'perl'; item 'testing'; item 'tdd'; }, 'has all required tags regardless of order' ); ``` ### Subtests ```perl use v5.36; use Test2::V0; subtest 'User creation' => sub { my $user = User->new(name => 'Alice', email => 'alice@example.com'); ok($user, 'user object created'); is($user->name, 'Alice', 'name is set'); is($user->email, 'alice@example.com', 'email is set'); }; subtest 'User validation' => sub { my $warnings = warns { User->new(name => '', email => 'bad'); }; ok($warnings, 'warns on invalid data'); }; done_testing; ``` ### Exception Testing with Test2 ```perl use v5.36; use Test2::V0; # Test that code dies like( dies { divide(10, 0) }, qr/Division by zero/, 'dies on division by zero' ); # Test that code lives ok(lives { divide(10, 2) }, 'division succeeds') or note($@); # Combined pattern subtest 'error handling' => sub { ok(lives { parse_config('valid.json') }, 'valid config parses'); like( dies { parse_config('missing.json') }, qr/Cannot open/, 'missing file dies with message' ); }; done_testing; ``` ## Test Organization and prove ### Directory Structure ```text t/ ├── 00-load.t # Verify modules compile ├── 01-basic.t # Core functionality ├── unit/ │ ├── config.t # Unit tests by module │ ├── user.t │ └── util.t ├── integration/ │ ├── database.t │ └── api.t ├── lib/ │ └── TestHelper.pm # Shared test utilities └── fixtures/ ├── config.json # Test data files └── users.csv ``` ### prove Commands ```bash # Run all tests prove -l t/ # Verbose output prove -lv t/ # Run specific test prove -lv t/unit/user.t # Recursive search prove -lr t/ # Parallel execution (8 jobs) prove -lr -j8 t/ # Run only failing tests from last run prove -l --state=failed t/ # Colored output with timer prove -l --color --timer t/ # TAP output for CI prove -l --formatter TAP::Formatter::JUnit t/ > results.xml ``` ### .proverc Configuration ```text -l --color --timer -r -j4 --state=save ``` ## Fixtures and Setup/Teardown ### Subtest Isolation ```perl use v5.36; use Test2::V0; use File::Temp qw(tempdir); use Path::Tiny; subtest 'file processing' => sub { # Setup my $dir = tempdir(CLEANUP => 1); my $file = path($dir, 'input.txt'); $file->spew_utf8("line1\nline2\nline3\n"); # Test my $result = process_file("$file"); is($result->{line_count}, 3, 'counts lines'); [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা ঝুঁকি কমিয়ে ধাপে ধাপে কাজ সম্পন্ন করতে সহায়তা করে।
এই role-এর মূল বিষয়সমূহ: perl-testing, perl, testing, patterns, test2, test।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: qa-testing-team, elixir-perl-other-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `perl-testing`
- `perl`
- `testing`
- `patterns`
- `test2`
- `test`
- `prove`
- `runner`
- `mocking`
- `coverage`
- `devel`
- `cover`
- `tdd`
- `methodology`

### Invocation

```bash
nexus ask "<task>" --role perl-testing
nexus prompt --role perl-testing
nexus team role perl-testing
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `perl-testing` | shapes design decisions in skills | audit log or reproducible transcript |
| `perl` | shapes design decisions in skills | audit log or reproducible transcript |
| `testing` | must be verified before promotion to production | test report and reviewer sign-off |
| `patterns` | shapes design decisions in skills | test report and reviewer sign-off |
| `test2` | must be verified before promotion to production | documented decision record |
| `test` | shapes design decisions in skills | audit log or reproducible transcript |
| `prove` | shapes design decisions in skills | audit log or reproducible transcript |
| `runner` | shapes design decisions in skills | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — produce evidence suitable for review.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected perl-testing, perl, testing surface and its owners.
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

Escalate when an assumption fails verification twice.
Primary teams: qa-testing-team, elixir-perl-other-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role perl-testing` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as perl-testing. Review the current state of perl-testing and list the top three risks ordered by task success.

Act as perl-testing. Produce a reversible plan to improve perl with explicit verification commands and a rollback path.

Act as perl-testing. Explain to a newcomer in Bangla and English why testing matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising perl-testing without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "perl-testing"
nexus vault bundle "perl-testing"
nexus routelearn record --task "..." --predicted general --actual perl-testing
nexus timeline add --role perl-testing --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `perl-testing` | core concept to verify | `perl-testing` |
| `perl` | design constraint | `perl-testing` |
| `testing` | design constraint | `perl-testing` |
| `patterns` | measurement surface | `perl-testing` |
| `test2` | design constraint | `perl-testing` |
| `test` | design constraint | `perl-testing` |
| `prove` | core concept to verify | `perl-testing` |
| `runner` | measurement surface | `perl-testing` |

### Search this handbook with the local vault

```bash
nexus vault search "perl-testing" --prefix playbooks/roles
nexus vault bundle "perl-testing perl-testing"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
