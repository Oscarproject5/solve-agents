---
title: "Tree of Thoughts: Deliberate Problem Solving with Large Language Models"
slug: tree-of-thoughts
authors: ["Shunyu Yao", "Dian Yu", "Jeffrey Zhao", "Izhak Shafran", "Thomas L. Griffiths", "Yuan Cao", "Karthik Narasimhan"]
year: 2023
venue: "NeurIPS 2023; arXiv:2305.10601"
type: paper
domain: solutions
tags: [planning, reasoning, search, deliberation, agent-loop]
url: https://arxiv.org/abs/2305.10601
pdf: https://arxiv.org/pdf/2305.10601
doi: ""
arxiv: "2305.10601"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Generalizes chain-of-thought into explicit **search over reasoning steps** — the basis for
> "plan, branch, evaluate, backtrack" control in deliberate agents.

## TL;DR

Tree of Thoughts (ToT) represents problem solving as a **tree of intermediate "thoughts"** the
model can expand, *self-evaluate*, and search (BFS/DFS) with backtracking — substantially
improving performance on tasks requiring planning or exploration (e.g., Game of 24).

## Summary

Where chain-of-thought commits to one linear path, ToT generates multiple candidate next steps,
scores their promise with the LLM, and searches the resulting tree, enabling lookahead and
backtracking. This deliberate exploration helps on problems where greedy left-to-right decoding
fails.

## Key Takeaways

- Structured search over reasoning steps beats single-path decoding on planning tasks.
- The model serves as both generator and (heuristic) evaluator of partial solutions.
- Provides a controllable knob for compute-vs-quality in an agent's deliberation phase.

## Solutions & Patterns

- **Search-augmented reasoning** (branch / evaluate / backtrack); a planning primitive for
  orchestrators and single agents.

## Why It Matters

A reusable deliberation pattern that orchestration layers invoke when a task needs exploration;
pairs with verification work since the evaluator step must be grounded to be trustworthy.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2305.10601` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{yao2023tot,
  title     = {Tree of Thoughts: Deliberate Problem Solving with Large Language Models},
  author    = {Yao, Shunyu and Yu, Dian and Zhao, Jeffrey and Shafran, Izhak and Griffiths, Thomas L. and Cao, Yuan and Narasimhan, Karthik},
  booktitle = {NeurIPS},
  year      = {2023},
  url       = {https://arxiv.org/abs/2305.10601}
}
```
