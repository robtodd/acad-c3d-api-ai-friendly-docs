"""Orchestrator – entry point for the crawl pipeline."""

from __future__ import annotations

import asyncio
import logging
import pathlib
import sys

import yaml

from .crawler import Crawler
from .converter import convert_all
from .discover_namespaces import discover_all_namespaces
from .discover_types import discover_all_types
from .linker import remap_all
from .manifest import load_manifest, save_manifest

logger = logging.getLogger(__name__)

CONFIG_PATH = pathlib.Path(__file__).resolve().parent.parent / "config.yaml"


def _load_config(path: pathlib.Path | None = None) -> dict:
    p = path or CONFIG_PATH
    with p.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


async def run_phase1(config: dict) -> None:
    """Phase 1 – discover namespace URLs and write the manifest."""
    manifest_path = config.get("manifest_path", "./manifest.json")

    crawler_kwargs = dict(
        concurrency=config.get("concurrency", 3),
        delay_seconds=config.get("delay_seconds", 0.4),
        cache_dir=config.get("cache_dir", ".cache"),
    )

    async with Crawler(**crawler_kwargs) as crawler:
        entries = await discover_all_namespaces(crawler, config["products"])

    logger.info("Total namespace entries discovered: %d", len(entries))

    # Print summary
    by_product_version: dict[str, list] = {}
    for e in entries:
        key = f"{e.product}/{e.version}"
        by_product_version.setdefault(key, []).append(e.namespace)

    for key in sorted(by_product_version):
        ns_list = sorted(by_product_version[key])
        logger.info("  %s: %d namespaces", key, len(ns_list))
        for ns in ns_list:
            logger.info("    - %s", ns)

    # Save manifest
    save_manifest(manifest_path, [e.to_dict() for e in entries])
    logger.info("Manifest written to %s", manifest_path)


async def run_phase2(config: dict) -> None:
    """Phase 2 – discover type URLs within each namespace."""
    ns_manifest_path = config.get("manifest_path", "./manifest.json")
    type_manifest_path = config.get("type_manifest_path", "./type_manifest.json")

    crawler_kwargs = dict(
        concurrency=config.get("concurrency", 3),
        delay_seconds=config.get("delay_seconds", 0.4),
        cache_dir=config.get("cache_dir", ".cache"),
    )

    ns_entries = load_manifest(ns_manifest_path)
    if not ns_entries:
        logger.error("No namespace entries found in %s — run phase1 first", ns_manifest_path)
        return

    logger.info("Loaded %d namespace entries from %s", len(ns_entries), ns_manifest_path)

    async with Crawler(**crawler_kwargs) as crawler:
        type_entries = await discover_all_types(
            crawler, ns_entries, config["products"],
        )

    logger.info("Total type entries discovered: %d", len(type_entries))

    # Print summary
    by_pv: dict[str, dict[str, int]] = {}
    for e in type_entries:
        key = f"{e.product}/{e.version}"
        by_pv.setdefault(key, {})
        by_pv[key][e.type_kind] = by_pv[key].get(e.type_kind, 0) + 1

    for key in sorted(by_pv):
        kinds = by_pv[key]
        parts = [f"{v} {k}" for k, v in sorted(kinds.items())]
        logger.info("  %s: %s", key, ", ".join(parts))

    save_manifest(type_manifest_path, [e.to_dict() for e in type_entries])
    logger.info("Type manifest written to %s", type_manifest_path)


async def run_phase3(config: dict) -> None:
    """Phase 3 – download and convert all pages to Markdown."""
    ns_manifest_path = config.get("manifest_path", "./manifest.json")
    type_manifest_path = config.get("type_manifest_path", "./type_manifest.json")
    output_dir = config.get("output_dir", "./docs")

    crawler_kwargs = dict(
        concurrency=config.get("concurrency", 3),
        delay_seconds=config.get("delay_seconds", 0.4),
        cache_dir=config.get("cache_dir", ".cache"),
    )

    ns_entries = load_manifest(ns_manifest_path)
    type_entries = load_manifest(type_manifest_path)

    if not ns_entries:
        logger.error("No namespace entries — run phase1 first")
        return
    if not type_entries:
        logger.error("No type entries — run phase2 first")
        return

    logger.info(
        "Phase 3: converting %d namespace + %d type pages",
        len(ns_entries), len(type_entries),
    )

    async with Crawler(**crawler_kwargs) as crawler:
        stats = await convert_all(crawler, ns_entries, type_entries, output_dir)

    logger.info("Phase 3 done: %s", stats)


def run_phase4(config: dict) -> None:
    """Phase 4 \u2013 remap links in all Markdown files."""
    ns_manifest_path = config.get("manifest_path", "./manifest.json")
    type_manifest_path = config.get("type_manifest_path", "./type_manifest.json")
    output_dir = config.get("output_dir", "./docs")

    ns_entries = load_manifest(ns_manifest_path)
    type_entries = load_manifest(type_manifest_path)

    if not ns_entries:
        logger.error("No namespace entries \u2014 run phase1 first")
        return
    if not type_entries:
        logger.error("No type entries \u2014 run phase2 first")
        return

    logger.info(
        "Phase 4: remapping links in %d namespace + %d type pages",
        len(ns_entries), len(type_entries),
    )

    stats = remap_all(ns_entries, type_entries, output_dir, config["products"])
    logger.info("Phase 4 done: %s", stats)


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
        stream=sys.stdout,
    )

    config = _load_config()

    phase = sys.argv[1] if len(sys.argv) > 1 else "phase1"

    if phase == "phase1":
        asyncio.run(run_phase1(config))
    elif phase == "phase2":
        asyncio.run(run_phase2(config))
    elif phase == "phase3":
        try:
            asyncio.run(run_phase3(config))
        except Exception:
            logger.exception("Phase 3 crashed with exception")
            sys.exit(1)
    elif phase == "phase4":
        run_phase4(config)
    else:
        logger.error("Unknown phase: %s (supported: phase1, phase2, phase3, phase4)", phase)
        sys.exit(1)


if __name__ == "__main__":
    main()
