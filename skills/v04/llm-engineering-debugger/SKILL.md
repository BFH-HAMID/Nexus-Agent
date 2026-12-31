---
name: v04-llm-engineering-debugger
description: Diagnostics procedure for llm engineering (5 specialists)
---

# Diagnostics — LLM Engineering

Applies to the 5 `llm-engineering-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable diagnostics workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: inspect state
- `pytest`: inspect state
- `ragas`: inspect state
- `ollama`: produce evidence
- `vllm`: validate a change

## Verification checklist

- [ ] `task success` checked against baseline
- [ ] `hallucination rate` checked against baseline
- [ ] `token cost` checked against baseline
- [ ] `eval regression` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `llm-engineering-debugger-lead`
- `llm-engineering-debugger-senior`
- `llm-engineering-debugger-principal`
- `llm-engineering-debugger-forensic`
- `llm-engineering-debugger-pragmatic`
