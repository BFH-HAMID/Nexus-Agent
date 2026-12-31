---
name: v04-llm-engineering-optimizer
description: Performance procedure for llm engineering (5 specialists)
---

# Performance — LLM Engineering

Applies to the 5 `llm-engineering-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable performance workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: produce evidence
- `pytest`: inspect state
- `ragas`: produce evidence
- `ollama`: inspect state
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

- `llm-engineering-optimizer-lead`
- `llm-engineering-optimizer-senior`
- `llm-engineering-optimizer-principal`
- `llm-engineering-optimizer-forensic`
- `llm-engineering-optimizer-pragmatic`
