---
name: v04-llm-engineering-architect
description: Architecture procedure for llm engineering (5 specialists)
---

# Architecture — LLM Engineering

Applies to the 5 `llm-engineering-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable architecture workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: enforce a guardrail
- `pytest`: enforce a guardrail
- `ragas`: validate a change
- `ollama`: validate a change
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

- `llm-engineering-architect-lead`
- `llm-engineering-architect-senior`
- `llm-engineering-architect-principal`
- `llm-engineering-architect-forensic`
- `llm-engineering-architect-pragmatic`
