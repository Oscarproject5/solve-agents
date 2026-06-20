---
name: library-sync
description: Grow and maintain the solve-agents source library. Finds and adds new verified sources on multi-agent/agentic LLM production failures, orchestration bottlenecks, and architectural traps (Problems) and on published solutions to agent/workflow orchestration (Solutions); re-checks existing cards; rebuilds the index; and opens a PR. Use for scheduled upkeep (e.g. from a Claude Code Routine) or whenever asked to update, grow, refresh, or maintain the library.
---

# library-sync

Keep the source library current in **one bounded pass**: grow it with new verified sources and
maintain what's there, then publish for review. Designed to be the single action a Claude Code
Routine runs. Everything here uses the repo's stdlib tools — **no `pip install` required**.

## 0. Orient (don't skip)

- Read `CLAUDE.md` and `docs/CONTRIBUTING.md` for the card schema, tag taxonomy, and licensing
  policy.
- Establish the dedupe set: collect every existing `slug`, `title`, and `arxiv` id from
  `library/problems/*.md` and `library/solutions/*.md` (read the frontmatter).
- Confirm a clean baseline: `python3 tools/validate.py` (expect 0 errors).

## 1. Grow — add up to ~6 NEW verified sources

Bounded on purpose (small, reliable runs beat large risky ones). For each candidate:

1. **Discover** via web search across the theme list below (favor the last ~6 months, but
   include any canonical source still missing).
2. **Dedupe** — skip if its arXiv id / slug / title is already in the library.
3. **Verify** — confirm the source exists and that title, authors, year, and venue are correct.
   If you cannot verify it, **do not add it**.
4. **Write the card** — copy `library/_template.md` into `library/problems/` or
   `library/solutions/`, filename `<slug>.md` (slug == filename stem). Fill frontmatter and the
   body sections (`## TL;DR`, `## Summary`, `## Key Takeaways`, `## Failure Modes Covered` for
   problems **or** `## Solutions & Patterns` for solutions, `## Why It Matters`, `## Citation`).
   Use tags from the taxonomy. Set `verified: true` only after step 3. Keep
   `full_text_included: false` unless the license clearly permits verbatim reproduction.
5. (Optional) Scaffold from metadata with `python3 tools/ingest.py --arxiv <id> --domain <d>
   --tags a,b,c --slug <slug>` if network + PyYAML are available, then fill the TODOs.

**Never fabricate** authors, abstracts, or quotes. Facts go in only when verified.

## 2. Maintain — keep existing cards healthy

- Run `python3 tools/validate.py --check-links`; fix dead links and any metadata errors.
- For cards with `full_text_included: false`, **if** the license permits redistribution **and**
  the environment allows network egress to the source: fetch the source, put a faithful Markdown
  rendering under `## Full Content`, set `full_text_included: true`, and record the `license`.
  Edit the card in place — do **not** run `ingest.py --overwrite` on a curated card (it would
  discard the hand-written summary).

## 3. Reindex + validate (must pass)

```bash
python3 tools/build_index.py     # regenerates library/INDEX.md + README index block
python3 tools/validate.py        # must report 0 errors
```

## 4. Publish

- If nothing was added or changed: **do nothing and exit** (no empty commits/PRs).
- Otherwise commit on a branch `library/auto-update-<YYYY-MM-DD>` with a message summarizing
  added/updated cards, push, and open a PR. (To push directly instead of opening a PR, follow
  the toggle documented in `ROUTINE.md`.)

## Discovery themes

**Problems:** multi-agent LLM failure taxonomies; agent reliability/robustness in production;
orchestration bottlenecks & coordination breakdown; context/memory traps (long-context, context
rot, multi-turn degradation); error/hallucination cascades; weak verification & self-correction
limits; sycophancy/conformity/monoculture; evaluation gaps; cost/latency of multi-agent scaling.

**Solutions:** orchestration patterns (routing, orchestrator-worker, evaluator-optimizer,
parallelization); agent frameworks (LangGraph, AutoGen, CrewAI, OpenAI Agents SDK, MetaGPT);
planning/reasoning (ReAct, Reflexion, ToT, debate); memory architectures; tool use & grounding;
interoperability protocols (MCP, A2A, ACP, ANP); durable execution; guardrails & observability;
context engineering; production engineering write-ups.

## Guardrails

- ≤ ~6 new cards per run; quality and verification over volume.
- One source per file; `slug` must equal the filename stem; `domain` matches the folder.
- Tags lowercase, drawn from the taxonomy in `docs/CONTRIBUTING.md`.
- `verified: true` only after confirming existence + bibliographic details.
