# Design and Analysis of Algorithms — Assignment 1 (CO1)

## Design, Analyse and Validate an Efficient Search Strategy for a Large-Scale Student Record System

**Course:** Design and Analysis of Algorithms  
**Course Outcome:** CO1 — Algorithm fundamentals, efficiency analysis, asymptotic analysis, mathematical analysis, recurrence analysis and Master Theorem.

> **Submission note:** Replace the student/institution details on your title page if required. Run `benchmark.py` on your computer and insert the actual values and generated graph in Tasks 9 and 10. No hardware-dependent experimental timings are fabricated in this report.

---

## Introduction

A university stores student records using unique Registration Numbers. Staff members need to determine whether a registration number exists and retrieve its corresponding record. Since the database can grow from 1,000 to more than 1,000,000 records, the search method should be evaluated for correctness, execution time, preprocessing cost, memory use and scalability.

This report compares three different strategies: iterative linear search, recursive binary search and hash-table search. The approaches differ in how they locate a key and in whether they require preprocessing.

## Task 1 — Design the Algorithm (5 Marks)

### 1.1 Iterative Linear Search

**Strategy:** Sequential search without preprocessing. The algorithm examines records from the beginning until the target registration number is found or the list ends. It is suitable as a simple baseline and works even when records are unsorted.

**Pseudocode**
```text
LINEAR-SEARCH(A, target)
    for i = 0 to length(A) - 1
        if A[i].registration == target
            return A[i]
    return NOT_FOUND
```

**Preprocessing:** None. New records can be appended without sorting or rebuilding an index.

**Justification:** It provides a straightforward baseline and is useful for small or rarely searched collections. Its disadvantage is that a large number of records may need to be inspected for each request.

### 1.2 Recursive Binary Search

**Strategy:** Divide-and-conquer search on records sorted by registration number. Compare the target with the middle key. If they differ, recursively search only the left or right half.

**Pseudocode**
```text
BINARY-SEARCH(A, target, low, high)
    if low > high
        return NOT_FOUND
    mid = floor((low + high) / 2)
    if A[mid].registration == target
        return A[mid]
    if target < A[mid].registration
        return BINARY-SEARCH(A, target, low, mid - 1)
    return BINARY-SEARCH(A, target, mid + 1, high)
```

**Preprocessing:** Sort the records by registration number. Sorting takes O(n log n) time with a comparison-based efficient sort. If records change, the sorted representation must be updated or rebuilt.

**Justification:** It reduces the search interval by half at each recursive call and provides logarithmic lookup time. The recursive form directly supports recurrence analysis.

### 1.3 Hash Table Search

**Strategy:** Transform the records into a hash table (Python dictionary) whose key is the registration number and whose value is the student record. A lookup computes the key's bucket/index and retrieves the record.

**Pseudocode**
```text
BUILD-HASH-INDEX(A)
    create empty hash table H
    for each record r in A
        H[r.registration] = r
    return H

HASH-SEARCH(H, target)
    if target is a key in H
        return H[target]
    return NOT_FOUND
```

**Preprocessing:** Build the hash index once from the records. Building the index takes expected O(n) time and O(n) additional space. Collision handling is managed by the dictionary implementation.

**Justification:** Hashing is meaningfully different from sequential scanning and divide-and-conquer. It is especially useful when many lookups are performed between relatively infrequent updates.

---

## Task 2 — Identify the Basic Operation (2 Marks)

| Algorithm | Basic operation | Location and reason |
|---|---|---|
| Linear search | Compare a record's registration number with the target | Executed once per examined record; the count grows with the number of records inspected. |
| Binary search | Compare the target with the middle registration number | Executed once per recursive level; each comparison discards approximately half the remaining records. |
| Hash search | Hash/key lookup and key equality check(s) | The key is mapped to a bucket and checked; expected probes are constant under a well-distributed hash function and controlled load factor. |

The selected operations dominate the work that changes with input size. Hash-table lookup may perform multiple equality checks when collisions occur, so O(1) is an average/expected bound, not a guaranteed worst-case bound.

## Task 3 — Derive the Time-Complexity Function Mathematically (6 Marks)

Let n be the number of records.

### 3.1 Linear search

If the target is at position k (using one-based positions), k comparisons are performed. If the target is absent, n comparisons are performed.

[
C_L(n)=n quad 	ext{(worst case)}
]

For a successful search where each position is equally likely:

[
E[C_L(n)]=rac{1+2+cdots+n}{n}
=rac{n(n+1)}{2n}=rac{n+1}{2}
]

Thus, search time is Θ(n) on average and in the worst case. Best case is one comparison, Θ(1). There is no preprocessing cost.

### 3.2 Recursive binary search

At each level, one middle-key comparison is performed and the remaining subproblem has at most half the elements. For n greater than 1:

[
T_B(n)=T_B(lfloor n/2floor)+c,qquad T_B(1)=c_0
]

After j divisions, the remaining size is approximately n/2^j. Stop when n/2^j ≤ 1, giving j ≥ log₂n. Therefore the number of levels and comparisons is proportional to log₂n:

[
T_B(n)=Theta(log n)
]

Preprocessing by sorting costs Θ(n log n). If sorting is done once and q searches follow, total cost is:

[
T_{	ext{total}}(n,q)=Theta(nlog n)+Theta(qlog n)
]

If the records are already sorted and maintained in sorted order, the sorting cost need not be paid for every search.

### 3.3 Hash-table search

Building the index inserts n records. With a suitable hash function and controlled load factor, expected insertion work is constant per record:

[
T_{	ext{build}}(n)=sum_{i=1}^{n}Theta(1)=Theta(n)
]

Expected lookup time is Θ(1). Therefore for q lookups after construction:

[
E[T_{	ext{total}}(n,q)]=Theta(n)+Theta(q)
]

In a pathological collision case, a lookup can degrade to Θ(n), so the worst-case total may be Θ(n+qn). The hash table also requires Θ(n) extra memory.

### 3.4 Preprocessing comparison

| Approach | Preprocessing | Search cost | Extra storage |
|---|---:|---:|---:|
| Linear | Θ(1) | Θ(n) worst | Θ(1) |
| Recursive binary | Θ(n log n) sorting | Θ(log n) | Depends on sort; recursive stack Θ(log n) |
| Hash table | Expected Θ(n) | Expected Θ(1), worst Θ(n) | Θ(n) |

The preprocessing cost must be included when comparing the complete system rather than a single isolated lookup.

## Task 4 — Best, Average and Worst-Case Behaviour (4 Marks)

| Algorithm | Best case | Average case | Worst case |
|---|---|---|---|
| Linear | Target is first: Θ(1) | Target position is uniformly distributed: Θ(n) | Target last or absent: Θ(n) |
| Binary | Middle key matches: Θ(1) | Repeated halving: Θ(log n) | Target absent or found at deepest level: Θ(log n) |
| Hash | No collision and key found: expected Θ(1) | Well-distributed keys: expected Θ(1) | Many collisions: Θ(n) |

Linear search differs greatly according to target position because it checks records in order. Binary search has logarithmic depth because each step halves the interval. Hash search is normally independent of n for a well-distributed table, but collisions can increase the number of checks.

## Task 5 — Asymptotic Analysis (3 Marks)

- **Linear search:** O(n) worst-case upper bound, Ω(1) best-case lower bound, and Θ(n) average/worst growth.
- **Binary search:** Θ(log n) search time on sorted input. Its sorting preprocessing is Θ(n log n).
- **Hash search:** Expected Θ(1) lookup with suitable hashing and load factor; worst-case O(n) when collisions are severe. Building the table is expected Θ(n).

As n grows from 1,000 to 1,000,000, linear search may inspect one thousand times as many records in the worst case. Binary search increases its number of halving steps only from about 10 to about 20. Expected hash lookup remains approximately constant, although index construction and memory grow linearly.

## Task 6 — Formulate the Recurrence Relation (3 Marks)

The recursive algorithm selected is binary search. For an input containing n sorted records:

- Original problem size: n.
- Recursive subproblem: at most floor(n/2) records.
- Number of recursive calls: one call to either the left or right half.
- Work outside recursion: a constant number of index calculations and key comparisons, represented by c.
- Base case: an empty interval returns NOT_FOUND; an interval of one element is checked directly.

Therefore:

[
T(n)=T(lfloor n/2floor)+c,quad n>1
]

with T(0)=c₀ (and equivalently a constant-time one-element base case).

## Task 7 — Solve the Recurrence Relation (4 Marks)

Use the iteration method. It applies because each recursive call reduces the input size by approximately a factor of two and performs constant work outside the call.

[
T(n)=T(n/2)+c
]
[
=c+T(n/2)
=2c+T(n/4)
=3c+T(n/8)
]

After k expansions:

[
T(n)=kc+T(n/2^k)
]

The base case is reached when n/2^k ≤ 1. Hence k ≥ log₂n. Taking k = ceil(log₂n):

[
T(n)=clceillog_2 nceil+c_0
]

Thus T(n)=Θ(log n). The result means that doubling the number of sorted records adds only about one additional level of recursion, rather than doubling the search work.

## Task 8 — Implement and Test the Algorithms (4 Marks)

The implementations are in `src/search_algorithms.py`; the reproducible experiment is in `benchmark.py`.

The benchmark creates deterministic synthetic records at 1,000, 10,000, 100,000 and 1,000,000 records. It uses equivalent present and absent query keys for all methods and checks that each algorithm returns the expected record or NOT_FOUND.

**Test conditions**
1. Use the same generated record set for all three strategies.
2. Shuffle the linear-search input to avoid relying on sorted order.
3. Sort a copy for binary search and measure sorting separately.
4. Build the hash index and measure construction separately.
5. Test both existing and missing registration numbers.
6. Use the same batch of 100 queries for each method.
7. Record the computer and Python version when submitting measured results.

Run:

```powershell
py -m pip install -r requirements.txt
py benchmark.py
```

## Task 9 — Record Experimental Performance (3 Marks)

After running the benchmark, the file `results/benchmark_results.csv` contains dataset size, algorithm, preprocessing seconds, query batch size, query seconds and available operation counts. The graph is saved as `results/search_performance.png`.

**Insert your measured results here.** Do not fill this table with guessed timings.

| Records (n) | Linear query time (100 queries) | Binary sort time | Binary query time | Hash build time | Hash query time |
|---:|---:|---:|---:|---:|---:|
| 1,000 | Run benchmark | Run benchmark | Run benchmark | Run benchmark | Run benchmark |
| 10,000 | Run benchmark | Run benchmark | Run benchmark | Run benchmark | Run benchmark |
| 100,000 | Run benchmark | Run benchmark | Run benchmark | Run benchmark | Run benchmark |
| 1,000,000 | Run benchmark | Run benchmark | Run benchmark | Run benchmark | Run benchmark |

Attach the generated graph and retain the CSV as experimental evidence. Record the device processor, RAM, operating system and Python version alongside the results because execution time depends on the environment.

## Task 10 — Compare Theory with Experimental Behaviour (4 Marks)

The expected trend is that linear search grows approximately in proportion to n, binary search grows with log₂n after sorting, and hash lookup remains approximately constant on average after index construction. The measured graph should be examined against these expectations.

Differences between theory and measurements can occur because of CPU cache behaviour, interpreter overhead, memory allocation, hash collisions, sorting implementation, operating-system scheduling and measurement noise. For a fair interpretation, compare preprocessing separately from repeated lookup and do not claim that a one-time index build is free.

Complete this discussion after running the experiment:
- **Observed fastest lookup:** [insert result from your CSV].
- **Effect of preprocessing:** [compare sort/index construction time with query time].
- **Scaling trend:** [describe the graph using your actual measurements].
- **Theory versus experiment:** [explain whether the observed trend agrees with the expected growth rates].

## Task 11 — Recommend and Defend the Final Design (4 Marks)

For a workload with repeated searches, a hash-table index is a strong practical choice because it has expected O(1) lookup time and expected O(n) one-time construction. It uses additional O(n) memory and its worst-case lookup can be O(n), so the implementation should use a reliable hash-table implementation and monitor load/collision behaviour.

Binary search is a strong alternative when ordered traversal, range queries or predictable logarithmic lookup is also required. Its lookup is O(log n), but the records must remain sorted. Linear search is simplest but is not suitable as the main method for a very large database with frequent requests.

The final submission should connect this recommendation to the actual Task 9 measurements. If the measured build cost is small relative to the volume of searches, the hash index's preprocessing is amortized over many lookups.

## Task 12 — Day-4 Design Challenge: Re-evaluate and Adapt the Design (8 Marks)

### A. Impact Analysis (2 Marks)

The changed requirement specifies 50,000 search requests per hour on 1,000,000 student records, while new records are added only once per day. The search workload is therefore frequent and the update workload is comparatively infrequent. A method that scans a large fraction of the records for every request would repeat substantial work. Since records change only daily, it is practical to build or refresh an index after the daily update and reuse it for many searches.

### B. Evaluation of the Original Design (2 Marks)

Linear search is unsuitable as the primary strategy because its worst-case cost is Θ(1,000,000) comparisons per request. Binary search reduces each lookup to approximately log₂(1,000,000), about 20 levels, but requires sorted data. Hash-table lookup offers expected constant-time access after the index has been built. The one-time index construction is reasonable to amortize over 50,000 searches per hour, subject to memory and operational constraints.

### C. Adaptation or Redesign (2 Marks)

**Decision: Modify the design to use a persistent hash index as the primary lookup structure.**

1. Load the daily student-record snapshot.
2. Build a hash index keyed by unique registration number.
3. Serve each request through the hash index.
4. When daily records are added, update the index or rebuild it from the refreshed snapshot.
5. Keep a sorted representation if ordered reports or range queries are required.

Expected index build cost is Θ(n), expected lookup cost is Θ(1), and index storage is Θ(n). If all 50,000 hourly requests use the index, expected work per hour is Θ(50,000), after the one-time build. In contrast, linear search can require up to Θ(50,000 × 1,000,000) comparisons per hour.

### D. Evidence-Based Defence (2 Marks)

The decision follows from the workload: one million records, 50,000 searches each hour, and only daily additions. A one-time Θ(n) index construction is amortized across many requests. Expected Θ(1) lookup reduces repeated work substantially. The trade-off is extra memory and the need to keep the index synchronized with daily updates. Task 9 measurements should be cited here to confirm the observed build and query costs on the test computer.

## Conclusion

The three strategies illustrate different design trade-offs. Linear search is simple and requires no preprocessing, but scales poorly for large collections. Recursive binary search provides Θ(log n) lookup after sorting and has a recurrence that demonstrates divide-and-conquer behaviour. Hash-table search requires expected Θ(n) construction and Θ(n) additional memory, but provides expected Θ(1) lookup. For the changed university workload, a daily refreshed hash index is the most suitable primary design, provided that measured results and memory constraints support the choice.

## References

1. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein, *Introduction to Algorithms*, 4th ed. MIT Press, 2022.
2. J. Kleinberg and É. Tardos, *Algorithm Design*. Pearson, 2005.
3. Python Software Foundation, “Built-in Types — Mapping Types: dict,” Python Documentation. https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
4. Python Software Foundation, “time — Time access and conversions,” Python Documentation. https://docs.python.org/3/library/time.html
