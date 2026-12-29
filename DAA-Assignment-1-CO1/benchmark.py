"""Reproducible benchmark for the CO1 search assignment.

Run: python benchmark.py
Creates results/benchmark_results.csv and results/search_performance.png.
Timings are machine-dependent; do not treat them as universal constants.
"""

import csv
import os
import random
import time
from typing import Callable, Dict, List, Tuple

from src.search_algorithms import (
    build_hash_index,
    hash_search,
    linear_search,
    recursive_binary_search,
)

Record = Tuple[str, str]
SIZES = [1_000, 10_000, 100_000, 1_000_000]
REPEATS = 100
SEED = 42


def make_records(n: int) -> List[Record]:
    # Fixed-width identifiers preserve lexicographic numeric order.
    return [(f"REG{i:07d}", f"Student {i}") for i in range(n)]


def timed_queries(search: Callable[[str], object], targets: List[str]) -> float:
    start = time.perf_counter()
    for target in targets:
        search(target)
    return time.perf_counter() - start


def main() -> None:
    random.seed(SEED)
    os.makedirs("results", exist_ok=True)
    rows: List[Dict[str, object]] = []

    for n in SIZES:
        records = make_records(n)
        shuffled = records[:]
        random.shuffle(shuffled)

        # Use a mix of present and absent targets; all algorithms receive
        # equivalent targets. A small fixed batch keeps runtime practical.
        targets = [f"REG{i:07d}" for i in
                   (random.randrange(n) for _ in range(REPEATS // 2))]
        targets += [f"MISSING{i:07d}" for i in range(REPEATS // 2)]

        # Linear search on unsorted input.
        linear_time = timed_queries(
            lambda key: linear_search(shuffled, key), targets
        )
        linear_checks = sum(
            next((i + 1 for i, rec in enumerate(shuffled) if rec[0] == key),
                 n)
            for key in targets
        )

        # Binary search: preprocessing and query time are measured separately.
        t0 = time.perf_counter()
        sorted_records = sorted(records, key=lambda item: item[0])
        binary_preprocess = time.perf_counter() - t0
        binary_time = timed_queries(
            lambda key: recursive_binary_search(sorted_records, key), targets
        )

        # Hash index: preprocessing and query time are measured separately.
        t0 = time.perf_counter()
        index = build_hash_index(records)
        hash_preprocess = time.perf_counter() - t0
        hash_time = timed_queries(lambda key: hash_search(index, key), targets)

        # Correctness checks on one existing and one absent key.
        assert linear_search(shuffled, records[-1][0]) == records[-1]
        assert recursive_binary_search(sorted_records, records[-1][0]) == records[-1]
        assert hash_search(index, records[-1][0]) == records[-1]
        assert linear_search(shuffled, "NOT-FOUND") is None
        assert recursive_binary_search(sorted_records, "NOT-FOUND") is None
        assert hash_search(index, "NOT-FOUND") is None

        rows.extend([
            {"n": n, "algorithm": "Iterative Linear Search",
             "preprocessing_seconds": 0.0, "query_batch": REPEATS,
             "query_seconds": linear_time, "comparisons_or_probes": linear_checks},
            {"n": n, "algorithm": "Recursive Binary Search",
             "preprocessing_seconds": binary_preprocess, "query_batch": REPEATS,
             "query_seconds": binary_time, "comparisons_or_probes": "not instrumented"},
            {"n": n, "algorithm": "Hash Table Search",
             "preprocessing_seconds": hash_preprocess, "query_batch": REPEATS,
             "query_seconds": hash_time, "comparisons_or_probes": "not instrumented"},
        ])
        print(f"Completed n={n}")

    csv_path = os.path.join("results", "benchmark_results.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    try:
        import matplotlib.pyplot as plt
        algorithms = ["Iterative Linear Search", "Recursive Binary Search",
                      "Hash Table Search"]
        for algorithm in algorithms:
            subset = [r for r in rows if r["algorithm"] == algorithm]
            plt.plot([r["n"] for r in subset],
                     [r["query_seconds"] for r in subset],
                     marker="o", label=algorithm)
        plt.xscale("log")
        plt.yscale("log")
        plt.xlabel("Number of records (n)")
        plt.ylabel(f"Time for {REPEATS} queries (seconds)")
        plt.title("Search performance by dataset size")
        plt.grid(True, which="both", linestyle=":")
        plt.legend()
        plt.tight_layout()
        plt.savefig(os.path.join("results", "search_performance.png"), dpi=200)
        plt.close()
    except ImportError:
        print("Matplotlib not installed; CSV saved, graph skipped.")

    print(f"Saved results to {csv_path}")


if __name__ == "__main__":
    main()
