---
title: "A Survey of Agent Interoperability Protocols: MCP, ACP, A2A, and ANP"
slug: survey-agent-interoperability-protocols
authors: ["Abul Ehtesham", "Aditi Singh", "Gaurav Kumar Gupta", "Saket Kumar"]
year: 2025
venue: "arXiv:2505.02279"
type: paper
domain: solutions
tags: [protocols, interoperability, survey, standards, coordination]
url: https://arxiv.org/abs/2505.02279
pdf: https://arxiv.org/pdf/2505.02279
doi: ""
arxiv: "2505.02279"
license: "arXiv.org perpetual non-exclusive license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The map of the agent-protocol landscape — useful for choosing how agents and tools should
> communicate instead of inventing brittle one-off interfaces.

## TL;DR

A comparative survey of four interoperability protocols — **MCP** (agent↔tool), **ACP** (general
RESTful messaging), **A2A** (agent↔agent collaboration), and **ANP** (decentralized agent
networks) — with a **phased adoption roadmap** for combining them.

## Summary

The paper situates each protocol by deployment context: MCP gives a JSON-RPC client-server
interface for secure tool invocation and typed data exchange; ACP defines general-purpose
communication over RESTful HTTP with MIME-typed multipart messages (sync/async); A2A enables
cross-vendor collaborative task execution; ANP targets decentralized agent marketplaces. It
recommends starting with MCP for tools, adding ACP for multimodal messaging, A2A for
collaboration, and ANP for open networks.

## Key Takeaways

- The protocols are complementary layers, not competitors.
- A concrete adoption roadmap reduces architecture risk (start MCP → ACP → A2A → ANP).
- Standard interfaces are a structural fix for inter-agent communication failures.

## Solutions & Patterns

- **Protocol-layered interoperability**; selection guidance across tool, messaging, agent-to-agent,
  and network protocols.

## Why It Matters

Coordination breakdowns often trace to ad-hoc interfaces; this survey is the decision aid for
adopting standard protocols (and complements the MCP and A2A entries).

## Full Content

Not reproduced here (see `url`); `full_text_included: false`. Run `routines/ingest.py
--arxiv 2505.02279` locally to attach verbatim content where licensing permits.

## Citation

```bibtex
@misc{ehtesham2025interop,
  title  = {A Survey of Agent Interoperability Protocols: MCP, ACP, A2A, and ANP},
  author = {Ehtesham, Abul and Singh, Aditi and Gupta, Gaurav Kumar and Kumar, Saket},
  year   = {2025},
  eprint = {2505.02279},
  url    = {https://arxiv.org/abs/2505.02279}
}
```
