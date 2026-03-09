"""Phase 1 – Discover and validate namespace URLs for AutoCAD and Civil 3D .NET API docs.

Architecture:
  - The Autodesk help site is a SPA (Athena framework). Actual content lives at
    static CloudHelp URLs, NOT the SPA viewer URLs.
  - AutoCAD: content URL = cloudhelp/{ver}/ENU/OARX-ManagedRefGuide/files/{guid}.html
    GUIDs are deterministic: OARX-ManagedRefGuide-{Namespace_With_Underscores}
  - Civil 3D: content URL = cloudhelp/{ver}/ENU/Civil3D-API/files/html/{guid}.htm
    GUIDs are opaque hex strings, stable across versions 2023-2026.
"""

from __future__ import annotations

import asyncio
import logging
from dataclasses import dataclass, asdict

from .crawler import Crawler

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class NamespaceEntry:
    product: str          # "autocad" | "civil3d"
    version: int          # 2023–2026
    namespace: str        # e.g. "Autodesk.AutoCAD.Runtime"
    guid: str             # the guid segment (OARX-style or hex)
    content_url: str      # direct CloudHelp content URL
    spa_url: str          # SPA viewer URL (for reference)

    def to_dict(self) -> dict:
        return asdict(self)


# ---------------------------------------------------------------------------
# AutoCAD namespace discovery
# ---------------------------------------------------------------------------

async def discover_oarx_namespaces(
    crawler: Crawler,
    product_cfg: dict,
) -> list[NamespaceEntry]:
    """Build and validate namespace entries for all AutoCAD versions.

    Since AutoCAD GUIDs are deterministic, we construct URLs from the
    known namespace list and validate them with HEAD requests.
    """
    content_tpl = product_cfg["content_url_template"]
    spa_tpl = product_cfg["spa_url_template"]
    guid_pattern = product_cfg["guid_pattern"]
    known_ns: list[str] = product_cfg["known_namespaces"]
    versions: list[int] = product_cfg["versions"]

    entries: list[NamespaceEntry] = []

    for version in versions:
        logger.info("[autocad/%d] Validating %d known namespaces…", version, len(known_ns))
        for ns in known_ns:
            ns_underscored = ns.replace(".", "_")
            guid = guid_pattern.format(namespace_underscored=ns_underscored)
            content_url = content_tpl.format(version=version, guid=guid)
            spa_url = spa_tpl.format(version=version, guid=guid)

            # Validate the content URL actually exists
            html = await crawler.fetch(content_url)
            if html is None:
                logger.warning("[autocad/%d] Namespace not found: %s", version, ns)
                continue

            entries.append(NamespaceEntry(
                product="autocad",
                version=version,
                namespace=ns,
                guid=guid,
                content_url=content_url,
                spa_url=spa_url,
            ))

        found = [e for e in entries if e.version == version]
        logger.info("[autocad/%d] Validated %d / %d namespaces", version, len(found), len(known_ns))

    return entries


# ---------------------------------------------------------------------------
# Civil 3D namespace discovery
# ---------------------------------------------------------------------------

async def discover_civ3d_namespaces(
    crawler: Crawler,
    product_cfg: dict,
) -> list[NamespaceEntry]:
    """Build and validate namespace entries for all Civil 3D versions.

    Civil 3D uses opaque hex GUIDs that are stable across versions.
    We use the known GUID mapping and validate each content URL.
    """
    content_tpl = product_cfg["content_url_template"]
    spa_tpl = product_cfg["spa_url_template"]
    known_ns: list[dict] = product_cfg["known_namespaces"]
    versions: list[int] = product_cfg["versions"]

    entries: list[NamespaceEntry] = []

    for version in versions:
        logger.info("[civil3d/%d] Validating %d known namespaces…", version, len(known_ns))
        for ns_cfg in known_ns:
            ns = ns_cfg["namespace"]
            guid = ns_cfg["guid"]
            content_url = content_tpl.format(version=version, guid=guid)
            spa_url = spa_tpl.format(version=version, guid=guid)

            html = await crawler.fetch(content_url)
            if html is None:
                logger.warning("[civil3d/%d] Namespace not found: %s", version, ns)
                continue

            entries.append(NamespaceEntry(
                product="civil3d",
                version=version,
                namespace=ns,
                guid=guid,
                content_url=content_url,
                spa_url=spa_url,
            ))

        found = [e for e in entries if e.version == version]
        logger.info("[civil3d/%d] Validated %d / %d namespaces", version, len(found), len(known_ns))

    return entries


# ---------------------------------------------------------------------------
# Combined entry point
# ---------------------------------------------------------------------------

async def discover_all_namespaces(
    crawler: Crawler,
    products: list[dict],
) -> list[NamespaceEntry]:
    """Run Phase 1 namespace discovery for all products and versions."""
    all_entries: list[NamespaceEntry] = []

    for product_cfg in products:
        name = product_cfg["name"]

        if name == "autocad":
            entries = await discover_oarx_namespaces(crawler, product_cfg)
        elif name == "civil3d":
            entries = await discover_civ3d_namespaces(crawler, product_cfg)
        else:
            logger.warning("Unknown product: %s", name)
            continue

        all_entries.extend(entries)

    return sorted(all_entries, key=lambda e: (e.product, e.version, e.namespace))
