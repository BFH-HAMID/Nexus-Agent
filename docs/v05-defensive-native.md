# Defensive native layer (v0.5.0)

> Nexus Agent v0.5.0 · `docs/v05-defensive-native.md` · EN / বাংলা

v0.5.0 adds a small defensive toolkit written in two native languages:

| Piece | Language | Binary | Python fallback |
|---|---|---|---|
| `nexus guard` | Nim | `native/bin/nexus-guard` | yes — `nexus/guard/core.py` (reference) |
| `nexus sentinel` | Rust (std only) | `native/bin/nexus-sentinel` | no — native only |

Everything here is **read-only**. Nothing executes files, nothing writes inside the
inspected tree, and symlinks are never followed.

## বাংলা সারাংশ

এই স্তর তিনটি কাজ করে: ফাইলের hash ও integrity manifest তৈরি ও যাচাই, সিক্রেট/
credential খোঁজা (মান কখনো প্রিন্ট হয় না), এবং path traversal ও symlink দিয়ে বাইরে
যাওয়া আটকানো। `nexus sentinel` ransomware-এর মতো আচরণ ধরে: হঠাৎ অনেক ফাইল মুছে যাওয়া,
extension বদলানো, বা সাধারণ নয় এমন উচ্চ-entropy লেখা। Nim বা Rust না থাকলে `guard`
স্বয়ংক্রিয়ভাবে Python সংস্করণে চলে।

## Commands

```bash
nexus guard status                       # which engine is active
nexus guard sha256 FILE...               # sha256sum-compatible output
nexus guard manifest ROOT --out m.tsv    # sha256 + size + path for every regular file
nexus guard verify ROOT m.tsv            # OK / MODIFIED / NEW / MISSING; exit 1 on drift
nexus guard scan [ROOT]                  # secret scanner; prints rule + location only
nexus guard confine ROOT CANDIDATE       # ok / deny outside-root / deny symlink-component

nexus sentinel snapshot DIR before.tsv
# ... time passes ...
nexus sentinel snapshot DIR after.tsv
nexus sentinel diff before.tsv after.tsv --threshold 25
```

Add `--engine native|python|auto` (default `auto`) to any `guard` command.

Exit codes: `0` clean, `1` finding / drift / denied, `2` usage or I/O error.
`sentinel diff` exits `0` (ok), `3` (suspicious), `4` (alarm).

## Secret scanner rules

| Rule | Matches |
|---|---|
| `aws-access-key-id` | `AKIA` / `ASIA` + 16 upper-case letters or digits |
| `github-token` | `ghp_`, `gho_`, `ghu_`, `ghs_`, `ghr_` + 36 alphanumerics |
| `github-fine-grained-pat` | `github_pat_` + 22–255 characters |
| `slack-token` | `xoxb-`, `xoxa-`, `xoxp-`, `xoxr-`, `xoxs-` tokens |
| `google-api-key` | `AIza` + 35 characters |
| `openai-style-key` | `sk-` + 32–200 characters |
| `private-key-block` | a `-----BEGIN … PRIVATE KEY-----` header |
| `credential-assignment` | `password`, `secret`, `token`, `api_key`… assigned a quoted value of 12+ characters |
| `high-entropy-string` | a quoted run of 24+ base64-ish characters with Shannon entropy ≥ 4.3 bits |

Skipped: `.git`, `node_modules`, `__pycache__`, `.venv`, `venv`, `dist`, `build`,
binary files (NUL in the first 4 KiB), files over 1 MiB, and any line containing the
marker `nexus-guard:allow`. Use the marker only for reviewed false positives.

Scanner output never contains the secret value, only `path:line`, the rule, and the kind.

## Sentinel heuristics

`diff` counts four things between two snapshots:

* **deleted** — paths that disappeared.
* **ext_renames** — a vanished `notes.txt` reappearing as `notes.txt.locked`, or as
  `notes.lockbit` in the same directory.
* **encrypted_like** — new or changed files whose first 64 KiB have entropy ≥ 7.5 bits
  per byte and whose extension is not a known compressed format (zip, jpg, mp4, pdf…).
* **modified** — same path, different size or mtime (informational).

Verdict: `alarm` when any of deleted / ext_renames / encrypted_like reaches the
threshold (default 25); `suspicious` at one fifth of the threshold (minimum 3); otherwise `ok`.
These are heuristics. A legitimate bulk cleanup or a folder of already-encrypted
archives can trigger them, so treat an alarm as a prompt to look, not proof.

## Building the native binaries

```bash
sh native/build.sh          # nim → native/bin/nexus-guard, cargo → native/bin/nexus-sentinel
```

* Nim ≥ 2.0 is needed for `nexus-guard`. Without it, `guard` uses the Python reference.
* Cargo is needed for `nexus-sentinel`. Without it, `nexus sentinel` prints the build hint.
* `NEXUS_GUARD_BIN` and `NEXUS_SENTINEL_BIN` override the binary location.

Compiled output lives in `native/bin/` and is git-ignored.

## Verification

* `tests/test_v05_guard.py` checks the Python reference against `hashlib` and the
  scanner against fixtures with known tokens. When the Nim binary is built, it also
  checks that native and Python output match byte-for-byte.
* `native/rust/nexus-sentinel` has unit tests (`cargo test`) for entropy, rename
  detection, and verdict thresholds.
