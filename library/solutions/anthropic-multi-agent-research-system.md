---
title: "How We Built Our Multi-Agent Research System"
slug: anthropic-multi-agent-research-system
authors: ["Anthropic (Applied AI / Research Engineering)"]
year: 2025
venue: "Anthropic Engineering"
type: blog
domain: solutions
tags: [orchestration-patterns, orchestrator-worker, production, parallelization, evaluation]
url: https://www.anthropic.com/engineering/built-multi-agent-research-system
pdf: ""
doi: ""
arxiv: ""
license: "© Anthropic — linked, not reproduced"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> A rare, detailed production write-up of an orchestrator-worker system that *works* — including
> the costs and failure modes, which makes it valuable for both halves of this library.

## TL;DR

Claude's Research feature is an **orchestrator-worker** system: a lead agent plans and spawns
3-5 specialized subagents that search **in parallel**, then synthesizes results with a separate
citation pass. On Anthropic's internal research eval it **beat single-agent Claude Opus 4 by
~90.2%** — at roughly **15× the tokens** of a normal chat.

## Summary

The post details how and when multi-agent helps: tasks that are broad, parallelizable, and
exceed a single context window. The lead agent decomposes the query, delegates with clear
objectives, and composes findings; subagents act as parallel "intelligent filters." It is candid
about engineering reality — prompt design for delegation, scaling effort to query complexity,
parallel tool calls for speed, the difficulty of evaluating non-deterministic multi-agent
behavior, and production concerns (stateful execution where errors compound, careful
deployments, end-state evaluation).

## Key Takeaways

- Orchestrator-worker shines for broad, parallelizable search/research; not for tightly coupled
  or shared-context tasks.
- Token cost is large (~15×) — multi-agent buys breadth/throughput, not free quality.
- Production multi-agent is mostly *engineering*: delegation prompts, parallelism, observability,
  and evaluation of trajectories, not just outcomes.

## Solutions & Patterns

- **Orchestrator-worker** at production scale; parallel subagent fan-out; separate
  synthesis/citation stage; effort scaling.

## Why It Matters

The empirical "when multi-agent is worth it" counterpart to Cognition's "don't build
multi-agents," grounding the trade-off in a shipped system.

## Full Content

Not reproduced (proprietary). See `url`. `full_text_included: false`.

## Citation

```bibtex
@misc{anthropic2025multiagent,
  title  = {How We Built Our Multi-Agent Research System},
  author = {{Anthropic}},
  howpublished = {Anthropic Engineering},
  year   = {2025},
  url    = {https://www.anthropic.com/engineering/built-multi-agent-research-system}
}
```
