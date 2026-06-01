import concurrent.futures
import urllib.request
import os
import time

URLS = [
    ("https://www.python.org/static/img/python-logo.png", "python_logo.png"),
    ("https://httpbin.org/image/jpeg", "sample_image.jpg"),
    ("https://httpbin.org/image/png", "sample_png.png"),
    (
        "https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png",
        "google_logo.png",
    ),
]

DOWNLOAD_DIR = "downloads"
MAX_WORKERS = 4  # Caps the thread pool size


def download_file(url: str, filename: str) -> dict:
    """Download a single file. Returns a result dict (no printing inside)."""
    dest = os.path.join(DOWNLOAD_DIR, filename)
    start = time.perf_counter()
    try:
        urllib.request.urlretrieve(url, dest)
        return {"filename": filename, "elapsed": time.perf_counter() - start, "error": None}
    except Exception as exc:
        return {"filename": filename, "elapsed": time.perf_counter() - start, "error": str(exc)}


def main() -> None:
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    print(f"Downloading {len(URLS)} files with ThreadPoolExecutor (max_workers={MAX_WORKERS})...\n")
    overall_start = time.perf_counter()

    # submit() fires each task immediately; as_completed() yields futures as they finish
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_name = {
            executor.submit(download_file, url, fname): fname
            for url, fname in URLS
        }

        for future in concurrent.futures.as_completed(future_to_name):
            result = future.result()
            if result["error"]:
                print(f"  [ERR] {result['filename']}: {result['error']}")
            else:
                print(f"  [OK]  {result['filename']}  ({result['elapsed']:.2f}s)")

    overall = time.perf_counter() - overall_start
    print(f"\nAll downloads finished in {overall:.2f}s  →  saved to '{DOWNLOAD_DIR}/'")


if __name__ == "__main__":
    main()