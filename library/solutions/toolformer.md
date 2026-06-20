---
title: "Toolformer: Language Models Can Teach Themselves to Use Tools"
slug: toolformer
authors: ["Timo Schick", "Jane Dwivedi-Yu", "Roberto Dessì", "Roberta Raileanu", "Maria Lomeli", "Luke Zettlemoyer", "Nicola Cancedda", "Thomas Scialom"]
year: 2023
venue: "NeurIPS 2023; arXiv:2302.04761 (Meta AI)"
type: paper
domain: solutions
tags: [tool-orchestration, tool-use, self-supervised, grounding, foundational]
url: https://arxiv.org/abs/2302.04761
pdf: https://arxiv.org/pdf/2302.04761
doi: ""
arxiv: "2302.04761"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> An early, influential demonstration that models can learn *when and how* to call tools — the
> grounding mechanism that makes tool-orchestration reliable.

## TL;DR

Toolformer teaches an LM, in a **self-supervised** way, to decide which **APIs** to call, when,
and with what arguments — inserting API calls into text using only a handful of demonstrations,
and keeping a call only if it reduces next-token loss.

## Summary

The model annotates raw text with candidate API calls (calculator, QA, search, translation,
calendar), executes them, and keeps the calls that improve language-modeling loss, producing a
self-supervised dataset to fine-tune on. The resulting model uses tools to improve zero-shot
performance without sacrificing core abilities.

## Key Takeaways

- Tool use can be learned with minimal supervision and a utility (loss-reduction) filter.
- Grounding outputs in tools mitigates hallucination — the basis of reliable function-calling.
- Conceptual precursor to today's function-calling and MCP-style tool orchestration.

## Solutions & Patterns

- **Learned tool invocation**; self-supervised tool-use data; grounding via external calls.

## Why It Matters

Tool grounding is the backbone of dependable agents; Toolformer frames the core decision —
*which tool, when* — that orchestration and protocols (MCP) later standardize.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2302.04761` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{schick2023toolformer,
  title     = {Toolformer: Language Models Can Teach Themselves to Use Tools},
  author    = {Schick, Timo and Dwivedi-Yu, Jane and Dess{\\`i}, Roberto and Raileanu, Roberta and Lomeli, Maria and Zettlemoyer, Luke and Cancedda, Nicola and Scialom, Thomas},
  booktitle = {NeurIPS},
  year      = {2023},
  url       = {https://arxiv.org/abs/2302.04761}
}
```
