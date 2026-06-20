---
title: "Announcing the Agent2Agent Protocol (A2A)"
slug: agent2agent-protocol
authors: ["Google", "Linux Foundation"]
year: 2025
venue: "Google Developers Blog; Linux Foundation A2A Project"
type: spec
domain: solutions
tags: [protocols, interoperability, multi-agent, standards, coordination]
url: https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
pdf: ""
doi: ""
arxiv: ""
license: "Open standard (A2A); Linux Foundation project"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The emerging standard for the **agent-to-agent** layer — how independently built agents
> discover one another and delegate work across vendors.

## TL;DR

A2A is an **open protocol** (announced by Google, April 2025; later a Linux Foundation project)
that lets agents from different frameworks/vendors **discover each other, exchange information
securely, and coordinate tasks** — using HTTP, Server-Sent Events, JSON-RPC 2.0, and "Agent
Cards" for capability advertisement.

## Summary

Where MCP connects agents to tools, A2A connects **agents to agents**. An agent publishes an
Agent Card describing its capabilities; peers discover it, then exchange tasks/messages over
standard web transports with streaming updates. Launched with 50+ partners and grown to 150+
organizations, it targets cross-vendor enterprise interoperability.

## Key Takeaways

- Standardizes agent discovery + delegation across heterogeneous systems.
- Complements MCP: A2A (agent↔agent) + MCP (agent↔tool) = an interoperability stack.
- Built on familiar web primitives (HTTP/SSE/JSON-RPC) for adoptability.

## Solutions & Patterns

- **Agent-to-agent interoperability protocol**; capability discovery (Agent Cards); cross-vendor
  task delegation.

## Why It Matters

Coordination failures often stem from ad-hoc agent interfaces; A2A offers a standard contract for
inter-agent communication, a structural mitigation for orchestration brittleness.

## Full Content

Not reproduced (see `url`). `full_text_included: false`.

## Citation

```bibtex
@misc{google2025a2a,
  title  = {Announcing the Agent2Agent Protocol (A2A)},
  author = {{Google}},
  howpublished = {Google Developers Blog},
  year   = {2025},
  url    = {https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/}
}
```
