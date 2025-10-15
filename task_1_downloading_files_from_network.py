"""
Task 1: Download multiple files concurrently using threads.

Usage:
	python task_1_downloading_files_from_network.py [url1] [url2] ...

If no URLs are provided, the script will download a few example small files.

This script uses requests and threading. Install requests if missing:
	pip install requests
"""

from __future__ import annotations

import os
import sys
import threading
from queue import Queue
from typing import List

try:
    import requests
except Exception as exc:  # pragma: no cover - runtime dependency
    print("The 'requests' library is required. Install it with: pip install requests")
    raise


def download_file(url: str, dest_folder: str, session: requests.Session | None = None) -> str:
    """Download a single file and save it to dest_folder.

    Parameters:
        url: The file URL to download.
        dest_folder: Local directory to save the downloaded file.
        session: Optional requests.Session to reuse connections.

    Returns:
        The filesystem path of the saved file.

    Raises:
        requests.HTTPError or other exceptions from requests on failure.
    """
    if session is None:
        session = requests.Session()

    local_filename = url.split("/")[-1] or "download"
    # ensure unique filename
    dest_path = os.path.join(dest_folder, local_filename)
    base, ext = os.path.splitext(dest_path)
    counter = 1
    while os.path.exists(dest_path):
        dest_path = f"{base}_{counter}{ext}"
        counter += 1

    with session.get(url, stream=True, timeout=30) as r:
        r.raise_for_status()
        with open(dest_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

    return dest_path


def worker(q: Queue, dest_folder: str, results: list, lock: threading.Lock, session: requests.Session):
    """Worker loop run by each thread pulling URLs from the queue.

    Parameters:
        q: Queue that yields tuples (url, idx) or None to signal exit.
        dest_folder: Destination directory to save downloads.
        results: Shared list to append results tuples (url, path, error).
        lock: Threading lock to synchronize access to results.
        session: requests.Session to use for downloads.
    """

    while True:
        item = q.get()
        if item is None:
            q.task_done()
            break

        url, idx = item
        try:
            path = download_file(url, dest_folder, session=session)
            with lock:
                results.append((url, path, None))
            print(f"[OK]   {url} -> {path}")
        except Exception as e:
            with lock:
                results.append((url, None, e))
            print(f"[FAIL] {url} -> {e}")
        finally:
            q.task_done()


def download_many(urls: List[str], dest_folder: str = "downloads", max_workers: int = 4) -> List[tuple]:
    """Download multiple URLs concurrently using a pool of threads.

    Parameters:
        urls: List of URLs to download.
        dest_folder: Destination directory for downloads.
        max_workers: Number of worker threads to use.

    Returns:
        A list of tuples (url, saved_path or None, exception or None).
    """

    os.makedirs(dest_folder, exist_ok=True)

    q: Queue = Queue()
    results: List[tuple] = []
    lock = threading.Lock()

    session = requests.Session()
    # set a user-agent to be polite
    session.headers.update({"User-Agent": "threaded-downloader/1.0"})

    threads = []
    for _ in range(max_workers):
        t = threading.Thread(target=worker, args=(
            q, dest_folder, results, lock, session), daemon=True)
        t.start()
        threads.append(t)

    for idx, url in enumerate(urls):
        q.put((url, idx))

    # signal workers to exit
    for _ in threads:
        q.put(None)

    q.join()

    # threads are daemonic; they will exit with the program
    return results


def main(argv: List[str] | None = None):
    argv = list(argv or sys.argv[1:])

    if not argv:
        # small example files (tiny images / text from gist/raw)
        argv = [
            "https://www.example.com/",
            "https://upload.wikimedia.org/wikipedia/commons/4/47/PNG_transparency_demonstration_1.png",
            "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
        ]
        print("No URLs provided. Using example URLs:")
        for u in argv:
            print(" - ", u)

    dest = "downloads"
    max_workers = min(8, max(1, len(argv)))
    print(
        f"Starting download of {len(argv)} files using {max_workers} threads...")

    results = download_many(argv, dest_folder=dest, max_workers=max_workers)

    success = [r for r in results if r[1] is not None]
    failed = [r for r in results if r[2] is not None]

    print("\nSummary:")
    print(f"  Successful: {len(success)}")
    print(f"  Failed:     {len(failed)}")

    if failed:
        print("\nFailures:")
        for url, _, err in failed:
            print(f" - {url}: {err}")


if __name__ == "__main__":
    main()
