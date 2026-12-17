"""Benchmark for <topic>. Run from the repo root: python <folder>/bench.py"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # so `common` can be imported
sys.path.insert(0, str(HERE))         # so this folder's module can be imported

from common.bench import doubling, plot, report  # noqa: E402

SIZES = [1_000, 2_000, 4_000, 8_000, 16_000]


def main():
    results = doubling(
        make_input=lambda n: list(range(n)),  # build the input (not timed)
        run=lambda data: sum(data),           # the operation being measured
        sizes=SIZES,
    )
    report(results, claim="O(n)")
    plot({"replace me": results}, str(HERE / "bench.png"), title="<topic>")


if __name__ == "__main__":
    main()
