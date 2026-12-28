# Telecom LLM Agent Workflow

Route customer messages to intents, plan tool calls with guardrails, escalate low confidence or sensitive cases to a human, and score agent decisions.

Synthetic learning project built to practise the target role skills. All data is synthetic; no employer, customer or personal data is used.

## Architecture

```mermaid
flowchart LR
  N0[Customer message] --> N1
  N1[Intent and risk routing] --> N2
  N2[Tool plan with guardrails] --> N3
  N3[Human escalation or reply] --> N4
  N4[Evaluation log]
```

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Design notes

Standard library only, deterministic inputs, explicit decision rules and human review for sensitive or low confidence outcomes. Tests cover the core calculation, an edge case and the decision or alert rule.

## Metrics and monitoring

In production I would log input completeness, decision rates, latency, errors, alert precision and review outcomes, compare versions on held out cases, and keep an audit trail before acting on automated recommendations.
