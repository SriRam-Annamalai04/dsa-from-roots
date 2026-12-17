"""Week 1 benchmark: average get time as the map grows.

Claim to check: get is O(1) on average, so the time per lookup should stay
roughly flat as n doubles. Python's dict is measured alongside for reference.
Run from the repo root: python 01-hashing/bench.py
"""

import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))

from common.bench import doubling, plot, report  # noqa: E402
from hashmap import HashMap  # noqa: E402

SIZES = [1_000, 10_000, 100_000, 1_000_000]
LOOKUPS = 10_000  # same number of lookups at every size, so time should stay flat


def build(n, cls):
    m = cls()
    put = m.put if hasattr(m, "put") else m.__setitem__
    for i in range(n):
        put(i, i)
    keys = [random.randrange(n) for _ in range(LOOKUPS)]
    return m, keys


def lookups(data):
    m, keys = data
    get = m.get
    for k in keys:
        get(k)


def main():
    series = {}
    try:
        mine = doubling(lambda n: build(n, HashMap), lookups, SIZES, repeats=3)
        print("HashMap (yours)")
        report(mine, claim="O(1)")
        series["HashMap (from scratch)"] = mine
    except NotImplementedError:
        print("HashMap not implemented yet; measuring dict only.")
    ref = doubling(lambda n: build(n, dict), lookups, SIZES, repeats=3)
    print("dict (reference)")
    report(ref, claim="O(1)")
    series["dict"] = ref
    plot(series, str(HERE / "bench.png"), title=f"{LOOKUPS:,} lookups at each map size")


if __name__ == "__main__":
    main()
