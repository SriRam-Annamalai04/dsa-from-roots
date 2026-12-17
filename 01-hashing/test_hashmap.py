"""Week 1 tests.

The acceptance tests at the top check the expected output from the plan:
same behaviour as Python's dict, and the load factor kept at or under 0.75.
They are skipped until HashMap is implemented, so CI stays green while you build.

Write your own unit tests at the bottom (collisions, overwrite, delete of a
missing key, resize, None as a value, and anything else you think can break).
"""

import random

import pytest
from hypothesis import given
from hypothesis import strategies as st

from hashmap import MAX_LOAD_FACTOR, HashMap


def _implemented() -> bool:
    try:
        HashMap().put("probe", 1)
    except NotImplementedError:
        return False
    return True


needs_impl = pytest.mark.skipif(not _implemented(), reason="HashMap not implemented yet")


# ---------- acceptance tests (expected output) ----------

@needs_impl
def test_matches_dict_on_10000_random_operations():
    rng = random.Random(42)
    mine, ref = HashMap(), {}
    for _ in range(10_000):
        key = rng.randrange(2_000)
        op = rng.random()
        if op < 0.6:
            mine.put(key, key * 10)
            ref[key] = key * 10
        elif op < 0.8:
            assert mine.get(key) == ref.get(key)
        elif key in ref:
            mine.delete(key)
            del ref[key]
        assert len(mine) == len(ref)
    assert sorted(mine) == sorted(ref)


@needs_impl
def test_load_factor_never_goes_above_the_limit():
    m = HashMap()
    for i in range(50_000):
        m.put(i, i)
        assert m.load_factor <= MAX_LOAD_FACTOR


@needs_impl
@given(st.lists(st.tuples(st.text(max_size=5), st.integers()), max_size=200))
def test_last_write_wins_like_dict(pairs):
    mine, ref = HashMap(), {}
    for k, v in pairs:
        mine.put(k, v)
        ref[k] = v
    assert len(mine) == len(ref)
    for k, v in ref.items():
        assert mine.get(k) == v


# ---------- your tests ----------

def test_module_imports():
    assert HashMap is not None
