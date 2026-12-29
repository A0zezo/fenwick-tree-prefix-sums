import random

import pytest

from fenwick import Fenwick


def test_prefix_sums_match_a_naive_scan():
    values = [3, 1, 4, 1, 5, 9, 2, 6]
    tree = Fenwick(values)
    for index in range(len(values)):
        assert tree.prefix(index) == sum(values[: index + 1])
    assert tree.total == sum(values)


def test_updates_keep_the_sums_right():
    tree = Fenwick([1, 2, 3, 4])
    tree.add(2, 10)
    assert tree[2] == 13
    assert tree.prefix(3) == 20
    tree[0] = 5
    assert tree.prefix(0) == 5
    assert tree.total == 24


def test_range_sums():
    tree = Fenwick([2, 4, 6, 8, 10])
    assert tree.range_sum(0, 4) == 30
    assert tree.range_sum(1, 3) == 18
    assert tree.range_sum(2, 2) == 6
    with pytest.raises(ValueError):
        tree.range_sum(3, 1)


def test_random_operations_agree_with_a_list():
    rng = random.Random(0)
    values = [0] * 32
    tree = Fenwick(values)
    for _ in range(300):
        index = rng.randrange(len(values))
        delta = rng.randrange(-5, 10)
        values[index] += delta
        tree.add(index, delta)
        assert tree.prefix(index) == sum(values[: index + 1])
        right = rng.randrange(index, len(values))
        assert tree.range_sum(index, right) == sum(values[index: right + 1])


def test_lower_bound_finds_the_crossing_index():
    tree = Fenwick([1, 1, 1, 1, 1])
    assert tree.lower_bound(1) == 0
    assert tree.lower_bound(3) == 2
    assert tree.lower_bound(5) == 4
    assert tree.lower_bound(6) is None
    assert Fenwick([]).lower_bound(1) is None


def test_empty_tree():
    tree = Fenwick([])
    assert len(tree) == 0
    assert tree.total == 0
    with pytest.raises(IndexError):
        tree.prefix(0)


def test_index_errors():
    tree = Fenwick([1, 2, 3])
    with pytest.raises(IndexError):
        tree.prefix(3)
    with pytest.raises(IndexError):
        tree.add(-1, 1)
    with pytest.raises(TypeError):
        tree.prefix(1.5)
