---
name: v04-llm-engineering-operator
description: Operations procedure for llm engineering (5 specialists)
---

# Operations — LLM Engineering

Applies to the 5 `llm-engineering-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves prompt design, RAG, evaluation harness, guardrails.
- You need a repeatable operations workflow grounded in langchain, pytest, ragas.
- The outcome must be judged by task success, hallucination rate, token cost.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for task success and hallucination rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `langchain`: produce evidence
- `pytest`: validate a change
- `ragas`: produce evidence
- `ollama`: validate a change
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

- `llm-engineering-operator-lead`
- `llm-engineering-operator-senior`
- `llm-engineering-operator-principal`
- `llm-engineering-operator-forensic`
- `llm-engineering-operator-pragmatic`
