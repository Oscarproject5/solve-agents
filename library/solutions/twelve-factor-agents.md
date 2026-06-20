---
title: "12-Factor Agents: Patterns of Reliable LLM Applications"
slug: twelve-factor-agents
authors: ["Dexter Horthy"]
year: 2025
venue: "HumanLayer (GitHub + AI Engineer World's Fair talk)"
type: docs
domain: solutions
tags: [orchestration-patterns, reliability, context-engineering, guardrails, engineering]
url: https://github.com/humanlayer/12-factor-agents
pdf: ""
doi: ""
arxiv: ""
license: "Open source (see repo)"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> A practitioner distillation (à la 12-Factor App) of what actually makes agents reliable in
> production — pragmatic engineering over autonomy maximalism.

## TL;DR

Twelve patterns for production-grade LLM apps emphasizing that the most reliable "agents" are
mostly **well-engineered software with LLMs at key points**: own your control flow, own your
prompts and context window, manage state explicitly, and build small, focused micro-agents.

## Summary

Dexter (Dex) Horthy of HumanLayer codified hard-won lessons into 12 factors. Core themes: treat
the LLM as a component, not the architecture; **own control flow** (don't cede it to an
autonomous loop); **curate the context window** deliberately; separate and manage **state**;
make tools/structured outputs explicit; keep agents **small and focused**; and combine
deterministic code (structure, guardrails) with LLM flexibility at strategic points.

## Key Takeaways

- Reliability comes from engineering discipline, not from maximizing autonomy.
- Explicit control flow, context curation, and state management beat "let the agent figure it
  out."
- Small, composable micro-agents are easier to test, debug, and operate.

## Solutions & Patterns

- **Hybrid deterministic+LLM design**; owned control flow; explicit context/state management;
  micro-agents; structured tool I/O.

## Why It Matters

Maps almost one-to-one onto the failure modes in "Problems" (context, coordination,
verification), offering concrete, widely-adopted countermeasures.

## Full Content

Not reproduced (see `url`). `full_text_included: false`.

## Citation

```bibtex
@misc{horthy202512factor,
  title  = {12-Factor Agents: Patterns of Reliable LLM Applications},
  author = {Horthy, Dexter},
  howpublished = {HumanLayer},
  year   = {2025},
  url    = {https://github.com/humanlayer/12-factor-agents}
}
```
