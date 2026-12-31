---
name: v04-llm-engineering-hardener
description: Hardening procedure for llm engineering (5 specialists)
---

# Hardening — LLM Engineering

Applies to the 5 `llm-engineering-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable hardening workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: enforce a guardrail
- `pytest`: validate a change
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

- `llm-engineering-hardener-lead`
- `llm-engineering-hardener-senior`
- `llm-engineering-hardener-principal`
- `llm-engineering-hardener-forensic`
- `llm-engineering-hardener-pragmatic`
