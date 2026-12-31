---
name: v04-llm-engineering-builder
description: Implementation procedure for llm engineering (5 specialists)
---

# Implementation — LLM Engineering

Applies to the 5 `llm-engineering-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable implementation workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: validate a change
- `pytest`: inspect state
- `ragas`: inspect state
- `ollama`: enforce a guardrail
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

- `llm-engineering-builder-lead`
- `llm-engineering-builder-senior`
- `llm-engineering-builder-principal`
- `llm-engineering-builder-forensic`
- `llm-engineering-builder-pragmatic`
