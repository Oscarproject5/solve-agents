---
title: "Towards a Science of AI Agent Reliability"
slug: towards-a-science-of-ai-agent-reliability
authors: ["Stephan Rabanser", "Sayash Kapoor", "Peter Kirgis", "Kangheng Liu", "Saiteja Utpala", "Arvind Narayanan"]
year: 2026
venue: "arXiv:2602.16666"
type: paper
domain: problems
tags: [reliability, evaluation, robustness, safety, metrics]
url: https://arxiv.org/abs/2602.16666
pdf: https://arxiv.org/pdf/2602.16666
doi: ""
arxiv: "2602.16666"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Argues that single-number "accuracy" hides the operational flaws that actually sink agents,
> and proposes a reliability-science framework borrowed from safety-critical engineering.

## TL;DR

Rising benchmark accuracy masks real-world fragility. The authors propose **twelve concrete
metrics** decomposing agent reliability along four dimensions — **consistency, robustness,
predictability, and safety** — so failures can be measured, not just averaged away.

## Summary

A 66-page position-plus-framework paper from Princeton-affiliated researchers (incl. Kapoor and
Narayanan of *AI Snake Oil*). Its core critique: compressing agent behavior into one success
metric obscures whether agents behave consistently across runs, withstand perturbations, fail
predictably, and keep error severity bounded. Grounded in safety-critical engineering, it offers
twelve measurable reliability metrics and an evaluation methodology.

## Key Takeaways

- `pass@1` / mean accuracy is insufficient; variance across runs and under perturbation matters.
- Reliability is multi-dimensional: consistency, robustness, predictability, safety.
- Predictable, bounded failure is a design goal — not just higher average success.

## Failure Modes Covered

- Run-to-run inconsistency, brittleness under perturbation, unpredictable/unbounded failures,
  and the evaluation blind spots that let these ship.

## Why It Matters

Provides the metric vocabulary the "Problems" domain needs to move from anecdotes to
engineering, and complements MAST (failure *modes*) with reliability *measurement*.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2602.16666` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{rabanser2026towards,
  title  = {Towards a Science of AI Agent Reliability},
  author = {Rabanser, Stephan and Kapoor, Sayash and Kirgis, Peter and Liu, Kangheng and Utpala, Saiteja and Narayanan, Arvind},
  year   = {2026},
  eprint = {2602.16666},
  url    = {https://arxiv.org/abs/2602.16666}
}
```
