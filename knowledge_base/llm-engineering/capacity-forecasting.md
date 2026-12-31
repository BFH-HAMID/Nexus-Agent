# LLM Engineering: Capacity Forecasting

> Domain `llm-engineering` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in llm engineering.
Primary signals: task success, hallucination rate, token cost, eval regression.

## Preconditions

- Current state of `prompt design` recorded with timestamp and owner.
- Current state of `RAG` recorded with timestamp and owner.
- Current state of `evaluation harness` recorded with timestamp and owner.
- Current state of `guardrails` recorded with timestamp and owner.
- Current state of `tool use` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare prompt design using `langchain`.
- Capture task success before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect RAG using `pytest`.
- Capture hallucination rate before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute evaluation harness using `ragas`.
- Capture token cost before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate guardrails using `ollama`.
- Capture eval regression before and after.
- Note any deviation from the expected state.

### 5. Record

- Record tool use using `vllm`.
- Capture task success before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `task success` improves | change is effective | proceed to next phase |
| `task success` regresses | hidden coupling in prompt design | pause and investigate |
| `task success` unchanged | langchain did not affect the target | revisit hypothesis |

| `hallucination rate` improves | change is effective | proceed to next phase |
| `hallucination rate` regresses | hidden coupling in RAG | pause and investigate |
| `hallucination rate` unchanged | pytest did not affect the target | revisit hypothesis |

| `token cost` improves | change is effective | proceed to next phase |
| `token cost` regresses | hidden coupling in evaluation harness | pause and investigate |
| `token cost` unchanged | ragas did not affect the target | revisit hypothesis |

| `eval regression` improves | change is effective | proceed to next phase |
| `eval regression` regresses | hidden coupling in guardrails | pause and investigate |
| `eval regression` unchanged | ollama did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good prompt design state.
3. Re-measure task success and hallucination rate and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

LLM Engineering এ Capacity Forecasting করার আগে prompt design, RAG, evaluation harness যাচাই করুন এবং task success, hallucination rate এর বেসলাইন সংরক্ষণ করুন।
