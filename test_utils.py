import pytest
from hypothesis import assume, given
from hypothesis import strategies as st
from utils import clamp, merge_sorted, parse_pair, unique_sorted


class TestClamp:
    def test_value_inside_range(self):
        assert clamp(5, 0, 10) == 5

    def test_value_outside_below(self):
        assert clamp(-5, 0, 10) == 0

    def test_value_outside_above(self):
        assert clamp(15, 0, 10) == 10

    def test_exactly_on_lo_boundary(self):
        assert clamp(0, 0, 10) == 0

    def test_exactly_on_hi_boundary(self):
        assert clamp(10, 0, 10) == 10

    def test_lo_equals_hi(self):
        assert clamp(5, 5, 5) == 5
        assert clamp(3, 5, 5) == 5
        assert clamp(7, 5, 5) == 5


class TestMergeSorted:
    def test_normal_case(self):
        assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]

    def test_both_empty(self):
        assert merge_sorted([], []) == []

    def test_first_empty(self):
        assert merge_sorted([], [1, 2, 3]) == [1, 2, 3]

    def test_second_empty(self):
        assert merge_sorted([1, 2, 3], []) == [1, 2, 3]

    def test_duplicates_across_lists(self):
        assert merge_sorted([1, 2, 2], [2, 3, 3]) == [1, 2, 2, 2, 3, 3]


class TestParsePair:
    def test_valid_input(self):
        assert parse_pair("1:2") == (1, 2)

    def test_negative_numbers(self):
        assert parse_pair("-5:-10") == (-5, -10)

    def test_large_numbers(self):
        assert parse_pair("1000000:2000000") == (1000000, 2000000)

    def test_no_separator(self):
        with pytest.raises(ValueError):
            parse_pair("hello")

    def test_multiple_separators(self):
        with pytest.raises(ValueError):
            parse_pair("1:2:3")

    def test_non_integer_values(self):
        with pytest.raises(ValueError):
            parse_pair("a:b")
        with pytest.raises(ValueError):
            parse_pair("1.5:2")


class TestUniqueSorted:
    def test_simple_case(self):
        assert unique_sorted([3, 1, 2, 1, 3]) == [1, 2, 3]

    def test_empty_list(self):
        assert unique_sorted([]) == []

    def test_single_element(self):
        assert unique_sorted([5]) == [5]

    def test_no_duplicates(self):
        assert unique_sorted([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_all_same(self):
        assert unique_sorted([7, 7, 7, 7]) == [7]

    def test_triple_duplicates(self):
        assert unique_sorted([1, 1, 1, 2]) == [1, 2]

    def test_many_consecutive_duplicates(self):
        assert unique_sorted([1, 1, 1, 1, 1]) == [1]

    def test_multiple_groups_of_triples(self):
        assert unique_sorted([1, 1, 1, 2, 2, 2, 3, 3, 3]) == [1, 2, 3]


@given(st.integers(), st.integers(), st.integers())
def test_clamp_in_bounds_property(x, lo, hi):
    assume(lo <= hi)
    result = clamp(x, lo, hi)
    assert lo <= result <= hi


@given(st.integers(), st.integers(), st.integers())
def test_clamp_idempotent_property(x, lo, hi):
    assume(lo <= hi)
    once = clamp(x, lo, hi)
    twice = clamp(once, lo, hi)
    assert twice == once


@given(st.integers(), st.integers(), st.integers())
def test_clamp_noop_when_in_range_property(x, lo, hi):
    assume(lo <= hi)
    assume(lo <= x <= hi)
    assert clamp(x, lo, hi) == x


sorted_lists = st.lists(st.integers()).map(sorted)


@given(sorted_lists, sorted_lists)
def test_merge_sorted_output_is_sorted_property(a, b):
    result = merge_sorted(a, b)
    assert result == sorted(result)


@given(sorted_lists, sorted_lists)
def test_merge_sorted_length_property(a, b):
    result = merge_sorted(a, b)
    assert len(result) == len(a) + len(b)


@given(sorted_lists, sorted_lists)
def test_merge_sorted_permutation_property(a, b):
    result = merge_sorted(a, b)
    assert sorted(result) == sorted(a + b)
