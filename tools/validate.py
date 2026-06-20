#!/usr/bin/env python3
"""Validate every source card against the library schema.

  python3 routines/validate.py                 # schema + structural checks (no network)
  python3 routines/validate.py --check-links    # also HEAD-check each url (needs network)

Exit code 0 = clean, 1 = problems found. Designed as a CI gate.
"""
from __future__ import annotations

import argparse
import sys
import urllib.request

from common import (
    DOMAINS, REPO_ROOT, REQUIRED_FIELDS, TYPES, USER_AGENT, iter_cards,
)


def _check_card(path, meta, body, slugs):
    errs, warns = [], []
    for field in REQUIRED_FIELDS:
        val = meta.get(field)
        if val is None or (isinstance(val, str) and not val.strip()) or val == []:
            errs.append(f"missing required field: {field}")

    if meta.get("domain") not in DOMAINS:
        errs.append(f"domain must be one of {DOMAINS}, got {meta.get('domain')!r}")
    if meta.get("type") not in TYPES:
        errs.append(f"type must be one of {TYPES}, got {meta.get('type')!r}")

    tags = meta.get("tags")
    if not isinstance(tags, list) or not tags:
        errs.append("tags must be a non-empty list")

    url = meta.get("url", "")
    if url and not str(url).startswith(("http://", "https://")):
        errs.append(f"url must be http(s): {url!r}")

    slug = meta.get("slug", "")
    if slug and slug != path.stem:
        errs.append(f"slug {slug!r} != filename stem {path.stem!r}")
    if slug in slugs:
        errs.append(f"duplicate slug: {slug}")
    slugs.add(slug)

    expected_dir = "problems" if meta.get("domain") == "problems" else "solutions"
    if expected_dir not in path.parts:
        errs.append(f"file should live under library/{expected_dir}/")

    if meta.get("verified") is not True:
        warns.append("verified is not true (cards committed to the library should be verified)")
    if not meta.get("year"):
        warns.append("no year set")
    if "## TL;DR" not in body:
        warns.append("no '## TL;DR' section")
    return errs, warns


def _link_ok(url: str) -> bool:
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=20) as resp:  # noqa: S310
                if resp.status < 400:
                    return True
        except Exception:  # noqa: BLE001
            continue
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check-links", action="store_true", help="HEAD/GET-check each url")
    args = ap.parse_args()

    slugs: set[str] = set()
    n = errors = warnings = 0
    for path, meta, body in iter_cards():
        n += 1
        rel = path.relative_to(REPO_ROOT)
        errs, warns = _check_card(path, meta, body, slugs)
        if args.check_links and meta.get("url") and not _link_ok(meta["url"]):
            errs.append(f"url not reachable: {meta['url']}")
        for e in errs:
            print(f"ERROR {rel}: {e}")
        for w in warns:
            print(f"warn  {rel}: {w}")
        errors += len(errs)
        warnings += len(warns)

    print(f"\nChecked {n} cards: {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
