---
title: "A Survey on Evaluation of LLM-based Agents"
slug: survey-on-evaluation-of-llm-based-agents
authors: ["Asaf Yehudai", "Lilach Eden", "Alan Li", "Guy Uziel", "Yilun Zhao", "Roy Bar-Haim", "Arman Cohan", "Michal Shmueli-Scheuer"]
year: 2025
venue: "arXiv:2503.16416"
type: paper
domain: problems
tags: [evaluation, benchmarks, survey, reliability, observability]
url: https://arxiv.org/abs/2503.16416
pdf: https://arxiv.org/pdf/2503.16416
doi: ""
arxiv: "2503.16416"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The map of how we (fail to) measure agents. Weak/mismatched evaluation is itself a root cause
> of production surprises, which is why this sits in "Problems."

## TL;DR

A comprehensive survey of agent evaluation across capabilities (planning, tool use, memory,
self-reflection), application-specific benchmarks, generalist benchmarks, and evaluation
frameworks — surfacing major gaps: cost/efficiency, safety, robustness, and fine-grained
process (not just outcome) evaluation.

## Summary

The paper organizes the evaluation landscape along four lines: (1) fundamental agent
capabilities, (2) application-specific benchmarks, (3) generalist agent benchmarks, and (4)
evaluation frameworks. It identifies emerging trends (more realistic, live, and continuously
updated benchmarks) and open problems — notably the lack of cost-efficiency, safety, and
robustness metrics, and a shortage of *process-level* (step-by-step) evaluation.

## Key Takeaways

- Outcome-only benchmarks miss process failures; fine-grained evaluation is underdeveloped.
- Cost, safety, and robustness are under-measured relative to task success.
- Benchmarks risk overestimating production performance; live/continuously-updated evals help.

## Failure Modes Covered

- The "evaluation gap": systems that look good on benchmarks yet fail in deployment because the
  wrong things were measured.

## Why It Matters

Pairs with reliability work (MAST, *Science of Agent Reliability*) to explain *why* failures go
undetected until production — the measurement layer is immature.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2503.16416` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{yehudai2025survey,
  title  = {A Survey on Evaluation of LLM-based Agents},
  author = {Yehudai, Asaf and Eden, Lilach and Li, Alan and Uziel, Guy and Zhao, Yilun and Bar-Haim, Roy and Cohan, Arman and Shmueli-Scheuer, Michal},
  year   = {2025},
  eprint = {2503.16416},
  url    = {https://arxiv.org/abs/2503.16416}
}
```
