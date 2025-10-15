"""
Task 7: Parallel factorial computation.

Splits the range 1..N into chunks, computes partial products in parallel, then multiplies
partial results to get N!. Use processes for heavy CPU work.
"""

from __future__ import annotations

import argparse
import math
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from functools import reduce
from operator import mul
from typing import Tuple, List


def partial_product(range_tuple: Tuple[int, int]) -> int:
    """Compute the product of integers in the inclusive range [a, b].

    Parameters:
        range_tuple: Tuple (a, b) representing integer range.

    Returns:
        Integer product of values from a to b. Returns 1 if a > b.
    """

    a, b = range_tuple
    # product of integers from a to b inclusive
    if a > b:
        return 1
    prod = 1
    for i in range(a, b + 1):
        prod *= i
    return prod


def chunk_ranges(n: int, chunks: int) -> List[Tuple[int, int]]:
    """Split 1..n into `chunks` contiguous ranges.

    Parameters:
        n: Upper bound of factorial (compute 1..n).
        chunks: Number of desired ranges.

    Returns:
        List of tuples (start, end) for each chunk.
    """

    if n <= 0:
        return []
    size = n // chunks
    ranges = []
    start = 1
    for i in range(chunks):
        end = start + size - 1
        # distribute remainder to last chunk
        if i == chunks - 1:
            end = n
        ranges.append((start, min(end, n)))
        start = end + 1
    return ranges


def compute_factorial(n: int, chunks: int = 4, mode: str = "process") -> int:
    """Compute n! by distributing work across workers.

    Parameters:
        n: Integer to compute factorial of (n >= 0).
        chunks: Number of chunks/workers.
        mode: 'process' or 'thread' to choose executor type.

    Returns:
        Integer value of n! computed by multiplying partial products.
    """

    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return 1

    ranges = chunk_ranges(n, chunks)

    Executor = ProcessPoolExecutor if mode == "process" else ThreadPoolExecutor
    partials = []
    with Executor(max_workers=chunks) as ex:
        futures = [ex.submit(partial_product, r) for r in ranges]
        for fut in as_completed(futures):
            partials.append(fut.result())

    # multiply partials
    return reduce(mul, partials, 1)


def main(argv=None):
    p = argparse.ArgumentParser(description="Parallel factorial (task 7)")
    p.add_argument("--n", type=int, required=True, help="Compute n!")
    p.add_argument("--chunks", type=int, default=4,
                   help="Number of chunks/workers")
    p.add_argument("--mode", choices=["process", "thread"], default="process")
    args = p.parse_args(argv)

    print(
        f"Computing {args.n}! using {args.chunks} chunks (mode={args.mode})...")
    result = compute_factorial(args.n, chunks=args.chunks, mode=args.mode)
    print(
        f"Result has {result.bit_length()} bits and {len(str(result))} decimal digits.")

    # verify for modest n
    if args.n <= 1000:
        expected = math.factorial(args.n)
        print("Verification:", "OK" if expected == result else "MISMATCH")

    return 0


if __name__ == "__main__":
    main()
