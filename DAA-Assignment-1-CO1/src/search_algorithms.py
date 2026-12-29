"""Search strategies for a student registration-number directory.

The functions return the matching record (or None). Registration numbers
are represented as strings so leading zeroes are preserved.
"""

from typing import Dict, List, Optional, Sequence, Tuple

Record = Tuple[str, str]


def linear_search(records: Sequence[Record], target: str) -> Optional[Record]:
    """Iterative scan; O(n) worst-case time and O(1) extra space."""
    for record in records:
        if record[0] == target:
            return record
    return None


def recursive_binary_search(
    sorted_records: Sequence[Record],
    target: str,
    low: int = 0,
    high: Optional[int] = None,
) -> Optional[Record]:
    """Recursive binary search. Input must be sorted by registration number."""
    if high is None:
        high = len(sorted_records) - 1
    if low > high:
        return None

    middle = (low + high) // 2
    key = sorted_records[middle][0]

    if key == target:
        return sorted_records[middle]
    if target < key:
        return recursive_binary_search(sorted_records, target, low, middle - 1)
    return recursive_binary_search(sorted_records, target, middle + 1, high)


def build_hash_index(records: Sequence[Record]) -> Dict[str, Record]:
    """Preprocess records into a dictionary keyed by registration number."""
    return {registration: record for registration, record in records}


def hash_search(index: Dict[str, Record], target: str) -> Optional[Record]:
    """Dictionary lookup; average O(1), worst-case O(n) in collision-heavy cases."""
    return index.get(target)
