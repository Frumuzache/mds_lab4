from hypothesis import assume, given
from hypothesis import strategies as st

from clamp import clamp


def test_inside_range():
    assert clamp(5, 0, 10) == 5


def test_below_range():
    assert clamp(-1, 0, 10) == 0


def test_above_range():
    assert clamp(11, 0, 10) == 10


def test_on_boundaries():
    assert clamp(0, 0, 10) == 0
    assert clamp(10, 0, 10) == 10


def test_equal_bounds():
    assert clamp(2, 5, 5) == 5


@given(st.integers(), st.integers(), st.integers())
def test_result_in_bounds(x, lo, hi):
    assume(lo <= hi)
    y = clamp(x, lo, hi)
    assert lo <= y <= hi


@given(st.integers(), st.integers(), st.integers())
def test_idempotent(x, lo, hi):
    assume(lo <= hi)
    assert clamp(clamp(x, lo, hi), lo, hi) == clamp(x, lo, hi)


@given(
    st.integers(),
    st.tuples(st.integers(), st.integers()).map(lambda t: (min(t), max(t))),
)
def test_noop_for_in_range_input(x, bounds):
    lo, hi = bounds
    x = lo + (abs(x) % (hi - lo + 1))
    assert clamp(x, lo, hi) == x
