---
title: "LLMs Get Lost In Multi-Turn Conversation"
slug: llms-get-lost-in-multi-turn-conversation
authors: ["Philippe Laban", "Hiroaki Hayashi", "Yingbo Zhou", "Jennifer Neville"]
year: 2025
venue: "arXiv:2505.06120 (Microsoft Research & Salesforce Research)"
type: paper
domain: problems
tags: [multi-turn, context, reliability, underspecification, evaluation]
url: https://arxiv.org/abs/2505.06120
pdf: https://arxiv.org/pdf/2505.06120
doi: ""
arxiv: "2505.06120"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Quantifies a failure mode every orchestration layer inherits: agents that must operate over
> multiple turns degrade badly and do not recover from a wrong turn.

## TL;DR

Across six generation tasks, top open- and closed-weight LLMs score **~39% lower in multi-turn
conversations than single-turn**. Once a model "takes a wrong turn," it gets lost and **fails to
recover** — a direct threat to any iterative or multi-agent workflow.

## Summary

Most evaluation focuses on single-turn, fully-specified instructions, but real use is multi-turn
and underspecified. Through large-scale simulation, the authors show a consistent, large
degradation in multi-turn settings driven less by lower best-case ability and more by
*unreliability*: early wrong assumptions snowball and the model cannot self-correct.

## Key Takeaways

- Multi-turn ≠ single-turn: a ~39% average drop appears across models and tasks.
- The damage is from non-recovery — errors compound rather than wash out.
- Underspecified instructions (the norm) amplify the effect.

## Failure Modes Covered

- Error compounding across turns; loss of recoverability; the per-agent root cause behind
  conversation derailment and "premature commitment" failures in orchestrated systems.

## Why It Matters

Explains why long agent dialogues and back-and-forth handoffs decay, motivating short horizons,
explicit re-grounding, and verification checkpoints in orchestration design.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Code:
`github.com/microsoft/lost_in_conversation`. Run `routines/ingest.py --arxiv 2505.06120` locally
to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{laban2025lost,
  title  = {LLMs Get Lost In Multi-Turn Conversation},
  author = {Laban, Philippe and Hayashi, Hiroaki and Zhou, Yingbo and Neville, Jennifer},
  year   = {2025},
  eprint = {2505.06120},
  url    = {https://arxiv.org/abs/2505.06120}
}
```
