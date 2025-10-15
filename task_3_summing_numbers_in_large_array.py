"""
Task 3: Sum parts of a large array in parallel using multiprocessing.

Usage examples:
  python task_3_summing_numbers_in_large_array.py --size 1000000 --chunks 8

This script generates a large list of integers (or uses a seeded pseudo-random generator),
splits it into `chunks` parts, then uses a multiprocessing Pool to compute the sum of each
part in parallel and prints the per-chunk sums and final total.
"""

from __future__ import annotations

import argparse
import math
import multiprocessing as mp
import random
from typing import List, Sequence


def chunked(seq: Sequence[int], n_chunks: int) -> List[List[int]]:
    """Split a sequence into n_chunks roughly equal-sized lists.

    Parameters:
        seq: The input sequence of integers.
        n_chunks: Desired number of chunks (must be >=1).

    Returns:
        A list containing n_chunks lists (some may be empty if n_chunks > len(seq)).
    """

    length = len(seq)
    if n_chunks <= 0:
        raise ValueError("n_chunks must be >= 1")
    size = math.ceil(length / n_chunks)
    return [list(seq[i * size: min((i + 1) * size, length)]) for i in range(n_chunks)]


def sum_chunk(chunk: Sequence[int]) -> int:
    """Sum numbers in a chunk.

    Parameters:
        chunk: Sequence of integers.

    Returns:
        Integer sum of the elements in the chunk.
    """

    return sum(chunk)


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Parallel sum of large array (task 3)")
    p.add_argument("--size", type=int, default=1_000_000,
                   help="Total number of integers")
    p.add_argument("--chunks", type=int, default=4,
                   help="Number of chunks / worker processes")
    p.add_argument("--seed", type=int, default=42,
                   help="Random seed (optional)")
    args = p.parse_args(argv)

    random.seed(args.seed)
    data = [random.randint(0, 100) for _ in range(args.size)]

    parts = chunked(data, args.chunks)

    print(f"Data length: {len(data)}, chunks: {len(parts)}")

    with mp.Pool(processes=args.chunks) as pool:
        results = pool.map(sum_chunk, parts)

    total = sum(results)

    for i, s in enumerate(results, start=1):
        print(f"Chunk {i}: sum={s}")

    print(f"Total: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
