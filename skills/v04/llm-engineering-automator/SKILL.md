---
name: v04-llm-engineering-automator
description: Automation procedure for llm engineering (5 specialists)
---

# Automation — LLM Engineering

Applies to the 5 `llm-engineering-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable automation workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: produce evidence
- `pytest`: produce evidence
- `ragas`: enforce a guardrail
- `ollama`: produce evidence
- `vllm`: inspect state

## Verification checklist

- [ ] `task success` checked against baseline
- [ ] `hallucination rate` checked against baseline
- [ ] `token cost` checked against baseline
- [ ] `eval regression` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `llm-engineering-automator-lead`
- `llm-engineering-automator-senior`
- `llm-engineering-automator-principal`
- `llm-engineering-automator-forensic`
- `llm-engineering-automator-pragmatic`
