# Set up the Claude Code Routine that maintains this library

This repo is built to be kept current by a **[Claude Code Routine](https://code.claude.com/docs/en/routines)** —
a saved automation (prompt + repo + connectors + triggers) that runs on Anthropic-managed cloud
infrastructure. No local install; nothing depends on your laptop being on.

It runs the **`/library-sync`** skill each time to **grow** (find & add new verified sources) and
**maintain** (re-check links, attach full text where licensed, reindex) the library, then opens a
PR.

## One-time setup

### 1. Create/choose the environment first
Environments **can't be edited while creating a routine**, so set it up first
(see the [Claude Code on the web docs](https://code.claude.com/docs/en/claude-code-on-the-web)):

- **Repository:** `oscarproject5/solve-agents`.
- **Network policy:** pick the policy that matches how much full text you want attached.
  - To let the routine **fetch verbatim full text** (arXiv, open docs), allow outbound web/egress
    to those hosts.
  - With a locked-down policy it still works — it just keeps cards as verified **summaries +
    links** (`full_text_included: false`), discovered via web search.
- **Connectors:** optional. GitHub access is needed to clone the repo and open PRs.

### 2. Create the routine
At **claude.ai/code/routines**, or run **`/schedule`** in any Claude Code session and paste the
prompt below.

- **Repository:** this repo (cloned fresh each run).
- **Prompt:** the block in the next section.
- **Trigger:** a **Schedule** — **weekly** is a good default (sources don't appear hourly).
  You can also add an **API** trigger (HTTP POST with the routine's bearer token) and/or a
  **GitHub** trigger.

### 3. (Optional) wire the API trigger
The routine gets a dedicated endpoint + bearer token in the web UI — POST to it to run the sync
on demand from a script or internal tool.

## The routine prompt (paste this in)

```text
You maintain the solve-agents source library in this repository. Run the `library-sync` skill.

Each run:
1. GROW — search for new, verified academic or verified-industry sources on (a) multi-agent /
   agentic LLM production failures, orchestration bottlenecks, and architectural traps, and
   (b) published solutions to agent / workflow orchestration. Add up to 6 NEW verified source
   cards this run; skip anything already present in library/.
2. MAINTAIN — re-check existing cards' links, fix metadata, and attach verbatim full text only
   where the source license permits and the environment allows network egress.
3. Rebuild and validate: run `python3 tools/build_index.py` then `python3 tools/validate.py`
   (must report 0 errors).
4. If anything was added or changed, commit on a branch named library/auto-update-<today> and
   open a pull request summarizing the changes. If nothing changed, do nothing and exit.

Follow CLAUDE.md and docs/CONTRIBUTING.md. Set `verified: true` only after confirming a source's
existence and bibliographic details. Never fabricate authors, abstracts, or quotes.
```

## Publish mode: PR (default) vs direct push

The prompt above opens a **PR** each run so additions are reviewable before they land — the safer
default for autonomous content. To have the routine **push directly** to a branch instead, replace
step 4 with: *"commit and push directly to `main` (or a branch you specify); do not open a PR."*

## What you get

A weekly (or on-demand) PR titled like `library: auto-update 2026-06-27` adding a handful of newly
verified sources and any maintenance fixes — with CI (`.github/workflows/library.yml`) validating
the schema and index on every PR.
