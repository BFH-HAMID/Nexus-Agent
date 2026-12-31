# content-hash-cache-pattern

> Role ID: `content-hash-cache-pattern` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Cache expensive file processing results using SHA-256 content hashes — path-independent, auto-invalidating, with service layer separation. Use when repeated file processing is slow and results should be cached and invalidated by content rather than path. # Content-Hash File Cache Pattern Cache expensive file processing results (PDF parsing, text extraction, image analysis) using SHA-256 content hashes as cache keys. Unlike path-based caching, this approach survives file moves/renames and auto-invalidates when content changes. ## When to Activate - Building file processing pipelines (PDF, images, text extraction) - Processing cost is high and same files are processed repeatedly - Need a `--cache/--no-cache` CLI option - Want to add caching to existing pure functions without modifying them ## Core Pattern ### 1. Content-Hash Based Cache Key Use file content (not path) as the cache key: ```python import hashlib from pathlib import Path _HASH_CHUNK_SIZE = 65536 # 64KB chunks for large files def compute_file_hash(path: Path) -> str: """SHA-256 of file contents (chunked for large files).""" if not path.is_file(): raise FileNotFoundError(f"File not found: {path}") sha256 = hashlib.sha256() with open(path, "rb") as f: while True: chunk = f.read(_HASH_CHUNK_SIZE) if not chunk: break sha256.update(chunk) return sha256.hexdigest() ``` **Why content hash?** File rename/move = cache hit. Content change = automatic invalidation. No index file needed. ### 2. Frozen Dataclass for Cache Entry ```python from dataclasses import dataclass @dataclass(frozen=True, slots=True) class CacheEntry: file_hash: str source_path: str document: ExtractedDocument # The cached result ``` ### 3. File-Based Cache Storage Each cache entry is stored as `{hash}.json` — O(1) lookup by hash, no index file required. ```python import json from typing import Any def write_cache(cache_dir: Path, entry: CacheEntry) -> None: cache_dir.mkdir(parents=True, exist_ok=True) cache_file = cache_dir / f"{entry.file_hash}.json" data = serialize_entry(entry) cache_file.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8") def read_cache(cache_dir: Path, file_hash: str) -> CacheEntry | None: cache_file = cache_dir / f"{file_hash}.json" if not cache_file.is_file(): return None try: raw = cache_file.read_text(encoding="utf-8") data = json.loads(raw) return deserialize_entry(data) except (json.JSONDecodeError, ValueError, KeyError): return None # Treat corruption as cache miss ``` ### 4. Service Layer Wrapper (SRP) Keep the processing function pure. Add caching as a separate service layer. ```python def extract_with_cache( file_path: Path, *, cache_enabled: bool = True, cache_dir: Path = Path(".cache"), ) -> ExtractedDocument: """Service layer: cache check -> extraction -> cache write.""" if not cache_enabled: return extract_text(file_path) # Pure function, no cache knowledge file_hash = compute_file_hash(file_path) # Check cache cached = read_cache(cache_dir, file_hash) if cached is not None: logger.info("Cache hit: %s (hash=%s)", file_path.name, file_hash[:12]) return cached.document # Cache miss -> extract -> store logger.info("Cache miss: %s (hash=%s)", file_path.name, file_hash[:12]) doc = extract_text(file_path) entry = CacheEntry(file_hash=file_hash, source_path=str(file_path), document=doc) write_cache(cache_dir, entry) return doc ``` ## Key Design Decisions | Decision | Rationale | |----------|-----------| | SHA-256 content hash | Path-independent, auto-invalidates on content change | | `{hash}.json` file naming | O(1) lookup, no index file needed | | Service layer wrapper | SRP: extraction stays pure, cache is a separate concern | | Manual JSON serialization | Full control over frozen dataclass serialization | | Corruption returns `None` | Graceful degradation, re-processes on next run | | `cache_dir.mkdir(parents=True)` | Lazy directory creation on first write | ## Best Practices - **Hash content, not paths** — paths change, content identity doesn't - **Chunk large files** when hashing — avoid loading entire files into memory - **Keep processing functions pure** — they should know nothing about caching - **Log cache hit/miss** with truncated hashes for debugging - **Handle corruption gracefully** — treat invalid cache entries as misses, never crash ## Anti-Patterns to Avoid ```python # BAD: Path-based caching (breaks on file move/rename) cache = {"/path/to/file.pdf": result} # BAD: Adding cache logic inside the processing function (SRP violation) def extract_text(path, *, cache_enabled=False, cache_dir=None): if cache_enabled: # Now this function has two responsibilities ... # BAD: Using dataclasses.asdict() with nested frozen dataclasses # (can cause issues with complex nested types) data = dataclasses.asdict(entry) # Use manual serialization instead ``` ## When to Use - File processing pipelines (PDF parsing, OCR, text extraction, image analysis) - CLI tools that benefit from `--cache/--no-cache` options - Batch processing where the same files appear across runs - Adding caching to existing pure functions without modifying them ## When NOT to Use - Data that must always be fresh (real-time feeds) - Cache entries that would be extremely large (consider streaming instead) - Results that depend on parameters beyond file content (e.g., different extraction configs)

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — continuous measurement.
Reasoning tone: deliberate; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: content-hash-cache-pattern, sha-256, path-independent, auto-invalidating, cache, expensive।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: performance-optimization-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `content-hash-cache-pattern`
- `sha-256`
- `path-independent`
- `auto-invalidating`
- `cache`
- `expensive`
- `file`
- `processing`
- `results`
- `content`
- `hashes`
- `service`
- `layer`
- `separation`

### Invocation

```bash
nexus ask "<task>" --role content-hash-cache-pattern
nexus prompt --role content-hash-cache-pattern
nexus team role content-hash-cache-pattern
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `content-hash-cache-pattern` | must be verified before promotion to production | test report and reviewer sign-off |
| `sha-256` | provides a measurable signal for acceptance criteria | test report and reviewer sign-off |
| `path-independent` | must be verified before promotion to production | test report and reviewer sign-off |
| `auto-invalidating` | directly affects reliability and user-visible behaviour | benchmark or telemetry snapshot |
| `cache` | shapes design decisions in skills | test report and reviewer sign-off |
| `expensive` | directly affects reliability and user-visible behaviour | configuration diff and validation output |
| `file` | a common source of silent regressions when changed | audit log or reproducible transcript |
| `processing` | must be verified before promotion to production | audit log or reproducible transcript |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — validate a hypothesis with a minimal command.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected content-hash-cache-pattern, sha-256, path-independent surface and its owners.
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

Escalate when cost, latency or compliance budgets would be breached.
Primary teams: performance-optimization-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role content-hash-cache-pattern` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as content-hash-cache-pattern. Review the current state of content-hash-cache-pattern and list the top three risks ordered by task success.

Act as content-hash-cache-pattern. Produce a reversible plan to improve sha-256 with explicit verification commands and a rollback path.

Act as content-hash-cache-pattern. Explain to a newcomer in Bangla and English why path-independent matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising content-hash-cache-pattern without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "content-hash-cache-pattern"
nexus vault bundle "content-hash-cache-pattern"
nexus routelearn record --task "..." --predicted general --actual content-hash-cache-pattern
nexus timeline add --role content-hash-cache-pattern --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `content-hash-cache-pattern` | operational boundary | `content-hash-cache-pattern` |
| `sha-256` | review criterion | `content-hash-cache-pattern` |
| `path-independent` | design constraint | `content-hash-cache-pattern` |
| `auto-invalidating` | measurement surface | `content-hash-cache-pattern` |
| `cache` | measurement surface | `content-hash-cache-pattern` |
| `expensive` | operational boundary | `content-hash-cache-pattern` |
| `file` | operational boundary | `content-hash-cache-pattern` |
| `processing` | design constraint | `content-hash-cache-pattern` |

### Search this handbook with the local vault

```bash
nexus vault search "content-hash-cache-pattern" --prefix playbooks/roles
nexus vault bundle "content-hash-cache-pattern content-hash-cache-pattern"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
