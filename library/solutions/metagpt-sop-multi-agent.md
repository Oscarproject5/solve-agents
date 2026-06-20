---
title: "MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework"
slug: metagpt-sop-multi-agent
authors: ["Sirui Hong", "Mingchen Zhuge", "Jonathan Chen", "Xiawu Zheng", "Yuheng Cheng", "Jinlin Wang", "Ceyao Zhang", "Zili Wang", "Steven Ka Shing Yau", "Zijuan Lin", "Liyang Zhou", "Chenyu Ran", "Lingfeng Xiao", "Chenglin Wu", "Jürgen Schmidhuber"]
year: 2024
venue: "ICLR 2024; arXiv:2308.00352"
type: paper
domain: solutions
tags: [frameworks, orchestration-patterns, sop, roles, software-engineering]
url: https://arxiv.org/abs/2308.00352
pdf: https://arxiv.org/pdf/2308.00352
doi: ""
arxiv: "2308.00352"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Shows that *encoding human SOPs* into a multi-agent workflow is a direct antidote to
> coordination chaos — a structured-orchestration counter to free-form agent chatter.

## TL;DR

MetaGPT injects **Standard Operating Procedures (SOPs)** into a role-based multi-agent system
(PM, architect, engineer, QA). Structured roles plus a shared, document-like message protocol
reduce cascading errors and produce coherent software-engineering outputs.

## Summary

MetaGPT assigns specialized roles with defined workflows and communicates via *structured
artifacts* (PRDs, designs, code) rather than unstructured chat. An "assembly-line" paradigm
sequences roles, and a publish-subscribe message pool plus structured outputs curb the
information loss and hallucination propagation that plague ad-hoc multi-agent conversation.

## Key Takeaways

- Encoding SOPs and structured artifacts mitigates inter-agent miscommunication.
- Role specialization + sequencing imposes verifiable structure on collaboration.
- Strong results on code-generation benchmarks from disciplined orchestration.

## Solutions & Patterns

- **SOP-driven role orchestration**; structured message/artifact passing; assembly-line workflow.

## Why It Matters

A concrete design that targets MAST's "inter-agent misalignment" failures by replacing free chat
with structured, role-scoped communication.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2308.00352` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@inproceedings{hong2024metagpt,
  title     = {MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework},
  author    = {Hong, Sirui and Zhuge, Mingchen and Chen, Jonathan and Zheng, Xiawu and Cheng, Yuheng and Wang, Jinlin and others},
  booktitle = {ICLR},
  year      = {2024},
  url       = {https://arxiv.org/abs/2308.00352}
}
```
