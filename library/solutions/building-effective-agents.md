---
title: "Building Effective Agents"
slug: building-effective-agents
authors: ["Erik Schluntz", "Barry Zhang"]
year: 2024
venue: "Anthropic (engineering/research)"
type: blog
domain: solutions
tags: [orchestration-patterns, workflows, routing, evaluator-optimizer, foundational]
url: https://www.anthropic.com/research/building-effective-agents
pdf: ""
doi: ""
arxiv: ""
license: "© Anthropic — linked, not reproduced"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The canonical, vendor-neutral catalog of orchestration patterns. If the library has one
> "start here" entry for Solutions, this is it.

## TL;DR

Distinguishes **workflows** (LLMs orchestrated through predefined code paths) from **agents**
(LLMs that dynamically direct their own process and tool use), and presents five composable
patterns plus a strong "**start simple**" principle: add agentic complexity only when it
demonstrably improves outcomes.

## Summary

Built on the **augmented LLM** (model + retrieval + tools + memory), the post lays out a ladder
of patterns: **prompt chaining** (decompose into sequential steps with gates), **routing**
(classify then dispatch to specialized handlers), **parallelization** (sectioning and voting),
**orchestrator-workers** (a central LLM dynamically delegates to workers and synthesizes), and
**evaluator-optimizer** (generate → critique → refine). It cautions that many use cases need only
a single well-engineered LLM call, and that frameworks can obscure the underlying prompts/control
flow.

## Key Takeaways

- Prefer the simplest thing that works; most "agent" needs are met by workflows.
- Five reusable patterns cover the majority of orchestration designs.
- Measure before adding agents; complexity trades latency/cost for flexibility.

## Solutions & Patterns

- Prompt chaining · routing · parallelization (sectioning/voting) · orchestrator-workers ·
  evaluator-optimizer · the augmented-LLM building block.

## Why It Matters

Provides the shared pattern vocabulary the rest of this domain instantiates, and the direct
counterpoint to "Don't Build Multi-Agents" in Problems (simplicity-first, but pro-orchestration).

## Full Content

Not reproduced (proprietary). See `url`. `full_text_included: false`.

## Citation

```bibtex
@misc{schluntz2024building,
  title  = {Building Effective Agents},
  author = {Schluntz, Erik and Zhang, Barry},
  howpublished = {Anthropic},
  year   = {2024},
  url    = {https://www.anthropic.com/research/building-effective-agents}
}
```
