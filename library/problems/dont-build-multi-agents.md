---
title: "Don't Build Multi-Agents: How to Build Reliable LLM Applications"
slug: dont-build-multi-agents
authors: ["Walden Yan"]
year: 2025
venue: "Cognition AI (engineering blog)"
type: blog
domain: problems
tags: [architecture, context-engineering, coordination, reliability, anti-pattern]
url: https://cognition.ai/blog/dont-build-multi-agents
pdf: ""
doi: ""
arxiv: ""
license: "© Cognition AI — linked, not reproduced"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The influential industry counter-argument to multi-agent hype, from the team behind Devin.
> Belongs in "Problems" because its thesis is that parallel multi-agent architectures are an
> architectural trap for most tasks.

## TL;DR

Parallel multi-agent systems are **fragile** because context and decisions fragment across
agents, producing conflicting assumptions that cannot be reconciled. The recommended default is
**single-threaded agents with rigorous context engineering**, escalating to specialized
sub-agents only with careful context handoff.

## Summary

Cognition argues that the hard part of agent building is *context engineering* — making sure
every decision-making step sees the right, consistent context. Multi-agent designs that split
work across parallel actors break two principles the post advocates: **(1) share full context /
the full agent trace**, and **(2) actions carry implicit decisions, so conflicting decisions by
separate agents cause incoherent results.** Their guidance: prefer linear, single-threaded
control; if you must parallelize, compress history reliably and avoid letting sub-agents make
conflicting decisions without a shared context.

## Key Takeaways

- "Share context" and "avoid conflicting implicit decisions" are the two load-bearing
  principles; naive multi-agent fan-out violates both.
- Long-running single agents need reliable **context compression** (often a trained model) to
  fit history into the window — itself a hard sub-problem (cf. *Lost in the Middle*).
- Most "agents" that succeed in production are mostly well-engineered software with LLMs at key
  points, not swarms of autonomous agents.

## Failure Modes Covered

- Dispersed/inconsistent context, conflicting implicit decisions across agents, fragile
  parallel orchestration — i.e., the architectural traps MAST measures, argued from practice.

## Why It Matters

A pragmatic, widely-read articulation of *when not to* go multi-agent; pairs directly with
Anthropic's "Building Effective Agents" (Solutions) which makes the complementary case.

## Full Content

Not reproduced (proprietary blog). See `url`. `full_text_included: false`.

## Citation

```bibtex
@misc{yan2025dontbuild,
  title  = {Don't Build Multi-Agents},
  author = {Yan, Walden},
  howpublished = {Cognition AI blog},
  year   = {2025},
  url    = {https://cognition.ai/blog/dont-build-multi-agents}
}
```
