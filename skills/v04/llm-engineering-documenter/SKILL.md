---
name: v04-llm-engineering-documenter
description: Documentation procedure for llm engineering (5 specialists)
---

# Documentation — LLM Engineering

Applies to the 5 `llm-engineering-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable documentation workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: enforce a guardrail
- `pytest`: inspect state
- `ragas`: inspect state
- `ollama`: inspect state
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

- `llm-engineering-documenter-lead`
- `llm-engineering-documenter-senior`
- `llm-engineering-documenter-principal`
- `llm-engineering-documenter-forensic`
- `llm-engineering-documenter-pragmatic`
