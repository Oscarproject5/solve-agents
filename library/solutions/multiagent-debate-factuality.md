---
title: "Improving Factuality and Reasoning in Language Models through Multiagent Debate"
slug: multiagent-debate-factuality
authors: ["Yilun Du", "Shuang Li", "Antonio Torralba", "Joshua B. Tenenbaum", "Igor Mordatch"]
year: 2023
venue: "arXiv:2305.14325; ICML 2024"
type: paper
domain: solutions
tags: [multi-agent-debate, verification, ensemble, reasoning, orchestration-patterns]
url: https://arxiv.org/abs/2305.14325
pdf: https://arxiv.org/pdf/2305.14325
doi: ""
arxiv: "2305.14325"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The reference proposal for "society of minds" debate as a verification/ensembling pattern —
> best read alongside *Problem Drift* (Problems), which shows its limits.

## TL;DR

Have **multiple LLM instances propose and debate** their answers over several rounds, converging
on a refined common answer. This improves factual accuracy and reasoning over single-model
outputs across several tasks.

## Summary

Each agent generates a candidate, then reads peers' answers and critiques/updates its own across
rounds until convergence. The cross-examination reduces individual errors and hallucinations and
acts as a model-agnostic, inference-time ensemble. The paper reports gains on reasoning and
factuality benchmarks.

## Key Takeaways

- Debate is a simple, model-agnostic way to ensemble and self-verify at inference time.
- Multiple rounds help — but only up to a point (see *Problem Drift*: too many rounds hurt).
- Effectiveness depends on agents actually disagreeing; correlated models limit gains (cf.
  monoculture collapse in Problems).

## Solutions & Patterns

- **Multi-agent debate / cross-examination**; inference-time ensembling for verification.

## Why It Matters

A canonical orchestration pattern for accuracy; the library pairs it with its failure analysis so
builders configure rounds, diversity, and termination deliberately.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2305.14325` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{du2023debate,
  title  = {Improving Factuality and Reasoning in Language Models through Multiagent Debate},
  author = {Du, Yilun and Li, Shuang and Torralba, Antonio and Tenenbaum, Joshua B. and Mordatch, Igor},
  year   = {2023},
  eprint = {2305.14325},
  url    = {https://arxiv.org/abs/2305.14325}
}
```
