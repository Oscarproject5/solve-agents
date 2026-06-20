---
title: "OpenAI Agents SDK & Swarm: Routines and Handoffs"
slug: openai-agents-sdk-swarm
authors: ["OpenAI"]
year: 2025
venue: "OpenAI (Agents SDK docs; Swarm reference)"
type: docs
domain: solutions
tags: [frameworks, routing, handoffs, orchestration-patterns, guardrails]
url: https://openai.github.io/openai-agents-python/
pdf: ""
doi: ""
arxiv: ""
license: "Open source (MIT)"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The minimalist orchestration model: just **routines** and **handoffs**. A clarifying contrast
> to heavyweight graph/role frameworks.

## TL;DR

OpenAI's Swarm introduced two primitives — **routines** (an instruction + the tools to execute
it, i.e. an agent) and **handoffs** (a function that transfers control to another agent). The
**Agents SDK** (March 2025) is the production successor, adding **guardrails**, **tracing**, and
TypeScript support.

## Summary

Swarm deliberately "solves orchestration by subtracting": it is stateless, with each run
processing messages through one or more agents that can hand off to a better-suited peer. The
Agents SDK keeps these primitives but hardens them for production with guardrails (input/output
validation), tracing/observability, and sessions. Handoffs implement lightweight **routing** and
delegation without a central graph.

## Key Takeaways

- Routines + handoffs are a tiny, composable orchestration vocabulary.
- Statelessness keeps control flow simple and debuggable.
- Production needs (guardrails, tracing) are first-class in the SDK, not afterthoughts.

## Solutions & Patterns

- **Routing via handoffs**; lightweight agent definition; guardrails and tracing for reliability.

## Why It Matters

Demonstrates that much orchestration value comes from disciplined routing/delegation rather than
elaborate frameworks — a useful design baseline.

## Full Content

Not reproduced (see `url`; Swarm: github.com/openai/swarm). `full_text_included: false`.

## Citation

```bibtex
@misc{openai2025agentssdk,
  title  = {OpenAI Agents SDK and Swarm: Routines and Handoffs},
  author = {{OpenAI}},
  year   = {2025},
  url    = {https://openai.github.io/openai-agents-python/}
}
```
