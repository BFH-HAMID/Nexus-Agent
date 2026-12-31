# redis-patterns

> Role ID: `redis-patterns` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Redis data structure patterns, caching strategies, distributed locks, rate limiting, pub/sub, and connection management for production applications. Use when adding caching, a distributed lock, rate limiting, or pub/sub with Redis, or when key design needs review. # Redis Patterns Quick reference for Redis best practices across common backend use cases. ## How It Works Redis is an in-memory data structure store that supports strings, hashes, lists, sets, sorted sets, streams, and more. Individual Redis commands are atomic on a single instance; multi-step workflows require Lua scripts, MULTI/EXEC transactions, or explicit synchronization to stay atomic. Data is optionally persisted via RDB snapshots or AOF logs. Clients communicate over TCP using the RESP protocol; connection pools are essential to avoid per-request handshake overhead. ## When to Activate - Adding caching to an application - Implementing rate limiting or throttling - Building distributed locks or coordination - Setting up session or token storage - Using Pub/Sub or Redis Streams for messaging - Configuring Redis in production (pooling, eviction, clustering) ## Data Structure Cheat Sheet | Use Case | Structure | Example Key | |----------|-----------|-------------| | Simple cache | String | `product:123` | | User session | Hash | `session:abc` | | Leaderboard | Sorted Set | `scores:weekly` | | Unique visitors | Set | `visitors:2024-01-01` | | Activity feed | List | `feed:user:456` | | Event stream | Stream | `events:orders` | | Counters / rate limits | String (INCR) | `ratelimit:user:123` | | Bloom filter / HLL | HyperLogLog | `hll:pageviews` | ## Core Patterns ### Cache-Aside (Lazy Loading) ```python import redis import json r = redis.Redis(host='localhost', port=6379, decode_responses=True) def get_product(product_id: int): cache_key = f"product:{product_id}" cached = r.get(cache_key) if cached: return json.loads(cached) product = db.query("SELECT * FROM products WHERE id = %s", product_id) r.setex(cache_key, 3600, json.dumps(product)) # TTL: 1 hour return product ``` ### Write-Through Cache ```python def update_product(product_id: int, data: dict): # Write to DB first db.execute("UPDATE products SET ... WHERE id = %s", product_id) # Immediately update cache cache_key = f"product:{product_id}" r.setex(cache_key, 3600, json.dumps(data)) ``` ### Cache Invalidation ```python # Tag-based invalidation — group related keys under a set def cache_product(product_id: int, category_id: int, data: dict): key = f"product:{product_id}" tag = f"tag:category:{category_id}" pipe = r.pipeline(transaction=True) pipe.setex(key, 3600, json.dumps(data)) pipe.sadd(tag, key) pipe.expire(tag, 3600) pipe.execute() def invalidate_category(category_id: int): tag = f"tag:category:{category_id}" keys = r.smembers(tag) if keys: r.delete(*keys) r.delete(tag) ``` ### Session Storage ```python import time import uuid def create_session(user_id: int, ttl: int = 86400) -> str: session_id = str(uuid.uuid4()) key = f"session:{session_id}" pipe = r.pipeline(transaction=True) pipe.hset(key, mapping={ "user_id": user_id, "created_at": int(time.time()), }) pipe.expire(key, ttl) pipe.execute() return session_id def get_session(session_id: str) -> dict | None: data = r.hgetall(f"session:{session_id}") return data if data else None def delete_session(session_id: str): r.delete(f"session:{session_id}") ``` ## Rate Limiting ### Fixed Window (Simple) ```python def is_rate_limited(user_id: int, limit: int = 100, window: int = 60) -> bool: key = f"ratelimit:{user_id}:{int(time.time()) // window}" pipe = r.pipeline(transaction=True) pipe.incr(key) pipe.expire(key, window) count, _ = pipe.execute() return count > limit ``` ### Sliding Window (Lua — Atomic) ```lua -- sliding_window.lua local key = KEYS[1] local now = tonumber(ARGV[1]) local window = tonumber(ARGV[2]) local limit = tonumber(ARGV[3]) redis.call('ZREMRANGEBYSCORE', key, 0, now - window) local count = redis.call('ZCARD', key) if count < limit then -- Use unique member (now + sequence) to avoid collisions within the same millisecond local seq_key = key .. ':seq' local seq = redis.call('INCR', seq_key) redis.call('EXPIRE', seq_key, math.ceil(window / 1000)) redis.call('ZADD', key, now, now .. '-' .. seq) redis.call('EXPIRE', key, math.ceil(window / 1000)) return 1 end return 0 ``` ```python sliding_window = r.register_script(open('sliding_window.lua').read()) def allow_request(user_id: int) -> bool: key = f"ratelimit:sliding:{user_id}" now = int(time.time() * 1000) return bool(sliding_window(keys=[key], args=[now, 60000, 100])) ``` ## Distributed Locks ### Distributed Lock (Single Node — SET NX PX) ```python import uuid def acquire_lock(resource: str, ttl_ms: int = 5000) -> str | None: lock_key = f"lock:{resource}" token = str(uuid.uuid4()) acquired = r.set(lock_key, token, px=ttl_ms, nx=True) return token if acquired else None def release_lock(resource: str, token: str) -> bool: release_script = """ if redis.call('get', KEYS[1]) == ARGV[1] then return redis.call('del', KEYS[1]) else return 0 end """ result = r.eval(release_script, 1, f"lock:{resource}", token) return bool(result) # Usage token = acquire_lock("order:payment:123") if token: try: process_payment() finally: release_lock("order:payment:123", token) ``` > For multi-node setups use the `redlock-py` library which implements the full Redlock algorithm. ## Pub/Sub & Streams ### Pub/Sub (Fire-and-Forget) ```python # Publisher def publish_event(channel: str, payload: dict): r.publish(channel, json.dumps(payload)) # Subscriber (blocking — run in separate thread/process) [... truncated on import]

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: evidence-first; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: redis-patterns, redis, data, structure, patterns, caching।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: full-stack-product-engineering-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `redis-patterns`
- `redis`
- `data`
- `structure`
- `patterns`
- `caching`
- `strategies`
- `distributed`
- `locks`
- `rate`
- `limiting`
- `pub`
- `sub`
- `connection`

### Invocation

```bash
nexus ask "<task>" --role redis-patterns
nexus prompt --role redis-patterns
nexus team role redis-patterns
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `redis-patterns` | shapes design decisions in skills | test report and reviewer sign-off |
| `redis` | shapes design decisions in skills | test report and reviewer sign-off |
| `data` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `structure` | must be verified before promotion to production | benchmark or telemetry snapshot |
| `patterns` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `caching` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `strategies` | a common source of silent regressions when changed | documented decision record |
| `distributed` | provides a measurable signal for acceptance criteria | documented decision record |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — automate a repeatable check or transformation.
2. `git` — produce evidence suitable for review.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected redis-patterns, redis, data surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run automated gates then human review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | within the team's error budget and SLO |
| G2 | safety | measured on a reproducible workload |
| G3 | clarity | no regression versus the established baseline |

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
Primary teams: full-stack-product-engineering-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role redis-patterns` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as redis-patterns. Review the current state of redis-patterns and list the top three risks ordered by task success.

Act as redis-patterns. Produce a reversible plan to improve redis with explicit verification commands and a rollback path.

Act as redis-patterns. Explain to a newcomer in Bangla and English why data matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising redis-patterns without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "redis-patterns"
nexus vault bundle "redis-patterns"
nexus routelearn record --task "..." --predicted general --actual redis-patterns
nexus timeline add --role redis-patterns --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `redis-patterns` | operational boundary | `redis-patterns` |
| `redis` | operational boundary | `redis-patterns` |
| `data` | measurement surface | `redis-patterns` |
| `structure` | design constraint | `redis-patterns` |
| `patterns` | design constraint | `redis-patterns` |
| `caching` | core concept to verify | `redis-patterns` |
| `strategies` | core concept to verify | `redis-patterns` |
| `distributed` | measurement surface | `redis-patterns` |

### Search this handbook with the local vault

```bash
nexus vault search "redis-patterns" --prefix playbooks/roles
nexus vault bundle "redis-patterns redis-patterns"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
