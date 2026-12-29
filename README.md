# fenwick-tree-prefix-sums

A Fenwick tree (binary indexed tree) for prefix sums with point updates. Each cell `i` covers the range
`(i - lowbit(i), i]`, so a prefix sum walks down by removing the lowest set bit and an update walks up by
adding it. Both are O(log n), iterative, and use one array of the same size as the input, which is why a
loop that mixes updates with prefix sums usually wants this over a segment tree.

## Layout

```
fenwick/tree.py        Fenwick: build, add, set, prefix, range_sum, total, lower_bound
tests/test_tree.py     naive agreement, updates, ranges, lower_bound, empty tree, index errors
demo.py                a small worked example and a timing comparison against list plus sum()
```

## Run it

```
python3 -m pytest -q
python3 demo.py
```

## Real output

```
20 values, prefix sums
  values      [50, 98, 54, 6, 34, 66, 63, 52]...
  prefixes    [50, 148, 202, 208, 242, 308, 371, 423]
  naive       [50, 148, 202, 208, 242, 308, 371, 423]

after adding 1000 at index 3: value 1006.0, prefix 5 = 1308.0, total 2001.0
range 2..6 = 1223.0

lower_bound: first index whose prefix reaches a target
  target   1 -> index 0
  target   5 -> index 0
  target   9 -> index 2
  target  17 -> index 3
  target  28 -> index None

200000 values
  build the tree                 0.203 s
  Fenwick, 50000 add+prefix pairs   0.120 s  (2.4 us per pair)
  list and sum(), 200 pairs      0.069 s  (344.8 us per pair)
  per pair the Fenwick tree is 144x faster
```

Tests:

```
.......                                                                  [100%]
7 passed in 0.01s
```

## What the numbers say

- Prefix sums and range sums agree with a naive scan on 300 random operations, including negative deltas.
- On 200000 values, an add followed by a prefix query costs 2.4 microseconds with the tree and 344.8
  microseconds with `sum(values[:index + 1])`: about 144x per pair. The tree's cost is logarithmic, the
  list's is linear, and the gap grows with the array.
- `lower_bound` finds the crossing index in O(log n) on non-negative weights: with `[5, 3, 8, 2, 9]` a
  target of 9 lands on index 2 and a target of 28 (the total) on index 4.
- Building the tree for 200000 values takes 0.2 s, because the constructor calls `add` once per element
  rather than building in place with the O(n) trick.

## Limits

- `lower_bound` assumes non-negative values; with negative deltas the prefix sums are not monotone and the
  search is meaningless.
- The constructor is O(n log n), not the O(n) in-place build that walks `i + lowbit(i)`. For a few hundred
  thousand values it does not matter; for tens of millions it would.
- One dimension only. A 2-D Fenwick tree for rectangle sums is a different implementation.
- Values are floats, so exact integer arithmetic above 2**53 loses precision like any double.
- One bug worth naming: the constructor iterated over the internal zero-filled list instead of the values
  it was given, so every tree was empty and every prefix sum was 0. Four tests failed at once, which is
  what a naive-agreement test is for.
