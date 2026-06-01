# /// script
# dependencies = ["fastapi", "uvicorn[standard]"]
# ///
"""
Exercise: Concurrent data fetching with asyncio.gather in FastAPI.

Two simulated I/O sources are awaited concurrently via asyncio.gather,
so the total latency equals the *slowest* task, not the *sum* of all tasks.

Run:
    uv run exercise/main.py
Then open:
    http://localhost:8000/docs
"""

import asyncio
import time
import uvicorn
from fastapi import FastAPI

app = FastAPI(
    title="Async Gather – Exercise",
    description="Concurrent data fetching with asyncio.gather",
    version="1.0.0",
)

# Simulated I/O sources
async def fetch_source_a() -> dict:
    """Simulate a slow database query (~2 s)."""
    await asyncio.sleep(2)
    return {"source": "A", "data": "user profile loaded", "latency_s": 2}

async def fetch_source_b() -> dict:
    """Simulate a fast external API call (~1 s)."""
    await asyncio.sleep(1)
    return {"source": "B", "data": "recent activity fetched", "latency_s": 1}

# Endpoints
@app.get(
    "/fetch-concurrent",
    summary="Fetch both sources concurrently (asyncio.gather)",
)
async def fetch_concurrent():
    """
    Both coroutines run **at the same time**.
    Total wall-clock time ≈ max(2 s, 1 s) = **~2 s**.
    """
    start = time.perf_counter()
    result_a, result_b = await asyncio.gather(fetch_source_a(), fetch_source_b())
    elapsed = round(time.perf_counter() - start, 3)

    return {
        "mode": "concurrent",
        "elapsed_s": elapsed,
        "results": [result_a, result_b],
    }

@app.get(
    "/fetch-sequential",
    summary="Fetch both sources sequentially (comparison baseline)",
)
async def fetch_sequential():
    """
    Coroutines run **one after the other**.
    Total wall-clock time ≈ 2 s + 1 s = **~3 s**.
    Compare with /fetch-concurrent to see the gain.
    """
    start = time.perf_counter()
    result_a = await fetch_source_a()
    result_b = await fetch_source_b()
    elapsed = round(time.perf_counter() - start, 3)

    return {
        "mode": "sequential",
        "elapsed_s": elapsed,
        "results": [result_a, result_b],
    }

@app.get("/", include_in_schema=False)
async def root():
    return {
        "hint": (
            "Visit /docs for the interactive API, "
            "or try /fetch-concurrent vs /fetch-sequential to see the timing difference."
        )
    }

# Entry-point (uv run exercise/main.py)
if __name__ == "__main__":
    uvicorn.run("__main__:app", host="0.0.0.0", port=8000, reload=False)