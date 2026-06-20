---
title: "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation"
slug: autogen-multi-agent-conversation
authors: ["Qingyun Wu", "Gagan Bansal", "Jieyu Zhang", "Yiran Wu", "Beibin Li", "Erkang Zhu", "Li Jiang", "Xiaoyun Zhang", "Shaokun Zhang", "Jiale Liu", "Ahmed H. Awadallah", "Ryen W. White", "Doug Burger", "Chi Wang"]
year: 2023
venue: "arXiv:2308.08155 (Microsoft); COLM 2024"
type: paper
domain: solutions
tags: [frameworks, orchestration-patterns, conversation, tool-orchestration, multi-agent]
url: https://arxiv.org/abs/2308.08155
pdf: https://arxiv.org/pdf/2308.08155
doi: ""
arxiv: "2308.08155"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> Microsoft's general framework that models orchestration as *conversation* among configurable
> agents — a widely adopted substrate (now the Microsoft Agent Framework lineage).

## TL;DR

AutoGen frames multi-agent applications as **conversations between customizable agents** that can
mix LLMs, tools, and humans. Agents converse to solve tasks; topologies (two-agent, group chat,
hierarchical) and conversation programming define the orchestration.

## Summary

AutoGen provides `ConversableAgent` building blocks (e.g., `AssistantAgent`, `UserProxyAgent`)
that exchange messages, call tools/code, and optionally loop in a human. Developers compose
flexible agent topologies and control flow via "conversation programming" (natural language +
code). It demonstrates breadth across math, coding, QA, retrieval-augmented chat, and
decision-making tasks.

## Key Takeaways

- Conversation is a flexible orchestration abstraction (centralized, group, or hierarchical).
- Human-in-the-loop and tool/code execution are first-class.
- A general substrate rather than a single fixed pattern — power and footgun both.

## Solutions & Patterns

- **Conversational multi-agent framework**; group-chat manager; human-in-the-loop; tool/code
  execution agents.

## Why It Matters

One of the most-used multi-agent frameworks; understanding its conversation model clarifies how
orchestration topologies (and their failure surfaces) are implemented.

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2308.08155` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{wu2023autogen,
  title  = {AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation},
  author = {Wu, Qingyun and Bansal, Gagan and Zhang, Jieyu and Wu, Yiran and Li, Beibin and Zhu, Erkang and Jiang, Li and Zhang, Xiaoyun and Zhang, Shaokun and Liu, Jiale and Awadallah, Ahmed H. and White, Ryen W. and Burger, Doug and Wang, Chi},
  year   = {2023},
  eprint = {2308.08155},
  url    = {https://arxiv.org/abs/2308.08155}
}
```
