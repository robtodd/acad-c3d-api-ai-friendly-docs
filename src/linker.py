"""Phase 4 – Remap links in generated Markdown files.

Replaces relative HTML links (left over from the original Autodesk pages) with
either:
  • relative Markdown paths to local files we converted, or
  • full absolute Autodesk CloudHelp URLs for pages outside our crawl scope.
"""

from __future__ import annotations

import json
import logging
import pathlib
import re
from urllib.parse import quote as url_quote

from .converter import safe_filename

logger = logging.getLogger(__name__)

# Markdown link pattern: [text](target)
_MD_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")

# AutoCAD member/overload sub-pages we didn't crawl
_ACAD_MEMBER_RE = re.compile(
    r"^(OARX-ManagedRefGuide-__.+)\.html$"
)

# AutoCAD cross-product C++ reference links (contain ./cloudhelp/)
_ACAD_CROSSREF_RE = re.compile(
    r"^OARX-ManagedRefGuide-\./cloudhelp/(.+)$"
)

# AutoCAD type/namespace page links
_ACAD_TYPE_RE = re.compile(
    r"^(OARX-ManagedRefGuide-.+)\.html$"
)

# Civil 3D hex-GUID links
_CIV3D_GUID_RE = re.compile(
    r"^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\.htm$"
)


# ---------------------------------------------------------------------------
# Build lookup tables
# ---------------------------------------------------------------------------

def _build_acad_lookup(
    ns_entries: list[dict],
    type_entries: list[dict],
) -> dict[tuple[int, str], dict]:
    """Map (version, html_filename) → manifest entry for AutoCAD pages."""
    lookup: dict[tuple[int, str], dict] = {}
    for e in ns_entries + type_entries:
        if e["product"] != "autocad":
            continue
        fname = e["content_url"].rsplit("/", 1)[-1]
        lookup[(e["version"], fname)] = e
    return lookup


def _build_civ3d_lookup(
    ns_entries: list[dict],
    type_entries: list[dict],
) -> dict[tuple[int, str], dict]:
    """Map (version, html_filename) → manifest entry for Civil 3D pages."""
    lookup: dict[tuple[int, str], dict] = {}
    for e in ns_entries + type_entries:
        if e["product"] != "civil3d":
            continue
        fname = e["content_url"].rsplit("/", 1)[-1]
        lookup[(e["version"], fname)] = e
    return lookup


def _entry_to_relpath(entry: dict, from_namespace: str) -> str:
    """Return a relative Markdown path from a file in *from_namespace* to *entry*."""
    target_ns = entry["namespace"]
    type_name = entry.get("type_name")

    if type_name:
        target_file = safe_filename(type_name) + ".md"
    else:
        target_file = "_index.md"

    if target_ns == from_namespace:
        # Same namespace directory
        return target_file
    else:
        # Cross-namespace: go up one dir then into sibling
        return f"../{target_ns}/{target_file}"


# ---------------------------------------------------------------------------
# Rewrite links in a single file
# ---------------------------------------------------------------------------

def _rewrite_file(
    md_path: pathlib.Path,
    product: str,
    version: int,
    namespace: str,
    acad_lookup: dict[tuple[int, str], dict],
    civ3d_lookup: dict[tuple[int, str], dict],
    acad_content_base: str,
    civ3d_content_base: str,
) -> int:
    """Rewrite links in one Markdown file.  Returns number of links rewritten."""
    text = md_path.read_text(encoding="utf-8")
    count = 0

    def _replace(m: re.Match) -> str:
        nonlocal count
        link_text = m.group(1)
        target = m.group(2)

        # Skip anchors and absolute URLs
        if target.startswith("#") or target.startswith("http"):
            return m.group(0)

        new_target = _resolve_link(
            target, product, version, namespace,
            acad_lookup, civ3d_lookup,
            acad_content_base, civ3d_content_base,
        )
        if new_target != target:
            count += 1
        return f"[{link_text}]({new_target})"

    new_text = _MD_LINK_RE.sub(_replace, text)
    if count > 0:
        md_path.write_text(new_text, encoding="utf-8")
    return count


def _resolve_link(
    target: str,
    product: str,
    version: int,
    namespace: str,
    acad_lookup: dict,
    civ3d_lookup: dict,
    acad_content_base: str,
    civ3d_content_base: str,
) -> str:
    """Resolve a single link target to either a local relative path or absolute URL."""

    if product == "autocad":
        return _resolve_acad_link(
            target, version, namespace, acad_lookup, acad_content_base,
        )
    else:
        return _resolve_civ3d_link(
            target, version, namespace, civ3d_lookup, civ3d_content_base,
        )


def _resolve_acad_link(
    target: str,
    version: int,
    namespace: str,
    acad_lookup: dict,
    content_base: str,
) -> str:
    """Resolve an AutoCAD link."""

    # Cross-product reference (C++ ObjectARX docs)
    m = _ACAD_CROSSREF_RE.match(target)
    if m:
        # Convert to absolute URL
        return f"https://help.autodesk.com/cloudhelp/{m.group(1)}"

    # Member/overload sub-page (not crawled)
    m = _ACAD_MEMBER_RE.match(target)
    if m:
        guid = m.group(1)
        return f"{content_base}{guid}.html"

    # Type or namespace page
    m = _ACAD_TYPE_RE.match(target)
    if m:
        html_fname = target
        entry = acad_lookup.get((version, html_fname))
        if entry:
            return _entry_to_relpath(entry, namespace)
        # Not in our manifest — make it an absolute URL
        guid = m.group(1)
        return f"{content_base}{guid}.html"

    return target


def _resolve_civ3d_link(
    target: str,
    version: int,
    namespace: str,
    civ3d_lookup: dict,
    content_base: str,
) -> str:
    """Resolve a Civil 3D link."""

    m = _CIV3D_GUID_RE.match(target)
    if m:
        entry = civ3d_lookup.get((version, target))
        if entry:
            return _entry_to_relpath(entry, namespace)
        # GUID page not in our manifest — absolute URL
        guid = m.group(1)
        return f"{content_base}{guid}.htm"

    return target


# ---------------------------------------------------------------------------
# Version-level index generation
# ---------------------------------------------------------------------------

_PRODUCT_TITLES = {
    "autocad": "AutoCAD .NET API Reference",
    "civil3d": "Civil 3D .NET API Reference",
}


def _generate_version_indexes(docs_root: pathlib.Path) -> int:
    """Create an ``_index.md`` in each version folder listing its namespaces.

    Returns the number of index files written.
    """
    count = 0
    for product_dir in sorted(docs_root.iterdir()):
        if not product_dir.is_dir():
            continue
        product = product_dir.name
        title_base = _PRODUCT_TITLES.get(product, product)

        for version_dir in sorted(product_dir.iterdir()):
            if not version_dir.is_dir():
                continue
            version = version_dir.name
            namespaces = sorted(
                d.name for d in version_dir.iterdir() if d.is_dir()
            )
            if not namespaces:
                continue

            lines = [
                f"# {title_base} {version}\n",
                "",
                "## Namespaces\n",
                "",
                "| Namespace | |",
                "|---|---|",
            ]
            for ns in namespaces:
                lines.append(f"| [{ns}]({ns}/_index.md) | |")
            lines.append("")

            index_path = version_dir / "_index.md"
            index_path.write_text("\n".join(lines), encoding="utf-8")
            count += 1

    return count


# ---------------------------------------------------------------------------
# Public entry point
# ---------------------------------------------------------------------------

def remap_all(
    ns_entries: list[dict],
    type_entries: list[dict],
    output_dir: str,
    products: list[dict],
) -> dict[str, int]:
    """Scan all generated Markdown files and remap links.

    Returns summary dict: {files_scanned, links_rewritten}.
    """
    # Build per-product content URL bases (without the GUID/filename part)
    content_bases: dict[str, dict[int, str]] = {}
    for prod in products:
        name = prod["name"]
        tpl = prod["content_url_template"]
        content_bases[name] = {}
        for ver in prod["versions"]:
            # Build the base URL (everything up to and including the last /)
            base = tpl.replace("{version}", str(ver))
            base = base.rsplit("/", 1)[0] + "/"
            content_bases[name][ver] = base

    acad_lookup = _build_acad_lookup(ns_entries, type_entries)
    civ3d_lookup = _build_civ3d_lookup(ns_entries, type_entries)

    files_scanned = 0
    links_rewritten = 0

    docs_root = pathlib.Path(output_dir)

    for product_dir in sorted(docs_root.iterdir()):
        if not product_dir.is_dir():
            continue
        product = product_dir.name  # "autocad" or "civil3d"

        for version_dir in sorted(product_dir.iterdir()):
            if not version_dir.is_dir():
                continue
            version = int(version_dir.name)

            acad_base = content_bases.get("autocad", {}).get(version, "")
            civ3d_base = content_bases.get("civil3d", {}).get(version, "")

            for ns_dir in sorted(version_dir.iterdir()):
                if not ns_dir.is_dir():
                    continue
                namespace = ns_dir.name

                for md_file in sorted(ns_dir.glob("*.md")):
                    n = _rewrite_file(
                        md_file, product, version, namespace,
                        acad_lookup, civ3d_lookup,
                        acad_base, civ3d_base,
                    )
                    files_scanned += 1
                    links_rewritten += n

                    if files_scanned % 2000 == 0:
                        logger.info(
                            "  Progress: %d files scanned, %d links rewritten",
                            files_scanned, links_rewritten,
                        )

    # --- Generate version-level _index.md files ---
    version_indexes = _generate_version_indexes(docs_root)

    logger.info(
        "Link remapping complete: %d files scanned, %d links rewritten, "
        "%d version index files written",
        files_scanned, links_rewritten, version_indexes,
    )
    return {
        "files_scanned": files_scanned,
        "links_rewritten": links_rewritten,
        "version_indexes": version_indexes,
    }
