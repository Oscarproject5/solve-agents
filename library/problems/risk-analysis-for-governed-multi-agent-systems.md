---
title: "Risk Analysis Techniques for Governed LLM-based Multi-Agent Systems"
slug: risk-analysis-for-governed-multi-agent-systems
authors: ["Alistair Reid", "Simon O'Callaghan", "Liam Carroll", "Tiberio Caetano"]
year: 2025
venue: "arXiv:2508.05687"
type: report
domain: problems
tags: [governance, reliability, coordination, safety, risk-analysis]
url: https://arxiv.org/abs/2508.05687
pdf: https://arxiv.org/pdf/2508.05687
doi: ""
arxiv: "2508.05687"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> A governance-and-risk lens on multi-agent failure: it catalogs *systemic* failure modes that
> emerge from agents interacting, not from any single model being wrong.

## TL;DR

A risk-analysis report identifying **six critical failure modes** of governed multi-agent
systems: cascading reliability failures, inter-agent communication failures, monoculture
collapse, conformity bias, deficient theory of mind, and mixed-motive dynamics.

## Summary

Aimed at organizations that control their agent configurations, the report adapts safety/risk
techniques to the early identification of multi-agent hazards. Its six failure modes capture how
problems *compound and correlate* across agents — e.g., shared base models causing correlated
errors (monoculture), agents converging on wrong answers (conformity), and misaligned incentives
between agents (mixed motive).

## Key Takeaways

- Multi-agent risk is *systemic*: correlated failures and emergent dynamics, not isolated bugs.
- **Monoculture collapse** — many agents sharing one model fail together — undercuts the
  "ensemble for robustness" intuition.
- **Conformity bias** and **deficient theory of mind** explain coordination breakdowns.

## Failure Modes Covered

- Cascading reliability failures, inter-agent communication failures, monoculture collapse,
  conformity bias, deficient theory of mind, mixed-motive dynamics.

## Why It Matters

Bridges reliability and governance; gives risk vocabulary for review boards and complements
MAST's bottom-up taxonomy with a top-down, systemic view.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2508.05687` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{reid2025risk,
  title  = {Risk Analysis Techniques for Governed LLM-based Multi-Agent Systems},
  author = {Reid, Alistair and O'Callaghan, Simon and Carroll, Liam and Caetano, Tiberio},
  year   = {2025},
  eprint = {2508.05687},
  url    = {https://arxiv.org/abs/2508.05687}
}
```
