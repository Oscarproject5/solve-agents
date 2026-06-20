"""Shared helpers for the solve-agents library tools.

Pure-stdlib where it matters (frontmatter parsing, indexing, validation) so the
local tools run anywhere with NOTHING installed -- which is what lets a Claude Code
Routine drive them without a setup step. Network + rich extraction
(arXiv/Crossref/HTML/PDF) use optional dependencies and degrade gracefully.
"""
from __future__ import annotations

import datetime
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

# No third-party dependency: frontmatter is read with the small stdlib parser below,
# which matches dump_frontmatter()'s output, so build_index.py / validate.py run with
# nothing installed. ingest.py's batch --from path lazily imports PyYAML only if used.

# --------------------------------------------------------------------------- #
# Paths & schema
# --------------------------------------------------------------------------- #
REPO_ROOT = Path(__file__).resolve().parent.parent
LIBRARY_DIR = REPO_ROOT / "library"
PROBLEMS_DIR = LIBRARY_DIR / "problems"
SOLUTIONS_DIR = LIBRARY_DIR / "solutions"
TEMPLATE_PATH = LIBRARY_DIR / "_template.md"
INDEX_PATH = LIBRARY_DIR / "INDEX.md"
README_PATH = REPO_ROOT / "README.md"

DOMAINS = ("problems", "solutions")
TYPES = ("paper", "blog", "docs", "report", "spec", "talk", "book")
REQUIRED_FIELDS = ("title", "slug", "domain", "type", "tags", "url", "verified")

# Deterministic frontmatter key order -> clean, reviewable diffs.
FIELD_ORDER = [
    "title", "slug", "authors", "year", "venue", "type", "domain", "tags",
    "url", "pdf", "doi", "arxiv", "license", "full_text_included",
    "verified", "date_added",
]

USER_AGENT = "solve-agents-library/1.0 (+https://github.com/oscarproject5/solve-agents)"


def today() -> str:
    return datetime.date.today().isoformat()


def slugify(text: str, maxlen: int = 80) -> str:
    text = (text or "").lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    if len(text) > maxlen:
        text = text[:maxlen].rstrip("-")
    return text or "untitled"


def dir_for_domain(domain: str) -> Path:
    return PROBLEMS_DIR if domain == "problems" else SOLUTIONS_DIR


# --------------------------------------------------------------------------- #
# Frontmatter (stdlib reader + deterministic emitter; no PyYAML required)
# --------------------------------------------------------------------------- #
def _unquote(token: str) -> str:
    token = token.strip()
    if len(token) >= 2 and token[0] == '"' and token[-1] == '"':
        return token[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return token


def _parse_scalar(token: str):
    token = token.strip()
    if token == "" or token == '""':
        return ""
    if token[0] == '"':
        return _unquote(token)
    if token == "true":
        return True
    if token == "false":
        return False
    if re.fullmatch(r"-?\d+", token):
        return int(token)
    return token


def _split_flow(inner: str):
    """Split a flow-list body on commas that are not inside double quotes."""
    items, buf, in_q, esc = [], [], False, False
    for ch in inner:
        if esc:
            buf.append(ch); esc = False; continue
        if ch == "\\":
            buf.append(ch); esc = True; continue
        if ch == '"':
            in_q = not in_q; buf.append(ch); continue
        if ch == "," and not in_q:
            items.append("".join(buf)); buf = []; continue
        buf.append(ch)
    tail = "".join(buf)
    if tail.strip():
        items.append(tail)
    return items


def _parse_value(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        return [_parse_scalar(x) for x in _split_flow(inner)] if inner else []
    return _parse_scalar(raw)


def parse_card(text: str):
    """Return (meta: dict, body: str) for a card's markdown text.

    Parses the subset of YAML emitted by dump_frontmatter(): one ``key: value`` per
    line, scalars (quoted strings, ints, bools, empty), and flow lists ``[a, b]``.
    """
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text
    meta = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, _, raw = line.partition(":")
        meta[key.strip()] = _parse_value(raw)
    body = "\n".join(lines[end + 1:]).lstrip("\n")
    return meta, body


def read_card(path: Path):
    meta, body = parse_card(Path(path).read_text(encoding="utf-8"))
    return meta, body


def _yaml_scalar(value) -> str:
    if value is None:
        return '""'
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int) and not isinstance(value, bool):
        return str(value)
    s = str(value).replace("\\", "\\\\").replace('"', '\\"')
    return f'"{s}"'


def dump_frontmatter(meta: dict) -> str:
    keys = [k for k in FIELD_ORDER if k in meta]
    keys += [k for k in meta if k not in FIELD_ORDER]
    out = []
    for k in keys:
        v = meta[k]
        if isinstance(v, (list, tuple)):
            inner = ", ".join(_yaml_scalar(x) for x in v)
            out.append(f"{k}: [{inner}]")
        else:
            out.append(f"{k}: {_yaml_scalar(v)}")
    return "\n".join(out)


def render_card(meta: dict, body: str) -> str:
    return f"---\n{dump_frontmatter(meta)}\n---\n\n{body.strip(chr(10))}\n"


def write_card(path: Path, meta: dict, body: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(render_card(meta, body), encoding="utf-8")


def iter_cards(library_dir: Path = LIBRARY_DIR):
    """Yield (path, meta, body) for every card, skipping templates/index."""
    for path in sorted(Path(library_dir).rglob("*.md")):
        if path.name.startswith("_") or path.name == "INDEX.md":
            continue
        meta, body = read_card(path)
        yield path, meta, body


# --------------------------------------------------------------------------- #
# Network + extraction (used by ingest.py; optional deps, graceful fallback)
# --------------------------------------------------------------------------- #
def http_get(url: str, accept: str | None = None, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    if accept:
        req.add_header("Accept", accept)
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310
        return resp.read()


def http_get_text(url: str, **kw) -> str:
    return http_get(url, **kw).decode("utf-8", errors="replace")


def fetch_arxiv(arxiv_id: str) -> dict:
    """Fetch metadata from the arXiv Atom API. Returns a partial card-meta dict."""
    arxiv_id = arxiv_id.strip().replace("arXiv:", "")
    url = f"http://export.arxiv.org/api/query?id_list={urllib.parse.quote(arxiv_id)}"
    root = ET.fromstring(http_get_text(url))
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    entry = root.find("a:entry", ns)
    if entry is None:
        raise ValueError(f"No arXiv entry for {arxiv_id}")
    title = " ".join((entry.findtext("a:title", "", ns) or "").split())
    summary = " ".join((entry.findtext("a:summary", "", ns) or "").split())
    authors = [a.findtext("a:name", "", ns) for a in entry.findall("a:author", ns)]
    published = entry.findtext("a:published", "", ns)
    year = int(published[:4]) if published[:4].isdigit() else None
    doi = entry.findtext("arxiv:doi", "", ns) or ""
    return {
        "title": title,
        "authors": [a for a in authors if a],
        "year": year,
        "venue": "arXiv preprint",
        "type": "paper",
        "url": f"https://arxiv.org/abs/{arxiv_id}",
        "pdf": f"https://arxiv.org/pdf/{arxiv_id}",
        "arxiv": arxiv_id,
        "doi": doi,
        "license": "arXiv.org perpetual non-exclusive license",
        "abstract": summary,
    }


def fetch_crossref(doi: str) -> dict:
    import json
    doi = doi.strip().replace("https://doi.org/", "")
    data = json.loads(http_get_text(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"))
    m = data["message"]
    authors = [" ".join(filter(None, [a.get("given"), a.get("family")]))
               for a in m.get("author", [])]
    issued = (m.get("issued", {}).get("date-parts") or [[None]])[0]
    return {
        "title": " ".join((m.get("title") or [""])[0].split()),
        "authors": authors,
        "year": issued[0],
        "venue": (m.get("container-title") or [""])[0],
        "type": "paper",
        "url": m.get("URL", f"https://doi.org/{doi}"),
        "doi": doi,
        "abstract": re.sub(r"<[^>]+>", "", m.get("abstract", "")).strip(),
    }


def html_to_markdown(html: str) -> str:
    """Best-effort HTML -> Markdown using whatever is installed."""
    try:
        from markdownify import markdownify
        return markdownify(html, heading_style="ATX").strip()
    except ImportError:
        pass
    try:
        import trafilatura
        md = trafilatura.extract(html, output_format="markdown", include_links=True)
        if md:
            return md.strip()
    except ImportError:
        pass
    text = re.sub(r"(?is)<(script|style).*?</\1>", "", html)
    text = re.sub(r"(?s)<[^>]+>", "", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def fetch_url(url: str) -> dict:
    """Fetch an arbitrary web page; return partial card-meta with extracted markdown."""
    html = http_get_text(url)
    title_m = re.search(r"(?is)<title[^>]*>(.*?)</title>", html)
    title = re.sub(r"\s+", " ", title_m.group(1)).strip() if title_m else url
    return {"title": title, "url": url, "type": "blog", "content_md": html_to_markdown(html)}


def pdf_to_markdown(data: bytes) -> str | None:
    try:
        import pymupdf4llm, pymupdf  # noqa: F401
        import tempfile, os
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as fh:
            fh.write(data)
            tmp = fh.name
        try:
            return pymupdf4llm.to_markdown(tmp)
        finally:
            os.unlink(tmp)
    except ImportError:
        return None
