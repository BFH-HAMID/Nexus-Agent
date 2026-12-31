# laravel-security

> Role ID: `laravel-security` · Category: `skills` · Agent: `openrouter-uncensored` · Source: `ecc.yaml`

## 1. Mission

Laravel security best practices — authentication, authorization, Eloquent safety, CSRF, XSS prevention, API security, and secure deployment configurations. Use when reviewing Laravel auth, Eloquent safety, CSRF, XSS, API security, or deployment configuration. # Laravel Security Best Practices Comprehensive security guidelines for Laravel applications to protect against common vulnerabilities. ## When to Activate - Setting up Laravel authentication and authorization (Sanctum, Passport, Jetstream, Breeze) - Implementing user roles, permissions, and policies - Configuring production security settings and environment variables - Reviewing Laravel applications for security vulnerabilities - Deploying Laravel applications to production - Writing secure Eloquent queries and migrations ## Production Configuration ### Essential Production Settings ```php // config/app.php 'env' => env('APP_ENV', 'production'), 'debug' => (bool) env('APP_DEBUG', false), // CRITICAL: Never true in production 'key' => env('APP_KEY'), // Must be set: php artisan key:generate // config/session.php 'secure' => env('SESSION_SECURE_COOKIE', true), 'http_only' => true, 'same_site' => 'lax', // Verify APP_KEY is set at boot // bootstrap/app.php or a service provider if (empty(config('app.key'))) { throw new RuntimeException('APP_KEY is not set. Run: php artisan key:generate'); } ``` ### Environment File Security ```bash # NEVER commit .env to version control # .gitignore already includes .env by default # Use .env.example with placeholders instead DB_PASSWORD= APP_KEY= SANCTUM_TOKEN_PREFIX= # Validate required variables at boot // In AppServiceProvider::boot() $requiredKeys = ['app.key', 'database.connections.mysql.database', 'database.connections.mysql.username']; foreach ($requiredKeys as $key) { if (empty(config($key))) { throw new RuntimeException("Missing required config key: {$key}"); } } ``` ### HTTPS Enforcement ```php // AppServiceProvider::boot() or middleware if (app()->environment('production')) { URL::forceScheme('https'); request()->server->set('HTTPS', 'on'); } // config/app.php for trusted proxies (load balancers) // Use specific IP ranges — * trusts all, allowing X-Forwarded-* spoofing // AWS: '10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16' 'trusted_proxies' => ['10.0.0.0/8', '172.16.0.0/12'], // Force HTTPS in production via middleware // app/Http/Middleware/ForceHttps.php public function handle($request, Closure $next) { if (!$request->secure() && app()->environment('production')) { return redirect()->secure($request->getRequestUri()); } return $next($request); } ``` ## Authentication ### Sanctum (API Token Authentication) ```php // config/sanctum.php 'stateful' => explode(',', env('SANCTUM_STATEFUL_DOMAINS', sprintf( '%s%s', 'localhost,localhost:3000,127.0.0.1,127.0.0.1:8000,::1', env('APP_URL') ? ',' . parse_url(env('APP_URL'), PHP_URL_HOST) : '' ))); 'expiration' => 60 * 24, // Token expiration in minutes (null = never) 'token_prefix' => env('SANCTUM_TOKEN_PREFIX', ''), // Issuing tokens with abilities $token = $user->createToken('api-token', ['read', 'write'])->plainTextToken; // Validate abilities on routes Route::middleware('auth:sanctum')->group(function () { Route::get('/orders', function () { // User must have 'read' ability abort_unless(Auth::user()->tokenCan('read'), 403); // ... })->middleware('abilities:read'); Route::post('/orders', function () { // User must have 'write' ability abort_unless(Auth::user()->tokenCan('write'), 403); // ... })->middleware('abilities:write'); }); ``` ### Password Security ```php // config/hashing.php // Default is bcrypt. Argon2id is stronger. 'bcrypt' => [ 'rounds' => env('BCRYPT_ROUNDS', 12), // Increase for stronger hashing ], 'argon' => [ 'memory' => 65536, 'threads' => 4, 'time' => 4, ], // Password validation in RegisterRequest public function rules(): array { return [ 'password' => [ 'required', 'confirmed', Password::min(12) ->letters() ->mixedCase() ->numbers() ->symbols() ->uncompromised(), // Checks haveibeenpwned ], ]; } // Rate limit login attempts // App\Http\Controllers\Auth\AuthenticatedSessionController protected function authenticated(Request $request, $user) { if ($user->wasRecentlyLockedOut()) { // Notify user of suspicious login $user->notify(new SuspiciousLoginNotification($request->ip())); } } ``` ### Session Management ```php // config/session.php 'driver' => env('SESSION_DRIVER', 'database'), // database/redis > file 'lifetime' => env('SESSION_LIFETIME', 120), 'expire_on_close' => env('SESSION_EXPIRE_ON_CLOSE', false), 'encrypt' => env('SESSION_ENCRYPT', false), // Regenerate session on login // App\Http\Controllers\Auth\AuthenticatedSessionController public function store(LoginRequest $request): RedirectResponse { $request->authenticate(); $request->session()->regenerate(); // CRITICAL: prevents session fixation return redirect()->intended(RouteServiceProvider::HOME); } // Invalidate session on logout public function destroy(Request $request): RedirectResponse { Auth::guard('web')->logout(); $request->session()->invalidate(); $request->session()->regenerateToken(); return redirect('/'); } ``` ## Authorization ### Gates ```php // App\Providers\AuthServiceProvider use App\Models\Post; use App\Models\User; use Illuminate\Support\Facades\Gate; public function boot(): void { Gate::define('update-post', function (User $user, Post $post): bool { return $user->id === $post->user_id; }); Gate::define('publish-post', function (User $user): bool { return $user->role === 'editor' || $user->role === 'admin'; }); [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — explicit checkpoints.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: laravel-security, laravel, security, practices, authentication, authorization।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: cms-web-platform-team, php-laravel-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `laravel-security`
- `laravel`
- `security`
- `practices`
- `authentication`
- `authorization`
- `eloquent`
- `safety`
- `csrf`
- `xss`
- `prevention`
- `api`
- `secure`
- `deployment`

### Invocation

```bash
nexus ask "<task>" --role laravel-security
nexus prompt --role laravel-security
nexus team role laravel-security
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `laravel-security` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `laravel` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `security` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `practices` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `authentication` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `authorization` | provides a measurable signal for acceptance criteria | documented decision record |
| `eloquent` | shapes design decisions in skills | test report and reviewer sign-off |
| `safety` | a common source of silent regressions when changed | configuration diff and validation output |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — enforce a guardrail in CI.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected laravel-security, laravel, security surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | verified both in CI and on a realistic sample |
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
| Root cause crosses domain boundaries | `nexus teams role laravel-security` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as laravel-security. Review the current state of laravel-security and list the top three risks ordered by task success.

Act as laravel-security. Produce a reversible plan to improve laravel with explicit verification commands and a rollback path.

Act as laravel-security. Explain to a newcomer in Bangla and English why security matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising laravel-security without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "laravel-security"
nexus vault bundle "laravel-security"
nexus routelearn record --task "..." --predicted general --actual laravel-security
nexus timeline add --role laravel-security --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `laravel-security` | core concept to verify | `laravel-security` |
| `laravel` | review criterion | `laravel-security` |
| `security` | core concept to verify | `laravel-security` |
| `practices` | core concept to verify | `laravel-security` |
| `authentication` | operational boundary | `laravel-security` |
| `authorization` | design constraint | `laravel-security` |
| `eloquent` | design constraint | `laravel-security` |
| `safety` | core concept to verify | `laravel-security` |

### Search this handbook with the local vault

```bash
nexus vault search "laravel-security" --prefix playbooks/roles
nexus vault bundle "laravel-security laravel-security"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
