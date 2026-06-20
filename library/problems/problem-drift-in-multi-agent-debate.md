---
title: "Stay Focused: Problem Drift in Multi-Agent Debate"
slug: problem-drift-in-multi-agent-debate
authors: ["Jonas Becker", "Lars Benedikt Kaesberg", "Andreas Stephan", "Jan Philip Wahle", "Terry Ruas", "Bela Gipp"]
year: 2025
venue: "arXiv:2502.19559 (University of Göttingen)"
type: paper
domain: problems
tags: [coordination, multi-agent-debate, orchestration, reasoning, evaluation]
url: https://arxiv.org/abs/2502.19559
pdf: https://arxiv.org/pdf/2502.19559
doi: ""
arxiv: "2502.19559"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Names and measures a specific orchestration bottleneck: long multi-agent debates wander away
> from the original question and *lose* the accuracy they initially gained.

## TL;DR

In multi-agent debate, performance tends to improve for a few rounds and then **decline** as the
discussion drifts off-topic — a phenomenon the authors call **problem drift**, quantified across
ten tasks.

## Summary

The paper studies how multi-agent debate evolves over turns. Beyond a sweet spot, additional
rounds degrade results: agents elaborate, hedge, and stray from the initial problem. The authors
quantify drift across generative, knowledge, reasoning, and instruction-following tasks and
explore mitigations that keep debate anchored to the task.

## Key Takeaways

- More debate rounds are not monotonically better; there is an optimal stopping point.
- Drift is a coordination/termination failure, echoing MAST's "no termination awareness."
- Anchoring/summarization and explicit re-grounding mitigate drift.

## Failure Modes Covered

- Orchestration bottleneck in iterative debate; derailment over turns; missing/incorrect
  termination conditions.

## Why It Matters

Concrete evidence that the popular "let agents debate" pattern needs bounded rounds, re-grounding,
and verification — informing how the "Solutions" debate/ensemble patterns should be configured.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2502.19559` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{becker2025stayfocused,
  title  = {Stay Focused: Problem Drift in Multi-Agent Debate},
  author = {Becker, Jonas and Kaesberg, Lars Benedikt and Stephan, Andreas and Wahle, Jan Philip and Ruas, Terry and Gipp, Bela},
  year   = {2025},
  eprint = {2502.19559},
  url    = {https://arxiv.org/abs/2502.19559}
}
```
