#!/usr/bin/env python3
"""Fetch a source and scaffold a library card from it.

Runs on a machine with outbound network (your laptop / CI). Examples:

  python3 tools/ingest.py --arxiv 2503.13657 --domain problems \
        --tags taxonomy,coordination,verification
  python3 tools/ingest.py --doi 10.1145/3586183 --domain solutions --tags frameworks
  python3 tools/ingest.py --url https://www.anthropic.com/research/building-effective-agents \
        --domain solutions --type blog --tags orchestration-patterns
  python3 tools/ingest.py --from tools/sources.yaml      # batch (needs PyYAML)

The card format matches library/_template.md so build_index.py / validate.py treat
ingested and hand-written cards identically. Without network (or optional parsers) it
still writes a metadata-only stub with TODOs instead of failing.
"""
from __future__ import annotations

import argparse
import sys

from common import (
    DOMAINS, TYPES, dir_for_domain, fetch_arxiv, fetch_crossref, fetch_url,
    read_card, render_card, slugify, today, write_card,
)


def _body(meta: dict, abstract: str, content_md: str) -> str:
    domain_section = (
        "## Failure Modes Covered" if meta["domain"] == "problems"
        else "## Solutions & Patterns"
    )
    full = content_md.strip() if (content_md and meta.get("full_text_included")) else (
        "Not reproduced here (see `url`). Summary and key passages above."
    )
    authors = ", ".join(meta.get("authors") or []) or "TODO"
    return f"""> TODO: one-paragraph framing of why this source is in the library.

## TL;DR

TODO: one to three sentences.

## Summary

{abstract.strip() or "TODO: paste the abstract / write a faithful synopsis."}

## Key Takeaways

- TODO

{domain_section}

- TODO

## Why It Matters

TODO

## Notable Quotes

> TODO

## Full Content

{full}

## Citation

```bibtex
@misc{{{meta['slug'].replace('-', '_')},
  title  = {{{meta.get('title', '')}}},
  author = {{{authors}}},
  year   = {{{meta.get('year') or ''}}},
  url    = {{{meta.get('url', '')}}}
}}
```
"""


def _scaffold(raw: dict, domain: str, tags, type_=None, overwrite=False, slug=None) -> str:
    meta = {
        "title": raw.get("title", "TITLE"),
        "slug": slug or slugify(raw.get("title", "untitled")),
        "authors": raw.get("authors", []),
        "year": raw.get("year"),
        "venue": raw.get("venue", ""),
        "type": type_ or raw.get("type", "paper"),
        "domain": domain,
        "tags": list(tags),
        "url": raw.get("url", ""),
        "pdf": raw.get("pdf", ""),
        "doi": raw.get("doi", ""),
        "arxiv": raw.get("arxiv", ""),
        "license": raw.get("license", "Unknown / All rights reserved"),
        "full_text_included": False,
        "verified": False,  # flip to true after a human confirms details
        "date_added": today(),
    }
    path = dir_for_domain(domain) / f"{meta['slug']}.md"
    if path.exists() and not overwrite:
        print(f"skip (exists): {path.name}  [use --overwrite]")
        return meta["slug"]
    body = _body(meta, raw.get("abstract", ""), raw.get("content_md", ""))
    write_card(path, meta, body)
    print(f"wrote {path.relative_to(path.parents[2])}")
    return meta["slug"]


def _fetch(arxiv=None, doi=None, url=None) -> dict:
    try:
        if arxiv:
            return fetch_arxiv(arxiv)
        if doi:
            return fetch_crossref(doi)
        if url:
            return fetch_url(url)
    except Exception as e:  # noqa: BLE001 - keep going with a stub on any network/parse error
        print(f"  ! fetch failed ({e}); writing metadata stub", file=sys.stderr)
    return {"url": url or "", "arxiv": arxiv or "", "doi": doi or ""}


def _one(spec: dict) -> None:
    domain = spec["domain"]
    if domain not in DOMAINS:
        raise SystemExit(f"domain must be one of {DOMAINS}")
    raw = _fetch(spec.get("arxiv"), spec.get("doi"), spec.get("url"))
    raw.update({k: spec[k] for k in ("title", "url", "type") if spec.get(k)})
    _scaffold(raw, domain, spec.get("tags", []), spec.get("type"),
              spec.get("overwrite", False), spec.get("slug"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--arxiv", help="arXiv id, e.g. 2503.13657")
    src.add_argument("--doi", help="DOI, e.g. 10.1145/3586183")
    src.add_argument("--url", help="article / docs / blog URL")
    src.add_argument("--from", dest="from_file", help="YAML list of sources (batch)")
    ap.add_argument("--domain", choices=DOMAINS)
    ap.add_argument("--type", choices=TYPES)
    ap.add_argument("--tags", default="", help="comma-separated tags")
    ap.add_argument("--slug", help="override the auto-generated slug / filename stem")
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()

    if args.from_file:
        try:
            import yaml
        except ImportError:
            raise SystemExit(
                "Batch --from needs PyYAML (pip install pyyaml). Single-source ingest and "
                "build_index.py / validate.py need nothing installed."
            )
        specs = yaml.safe_load(open(args.from_file, encoding="utf-8")) or []
        print(f"Batch ingest: {len(specs)} sources from {args.from_file}")
        for spec in specs:
            spec.setdefault("overwrite", args.overwrite)
            _one(spec)
        return 0

    if not args.domain:
        ap.error("--domain is required unless using --from")
    _one({
        "arxiv": args.arxiv, "doi": args.doi, "url": args.url,
        "domain": args.domain, "type": args.type, "slug": args.slug,
        "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
        "overwrite": args.overwrite,
    })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
