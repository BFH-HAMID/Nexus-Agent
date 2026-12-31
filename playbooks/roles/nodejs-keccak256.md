# nodejs-keccak256

> Role ID: `nodejs-keccak256` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Prevent Ethereum hashing bugs in JavaScript and TypeScript. Node's sha3-256 is NIST SHA3, not Ethereum Keccak-256, and silently breaks selectors, signatures, storage slots, and address derivation. Use when hashing for Ethereum in JavaScript or TypeScript, or when a selector, signature, storage slot, or derived address is wrong. # Node.js Keccak-256 Ethereum uses Keccak-256, not the NIST-standardized SHA3 variant exposed by Node's `crypto.createHash('sha3-256')`. ## When to Use - Computing Ethereum function selectors or event topics - Building EIP-712, signature, Merkle, or storage-slot helpers in JS/TS - Reviewing any code that hashes Ethereum data with Node crypto directly ## How It Works The two algorithms produce different outputs for the same input, and Node will not warn you. ```javascript import crypto from 'crypto'; import { keccak256, toUtf8Bytes } from 'ethers'; const data = 'hello'; const nistSha3 = crypto.createHash('sha3-256').update(data).digest('hex'); const keccak = keccak256(toUtf8Bytes(data)).slice(2); console.log(nistSha3 === keccak); // false ``` ## Examples ### ethers v6 ```typescript import { keccak256, toUtf8Bytes, solidityPackedKeccak256, id } from 'ethers'; const hash = keccak256(new Uint8Array([0x01, 0x02])); const hash2 = keccak256(toUtf8Bytes('hello')); const topic = id('Transfer(address,address,uint256)'); const packed = solidityPackedKeccak256( ['address', 'uint256'], ['0x742d35Cc6634C0532925a3b8D4C9B569890FaC1c', 100n], ); ``` ### viem ```typescript import { keccak256, toBytes } from 'viem'; const hash = keccak256(toBytes('hello')); ``` ### web3.js ```javascript const hash = web3.utils.keccak256('hello'); const packed = web3.utils.soliditySha3( { type: 'address', value: '0x742d35Cc6634C0532925a3b8D4C9B569890FaC1c' }, { type: 'uint256', value: '100' }, ); ``` ### Common patterns ```typescript import { id, keccak256, AbiCoder } from 'ethers'; const selector = id('transfer(address,uint256)').slice(0, 10); const typeHash = keccak256(toUtf8Bytes('Transfer(address from,address to,uint256 value)')); function getMappingSlot(key: string, mappingSlot: number): string { return keccak256( AbiCoder.defaultAbiCoder().encode(['address', 'uint256'], [key, mappingSlot]), ); } ``` ### Address from public key ```typescript import { keccak256 } from 'ethers'; function pubkeyToAddress(pubkeyBytes: Uint8Array): string { const hash = keccak256(pubkeyBytes.slice(1)); return '0x' + hash.slice(-40); } ``` ### Audit your codebase ```bash grep -rn "createHash.*sha3" --include="*.ts" --include="*.js" --exclude-dir=node_modules . grep -rn "keccak256" --include="*.ts" --include="*.js" . | grep -v node_modules ``` ## Rule For Ethereum contexts, never use `crypto.createHash('sha3-256')`. Use Keccak-aware helpers from `ethers`, `viem`, `web3`, or another explicit Keccak implementation.

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: methodical; verification style: evidence-based checklist review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই ভূমিকা পরিমাপযোগ্য ফলাফল এবং পুনরায় ব্যবহারযোগ্য নথির উপর ফোকাস করে।
এই role-এর মূল বিষয়সমূহ: nodejs-keccak256, sha3-256, keccak-256, prevent, ethereum, hashing।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: blockchain-defi-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `nodejs-keccak256`
- `sha3-256`
- `keccak-256`
- `prevent`
- `ethereum`
- `hashing`
- `bugs`
- `javascript`
- `typescript`
- `node`
- `nist`
- `sha3`
- `not`
- `silently`

### Invocation

```bash
nexus ask "<task>" --role nodejs-keccak256
nexus prompt --role nodejs-keccak256
nexus team role nodejs-keccak256
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `nodejs-keccak256` | a common source of silent regressions when changed | configuration diff and validation output |
| `sha3-256` | shapes design decisions in skills | configuration diff and validation output |
| `keccak-256` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `prevent` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `ethereum` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `hashing` | provides a measurable signal for acceptance criteria | configuration diff and validation output |
| `bugs` | shapes design decisions in skills | benchmark or telemetry snapshot |
| `javascript` | must be verified before promotion to production | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — enforce a guardrail in CI.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected nodejs-keccak256, sha3-256, keccak-256 surface and its owners.
3. Identify the smallest reversible change that satisfies the request.
4. Write down the failure modes and the verification command before editing.
5. Apply the change following balance speed with safety.
6. Run evidence-based checklist review.
7. Measure task success and safety against the baseline.
8. Record residuals, follow-ups and the exact evidence used.

## 7. Quality Gates

| Gate | Metric | Threshold guidance |
|---|---|---|
| G1 | task success | documented with a pass/fail artefact |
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
Primary teams: blockchain-defi-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role nodejs-keccak256` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as nodejs-keccak256. Review the current state of nodejs-keccak256 and list the top three risks ordered by task success.

Act as nodejs-keccak256. Produce a reversible plan to improve sha3-256 with explicit verification commands and a rollback path.

Act as nodejs-keccak256. Explain to a newcomer in Bangla and English why keccak-256 matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising nodejs-keccak256 without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "nodejs-keccak256"
nexus vault bundle "nodejs-keccak256"
nexus routelearn record --task "..." --predicted general --actual nodejs-keccak256
nexus timeline add --role nodejs-keccak256 --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `nodejs-keccak256` | design constraint | `nodejs-keccak256` |
| `sha3-256` | design constraint | `nodejs-keccak256` |
| `keccak-256` | review criterion | `nodejs-keccak256` |
| `prevent` | measurement surface | `nodejs-keccak256` |
| `ethereum` | design constraint | `nodejs-keccak256` |
| `hashing` | core concept to verify | `nodejs-keccak256` |
| `bugs` | measurement surface | `nodejs-keccak256` |
| `javascript` | core concept to verify | `nodejs-keccak256` |

### Search this handbook with the local vault

```bash
nexus vault search "nodejs-keccak256" --prefix playbooks/roles
nexus vault bundle "nodejs-keccak256 nodejs-keccak256"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
