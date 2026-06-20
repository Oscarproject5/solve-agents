---
title: "Generative Agents: Interactive Simulacra of Human Behavior"
slug: generative-agents-simulacra
authors: ["Joon Sung Park", "Joseph C. O'Brien", "Carrie J. Cai", "Meredith Ringel Morris", "Percy Liang", "Michael S. Bernstein"]
year: 2023
venue: "UIST 2023; arXiv:2304.03442"
type: paper
domain: solutions
tags: [memory-architecture, planning, reflection, multi-agent, foundational]
url: https://arxiv.org/abs/2304.03442
pdf: https://arxiv.org/pdf/2304.03442
doi: ""
arxiv: "2304.03442"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The "Smallville" paper — the reference design for a **memory stream + retrieval + reflection +
> planning** loop that keeps long-lived agents coherent.

## TL;DR

25 agents in a sandbox town exhibit believable individual and emergent social behavior using an
architecture that **stores experiences in a memory stream**, **retrieves** by recency /
importance / relevance, periodically **reflects** into higher-level insights, and **plans**
accordingly.

## Summary

The core contribution is an agent architecture for long-term coherence: a natural-language
*memory stream* records observations; a retrieval function scores memories by recency,
importance, and relevance; *reflection* synthesizes memories into abstract insights; and
*planning* turns reflections into time-structured action. The result is emergent, plausible
behavior (e.g., agents organizing an event) over long horizons.

## Key Takeaways

- Recency/importance/relevance retrieval is a practical answer to "what context do I load now?"
- Reflection (memory → insight) combats context overload and supports planning.
- A blueprint for durable memory that directly mitigates "lost in the middle"-style failures.

## Solutions & Patterns

- **Memory-stream architecture**; importance-weighted retrieval; reflection; long-horizon
  planning; emergent multi-agent coordination.

## Why It Matters

Foundational memory design reused across agent frameworks; the retrieval+reflection pattern is a
direct, practical countermeasure to context-management problems catalogued in "Problems."

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2304.03442` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{park2023generative,
  title     = {Generative Agents: Interactive Simulacra of Human Behavior},
  author    = {Park, Joon Sung and O'Brien, Joseph C. and Cai, Carrie J. and Morris, Meredith Ringel and Liang, Percy and Bernstein, Michael S.},
  booktitle = {UIST},
  year      = {2023},
  url       = {https://arxiv.org/abs/2304.03442}
}
```
