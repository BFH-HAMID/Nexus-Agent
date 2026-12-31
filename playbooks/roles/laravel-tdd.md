# laravel-tdd

> Role ID: `laravel-tdd` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Laravel testing strategies with PHPUnit, Pest, model factories, HTTP tests, Sanctum authentication testing, mocking, and coverage. Use when writing Laravel tests with PHPUnit or Pest, or driving a Laravel feature test-first. # Laravel Testing with TDD Test-driven development for Laravel applications using PHPUnit, Pest, Laravel factories, and testing helpers. ## When to Activate - Writing new Laravel applications or features - Implementing API endpoints with Sanctum or Passport authentication - Testing Eloquent models, relationships, scopes, and accessors - Setting up testing infrastructure for Laravel projects - Writing feature tests for HTTP controllers and form requests - Mocking external services (queues, mail, notifications, HTTP) ## TDD Workflow for Laravel ### Red-Green-Refactor Cycle ```php // Step 1: RED — Write a failing test public function test_a_product_can_be_created(): void { $product = Product::factory()->create(['name' => 'Test Product']); $this->assertDatabaseHas('products', ['name' => 'Test Product']); } // Step 2: GREEN — Write the migration, model, and factory // Step 3: REFACTOR — Improve while keeping tests green ``` ## Setup ### PHPUnit Configuration ```xml <?xml version="1.0" encoding="UTF-8"?> <phpunit xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="vendor/phpunit/phpunit/phpunit.xsd" bootstrap="vendor/autoload.php" colors="true"> <testsuites> <testsuite name="Unit"> <directory suffix="Test.php">tests/Unit</directory> </testsuite> <testsuite name="Feature"> <directory suffix="Test.php">tests/Feature</directory> </testsuite> </testsuites> <php> <env name="APP_ENV" value="testing"/> <env name="BCRYPT_ROUNDS" value="4"/> <env name="CACHE_STORE" value="array"/> <env name="DB_CONNECTION" value="sqlite"/> <env name="DB_DATABASE" value=":memory:"/> <env name="MAIL_MAILER" value="array"/> <env name="QUEUE_CONNECTION" value="sync"/> <env name="SESSION_DRIVER" value="array"/> </php> </phpunit> ``` ### Base TestCase Setup ```php namespace Tests; use Illuminate\Foundation\Testing\TestCase as BaseTestCase; abstract class TestCase extends BaseTestCase { protected function setUp(): void { parent::setUp(); // Call $this->withoutExceptionHandling() only in tests that // test non-HTTP exceptions; it suppresses assertStatus() etc. } // Helper: Authenticate and return user protected function actingAsUser(): mixed { $user = \App\Models\User::factory()->create(); $this->actingAs($user); return $user; } protected function actingAsAdmin(): mixed { $admin = \App\Models\User::factory()->admin()->create(); $this->actingAs($admin); return $admin; } } ``` ## Model Factories ```php // database/factories/UserFactory.php class UserFactory extends Factory { protected static ?string $password = null; public function definition(): array { return [ 'name' => fake()->name(), 'email' => fake()->unique()->safeEmail(), 'email_verified_at' => now(), 'password' => static::$password ??= Hash::make('password'), 'remember_token' => Str::random(10), 'role' => 'user', ]; } public function admin(): static { return $this->state(fn (array $attributes) => ['role' => 'admin']); } public function unverified(): static { return $this->state(fn (array $attributes) => ['email_verified_at' => null]); } } // database/factories/ProductFactory.php class ProductFactory extends Factory { public function definition(): array { return [ 'name' => fake()->unique()->words(3, true), 'slug' => fn (array $attrs) => Str::slug($attrs['name']), 'description' => fake()->paragraph(), 'price' => fake()->numberBetween(100, 100000), 'stock' => fake()->numberBetween(0, 100), 'is_active' => true, 'user_id' => UserFactory::new(), ]; } public function outOfStock(): static { return $this->state(fn (array $attributes) => ['stock' => 0]); } } ``` ### Using Factories ```php $user = User::factory()->create(); $admin = User::factory()->admin()->create(); $product = Product::factory()->create(['user_id' => $user->id]); $products = Product::factory()->count(10)->create(); $draft = Product::factory()->make(); // Not persisted // With relationships $user = User::factory()->has(Product::factory()->count(3))->create(); // Sequences User::factory()->count(3)->sequence( ['role' => 'admin'], ['role' => 'editor'], ['role' => 'user'], )->create(); ``` ## Model Testing ```php namespace Tests\Unit\Models; use App\Models\User; use App\Models\Product; use Illuminate\Foundation\Testing\RefreshDatabase; use Tests\TestCase; class UserTest extends TestCase { use RefreshDatabase; public function test_it_hides_sensitive_attributes(): void { $user = User::factory()->create(); $this->assertArrayNotHasKey('password', $user->toArray()); } public function test_admin_scope_returns_only_admins(): void { User::factory()->admin()->create(); User::factory()->count(3)->create(); $this->assertCount(1, User::admin()->get()); } } class ProductTest extends TestCase { use RefreshDatabase; public function test_active_scope_filters_correctly(): void { Product::factory()->count(3)->create(['is_active' => true]); Product::factory()->count(2)->create(['is_active' => false]); $this->assertCount(3, Product::active()->get()); } public function test_it_belongs_to_a_user(): void { $user = User::factory()->create(); [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: pragmatic; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: laravel-tdd, test-first, laravel, testing, strategies, phpunit।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: cms-web-platform-team, php-laravel-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `laravel-tdd`
- `test-first`
- `laravel`
- `testing`
- `strategies`
- `phpunit`
- `pest`
- `model`
- `factories`
- `http`
- `tests`
- `sanctum`
- `authentication`
- `mocking`

### Invocation

```bash
nexus ask "<task>" --role laravel-tdd
nexus prompt --role laravel-tdd
nexus team role laravel-tdd
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `laravel-tdd` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `test-first` | shapes design decisions in skills | audit log or reproducible transcript |
| `laravel` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `testing` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `strategies` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `phpunit` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `pest` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `model` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — validate a hypothesis with a minimal command.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected laravel-tdd, test-first, laravel surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
| G2 | safety | measured on a reproducible workload |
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: cms-web-platform-team, php-laravel-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role laravel-tdd` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as laravel-tdd. Review the current state of laravel-tdd and list the top three risks ordered by task success.

Act as laravel-tdd. Produce a reversible plan to improve test-first with explicit verification commands and a rollback path.

Act as laravel-tdd. Explain to a newcomer in Bangla and English why laravel matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising laravel-tdd without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "laravel-tdd"
nexus vault bundle "laravel-tdd"
nexus routelearn record --task "..." --predicted general --actual laravel-tdd
nexus timeline add --role laravel-tdd --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `laravel-tdd` | operational boundary | `laravel-tdd` |
| `test-first` | review criterion | `laravel-tdd` |
| `laravel` | core concept to verify | `laravel-tdd` |
| `testing` | review criterion | `laravel-tdd` |
| `strategies` | operational boundary | `laravel-tdd` |
| `phpunit` | review criterion | `laravel-tdd` |
| `pest` | core concept to verify | `laravel-tdd` |
| `model` | design constraint | `laravel-tdd` |

### Search this handbook with the local vault

```bash
nexus vault search "laravel-tdd" --prefix playbooks/roles
nexus vault bundle "laravel-tdd laravel-tdd"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
