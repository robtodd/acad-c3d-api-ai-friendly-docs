"""Phase 2 – Discover type URLs within each namespace.

For each namespace entry from Phase 1, fetch the namespace page and extract
the Classes, Enumerations, Interfaces, Structures, and Delegates/Types tables.

AutoCAD HTML layout (Doc-O-Matic generated):
  - Tables are preceded by <h3 class="sectiontitle"> with text:
    "Classes", "Enumerations", "Interfaces", "Types"
  - Each table has 2 columns: [Kind, Description]
  - Links are relative filenames: OARX-ManagedRefGuide-{Ns}_{TypeName}.html

Civil 3D HTML layout (Sandcastle generated):
  - Tables are preceded by <h2 class="sectiontitle"> with text:
    "Classes", "Enumerations", "Interfaces", "Structures"
  - Each table has 3 columns: [icon, Name, Description]
  - Links are relative hex-GUID filenames: {guid}.htm
  - The icon <img alt="..."> carries the type kind
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass, asdict
from urllib.parse import urljoin

from bs4 import BeautifulSoup, Tag

from .crawler import Crawler

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class TypeEntry:
    product: str        # "autocad" | "civil3d"
    version: int        # 2023–2026
    namespace: str      # e.g. "Autodesk.AutoCAD.Runtime"
    type_name: str      # e.g. "CommandMethodAttribute"
    type_kind: str      # "class" | "enum" | "interface" | "struct" | "delegate"
    guid: str           # filename stem (no extension)
    content_url: str    # full CloudHelp content URL
    spa_url: str        # SPA viewer URL (for reference)

    def to_dict(self) -> dict:
        return asdict(self)


# ---------------------------------------------------------------------------
# Section heading → type_kind mapping
# ---------------------------------------------------------------------------

_SECTION_TO_KIND: dict[str, str] = {
    "classes": "class",
    "enumerations": "enum",
    "interfaces": "interface",
    "structures": "struct",
    "types": "delegate",          # AutoCAD "Types" section = delegates/handlers
    "delegates": "delegate",
}


def _normalise_kind(section_text: str) -> str:
    """Map a section heading like 'Classes' to a canonical type_kind."""
    key = section_text.strip().lower()
    return _SECTION_TO_KIND.get(key, key)


# ---------------------------------------------------------------------------
# AutoCAD type extraction
# ---------------------------------------------------------------------------

def _parse_oarx_types(
    html: str,
    ns_entry: dict,
    product_cfg: dict,
) -> list[TypeEntry]:
    """Extract type entries from an AutoCAD (Doc-O-Matic) namespace page."""
    soup = BeautifulSoup(html, "lxml")
    entries: list[TypeEntry] = []
    version = ns_entry["version"]
    namespace = ns_entry["namespace"]
    content_url_tpl = product_cfg["content_url_template"]
    spa_url_tpl = product_cfg["spa_url_template"]

    # Walk every <h3> that precedes a table
    for heading in soup.find_all("h3"):
        section_text = heading.get_text(strip=True)
        kind = _normalise_kind(section_text)
        if kind not in ("class", "enum", "interface", "struct", "delegate"):
            continue

        # Find the next sibling table (may be wrapped in a div)
        table = heading.find_next("table")
        if table is None:
            continue

        for row in table.find_all("tr"):
            cells = row.find_all("td")
            if not cells:
                continue  # header row

            # The first cell (possibly with icon) contains the link
            link: Tag | None = None
            for cell in cells:
                link = cell.find("a", href=True)
                if link:
                    break
            if link is None:
                continue

            href: str = link["href"]
            type_name = link.get_text(strip=True)
            if not type_name:
                continue

            # Derive guid from href filename (strip .html extension)
            guid = re.sub(r"\.html?$", "", href.split("/")[-1])
            content_url = content_url_tpl.format(version=version, guid=guid)
            spa_url = spa_url_tpl.format(version=version, guid=guid)

            entries.append(TypeEntry(
                product="autocad",
                version=version,
                namespace=namespace,
                type_name=type_name,
                type_kind=kind,
                guid=guid,
                content_url=content_url,
                spa_url=spa_url,
            ))

    return entries


# ---------------------------------------------------------------------------
# Civil 3D type extraction
# ---------------------------------------------------------------------------

# Map Civil 3D icon alt text to type kind
_CIV3D_ALT_TO_KIND: dict[str, str] = {
    "public class": "class",
    "public enumeration": "enum",
    "public interface": "interface",
    "public structure": "struct",
    "public delegate": "delegate",
}


def _parse_civ3d_types(
    html: str,
    ns_entry: dict,
    product_cfg: dict,
) -> list[TypeEntry]:
    """Extract type entries from a Civil 3D (Sandcastle) namespace page."""
    soup = BeautifulSoup(html, "lxml")
    entries: list[TypeEntry] = []
    version = ns_entry["version"]
    namespace = ns_entry["namespace"]
    content_url_tpl = product_cfg["content_url_template"]
    spa_url_tpl = product_cfg["spa_url_template"]

    # Walk every <h2> that precedes a table
    for heading in soup.find_all("h2"):
        section_text = heading.get_text(strip=True)
        section_kind = _normalise_kind(section_text)
        if section_kind not in ("class", "enum", "interface", "struct", "delegate"):
            continue

        table = heading.find_next("table")
        if table is None:
            continue

        for row in table.find_all("tr"):
            cells = row.find_all("td")
            if not cells:
                continue  # header row

            # Find the link in the row
            link: Tag | None = None
            for cell in cells:
                link = cell.find("a", href=True)
                if link:
                    break
            if link is None:
                continue

            href: str = link["href"]
            type_name = link.get_text(strip=True)
            if not type_name:
                continue

            # Determine kind from icon alt text (more precise than section heading)
            kind = section_kind
            img = row.find("img", alt=True)
            if img:
                alt_lower = img["alt"].strip().lower()
                kind = _CIV3D_ALT_TO_KIND.get(alt_lower, section_kind)

            # guid = filename stem
            guid = re.sub(r"\.html?$", "", href.split("/")[-1])
            content_url = content_url_tpl.format(version=version, guid=guid)
            spa_url = spa_url_tpl.format(version=version, guid=guid)

            entries.append(TypeEntry(
                product="civil3d",
                version=version,
                namespace=namespace,
                type_name=type_name,
                type_kind=kind,
                guid=guid,
                content_url=content_url,
                spa_url=spa_url,
            ))

    return entries


# ---------------------------------------------------------------------------
# Per-namespace dispatcher
# ---------------------------------------------------------------------------

async def discover_types_for_namespace(
    crawler: Crawler,
    ns_entry: dict,
    product_cfg: dict,
) -> list[TypeEntry]:
    """Fetch a namespace page and extract all type entries."""
    product = ns_entry["product"]
    namespace = ns_entry["namespace"]
    version = ns_entry["version"]
    content_url = ns_entry["content_url"]

    html = await crawler.fetch(content_url)
    if html is None:
        logger.error("[%s/%d] Failed to fetch namespace page: %s", product, version, namespace)
        return []

    if product == "autocad":
        entries = _parse_oarx_types(html, ns_entry, product_cfg)
    elif product == "civil3d":
        entries = _parse_civ3d_types(html, ns_entry, product_cfg)
    else:
        logger.warning("Unknown product: %s", product)
        return []

    logger.info(
        "[%s/%d] %s: %d types discovered",
        product, version, namespace, len(entries),
    )
    return entries


# ---------------------------------------------------------------------------
# Combined entry point
# ---------------------------------------------------------------------------

async def discover_all_types(
    crawler: Crawler,
    namespace_entries: list[dict],
    products_cfg: list[dict],
) -> list[TypeEntry]:
    """Run Phase 2 type discovery for every namespace in the manifest.

    *namespace_entries* is the list of dicts from the Phase 1 manifest.
    *products_cfg* is the ``products`` list from config.yaml.
    """
    # Build a lookup: product name → product config
    cfg_by_name = {p["name"]: p for p in products_cfg}

    all_types: list[TypeEntry] = []

    for ns_entry in namespace_entries:
        product = ns_entry["product"]
        product_cfg = cfg_by_name.get(product)
        if product_cfg is None:
            logger.warning("No config for product: %s", product)
            continue

        types = await discover_types_for_namespace(crawler, ns_entry, product_cfg)
        all_types.extend(types)

    return sorted(all_types, key=lambda e: (e.product, e.version, e.namespace, e.type_name))
