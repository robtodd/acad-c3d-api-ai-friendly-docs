"""Phase 3 – Download HTML pages and convert to Markdown files.

Processes both namespace pages (→ _index.md) and type detail pages (→ {Type}.md).
Uses markdownify for HTML→Markdown conversion after stripping navigation chrome.
"""

from __future__ import annotations

import logging
import pathlib
import re
import warnings

from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning
from markdownify import markdownify as md

from .crawler import Crawler

logger = logging.getLogger(__name__)

# Suppress XMLParsedAsHTMLWarning from BeautifulSoup
warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

# Characters illegal in Windows filenames
_ILLEGAL_FILENAME_RE = re.compile(r'[<>:"/\\|?*]')


# ---------------------------------------------------------------------------
# Filename helpers
# ---------------------------------------------------------------------------

def safe_filename(name: str, max_len: int = 120) -> str:
    """Make a type name safe for use as a filename.

    Handles C++/CLI generics like ``Property<T>``, ``ParamBase<1,bool,...>``,
    and strips characters illegal on Windows.
    """
    # C++/CLI → dotted: Autodesk::Civil::Foo → Autodesk.Civil.Foo
    name = name.replace("::", ".")
    # Strip pointer markers and spaces
    name = name.replace(" ^", "").replace("^", "")
    # Generics: replace angle brackets
    name = name.replace("<", "_").replace(">", "")
    # Commas and spaces to underscore
    name = name.replace(",", "_").replace(" ", "_")
    # Collapse runs of underscores
    name = re.sub(r"_+", "_", name)
    # Strip leading/trailing underscores
    name = name.strip("_")
    # Replace any remaining illegal chars
    name = _ILLEGAL_FILENAME_RE.sub("_", name)
    # Truncate if too long (Windows MAX_PATH concern)
    if len(name) > max_len:
        name = name[:max_len]
    return name


def namespace_dir(output_dir: str, product: str, version: int, namespace: str) -> pathlib.Path:
    """Return the local directory for a given product/version/namespace."""
    return pathlib.Path(output_dir) / product / str(version) / namespace


# ---------------------------------------------------------------------------
# HTML extraction
# ---------------------------------------------------------------------------

def _extract_body(html: str) -> str:
    """Extract the main content <div class='body'> and clean it up."""
    soup = BeautifulSoup(html, "lxml")

    body_div = soup.find("div", class_="body")
    if body_div is None:
        # Fallback: use the entire <body>
        body_div = soup.find("body")
    if body_div is None:
        return ""

    # Remove scripts, styles, and feedback widgets
    for tag in body_div.find_all(["script", "style", "noscript"]):
        tag.decompose()

    # Remove icon images (indicator_class.gif etc.) — they add noise
    for img in body_div.find_all("img"):
        img.decompose()

    # Remove empty links (anchors with no text)
    for a_tag in body_div.find_all("a"):
        if not a_tag.get_text(strip=True) and not a_tag.find("img"):
            a_tag.decompose()

    return str(body_div)


# ---------------------------------------------------------------------------
# Convert HTML body to Markdown
# ---------------------------------------------------------------------------

def _html_to_markdown(body_html: str) -> str:
    """Convert an extracted HTML body to clean Markdown."""
    result = md(
        body_html,
        heading_style="ATX",
        strip=[],
        newline_style="backslash",
    )

    # Clean up excessive blank lines (3+ → 2)
    result = re.sub(r"\n{3,}", "\n\n", result)
    # Strip trailing whitespace per line
    result = "\n".join(line.rstrip() for line in result.split("\n"))

    return result.strip() + "\n"


# ---------------------------------------------------------------------------
# Build the Markdown title line
# ---------------------------------------------------------------------------

def _build_ns_title(namespace: str) -> str:
    return f"# {namespace} Namespace\n"


def _build_type_title(type_name: str, type_kind: str) -> str:
    kind_label = {
        "class": "Class",
        "enum": "Enumeration",
        "interface": "Interface",
        "struct": "Structure",
        "delegate": "Delegate",
    }.get(type_kind, type_kind.title())
    return f"# {type_name} {kind_label}\n"


# ---------------------------------------------------------------------------
# Process a single namespace page
# ---------------------------------------------------------------------------

async def convert_namespace_page(
    crawler: Crawler,
    ns_entry: dict,
    output_dir: str,
) -> pathlib.Path | None:
    """Download and convert a namespace page to _index.md."""
    product = ns_entry["product"]
    version = ns_entry["version"]
    namespace = ns_entry["namespace"]
    content_url = ns_entry["content_url"]

    html = await crawler.fetch(content_url)
    if html is None:
        logger.error("[%s/%d] Failed to fetch: %s", product, version, namespace)
        return None

    body_html = _extract_body(html)
    markdown = _html_to_markdown(body_html)

    # Write file
    out_dir = namespace_dir(output_dir, product, version, namespace)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "_index.md"
    out_path.write_text(markdown, encoding="utf-8")

    return out_path


# ---------------------------------------------------------------------------
# Process a single type page
# ---------------------------------------------------------------------------

async def convert_type_page(
    crawler: Crawler,
    type_entry: dict,
    output_dir: str,
) -> pathlib.Path | None:
    """Download and convert a type detail page to {TypeName}.md."""
    product = type_entry["product"]
    version = type_entry["version"]
    namespace = type_entry["namespace"]
    type_name = type_entry["type_name"]
    content_url = type_entry["content_url"]

    html = await crawler.fetch(content_url)
    if html is None:
        logger.error(
            "[%s/%d] Failed to fetch: %s.%s",
            product, version, namespace, type_name,
        )
        return None

    body_html = _extract_body(html)
    markdown = _html_to_markdown(body_html)

    # Write file
    out_dir = namespace_dir(output_dir, product, version, namespace)
    out_dir.mkdir(parents=True, exist_ok=True)
    filename = safe_filename(type_name) + ".md"
    out_path = out_dir / filename
    out_path.write_text(markdown, encoding="utf-8")

    return out_path


# ---------------------------------------------------------------------------
# Combined entry point
# ---------------------------------------------------------------------------

async def convert_all(
    crawler: Crawler,
    ns_entries: list[dict],
    type_entries: list[dict],
    output_dir: str,
) -> dict[str, int]:
    """Download and convert all namespace + type pages to Markdown.

    Returns a summary dict with counts: {written, failed}.
    """
    written = 0
    failed = 0
    total = len(ns_entries) + len(type_entries)

    # --- Namespace pages ---
    logger.info("Converting %d namespace pages…", len(ns_entries))
    for i, ns in enumerate(ns_entries, 1):
        path = await convert_namespace_page(crawler, ns, output_dir)
        if path:
            written += 1
        else:
            failed += 1
        if i % 20 == 0:
            logger.info("  Namespace progress: %d / %d", i, len(ns_entries))

    # --- Type pages ---
    logger.info("Converting %d type pages…", len(type_entries))
    for i, te in enumerate(type_entries, 1):
        try:
            path = await convert_type_page(crawler, te, output_dir)
        except Exception as exc:
            logger.error(
                "Error converting %s/%d %s.%s: %s",
                te["product"], te["version"], te["namespace"], te["type_name"], exc,
            )
            path = None
        if path:
            written += 1
        else:
            failed += 1
        if i % 500 == 0:
            logger.info(
                "  Type progress: %d / %d (written=%d, failed=%d)",
                i, len(type_entries), written, failed,
            )

    logger.info(
        "Conversion complete: %d written, %d failed out of %d total",
        written, failed, total,
    )
    return {"written": written, "failed": failed}
