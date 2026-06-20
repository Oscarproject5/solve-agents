---
title: "Reflexion: Language Agents with Verbal Reinforcement Learning"
slug: reflexion-verbal-reinforcement
authors: ["Noah Shinn", "Federico Cassano", "Edward Berman", "Ashwin Gopinath", "Karthik Narasimhan", "Shunyu Yao"]
year: 2023
venue: "NeurIPS 2023; arXiv:2303.11366"
type: paper
domain: solutions
tags: [self-reflection, evaluator-optimizer, memory-architecture, planning, agent-loop]
url: https://arxiv.org/abs/2303.11366
pdf: https://arxiv.org/pdf/2303.11366
doi: ""
arxiv: "2303.11366"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The reference design for self-improvement loops — and a useful contrast with "LLMs Cannot
> Self-Correct Yet": Reflexion works because reflection is driven by *external* feedback signals.

## TL;DR

After a failed attempt, the agent writes a **verbal self-reflection** about what went wrong and
stores it in episodic memory to guide the next attempt — "reinforcement" via language instead of
weight updates. Crucially, reflection is triggered by an environment/test signal.

## Summary

Reflexion agents convert feedback (success/failure, test results, heuristics) into reflective
text appended to memory, which conditions subsequent trials. It improves performance on decision,
reasoning, and coding tasks (e.g., strong pass@1 on HumanEval) without fine-tuning. The key is
that reflection is grounded in *external* feedback, sidestepping the failure of purely intrinsic
self-correction.

## Key Takeaways

- Verbal reflection + episodic memory yields iterative improvement without training.
- Works because it consumes an external signal (tests, env reward) — not self-judgment alone.
- A concrete instance of the evaluator-optimizer pattern with persistent memory.

## Solutions & Patterns

- **Evaluator-optimizer / reflect-and-retry** loop; episodic memory architecture for agents.

## Why It Matters

Shows how to build *grounded* self-improvement — the safe way to do what naive self-correction
cannot — and pairs directly with the "self-correction" caution in Problems.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2303.11366` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{shinn2023reflexion,
  title     = {Reflexion: Language Agents with Verbal Reinforcement Learning},
  author    = {Shinn, Noah and Cassano, Federico and Berman, Edward and Gopinath, Ashwin and Narasimhan, Karthik and Yao, Shunyu},
  booktitle = {NeurIPS},
  year      = {2023},
  url       = {https://arxiv.org/abs/2303.11366}
}
```
