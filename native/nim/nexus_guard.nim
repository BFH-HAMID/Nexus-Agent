## nexus-guard — native defensive checks for Nexus Agent (v0.5.0).
##
## Subcommands (all read-only; nothing is ever executed or modified):
##
##   sha256   FILE...              sha256sum-compatible lines: "<hex>\t<path>"
##   manifest ROOT                 "<sha256>\t<size>\t<relpath>" lines, sorted
##   verify   ROOT MANIFEST        compare ROOT against a manifest; exit 1 on drift
##   scan     ROOT                 secret / credential scanner (never prints values);
##                                 a line containing nexus-guard:allow is skipped
##   confine  ROOT CANDIDATE       reject path traversal and symlink escapes
##   version
##
## Exit codes: 0 clean, 1 finding / drift / denied, 2 usage or I/O error.
##
## The Python reference implementation in nexus/guard/core.py must produce
## byte-identical output; tests/test_v05_guard.py checks that parity.

import std/[os, strutils, algorithm, math, tables]

const
  Version = "0.5.0"
  MaxScanBytes = 1024 * 1024
  BinarySniffBytes = 4096
  EntropyMinLen = 24
  EntropyThreshold = 4.3
  AllowMarker = "nexus-guard:allow"
  SkipDirs = [".git", "node_modules", "__pycache__", ".venv", "venv",
              "dist", "build", ".mypy_cache", ".pytest_cache"]

# ── SHA-256 (FIPS 180-4), streaming ──────────────────────────────────────────

const K: array[64, uint32] = [
  0x428a2f98'u32, 0x71374491'u32, 0xb5c0fbcf'u32, 0xe9b5dba5'u32, 0x3956c25b'u32,
  0x59f111f1'u32, 0x923f82a4'u32, 0xab1c5ed5'u32, 0xd807aa98'u32, 0x12835b01'u32,
  0x243185be'u32, 0x550c7dc3'u32, 0x72be5d74'u32, 0x80deb1fe'u32, 0x9bdc06a7'u32,
  0xc19bf174'u32, 0xe49b69c1'u32, 0xefbe4786'u32, 0x0fc19dc6'u32, 0x240ca1cc'u32,
  0x2de92c6f'u32, 0x4a7484aa'u32, 0x5cb0a9dc'u32, 0x76f988da'u32, 0x983e5152'u32,
  0xa831c66d'u32, 0xb00327c8'u32, 0xbf597fc7'u32, 0xc6e00bf3'u32, 0xd5a79147'u32,
  0x06ca6351'u32, 0x14292967'u32, 0x27b70a85'u32, 0x2e1b2138'u32, 0x4d2c6dfc'u32,
  0x53380d13'u32, 0x650a7354'u32, 0x766a0abb'u32, 0x81c2c92e'u32, 0x92722c85'u32,
  0xa2bfe8a1'u32, 0xa81a664b'u32, 0xc24b8b70'u32, 0xc76c51a3'u32, 0xd192e819'u32,
  0xd6990624'u32, 0xf40e3585'u32, 0x106aa070'u32, 0x19a4c116'u32, 0x1e376c08'u32,
  0x2748774c'u32, 0x34b0bcb5'u32, 0x391c0cb3'u32, 0x4ed8aa4a'u32, 0x5b9cca4f'u32,
  0x682e6ff3'u32, 0x748f82ee'u32, 0x78a5636f'u32, 0x84c87814'u32, 0x8cc70208'u32,
  0x90befffa'u32, 0xa4506ceb'u32, 0xbef9a3f7'u32, 0xc67178f2'u32]

type
  Sha256 = object
    h: array[8, uint32]
    buf: array[64, byte]
    bufLen: int
    total: uint64

proc rotr(x: uint32, n: int): uint32 {.inline.} =
  (x shr n) or (x shl (32 - n))

proc initSha(): Sha256 =
  result.h = [0x6a09e667'u32, 0xbb67ae85'u32, 0x3c6ef372'u32, 0xa54ff53a'u32,
              0x510e527f'u32, 0x9b05688c'u32, 0x1f83d9ab'u32, 0x5be0cd19'u32]

proc compress(s: var Sha256, chunk: openArray[byte]) =
  var w: array[64, uint32]
  for i in 0 ..< 16:
    w[i] = (uint32(chunk[i * 4]) shl 24) or (uint32(chunk[i * 4 + 1]) shl 16) or
           (uint32(chunk[i * 4 + 2]) shl 8) or uint32(chunk[i * 4 + 3])
  for i in 16 ..< 64:
    let s0 = rotr(w[i - 15], 7) xor rotr(w[i - 15], 18) xor (w[i - 15] shr 3)
    let s1 = rotr(w[i - 2], 17) xor rotr(w[i - 2], 19) xor (w[i - 2] shr 10)
    w[i] = w[i - 16] + s0 + w[i - 7] + s1
  var a = s.h[0]
  var b = s.h[1]
  var c = s.h[2]
  var d = s.h[3]
  var e = s.h[4]
  var f = s.h[5]
  var g = s.h[6]
  var h = s.h[7]
  for i in 0 ..< 64:
    let bigS1 = rotr(e, 6) xor rotr(e, 11) xor rotr(e, 25)
    let ch = (e and f) xor ((not e) and g)
    let t1 = h + bigS1 + ch + K[i] + w[i]
    let bigS0 = rotr(a, 2) xor rotr(a, 13) xor rotr(a, 22)
    let maj = (a and b) xor (a and c) xor (b and c)
    let t2 = bigS0 + maj
    h = g
    g = f
    f = e
    e = d + t1
    d = c
    c = b
    b = a
    a = t1 + t2
  s.h[0] += a
  s.h[1] += b
  s.h[2] += c
  s.h[3] += d
  s.h[4] += e
  s.h[5] += f
  s.h[6] += g
  s.h[7] += h

proc update(s: var Sha256, data: openArray[byte]) =
  s.total += uint64(data.len)
  var i = 0
  while i < data.len:
    let take = min(64 - s.bufLen, data.len - i)
    for j in 0 ..< take:
      s.buf[s.bufLen + j] = data[i + j]
    s.bufLen += take
    i += take
    if s.bufLen == 64:
      s.compress(s.buf)
      s.bufLen = 0

proc finish(s: var Sha256): string =
  let bitLen = s.total * 8'u64
  var pad: seq[byte] = @[0x80'u8]
  while (s.bufLen + pad.len) mod 64 != 56:
    pad.add 0'u8
  for k in countdown(7, 0):
    pad.add byte((bitLen shr (k * 8)) and 0xff'u64)
  s.update(pad)
  result = ""
  for v in s.h:
    result.add toLowerAscii(toHex(int(v), 8))

proc sha256Bytes(data: openArray[byte]): string =
  var s = initSha()
  s.update(data)
  s.finish()

proc sha256File(path: string): string =
  var f: File
  if not open(f, path, fmRead):
    raise newException(IOError, "cannot open " & path)
  defer: f.close()
  var s = initSha()
  var buf = newSeq[byte](65536)
  while true:
    let n = f.readBytes(buf, 0, buf.len)
    if n <= 0:
      break
    s.update(buf.toOpenArray(0, n - 1))
  s.finish()

# ── helpers ─────────────────────────────────────────────────────────────────

proc posixPath(p: string): string =
  p.replace('\\', '/')

proc isAlnum(c: char): bool {.inline.} =
  c in {'a'..'z', 'A'..'Z', '0'..'9'}

proc readLimited(path: string, limit: int): string =
  var f: File
  if not open(f, path, fmRead):
    return ""
  defer: f.close()
  result = newString(limit)
  let n = f.readBuffer(addr result[0], limit)
  result.setLen(n)

proc isBinaryPrefix(data: string): bool =
  for i in 0 ..< min(data.len, BinarySniffBytes):
    if data[i] == '\0':
      return true

# Lists regular files under root (no symlinks, no skipped dirs) as sorted
# forward-slash relative paths.
proc listFiles(root: string): seq[string] =
  proc walk(dir, rel: string, acc: var seq[string]) =
    for kind, path in walkDir(dir, relative = false, checkDir = false):
      let name = extractFilename(path)
      let relPath = if rel.len == 0: name else: rel & "/" & name
      case kind
      of pcFile:
        acc.add relPath
      of pcDir:
        if name notin SkipDirs:
          walk(path, relPath, acc)
      else:
        discard # symlinks and special files are never followed
  walk(root, "", result)
  result.sort(cmp)

# ── commands ────────────────────────────────────────────────────────────────

proc cmdSha256(files: seq[string]): int =
  if files.len == 0:
    stderr.writeLine "usage: nexus-guard sha256 FILE..."
    return 2
  for f in files:
    try:
      echo sha256File(f), "\t", posixPath(f)
    except IOError as e:
      stderr.writeLine e.msg
      return 2
  0

proc cmdManifest(root: string): int =
  for rel in listFiles(root):
    let full = root / rel
    let size = getFileSize(full)
    echo sha256File(full), "\t", size, "\t", rel
  0

proc cmdVerify(root, manifestPath: string): int =
  if not fileExists(manifestPath):
    stderr.writeLine "manifest not found: " & manifestPath
    return 2
  var expected = initOrderedTable[string, (string, string)]()
  for line in lines(manifestPath):
    let parts = line.split('\t', maxsplit = 2)
    if parts.len != 3 or parts[0].len != 64:
      stderr.writeLine "malformed manifest line"
      return 2
    expected[parts[2]] = (parts[0], parts[1])
  var drift = 0
  var seen = initOrderedTable[string, bool]()
  for rel in listFiles(root):
    seen[rel] = true
    if rel notin expected:
      echo "NEW\t", rel
      inc drift
      continue
    let current = sha256File(root / rel)
    if current != expected[rel][0]:
      echo "MODIFIED\t", rel
      inc drift
    else:
      echo "OK\t", rel
  for rel, _ in expected.pairs:
    if rel notin seen:
      echo "MISSING\t", rel
      inc drift
  echo "# drift=", drift
  if drift > 0: 1 else: 0

# Secret rules --------------------------------------------------------------

type TokenRule = object
  name: string
  prefixes: seq[string]
  bodyChars: set[char]
  minLen, maxLen: int

const TokenRules: seq[TokenRule] = @[
  TokenRule(name: "aws-access-key-id", prefixes: @["AKIA", "ASIA"],
            bodyChars: {'A'..'Z', '0'..'9'}, minLen: 16, maxLen: 16),
  TokenRule(name: "github-token", prefixes: @["ghp_", "gho_", "ghu_", "ghs_", "ghr_"],
            bodyChars: {'a'..'z', 'A'..'Z', '0'..'9'}, minLen: 36, maxLen: 36),
  TokenRule(name: "github-fine-grained-pat", prefixes: @["github_pat_"],
            bodyChars: {'a'..'z', 'A'..'Z', '0'..'9', '_'}, minLen: 22, maxLen: 255),
  TokenRule(name: "slack-token", prefixes: @["xoxb-", "xoxa-", "xoxp-", "xoxr-", "xoxs-"],
            bodyChars: {'a'..'z', 'A'..'Z', '0'..'9', '-'}, minLen: 10, maxLen: 200),
  TokenRule(name: "google-api-key", prefixes: @["AIza"],
            bodyChars: {'a'..'z', 'A'..'Z', '0'..'9', '_', '-'}, minLen: 35, maxLen: 35),
  TokenRule(name: "openai-style-key", prefixes: @["sk-"],
            bodyChars: {'a'..'z', 'A'..'Z', '0'..'9', '_', '-'}, minLen: 32, maxLen: 200),
]

const AssignKeywords = ["api_key", "apikey", "api-key", "secret", "password",
                        "passwd", "token", "access_key", "access-key"]

proc tokenFindings(line: string): seq[string] =
  ## Returns rule names that match somewhere on the line (token rules only).
  for rule in TokenRules:
    var found = false
    for prefix in rule.prefixes:
      var pos = line.find(prefix)
      while pos >= 0 and not found:
        let before = if pos == 0: ' ' else: line[pos - 1]
        var j = pos + prefix.len
        while j < line.len and line[j] in rule.bodyChars and (j - (pos + prefix.len)) < rule.maxLen:
          inc j
        let bodyLen = j - (pos + prefix.len)
        let after = if j < line.len: line[j] else: ' '
        let boundaryAfter = not (after in rule.bodyChars or isAlnum(after))
        if not isAlnum(before) and bodyLen >= rule.minLen and bodyLen <= rule.maxLen and boundaryAfter:
          found = true
        pos = line.find(prefix, pos + 1)
    if found:
      result.add rule.name
  if line.contains("-----BEGIN") and line.contains("PRIVATE KEY-----"):
    result.add "private-key-block"

proc assignmentFinding(line: string): bool =
  ## keyword, then a quote within 20 non-quote chars, then >=12 non-quote chars, then a quote.
  let lower = line.toLowerAscii
  for kw in AssignKeywords:
    var pos = lower.find(kw)
    while pos >= 0:
      var i = pos + kw.len
      let limit = min(line.len, i + 20)
      while i < limit and line[i] notin {'"', '\''}:
        inc i
      if i < line.len and line[i] in {'"', '\''}:
        var j = i + 1
        while j < line.len and line[j] notin {'"', '\'', '\n'}:
          inc j
        if j - (i + 1) >= 12 and j < line.len and line[j] in {'"', '\''}:
          return true
      pos = lower.find(kw, pos + 1)
  false

proc shannon(s: string): float =
  # Fixed 0..255 order so the float sum matches the Python reference exactly.
  var counts: array[256, int]
  for c in s:
    counts[ord(c)] += 1
  let n = float(s.len)
  for v in counts:
    if v > 0:
      let p = float(v) / n
      result -= p * log2(p)

proc entropyFindings(line: string): bool =
  ## quoted run of base64/hex-ish chars, long and high entropy.
  const body = {'a'..'z', 'A'..'Z', '0'..'9', '+', '/', '=', '_', '-'}
  var i = 0
  while i < line.len:
    if line[i] in {'"', '\''}:
      var j = i + 1
      while j < line.len and line[j] in body:
        inc j
      let runLen = j - (i + 1)
      if runLen >= EntropyMinLen and j < line.len and line[j] in {'"', '\''}:
        if shannon(line[i + 1 ..< j]) >= EntropyThreshold:
          return true
        i = j + 1
        continue
    inc i
  false

proc scanLine(line: string, rel: string, lineNo: int, out_hits: var seq[string]) =
  for rule in tokenFindings(line):
    out_hits.add rel & ":" & $lineNo & "\t" & rule & "\t" & "token"
  if assignmentFinding(line):
    out_hits.add rel & ":" & $lineNo & "\tcredential-assignment\tvalue"
  if entropyFindings(line):
    out_hits.add rel & ":" & $lineNo & "\thigh-entropy-string\tquoted"

proc cmdScan(root: string): int =
  var hits: seq[string] = @[]
  var scanned = 0
  for rel in listFiles(root):
    let full = root / rel
    if getFileSize(full) > MaxScanBytes:
      continue
    let head = readLimited(full, BinarySniffBytes)
    if isBinaryPrefix(head):
      continue
    inc scanned
    var lineNo = 0
    for line in lines(full):
      inc lineNo
      let text = line.strip(leading = false, chars = {'\r'})
      if text.len > 4000 or text.contains(AllowMarker):
        continue
      scanLine(text, posixPath(rel), lineNo, hits)
  for h in hits:
    echo h
  echo "# findings=", hits.len, " files=", scanned
  if hits.len > 0: 1 else: 0

proc cmdConfine(root, candidate: string): int =
  let realRoot = expandFilename(root)
  if not dirExists(realRoot):
    stderr.writeLine "root is not a directory"
    return 2
  let joined = if isAbsolute(candidate): candidate else: realRoot / candidate
  let norm = normalizedPath(absolutePath(joined))
  let prefix = realRoot.strip(leading = false, chars = {'/'}) & "/"
  if not (norm == realRoot or norm.startsWith(prefix)):
    echo "deny\toutside-root"
    return 1
  # Every existing component below the root must be a real file or directory.
  var cur = realRoot
  let rest = norm[realRoot.len .. ^1].strip(chars = {'/'})
  if rest.len > 0:
    for part in rest.split('/'):
      cur = cur / part
      if symlinkExists(cur):
        echo "deny\tsymlink-component\t", posixPath(cur)
        return 1
  echo "ok\t", posixPath(norm)
  0

proc usage(): int =
  stderr.writeLine "nexus-guard " & Version & " — usage:"
  stderr.writeLine "  nexus-guard sha256 FILE..."
  stderr.writeLine "  nexus-guard manifest ROOT"
  stderr.writeLine "  nexus-guard verify ROOT MANIFEST"
  stderr.writeLine "  nexus-guard scan ROOT"
  stderr.writeLine "  nexus-guard confine ROOT CANDIDATE"
  2

when isMainModule:
  let args = commandLineParams()
  if args.len == 0:
    quit usage()
  let rc = case args[0]
    of "version", "--version": echo Version; 0
    of "sha256": cmdSha256(args[1 .. ^1])
    of "manifest":
      if args.len != 2: usage() else: cmdManifest(args[1])
    of "verify":
      if args.len != 3: usage() else: cmdVerify(args[1], args[2])
    of "scan":
      if args.len != 2: usage() else: cmdScan(args[1])
    of "confine":
      if args.len != 3: usage() else: cmdConfine(args[1], args[2])
    else: usage()
  quit rc
