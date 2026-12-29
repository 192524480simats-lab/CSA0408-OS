# Design and Analysis of Algorithms — Assignment 1 (CO1)

**Title:** Design, Analyse and Validate an Efficient Search Strategy for a Large-Scale Student Record System

This folder contains the report draft, Python implementations and a reproducible benchmark for the 12 tasks in the assignment brief.

## Algorithms
1. Iterative Linear Search — no preprocessing; O(n) search.
2. Recursive Binary Search — sort records once; O(log n) search after preprocessing.
3. Hash Table Search — build a registration-number index once; average O(1) lookup.

## Folder structure
- `REPORT.md` — assignment write-up organized by Tasks 1–12.
- `src/search_algorithms.py` — the three search implementations.
- `benchmark.py` — generates datasets of 1,000, 10,000, 100,000 and 1,000,000 records, tests correctness, records timings/comparisons and creates CSV/PNG outputs.
- `requirements.txt` — plotting dependency.

## Run on Windows (PowerShell)
```powershell
py -m pip install -r requirements.txt
py benchmark.py
```

If pip is unavailable, try `python -m pip install -r requirements.txt`.

The benchmark creates a `results` folder containing `benchmark_results.csv` and `search_performance.png`. Run it on your own computer and use those measured values in Task 9 and Task 10. Runtime values depend on hardware and should not be copied from another computer.

## Important experiment notes
- Linear search uses the unsorted records.
- Binary search includes sorting as a preprocessing step; the benchmark reports preprocessing time separately from repeated lookup time.
- Hash search includes index construction as preprocessing and reports repeated lookup time separately.
- All methods are tested against equivalent registration numbers and correctness is checked.
- The benchmark uses deterministic synthetic registration numbers, not real student personal data.

See [REPORT.md](REPORT.md) for the complete task-wise discussion and places to insert your measured results.
