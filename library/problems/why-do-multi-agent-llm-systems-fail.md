---
title: "Why Do Multi-Agent LLM Systems Fail?"
slug: why-do-multi-agent-llm-systems-fail
authors: ["Mert Cemri", "Melissa Z. Pan", "Shuyi Yang", "Lakshya A. Agrawal", "Kurt Keutzer", "Matei Zaharia", "Joseph E. Gonzalez", "Ion Stoica"]
year: 2025
venue: "arXiv:2503.13657; NeurIPS 2025 (Datasets & Benchmarks)"
type: paper
domain: problems
tags: [taxonomy, coordination, inter-agent-misalignment, verification, evaluation, reliability]
url: https://arxiv.org/abs/2503.13657
pdf: https://arxiv.org/pdf/2503.13657
doi: ""
arxiv: "2503.13657"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The single most-cited empirical study of *why* multi-agent LLM systems break. It is the
> anchor reference for the "Problems" half of this library — a grounded taxonomy rather than
> anecdote.

## TL;DR

A UC Berkeley team hand-annotated 1,600+ execution traces across 7 popular multi-agent
frameworks and distilled **14 distinct failure modes** into the **MAST** taxonomy (Multi-Agent
System failure Taxonomy). The headline finding: most failures are **design and coordination
problems, not raw model-capability problems.**

## Summary

The authors analyze why agentic multi-agent systems (MAS) underperform despite strong base
models. Six expert annotators labeled traces (inter-annotator Cohen's κ = 0.88), producing a
taxonomy of 14 failure modes grouped into three categories: **(1) specification & system-design
issues**, **(2) inter-agent misalignment / coordination breakdowns**, and **(3) task
verification & termination failures**. Roughly 42% of failures trace to specification/design,
~37% to inter-agent misalignment, and ~21% to poor verification.

## Key Takeaways

- Failures are dominated by *organizational* causes — unclear role/spec, dropped context,
  agents ignoring peers — rather than the LLM "not being smart enough."
- Adding agents does not monotonically improve results; naive multi-agent scaling often *adds*
  coordination failure surface (a rebuttal to the "more agents = better" assumption).
- A reproducible, inter-rater-validated taxonomy enables apples-to-apples failure analysis.

## Failure Modes Covered

- **System design:** disobeying role/spec, step repetition, loss of conversation history,
  unaware of termination conditions.
- **Inter-agent misalignment:** conversation reset, failure to clarify, derailment, information
  withholding, ignored input from other agents.
- **Task verification:** premature termination, no/weak verification, incorrect verification.

## Why It Matters

Gives builders a shared vocabulary to diagnose orchestration bugs and shows that reliability
gains come mostly from better specifications, context-passing, and verification — not from
swapping in a bigger model.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2503.13657` on a networked machine to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{cemri2025why,
  title     = {Why Do Multi-Agent LLM Systems Fail?},
  author    = {Cemri, Mert and Pan, Melissa Z. and Yang, Shuyi and Agrawal, Lakshya A. and Keutzer, Kurt and Zaharia, Matei and Gonzalez, Joseph E. and Stoica, Ion},
  booktitle = {NeurIPS Datasets and Benchmarks},
  year      = {2025},
  eprint    = {2503.13657},
  url       = {https://arxiv.org/abs/2503.13657}
}
```
