---
title: "Cognitive Architectures for Language Agents (CoALA)"
slug: coala-cognitive-architectures
authors: ["Theodore R. Sumers", "Shunyu Yao", "Karthik Narasimhan", "Thomas L. Griffiths"]
year: 2024
venue: "TMLR 2024; arXiv:2309.02427"
type: paper
domain: solutions
tags: [memory-architecture, planning, framework, agent-loop, conceptual]
url: https://arxiv.org/abs/2309.02427
pdf: https://arxiv.org/pdf/2309.02427
doi: ""
arxiv: "2309.02427"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> A unifying conceptual framework for *how to structure* a language agent — the reference
> blueprint for memory, action space, and decision-making.

## TL;DR

CoALA organizes language agents along three axes: **memory** (working, episodic, semantic,
procedural), **action space** (internal reasoning/retrieval/learning vs. external grounding),
and a structured **decision-making loop** (plan → act). It situates today's agents in the
lineage of classic cognitive architectures.

## Summary

Rather than a new system, CoALA offers a framework to *design and compare* agents. Working memory
holds the current context; long-term memory is split into episodic (experience), semantic
(facts), and procedural (skills). Actions are internal (reasoning, retrieval, learning) or
external (grounding in environments/tools). A decision cycle proposes, evaluates, and selects
actions. The paper uses this to taxonomize prior agents and chart open directions.

## Key Takeaways

- Clear separation of memory types is a design lever for reliability and context management.
- Distinguishing internal vs. external actions clarifies grounding and verification.
- A vocabulary for comparing agent designs apples-to-apples.

## Solutions & Patterns

- **Agent cognitive architecture**: modular memory, structured action space, decision loop.

## Why It Matters

Gives the "Solutions" domain a principled scaffold; many memory/orchestration choices map onto
CoALA's axes, and its memory taxonomy directly addresses context-management failures.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2309.02427` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@article{sumers2024coala,
  title   = {Cognitive Architectures for Language Agents},
  author  = {Sumers, Theodore R. and Yao, Shunyu and Narasimhan, Karthik and Griffiths, Thomas L.},
  journal = {Transactions on Machine Learning Research (TMLR)},
  year    = {2024},
  url     = {https://arxiv.org/abs/2309.02427}
}
```
