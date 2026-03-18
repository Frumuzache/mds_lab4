from hypothesis import given
from hypothesis import strategies as st

from merge_sorted import merge_sorted


def test_basic_merge():
    assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]


def test_with_empty_inputs():
    assert merge_sorted([], []) == []
    assert merge_sorted([1, 2], []) == [1, 2]
    assert merge_sorted([], [1, 2]) == [1, 2]


def test_duplicates_preserved():
    assert merge_sorted([1, 2, 2], [2, 3]) == [1, 2, 2, 2, 3]


sorted_lists = st.lists(st.integers()).map(sorted)


@given(sorted_lists, sorted_lists)
def test_sorted_output(a, b):
    result = merge_sorted(a, b)
    assert result == sorted(result)


@given(sorted_lists, sorted_lists)
def test_length(a, b):
    result = merge_sorted(a, b)
    assert len(result) == len(a) + len(b)


@given(sorted_lists, sorted_lists)
def test_permutation(a, b):
    result = merge_sorted(a, b)
    assert sorted(result) == sorted(a + b)
