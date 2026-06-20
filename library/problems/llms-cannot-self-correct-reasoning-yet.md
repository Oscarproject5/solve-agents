---
title: "Large Language Models Cannot Self-Correct Reasoning Yet"
slug: llms-cannot-self-correct-reasoning-yet
authors: ["Jie Huang", "Xinyun Chen", "Swaroop Mishra", "Huaixiu Steven Zheng", "Adams Wei Yu", "Xinying Song", "Denny Zhou"]
year: 2024
venue: "ICLR 2024; arXiv:2310.01798 (Google DeepMind)"
type: paper
domain: problems
tags: [verification, self-correction, reasoning, reliability, evaluation]
url: https://arxiv.org/abs/2310.01798
pdf: https://arxiv.org/pdf/2310.01798
doi: ""
arxiv: "2310.01798"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Punctures a load-bearing assumption of many agent/orchestration designs: that an agent can
> reliably check and fix its own reasoning without external feedback.

## TL;DR

Without an oracle or external signal, LLMs **cannot reliably self-correct reasoning** — and
intrinsic self-correction often makes answers *worse*. Self-verification loops that lack ground
truth are a verification trap.

## Summary

The paper studies "intrinsic self-correction," where a model is asked to critique and revise its
own answer using only its own judgment. Across reasoning benchmarks, performance frequently
*degrades* after self-correction, because the model cannot tell which answers were already
correct. Gains reported elsewhere often smuggle in oracle labels (knowing when to stop) or
external feedback — not true self-correction.

## Key Takeaways

- Intrinsic (no external feedback) self-correction is unreliable and can reduce accuracy.
- Apparent self-correction wins frequently depend on an oracle stopping signal.
- Reliable correction needs *external* verification — tools, tests, retrieval, or a separate
  grounded checker — not the same model second-guessing itself.

## Failure Modes Covered

- Weak/incorrect verification; evaluator-optimizer and debate loops that assume free
  self-checking; over-trust in reflection without grounded feedback.

## Why It Matters

Constrains the design of the evaluator-optimizer and reflection patterns in "Solutions":
verification must be *grounded* (tests, tools, ground truth), not self-referential.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2310.01798` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{huang2024llms,
  title     = {Large Language Models Cannot Self-Correct Reasoning Yet},
  author    = {Huang, Jie and Chen, Xinyun and Mishra, Swaroop and Zheng, Huaixiu Steven and Yu, Adams Wei and Song, Xinying and Zhou, Denny},
  booktitle = {ICLR},
  year      = {2024},
  url       = {https://arxiv.org/abs/2310.01798}
}
```
