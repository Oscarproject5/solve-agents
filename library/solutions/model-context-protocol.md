---
title: "Introducing the Model Context Protocol (MCP)"
slug: model-context-protocol
authors: ["Anthropic"]
year: 2024
venue: "Anthropic (open standard); modelcontextprotocol.io"
type: spec
domain: solutions
tags: [protocols, tool-orchestration, interoperability, standards, integration]
url: https://www.anthropic.com/news/model-context-protocol
pdf: ""
doi: ""
arxiv: ""
license: "Open standard (MCP); spec under open license"
full_text_included: false
verified: true
date_added: 2026-06-20
---

> The de facto standard for the **agent-to-tool** layer. Solves the N×M integration problem that
> otherwise makes tool orchestration brittle and unscalable.

## TL;DR

MCP is an **open standard** for connecting AI applications to external tools, data, and prompts
through a uniform client/server interface — replacing bespoke per-integration glue with one
protocol. Introduced by Anthropic in late November 2024; since broadly adopted.

## Summary

Developers expose capabilities via **MCP servers** (tools, resources, prompts) and build AI apps
as **MCP clients** that connect to them. This decouples model/agent from integrations: any
MCP-compatible client can use any MCP server. Anthropic shipped reference servers (Google Drive,
Slack, GitHub, Git, Postgres, Puppeteer), and adoption has spread across major vendors, making
MCP a common substrate for agent tool access.

## Key Takeaways

- Standardizes the agent↔tool boundary, taming integration sprawl (the N×M problem).
- Clear separation of client (app/agent) and server (capability provider).
- Foundation for portable, composable tool orchestration across ecosystems.

## Solutions & Patterns

- **Tool/integration protocol**; capability servers; portable client-server tool access. Pairs
  with A2A (agent-to-agent) to form the interoperability stack.

## Why It Matters

Reliable tool grounding requires a stable interface; MCP is the standardization of the tool
layer that Toolformer-style function calling made necessary.

## Full Content

Not reproduced (see `url` and modelcontextprotocol.io). `full_text_included: false`.

## Citation

```bibtex
@misc{anthropic2024mcp,
  title  = {Introducing the Model Context Protocol},
  author = {{Anthropic}},
  year   = {2024},
  url    = {https://www.anthropic.com/news/model-context-protocol}
}
```
