---
name: v04-llm-engineering-migrator
description: Migration procedure for llm engineering (5 specialists)
---

# Migration — LLM Engineering

Applies to the 5 `llm-engineering-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable migration workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: enforce a guardrail
- `pytest`: produce evidence
- `ragas`: enforce a guardrail
- `ollama`: produce evidence
- `vllm`: enforce a guardrail

## Verification checklist

- [ ] `task success` checked against baseline
- [ ] `hallucination rate` checked against baseline
- [ ] `token cost` checked against baseline
- [ ] `eval regression` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `llm-engineering-migrator-lead`
- `llm-engineering-migrator-senior`
- `llm-engineering-migrator-principal`
- `llm-engineering-migrator-forensic`
- `llm-engineering-migrator-pragmatic`
