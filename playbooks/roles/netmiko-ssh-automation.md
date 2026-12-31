# netmiko-ssh-automation

> Role ID: `netmiko-ssh-automation` · Category: `skills` · Agent: `default` · Source: `ecc.yaml`

## 1. Mission

Safe Python Netmiko patterns for read-only collection, bounded batch SSH, TextFSM parsing, guarded config changes, timeouts, and network automation error handling. Use when automating network device access with Python Netmiko, whether collecting state or pushing guarded config changes. # Netmiko SSH Automation Use this skill when writing or reviewing Python automation that connects to network devices with Netmiko. Keep the default path read-only; config changes need a separate change window, peer review, and rollback plan. ## When to Use - Collecting `show` command output across routers, switches, or firewalls. - Building a small audit script for interface, routing, or config evidence. - Adding timeouts and exception handling to network SSH scripts. - Parsing command output with TextFSM when a template exists. - Reviewing automation before it touches production devices. ## Safety Defaults - Start with read-only `send_command()` collection. - Keep inventory small and explicit; do not sweep whole address ranges. - Use environment variables, a vault, or `getpass`; never hardcode credentials. - Set connection and read timeouts. - Limit concurrency so older devices are not overloaded. - Require an explicit operator flag before `send_config_set()`. - Do not call `save_config()` until the change has been verified and approved. ## Read-Only Connection Pattern ```python import os from getpass import getpass from netmiko import ConnectHandler from netmiko.exceptions import ( NetmikoAuthenticationException, NetmikoTimeoutException, ReadTimeout, ) device = { "device_type": "cisco_ios", "host": "192.0.2.10", "username": os.environ.get("NETMIKO_USERNAME") or input("Username: "), "password": os.environ.get("NETMIKO_PASSWORD") or getpass("Password: "), "secret": os.environ.get("NETMIKO_ENABLE_SECRET"), "conn_timeout": 10, "auth_timeout": 20, "banner_timeout": 15, "read_timeout_override": 30, } try: with ConnectHandler(**device) as conn: if device.get("secret") and not conn.check_enable_mode(): conn.enable() output = conn.send_command("show ip interface brief", read_timeout=30) print(output) except NetmikoAuthenticationException: print("Authentication failed") except NetmikoTimeoutException: print("SSH connection timed out") except ReadTimeout: print("Command read timed out") ``` Use placeholder addresses from documentation ranges in examples. Keep real inventory in an ignored local file or a secrets-managed system. ## Batch Collection ```python from concurrent.futures import ThreadPoolExecutor, as_completed from typing import Any def collect_show(device: dict[str, Any], command: str) -> dict[str, Any]: host = device["host"] try: with ConnectHandler(**device) as conn: output = conn.send_command(command, read_timeout=45) return {"host": host, "ok": True, "output": output} except (NetmikoAuthenticationException, NetmikoTimeoutException, ReadTimeout) as exc: return {"host": host, "ok": False, "error": type(exc).__name__} results = [] with ThreadPoolExecutor(max_workers=8) as pool: futures = [pool.submit(collect_show, device, "show version") for device in devices] for future in as_completed(futures): results.append(future.result()) ``` Keep `max_workers` low unless the device estate and AAA systems are known to handle higher connection volume. ## Structured Parsing Netmiko can ask TextFSM, TTP, or Genie to parse supported command output. Treat parser output as an optimization, not the only evidence path. ```python with ConnectHandler(**device) as conn: parsed = conn.send_command( "show ip interface brief", use_textfsm=True, raise_parsing_error=False, read_timeout=30, ) if isinstance(parsed, str): print("No parser template matched; store raw output for review") else: for row in parsed: print(row) ``` If parsing drives a blocking decision, keep the raw command output alongside the parsed result so an operator can inspect mismatches. ## Guarded Config Pattern ```python import os commands = [ "interface GigabitEthernet0/1", "description CHANGE-1234 UPLINK-TO-CORE", ] apply_changes = os.environ.get("APPLY_NETWORK_CHANGES") == "1" if not apply_changes: print("Dry run only. Candidate commands:") print("\n".join(commands)) else: with ConnectHandler(**device) as conn: conn.enable() before = conn.send_command("show running-config interface GigabitEthernet0/1") output = conn.send_config_set(commands) after = conn.send_command("show running-config interface GigabitEthernet0/1") print(before) print(output) print(after) print("Verify behavior before saving startup config.") ``` Saving the config is a separate approval step. In production, include a rollback snippet and capture before/after evidence in the change record. ## Review Checklist - Does the script identify an explicit inventory source? - Are credentials absent from source, logs, and exception messages? - Are `conn_timeout`, `auth_timeout`, and command `read_timeout` set? - Are failures reported per device without stopping the whole batch? - Does the script avoid broad scans and unbounded concurrency? - Are config changes behind a dry-run or explicit operator flag? - Is `save_config()` separate from the initial push and tied to verification? ## Anti-Patterns - Hardcoding passwords, enable secrets, or private keys in source. - Sending config commands as the default code path. - Running automation against a CIDR range instead of a reviewed inventory. - Logging full running configs to shared systems without sanitization. - Treating parser success as proof that the device state is correct. ## See Also - Skill: `cisco-ios-patterns` - Skill: `network-config-validation` - Skill: `network-interface-health`

Operating posture: **Balanced** — balance speed with safety.
Discipline: **General Practice** — short reversible increments.
Reasoning tone: deliberate; verification style: automated gates then human review.

## 2. বাংলা সারসংক্ষেপ (Bangla Summary)

এই বিশেষজ্ঞ ভূমিকা পরিষ্কার প্রমাণ ও নিরাপদ পদক্ষেপের উপর জোর দেয়।
এই role-এর মূল বিষয়সমূহ: netmiko-ssh-automation, read-only, safe, python, netmiko, patterns।
প্রধান মাপকাঠি: task success, safety, clarity।
সম্পর্কিত টিম: platform-infrastructure-team।

## 3. Routing Signals

Keywords that select this role (lower-case, weighted by the router):

- `netmiko-ssh-automation`
- `read-only`
- `safe`
- `python`
- `netmiko`
- `patterns`
- `collection`
- `bounded`
- `batch`
- `ssh`
- `textfsm`
- `parsing`
- `guarded`
- `config`

### Invocation

```bash
nexus ask "<task>" --role netmiko-ssh-automation
nexus prompt --role netmiko-ssh-automation
nexus team role netmiko-ssh-automation
```

## 4. Domain Vocabulary

| Concept | Why it matters | Typical evidence |
|---|---|---|
| `netmiko-ssh-automation` | directly affects reliability and user-visible behaviour | test report and reviewer sign-off |
| `read-only` | a common source of silent regressions when changed | test report and reviewer sign-off |
| `safe` | a common source of silent regressions when changed | benchmark or telemetry snapshot |
| `python` | a common source of silent regressions when changed | documented decision record |
| `netmiko` | directly affects reliability and user-visible behaviour | audit log or reproducible transcript |
| `patterns` | must be verified before promotion to production | audit log or reproducible transcript |
| `collection` | provides a measurable signal for acceptance criteria | audit log or reproducible transcript |
| `bounded` | shapes design decisions in skills | benchmark or telemetry snapshot |

## 5. Tooling

Preferred tools and when to reach for them:

1. `nexus` — inspect current state before proposing changes.
2. `git` — automate a repeatable check or transformation.

## 6. Standard Workflow

1. Frame the objective, constraints and non-goals in one short paragraph.
2. Inventory the affected netmiko-ssh-automation, read-only, safe surface and its owners.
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
| G2 | safety | no regression versus the established baseline |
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

Escalate when blast radius exceeds one service or touches credentials.
Primary teams: platform-infrastructure-team.

| Situation | Hand to | Brief to include |
|---|---|---|
| Root cause crosses domain boundaries | `nexus teams role netmiko-ssh-automation` | Reproduction + evidence |
| Irreversible or high-risk action | operator / approval gate | Blast radius + rollback |
| Policy or compliance question | security-audit / policy pack | Affected controls + audit trail |
| Performance regression | performance-engineer | Baseline vs new measurement |

## 12. Sample Prompts

```text
Act as netmiko-ssh-automation. Review the current state of netmiko-ssh-automation and list the top three risks ordered by task success.

Act as netmiko-ssh-automation. Produce a reversible plan to improve read-only with explicit verification commands and a rollback path.

Act as netmiko-ssh-automation. Explain to a newcomer in Bangla and English why safe matters, with one concrete example.
```

## 13. Common Pitfalls

- Optimising netmiko-ssh-automation without a baseline measurement.
- Expanding scope beyond the agreed acceptance criteria.
- Treating a passing unit test as proof of production behaviour.
- Skipping the rollback plan for a state-changing step.
- Hiding uncertainty instead of stating what evidence is missing.
- Sending credentials or untrusted output to an unapproved endpoint.
- Confusing correlation with causation during diagnosis.
- Leaving configuration drift undocumented for the next operator.

## 14. Related Commands

```bash
nexus vault search "netmiko-ssh-automation"
nexus vault bundle "netmiko-ssh-automation"
nexus routelearn record --task "..." --predicted general --actual netmiko-ssh-automation
nexus timeline add --role netmiko-ssh-automation --label checkpoint
nexus spans list
```

## 15. Glossary & Cross-References

| Term | Meaning in this role | Related role |
|---|---|---|
| `netmiko-ssh-automation` | review criterion | `netmiko-ssh-automation` |
| `read-only` | operational boundary | `netmiko-ssh-automation` |
| `safe` | design constraint | `netmiko-ssh-automation` |
| `python` | design constraint | `netmiko-ssh-automation` |
| `netmiko` | operational boundary | `netmiko-ssh-automation` |
| `patterns` | core concept to verify | `netmiko-ssh-automation` |
| `collection` | design constraint | `netmiko-ssh-automation` |
| `bounded` | core concept to verify | `netmiko-ssh-automation` |

### Search this handbook with the local vault

```bash
nexus vault search "netmiko-ssh-automation" --prefix playbooks/roles
nexus vault bundle "netmiko-ssh-automation netmiko-ssh-automation"
```

---

*Generated from the installed role definition (`ecc.yaml`) by `scripts/build_v04_content.py`. Edit the role or its generator, not this handbook.*
