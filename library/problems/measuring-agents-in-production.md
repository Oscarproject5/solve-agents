---
title: "Measuring Agents in Production"
slug: measuring-agents-in-production
authors: ["Melissa Z. Pan", "et al."]
year: 2025
venue: "arXiv:2512.04123"
type: paper
domain: problems
tags: [reliability, evaluation, production, empirical, observability]
url: https://arxiv.org/abs/2512.04123
pdf: https://arxiv.org/pdf/2512.04123
doi: ""
arxiv: "2512.04123"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Empirical, practitioner-sourced ground truth on how real deployed agents are built and where
> they break — a counterweight to benchmark-only narratives.

## TL;DR

A systematic study of agents *in the wild*: 20 in-depth case studies plus surveys of 86
deployed systems across 26 domains. **Reliability** — consistent correct behavior over time — is
the paramount challenge, and teams address it with conservative systems design rather than
fancier models.

## Summary

The paper reports first-hand data from agent developers. Production agents skew simple and
controllable: ~68% execute at most 10 steps before human intervention, ~70% rely on prompting
off-the-shelf models (not fine-tuning), and ~74% depend primarily on human evaluation. Agents
are deployed mostly to boost productivity (~80%) and to serve human users rather than other
systems. Evaluation and verification paradigms lag behind architectural sophistication.

## Key Takeaways

- Real deployments favor short horizons, guardrails, and human-in-the-loop over fully
  autonomous long-horizon agents.
- The binding constraint is **reliability and evaluation**, not model intelligence.
- There is a measurement gap: teams lack good ways to verify agent behavior in production.

## Failure Modes Covered

- Reliability drift over time; inadequate verification/evaluation in production; over-reliance on
  human oversight as the de facto safety net.

## Why It Matters

Grounds the "Problems" library in field data and validates conservative orchestration patterns
(bounded steps, human checkpoints) as current best practice.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2512.04123` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{pan2025measuring,
  title  = {Measuring Agents in Production},
  author = {Pan, Melissa Z. and others},
  year   = {2025},
  eprint = {2512.04123},
  url    = {https://arxiv.org/abs/2512.04123}
}
```
