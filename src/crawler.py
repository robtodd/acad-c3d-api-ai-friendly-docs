"""Async HTTP crawler with rate limiting, retries, and disk caching."""

from __future__ import annotations

import asyncio
import hashlib
import logging
import pathlib
from typing import Optional

import httpx

logger = logging.getLogger(__name__)


class Crawler:
    """Fetches URLs with concurrency control, rate limiting, and local HTML caching."""

    def __init__(
        self,
        concurrency: int = 3,
        delay_seconds: float = 0.4,
        cache_dir: str | pathlib.Path = ".cache",
        max_retries: int = 3,
    ) -> None:
        self._semaphore = asyncio.Semaphore(concurrency)
        self._delay = delay_seconds
        self._cache_dir = pathlib.Path(cache_dir)
        self._cache_dir.mkdir(parents=True, exist_ok=True)
        self._max_retries = max_retries
        self._client: Optional[httpx.AsyncClient] = None

    # ------------------------------------------------------------------
    # Context manager
    # ------------------------------------------------------------------

    async def __aenter__(self) -> "Crawler":
        self._client = httpx.AsyncClient(
            follow_redirects=True,
            timeout=httpx.Timeout(30.0),
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/131.0.0.0 Safari/537.36"
                ),
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.5",
            },
        )
        return self

    async def __aexit__(self, *exc) -> None:
        if self._client:
            await self._client.aclose()
            self._client = None

    # ------------------------------------------------------------------
    # Cache helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _cache_key(url: str) -> str:
        return hashlib.sha256(url.encode()).hexdigest()

    def _cache_path(self, url: str) -> pathlib.Path:
        return self._cache_dir / f"{self._cache_key(url)}.html"

    def _read_cache(self, url: str) -> Optional[str]:
        path = self._cache_path(url)
        if path.exists():
            return path.read_text(encoding="utf-8")
        return None

    def _write_cache(self, url: str, html: str) -> None:
        self._cache_path(url).write_text(html, encoding="utf-8")

    # ------------------------------------------------------------------
    # Fetch
    # ------------------------------------------------------------------

    async def fetch(self, url: str, *, use_cache: bool = True) -> Optional[str]:
        """Fetch *url* and return the HTML body, or ``None`` on permanent failure."""
        if use_cache:
            cached = self._read_cache(url)
            if cached is not None:
                logger.debug("cache hit: %s", url)
                return cached

        assert self._client is not None, "Crawler must be used as async context manager"

        for attempt in range(1, self._max_retries + 1):
            async with self._semaphore:
                try:
                    await asyncio.sleep(self._delay)
                    resp = await self._client.get(url)
                    if resp.status_code == 200:
                        html = resp.text
                        if use_cache:
                            try:
                                self._write_cache(url, html)
                            except OSError as exc:
                                logger.warning("Cache write failed for %s: %s", url, exc)
                        return html
                    if resp.status_code == 404:
                        logger.warning("404 Not Found: %s", url)
                        return None
                    if resp.status_code == 429:
                        retry_after = int(resp.headers.get("Retry-After", 5))
                        logger.warning("429 rate-limited, sleeping %ds: %s", retry_after, url)
                        await asyncio.sleep(retry_after)
                        continue
                    logger.warning(
                        "HTTP %d (attempt %d/%d): %s",
                        resp.status_code, attempt, self._max_retries, url,
                    )
                except httpx.HTTPError as exc:
                    logger.warning(
                        "Request error (attempt %d/%d): %s – %s",
                        attempt, self._max_retries, url, exc,
                    )

            # exponential back-off between retries
            if attempt < self._max_retries:
                await asyncio.sleep(2 ** attempt)

        logger.error("Giving up after %d attempts: %s", self._max_retries, url)
        return None

    async def fetch_many(self, urls: list[str], *, use_cache: bool = True) -> dict[str, Optional[str]]:
        """Fetch multiple URLs concurrently. Returns {url: html_or_None}."""
        tasks = {url: asyncio.create_task(self.fetch(url, use_cache=use_cache)) for url in urls}
        results: dict[str, Optional[str]] = {}
        for url, task in tasks.items():
            results[url] = await task
        return results
