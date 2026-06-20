---
title: "ReAct: Synergizing Reasoning and Acting in Language Models"
slug: react-reasoning-and-acting
authors: ["Shunyu Yao", "Jeffrey Zhao", "Dian Yu", "Nan Du", "Izhak Shafran", "Karthik Narasimhan", "Yuan Cao"]
year: 2023
venue: "ICLR 2023; arXiv:2210.03629"
type: paper
domain: solutions
tags: [planning, reasoning, tool-orchestration, agent-loop, foundational]
url: https://arxiv.org/abs/2210.03629
pdf: https://arxiv.org/pdf/2210.03629
doi: ""
arxiv: "2210.03629"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The foundational agent loop. Almost every orchestration framework's core control flow is a
> descendant of ReAct's interleaving of thought, action, and observation.

## TL;DR

Interleave **reasoning traces** ("thoughts") with **actions** (tool/API/environment calls) and
**observations** in a single loop. Reasoning guides which action to take; observations ground the
next thought — reducing hallucination and enabling tool use.

## Summary

ReAct prompts a model to alternate between *Thought*, *Action*, and *Observation* steps. The
reasoning helps the model plan, track state, and handle exceptions, while the actions let it
consult external sources (e.g., a search API). On knowledge tasks it reduces hallucination versus
chain-of-thought alone; on interactive benchmarks (ALFWorld, WebShop) it improves success and
yields human-interpretable trajectories.

## Key Takeaways

- The Thought→Action→Observation loop is the canonical single-agent control flow.
- Grounding reasoning in tool observations curbs hallucination and error accumulation.
- Trajectories are interpretable and steerable — a basis for debugging and guardrails.

## Solutions & Patterns

- The **agent loop** primitive underlying ReAct-style agents, function-calling agents, and the
  per-agent behavior inside multi-agent orchestrators.

## Why It Matters

Defines the building block the rest of the "Solutions" library composes (routing, orchestration,
reflection all wrap a ReAct-like loop).

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2210.03629` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{yao2023react,
  title     = {ReAct: Synergizing Reasoning and Acting in Language Models},
  author    = {Yao, Shunyu and Zhao, Jeffrey and Yu, Dian and Du, Nan and Shafran, Izhak and Narasimhan, Karthik and Cao, Yuan},
  booktitle = {ICLR},
  year      = {2023},
  url       = {https://arxiv.org/abs/2210.03629}
}
```
