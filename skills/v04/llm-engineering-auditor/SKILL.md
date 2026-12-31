---
name: v04-llm-engineering-auditor
description: Compliance procedure for llm engineering (5 specialists)
---

# Compliance — LLM Engineering

Applies to the 5 `llm-engineering-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable compliance workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: validate a change
- `pytest`: inspect state
- `ragas`: produce evidence
- `ollama`: validate a change
- `vllm`: produce evidence

## Verification checklist

- [ ] `task success` checked against baseline
- [ ] `hallucination rate` checked against baseline
- [ ] `token cost` checked against baseline
- [ ] `eval regression` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `llm-engineering-auditor-lead`
- `llm-engineering-auditor-senior`
- `llm-engineering-auditor-principal`
- `llm-engineering-auditor-forensic`
- `llm-engineering-auditor-pragmatic`
