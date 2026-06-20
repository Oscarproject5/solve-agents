# CLAUDE.md — working in this repository

`solve-agents` is a **library of verified sources** (an annotated bibliography) on two topics:

- **Problems** (`library/problems/`) — production failures, orchestration bottlenecks, and
  architectural traps in multi-agent / agentic LLM systems.
- **Solutions** (`library/solutions/`) — published & verified solutions to agent / workflow
  orchestration problems.

## To update the library

Run the **`library-sync`** skill (`.claude/skills/library-sync/SKILL.md`). It grows the library
with new verified sources, maintains existing cards, rebuilds the index, and opens a PR. A
scheduled **Claude Code Routine** invokes it automatically — see `ROUTINE.md`.

## Tools (no install required)

`tools/build_index.py` and `tools/validate.py` are **pure Python standard library** — run them
directly, never add a `pip install` step for them.

```bash
python3 tools/build_index.py          # regenerate library/INDEX.md + README index block
python3 tools/validate.py             # schema/structure checks (CI gate); --check-links to verify URLs
python3 tools/ingest.py --arxiv <id> --domain <d> --tags a,b --slug <slug>   # scaffold (optional deps)
```

After any change to cards, **always** run `tools/build_index.py` then `tools/validate.py`
(must report 0 errors) before committing.

## Card schema (frontmatter)

Required: `title`, `slug` (== filename stem), `domain` (`problems`|`solutions`),
`type` (`paper`|`blog`|`docs`|`report`|`spec`|`talk`|`book`), `tags` (non-empty list), `url`,
`verified`. Recommended: `authors`, `year`, `venue`. Optional: `pdf`, `doi`, `arxiv`, `license`,
`full_text_included`, `date_added`. Body: `## TL;DR`, `## Summary`, `## Key Takeaways`,
`## Failure Modes Covered` (problems) **or** `## Solutions & Patterns` (solutions),
`## Why It Matters`, optional `## Notable Quotes`, `## Full Content`, `## Citation`. Full schema
and tag taxonomy: `docs/CONTRIBUTING.md`. Template: `library/_template.md`.

## Non-negotiables

- **Verify before committing.** Set `verified: true` only after confirming a source exists and
  its title/authors/year/venue are correct. Never fabricate authors, abstracts, or quotes.
- **Licensing.** Always OK: metadata, faithful summary, key takeaways, short attributed quotes.
  Set `full_text_included: true` (and paste verbatim text under `## Full Content`) **only** when
  the license clearly permits redistribution (CC-BY/CC0/SA, public domain, explicit permission).
  Otherwise link, don't reproduce.
- **One source per file**; keep `slug` == filename and `domain` == folder; tags from the taxonomy.
- Do **not** create a PR unless asked or unless running the `library-sync` upkeep workflow.
