"""A Fenwick tree (binary indexed tree) for prefix sums with point updates.

Each cell i of the tree covers the range (i - lowbit(i), i], so a prefix sum walks down by removing the
lowest set bit and an update walks up by adding it. Both are O(log n) with no recursion and no extra
memory beyond the array, which is why a prefix-sum-heavy loop usually wants this rather than a segment
tree. Indices here are 0-based for the caller and 1-based inside.
"""
from __future__ import annotations


class Fenwick:
    def __init__(self, values=None):
        self._values = [0.0] * (len(values) if values else 0)
        self._tree = [0.0] * (len(self._values) + 1)
        for index, value in enumerate(values or []):
            self._values[index] = float(value)
            self._add(index, float(value))

    def __len__(self) -> int:
        return len(self._values)

    def __repr__(self) -> str:
        return f"Fenwick({self._values!r})"

    def _check(self, index: int) -> None:
        if not isinstance(index, int):
            raise TypeError("indices must be integers")
        if index < 0 or index >= len(self._values):
            raise IndexError(f"index {index} is outside the tree of size {len(self._values)}")

    def _add(self, index: int, delta: float) -> None:
        position = index + 1
        while position <= len(self._values):
            self._tree[position] += delta
            position += position & -position

    def add(self, index: int, delta: float) -> None:
        self._check(index)
        self._add(index, float(delta))
        self._values[index] += float(delta)

    def __setitem__(self, index: int, value: float) -> None:
        self._check(index)
        self._add(index, float(value) - self._values[index])
        self._values[index] = float(value)

    def __getitem__(self, index: int) -> float:
        self._check(index)
        return self._values[index]

    def prefix(self, index: int) -> float:
        """Sum of values[0..index] inclusive."""
        self._check(index)
        position = index + 1
        total = 0.0
        while position > 0:
            total += self._tree[position]
            position -= position & -position
        return total

    def range_sum(self, left: int, right: int) -> float:
        if right < left:
            raise ValueError("right must not be before left")
        self._check(left)
        self._check(right)
        return self.prefix(right) - (self.prefix(left - 1) if left else 0.0)

    @property
    def total(self) -> float:
        return self.prefix(len(self._values) - 1) if self._values else 0.0

    def lower_bound(self, target: float):
        """Smallest index whose prefix sum is at least target, or None. Assumes non-negative values."""
        if not self._values:
            return None
        if target <= 0:
            return 0
        position = 0
        remaining = float(target)
        step = 1
        while step * 2 <= len(self._values):
            step *= 2
        while step:
            candidate = position + step
            if candidate <= len(self._values) and self._tree[candidate] < remaining:
                position = candidate
                remaining -= self._tree[candidate]
            step //= 2
        return position if position < len(self._values) else None
