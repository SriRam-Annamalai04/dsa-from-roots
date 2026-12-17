"""Tests for the benchmark helper itself, so the plots can be trusted."""

import pytest

from common.bench import doubling, expected_growth, plot, ratios


@pytest.mark.parametrize(
    "claim, n1, n2, expected",
    [("O(1)", 100, 200, 1.0), ("O(n)", 100, 200, 2.0), ("O(n^2)", 100, 200, 4.0), ("O(n)", 1_000, 10_000, 10.0)],
)
def test_expected_growth(claim, n1, n2, expected):
    assert expected_growth(claim, n1, n2) == pytest.approx(expected)


def test_unknown_claim_gives_none():
    assert expected_growth("O(magic)", 10, 20) is None


def test_doubling_returns_one_result_per_size():
    results = doubling(make_input=lambda n: list(range(n)), run=sum, sizes=[10, 20, 40], repeats=2)
    assert [n for n, _ in results] == [10, 20, 40]
    assert all(t >= 0 for _, t in results)


def test_input_is_rebuilt_before_every_run():
    built = []

    def make_input(n):
        built.append(n)
        return [0] * n

    doubling(make_input=make_input, run=lambda data: data.clear(), sizes=[5], repeats=3)
    assert built == [5, 5, 5]


def test_ratios_divide_each_time_by_the_one_before():
    assert ratios([(1, 1.0), (2, 2.0), (4, 8.0)]) == [2.0, 4.0]


def test_repeats_must_be_positive():
    with pytest.raises(ValueError):
        doubling(make_input=lambda n: n, run=lambda x: x, repeats=0)


def test_plot_writes_a_file(tmp_path):
    out = tmp_path / "bench.png"
    plot({"line": [(10, 0.001), (20, 0.002)]}, str(out), title="check")
    assert out.exists() and out.stat().st_size > 0
