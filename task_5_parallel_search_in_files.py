"""
Task 5: Parallel search for text in multiple files.

Usage:
  python task_5_parallel_search_in_files.py --pattern "needle" --folder search_files --mode thread --workers 4

This script searches each file independently in parallel using threads or processes
and prints matches with filename and line number.
"""

from __future__ import annotations

import argparse
import os
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from typing import List, Tuple


def search_in_file(path: str, pattern: str) -> List[Tuple[int, str]]:
    """Search for a text pattern in a single file.

    Parameters:
        path: Path to the file to search.
        pattern: Substring to search for in each line.

    Returns:
        List of tuples (line_number, line_text) for each matching line.
    """

    matches = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for i, line in enumerate(f, start=1):
            if pattern in line:
                matches.append((i, line.rstrip("\n")))
    return matches


def find_files(folder: str) -> List[str]:
    """Return a sorted list of file paths inside a folder.

    Parameters:
        folder: Directory to scan for files.

    Returns:
        Sorted list of file paths. Empty list if folder doesn't exist.
    """

    if not os.path.isdir(folder):
        return []
    files = [os.path.join(folder, f) for f in os.listdir(
        folder) if os.path.isfile(os.path.join(folder, f))]
    return sorted(files)


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Parallel search in files (task 5)")
    p.add_argument("--pattern", required=True,
                   help="Text pattern to search for")
    p.add_argument("--folder", default="search_files",
                   help="Folder with files to search")
    p.add_argument("--mode", choices=["thread", "process"], default="thread")
    p.add_argument("--workers", type=int, default=4)
    args = p.parse_args(argv)

    files = find_files(args.folder)
    if not files:
        print("No files found in", args.folder)
        return 1

    Executor = ProcessPoolExecutor if args.mode == "process" else ThreadPoolExecutor
    results = {}

    with Executor(max_workers=args.workers) as ex:
        future_to_file = {
            ex.submit(search_in_file, f, args.pattern): f for f in files}
        for fut in as_completed(future_to_file):
            f = future_to_file[fut]
            try:
                matches = fut.result()
            except Exception as e:
                print(f"Error searching {f}: {e}")
                matches = []
            results[f] = matches

    # Print results
    total_matches = 0
    for f, matches in results.items():
        if matches:
            print(f"\nMatches in {f}:")
            for ln, text in matches:
                print(f"  {ln}: {text}")
            total_matches += len(matches)
    print(f"\nTotal matches: {total_matches}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
