"""Growth benchmark: time a function at growing sizes (n, 2n, 4n, ... or any steps) and compare the measured growth with the growth the Big-O claim predicts.

Usage from a topic folder's bench.py:

    from common.bench import doubling, report, plot

    results = doubling(make_input=lambda n: list(range(n)),
                       run=lambda data: sum(data),
                       sizes=[10_000, 20_000, 40_000, 80_000])
    report(results, claim="O(n)")
    plot({"sum": results}, "bench.png", title="sum of n numbers")
"""

from __future__ import annotations

import math
import time
from typing import Any, Callable, Sequence

Result = list[tuple[int, float]]

# How the time should grow when n goes from n1 to n2, for each complexity claim.
GROWTH = {
    "O(1)": lambda n1, n2: 1.0,
    "O(log n)": lambda n1, n2: math.log(n2) / math.log(n1),
    "O(n)": lambda n1, n2: n2 / n1,
    "O(n log n)": lambda n1, n2: (n2 * math.log(n2)) / (n1 * math.log(n1)),
    "O(n^2)": lambda n1, n2: (n2 / n1) ** 2,
}


def expected_growth(claim: str, n1: int, n2: int) -> float | None:
    """Expected time ratio between size n1 and n2 under `claim`, or None if unknown."""
    rule = GROWTH.get(claim)
    return rule(n1, n2) if rule and n1 > 1 else None


def doubling(
    make_input: Callable[[int], Any],
    run: Callable[[Any], Any],
    sizes: Sequence[int] = (1_000, 2_000, 4_000, 8_000),
    repeats: int = 5,
) -> Result:
    """Time `run(make_input(n))` for each n. Input building is not timed.

    Returns (n, seconds) pairs, using the fastest of `repeats` runs to reduce noise.
    `make_input` is called again before every run, so `run` may change its input.
    """
    if repeats < 1:
        raise ValueError("repeats must be at least 1")
    results: Result = []
    for n in sizes:
        best = float("inf")
        for _ in range(repeats):
            data = make_input(n)
            start = time.perf_counter()
            run(data)
            best = min(best, time.perf_counter() - start)
        results.append((n, best))
    return results


def ratios(results: Result) -> list[float]:
    """Time growth between consecutive sizes (each later time divided by the one before)."""
    out = []
    for (_, t_prev), (_, t_next) in zip(results, results[1:]):
        out.append(t_next / t_prev if t_prev > 0 else float("inf"))
    return out


def report(results: Result, claim: str | None = None) -> None:
    """Print n, time, measured growth from the previous size, and the growth `claim` predicts."""
    print(f"{'n':>12}  {'seconds':>12}  {'measured':>9}  {'expected':>9}")
    previous = None
    for n, t in results:
        measured = expected = ""
        if previous is not None:
            n_prev, t_prev = previous
            if t_prev > 0:
                measured = f"{t / t_prev:.2f}x"
            if claim:
                e = expected_growth(claim, n_prev, n)
                expected = f"{e:.2f}x" if e is not None else "?"
        print(f"{n:>12}  {t:>12.6f}  {measured:>9}  {expected:>9}")
        previous = (n, t)
    if claim:
        print(f"claim: {claim}. Big gaps between measured and expected need an explanation in the README.")


def plot(series: dict[str, Result], path: str, title: str = "") -> None:
    """Save a log-log plot of time against n, one line per series."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(6, 4))
    for label, results in series.items():
        ns = [n for n, _ in results]
        ts = [t for _, t in results]
        ax.plot(ns, ts, marker="o", label=label)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("n (input size)")
    ax.set_ylabel("seconds (best of runs)")
    if title:
        ax.set_title(title)
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
