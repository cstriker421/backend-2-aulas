# /// script
# dependencies = ["fastapi", "uvicorn[standard]", "aiohttp"]
# ///
"""
Challenge: Asynchronous web scraper with aiohttp + asyncio.gather in FastAPI.

Fetches HTML from multiple URLs concurrently.  For each URL the scraper
records the HTTP status, response size, elapsed time, and the page <title>.

Run:
    uv run challenge/main.py
Then open:
    http://localhost:8001/docs
"""

import asyncio
import re
import time
from typing import Annotated

import aiohttp
import uvicorn
from fastapi import FastAPI, Query
from pydantic import BaseModel, HttpUrl

# Constants
DEFAULT_URLS: list[str] = [
    "https://httpbin.org/html",
    "https://httpbin.org/json",
    "https://httpbin.org/uuid",
    "https://example.com",
]

REQUEST_TIMEOUT = aiohttp.ClientTimeout(total=10)  # seconds per request

# Pydantic response models
class ScrapeResult(BaseModel):
    url: str
    status: int | None = None
    size_bytes: int | None = None
    elapsed_s: float | None = None
    title: str | None = None
    error: str | None = None

class ScrapeResponse(BaseModel):
    total_elapsed_s: float
    results: list[ScrapeResult]


# Core scraping logic
_TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)

def _extract_title(html: str) -> str | None:
    """Return the text inside the first <title> tag, or None."""
    match = _TITLE_RE.search(html)
    return match.group(1).strip() if match else None

async def fetch_url(session: aiohttp.ClientSession, url: str) -> ScrapeResult:
    """
    Fetch a single URL and return a structured ScrapeResult.

    Errors (timeouts, DNS failures, non-200 codes, …) are captured in the
    `error` field rather than raising, so a single bad URL never aborts the
    whole gather batch.
    """
    start = time.perf_counter()
    try:
        async with session.get(url, allow_redirects=True) as response:
            body = await response.text(errors="replace")
            elapsed = round(time.perf_counter() - start, 3)
            return ScrapeResult(
                url=url,
                status=response.status,
                size_bytes=len(body.encode()),
                elapsed_s=elapsed,
                title=_extract_title(body),
            )
    except aiohttp.ClientError as exc:
        elapsed = round(time.perf_counter() - start, 3)
        return ScrapeResult(url=url, elapsed_s=elapsed, error=str(exc))
    except asyncio.TimeoutError:
        elapsed = round(time.perf_counter() - start, 3)
        return ScrapeResult(url=url, elapsed_s=elapsed, error="request timed out")

async def scrape_all(urls: list[str]) -> ScrapeResponse:
    """
    Scrape every URL in *urls* concurrently using a shared aiohttp session
    and asyncio.gather, then return the aggregated ScrapeResponse.
    """
    start = time.perf_counter()

    # A single ClientSession reuses the underlying TCP connection pool.
    async with aiohttp.ClientSession(timeout=REQUEST_TIMEOUT) as session:
        results: list[ScrapeResult] = await asyncio.gather(
            *[fetch_url(session, url) for url in urls]
        )

    return ScrapeResponse(
        total_elapsed_s=round(time.perf_counter() - start, 3),
        results=list(results),
    )


# FastAPI app
app = FastAPI(
    title="Async Web Scraper – Challenge",
    description="Fetch HTML from multiple URLs concurrently with aiohttp + asyncio.gather",
    version="1.0.0",
)

@app.get(
    "/scrape",
    response_model=ScrapeResponse,
    summary="Scrape one or more URLs concurrently",
)
async def scrape(
    urls: Annotated[
        list[str],
        Query(
            description="URLs to scrape (repeat the parameter for multiple). "
            "Falls back to a built-in demo list when omitted.",
        ),
    ] = [],
):
    """
    Pass one or more `urls` query parameters to scrape them concurrently.

    **Example:**
    ```
    GET /scrape?urls=https://example.com&urls=https://httpbin.org/html
    ```

    When no URLs are supplied the endpoint uses a built-in demo set so you
    can try it straight from `/docs` without any parameters.
    """
    targets = urls if urls else DEFAULT_URLS
    return await scrape_all(targets)

@app.get("/", include_in_schema=False)
async def root():
    return {
        "hint": "Visit /docs and call GET /scrape to try the async scraper.",
        "default_urls": DEFAULT_URLS,
    }

# Entry-point (uv run challenge/main.py)
if __name__ == "__main__":
    uvicorn.run("__main__:app", host="0.0.0.0", port=8001, reload=False)