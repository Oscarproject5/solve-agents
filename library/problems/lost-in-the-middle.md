---
title: "Lost in the Middle: How Language Models Use Long Contexts"
slug: lost-in-the-middle
authors: ["Nelson F. Liu", "Kevin Lin", "John Hewitt", "Ashwin Paranjape", "Michele Bevilacqua", "Fabio Petroni", "Percy Liang"]
year: 2024
venue: "TACL 2024; arXiv:2307.03172"
type: paper
domain: problems
tags: [context, memory, architecture, long-context, retrieval]
url: https://arxiv.org/abs/2307.03172
pdf: https://arxiv.org/pdf/2307.03172
doi: "10.1162/tacl_a_00638"
arxiv: "2307.03172"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The canonical evidence for a core architectural trap in agent memory/context design: stuffing
> more into the context window does not mean the model will *use* it.

## TL;DR

LLM performance is **U-shaped** over the position of relevant information in a long context:
models use evidence well at the very beginning or end and **degrade sharply when key
information sits in the middle.** Naive "just put it all in context" memory strategies are fragile.

## Summary

The authors probe multi-document QA and key-value retrieval as a function of where the relevant
content appears in the input. Accuracy is highest when relevant info is at the start (primacy)
or end (recency) and drops markedly in the middle — and longer contexts generally make things
worse, even for models explicitly built for long contexts.

## Key Takeaways

- Position matters: middle-of-context information is frequently ignored ("lost in the middle").
- More context tokens ≠ more usable information; retrieval/ordering must be deliberate.
- Direct implication for agents: dumping full history/scratchpads into context silently drops
  signal — curate, rank, and place context intentionally.

## Failure Modes Covered

- Context/memory mismanagement: relevant evidence present but unused; degradation as context
  grows; the root cause behind many "the agent forgot what it was told" bugs.

## Why It Matters

Underpins context-engineering practice (compaction, retrieval, recency placement) that the
"Solutions" domain operationalizes; explains a large class of orchestration memory failures.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2307.03172` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@article{liu2024lost,
  title   = {Lost in the Middle: How Language Models Use Long Contexts},
  author  = {Liu, Nelson F. and Lin, Kevin and Hewitt, John and Paranjape, Ashwin and Bevilacqua, Michele and Petroni, Fabio and Liang, Percy},
  journal = {Transactions of the Association for Computational Linguistics (TACL)},
  year    = {2024},
  url     = {https://arxiv.org/abs/2307.03172}
}
```
