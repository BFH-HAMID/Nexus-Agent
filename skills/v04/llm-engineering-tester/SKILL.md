---
name: v04-llm-engineering-tester
description: Test procedure for llm engineering (5 specialists)
---

# Test — LLM Engineering

Applies to the 5 `llm-engineering-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable test workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: enforce a guardrail
- `pytest`: enforce a guardrail
- `ragas`: inspect state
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

- `llm-engineering-tester-lead`
- `llm-engineering-tester-senior`
- `llm-engineering-tester-principal`
- `llm-engineering-tester-forensic`
- `llm-engineering-tester-pragmatic`
