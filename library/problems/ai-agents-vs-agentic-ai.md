---
title: "AI Agents vs. Agentic AI: A Conceptual Taxonomy, Applications and Challenges"
slug: ai-agents-vs-agentic-ai
authors: ["Ranjan Sapkota", "Konstantinos I. Roumeliotis", "Manoj Karkee"]
year: 2025
venue: "arXiv:2505.10468"
type: paper
domain: problems
tags: [taxonomy, architecture, coordination, challenges, survey]
url: https://arxiv.org/abs/2505.10468
pdf: https://arxiv.org/pdf/2505.10468
doi: ""
arxiv: "2505.10468"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Draws the line between single "AI agents" and orchestrated "Agentic AI," then catalogs the
> *new* failure surface that appears once you coordinate many agents.

## TL;DR

A widely-cited taxonomy distinguishing tool-using single agents from multi-agent **Agentic AI**,
and enumerating the challenges each inherits — for agentic systems: coordination, error
cascades, unpredictability, and verification at scale.

## Summary

The survey contrasts paradigms along autonomy, coordination, and memory, then maps applications
and an explicit challenges section. For Agentic AI it highlights amplified failure modes:
inter-agent coordination overhead, compounding/cascading errors, emergent unpredictability,
hallucination propagation, and the difficulty of explainability and verification when control is
distributed across agents.

## Key Takeaways

- "Agentic AI" is not just "more agents" — it introduces qualitatively new coordination and
  verification problems.
- Error and hallucination propagation across agents is a first-class risk.
- Proposed mitigations cluster around orchestration, memory design, and verification layers.

## Failure Modes Covered

- Coordination overhead, cascading errors, emergent unpredictability, hallucination propagation,
  weak explainability/verification in distributed control.

## Why It Matters

Gives a clean conceptual frame for the whole library — what changes (and breaks) when you move
from one agent to an orchestrated system.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2505.10468` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{sapkota2025aiagents,
  title  = {AI Agents vs. Agentic AI: A Conceptual Taxonomy, Applications and Challenges},
  author = {Sapkota, Ranjan and Roumeliotis, Konstantinos I. and Karkee, Manoj},
  year   = {2025},
  eprint = {2505.10468},
  url    = {https://arxiv.org/abs/2505.10468}
}
```
