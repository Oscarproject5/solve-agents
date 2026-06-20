# Contributing to the solve-agents library

This library is an **annotated bibliography** of verified sources on multi-agent / agentic LLM
**problems** and **solutions**. This guide covers the card schema, the tag taxonomy, the
licensing policy, and the workflow for adding a source.

## Add a source

The usual path is the **`library-sync` skill** (`.claude/skills/library-sync/SKILL.md`), which a
Claude Code Routine runs automatically (see `ROUTINE.md`). To add one by hand:

**Option A — scaffold with `ingest.py` (needs network + `pip install -r tools/requirements.txt`):**

```bash
python3 tools/ingest.py --arxiv 2503.13657 --domain problems \
        --tags taxonomy,coordination,verification --slug why-do-multi-agent-llm-systems-fail
# or --doi 10.x/y, or --url https://...  (use --type blog|docs|spec|report for non-papers)
```

This writes `library/<domain>/<slug>.md` from `library/_template.md`, pre-filled with fetched
metadata. Then fill in the `TODO` sections and set `verified: true` once you've confirmed details.

**Option B — by hand:** copy `library/_template.md` into the right domain folder and fill it in.

Either way, finish with (these need **nothing installed** — pure stdlib):

```bash
python3 tools/build_index.py     # refresh library/INDEX.md + README index block
python3 tools/validate.py        # must report 0 errors
```

Optionally add the source to `tools/sources.yaml` so the curated seed set stays reproducible.

## Card schema (frontmatter)

| field | required | notes |
|-------|----------|-------|
| `title` | yes | source title |
| `slug` | yes | must equal the filename stem; kebab-case |
| `domain` | yes | `problems` or `solutions` |
| `type` | yes | `paper` `blog` `docs` `report` `spec` `talk` `book` |
| `tags` | yes | non-empty list; see taxonomy below |
| `url` | yes | canonical, resolvable link |
| `verified` | yes | `true` only after existence + bib details confirmed |
| `authors` `year` `venue` | recommended | |
| `pdf` `doi` `arxiv` | optional | identifiers |
| `license` | optional | governs `full_text_included` |
| `full_text_included` | optional | `true` only if license permits verbatim reproduction |
| `date_added` | optional | ISO date |

Body sections: `## TL;DR`, `## Summary`, `## Key Takeaways`, `## Failure Modes Covered`
(problems) **or** `## Solutions & Patterns` (solutions), `## Why It Matters`, optional
`## Notable Quotes` (verifiable quotes only), `## Full Content`, `## Citation` (BibTeX).

## Tag taxonomy

**Problems:** `taxonomy` · `specification` · `system-design` · `coordination` ·
`inter-agent-misalignment` · `verification` · `context` · `memory` · `tool-orchestration` ·
`reliability` · `robustness` · `evaluation` · `cost` · `latency` · `governance` · `safety` ·
`anti-pattern`.

**Solutions:** `orchestration-patterns` · `workflows` · `frameworks` · `protocols` ·
`interoperability` · `planning` · `reasoning` · `agent-loop` · `memory-architecture` ·
`self-reflection` · `evaluator-optimizer` · `routing` · `handoffs` · `durable-execution` ·
`tool-orchestration` · `guardrails` · `multi-agent-debate` · `foundational`.

Keep tags lowercase and reuse existing ones where possible; `validate.py` does not hard-enforce
the vocabulary, but consistency keeps `INDEX.md` useful.

## Licensing policy (important)

- **Always allowed:** metadata, a faithful summary, key takeaways, and short attributed quotes
  (fair use). This is what every card contains.
- **Verbatim full text** (`## Full Content` populated, `full_text_included: true`) is permitted
  **only** when the source's license clearly allows redistribution — e.g. CC-BY / CC-BY-SA /
  CC0, public domain, or explicit author permission.
- **Do not** paste the full text of paywalled or all-rights-reserved works (including most
  journal PDFs and proprietary blogs). Link to them instead.
- arXiv: default to summary + link unless the specific paper carries a permissive CC license.

When in doubt, leave `full_text_included: false` and rely on the summary + `url`.

## Verification bar

A card is committed with `verified: true` only when you have confirmed (1) the source exists at
`url` and (2) title, authors, year, and venue are correct. CI runs `tools/validate.py`; you can
run `python3 tools/validate.py --check-links` locally to confirm URLs resolve.
