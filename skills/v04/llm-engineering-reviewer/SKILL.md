---
name: v04-llm-engineering-reviewer
description: Review procedure for llm engineering (5 specialists)
---

# Review — LLM Engineering

Applies to the 5 `llm-engineering-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable review workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: produce evidence
- `pytest`: inspect state
- `ragas`: produce evidence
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

- `llm-engineering-reviewer-lead`
- `llm-engineering-reviewer-senior`
- `llm-engineering-reviewer-principal`
- `llm-engineering-reviewer-forensic`
- `llm-engineering-reviewer-pragmatic`
