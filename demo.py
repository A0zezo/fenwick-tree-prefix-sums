"""Prefix sums under updates: Fenwick against recomputing the sum every time."""
import random
import time

from fenwick import Fenwick

rng = random.Random(0)
values = [rng.randrange(1, 100) for _ in range(20)]
tree = Fenwick(values)
print("20 values, prefix sums")
print(f"  values      {values[:8]}...")
print(f"  prefixes    {[round(tree.prefix(i)) for i in range(8)]}")
print(f"  naive       {[sum(values[: i + 1]) for i in range(8)]}")

tree.add(3, 1000)
print()
print(f"after adding 1000 at index 3: value {tree[3]}, prefix 5 = {tree.prefix(5)}, total {tree.total}")
print(f"range 2..6 = {tree.range_sum(2, 6)}")

print()
print("lower_bound: first index whose prefix reaches a target")
weights = [5, 3, 8, 2, 9]
weighted = Fenwick(weights)
for target in (1, 5, 9, 17, 28):
    print(f"  target {target:>3} -> index {weighted.lower_bound(target)}")

size = 200_000
big = [1.0] * size
start = time.perf_counter()
big_tree = Fenwick(big)
build_seconds = time.perf_counter() - start

pairs = 50_000
start = time.perf_counter()
total = 0.0
for _ in range(pairs):
    index = rng.randrange(size)
    big_tree.add(index, 1.0)
    total += big_tree.prefix(index)
tree_seconds = time.perf_counter() - start

# the naive version is O(n) per query, so it gets far fewer pairs to stay in the same order of magnitude
naive_pairs = 200
plain = list(big)
start = time.perf_counter()
for _ in range(naive_pairs):
    index = rng.randrange(size)
    plain[index] += 1.0
    total += sum(plain[: index + 1])
list_seconds = time.perf_counter() - start

print()
print(f"{size} values")
print(f"  build the tree                 {build_seconds:.3f} s")
print(f"  Fenwick, {pairs} add+prefix pairs   {tree_seconds:.3f} s  ({tree_seconds / pairs * 1e6:.1f} us per pair)")
print(f"  list and sum(), {naive_pairs} pairs      {list_seconds:.3f} s  ({list_seconds / naive_pairs * 1e6:.1f} us per pair)")
print(f"  per pair the Fenwick tree is {list_seconds / naive_pairs / (tree_seconds / pairs):.0f}x faster")
