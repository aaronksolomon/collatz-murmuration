"""Tests for the exact RLL exchange-convexity probe."""

import io

from tools.probe_local_ladder_chain_charging import all_A_values
from tools.probe_rll_exchange_convexity import (
    all_compositions,
    audit_row,
    exchange,
    rho_min_gap,
    rho_profile_gap,
)


def test_compositions_and_exchange_preserve_row() -> None:
    words = list(all_compositions(3, 2))

    assert words == [(0, 3), (1, 2), (2, 1), (3, 0)]
    assert exchange((1, 2), 1, 0) == (2, 1)
    assert sum(exchange((1, 2), 1, 0)) == 3


def test_rho_min_gap_matches_exact_rooted_formula() -> None:
    assert rho_profile_gap((0, 2)) == (5, 11)
    assert rho_profile_gap((1, 1)) == (7, 7)
    assert rho_min_gap((0, 2)) == 5
    assert rho_min_gap((1, 1)) == 7
    assert rho_min_gap((2, 0)) == 5

    gaps = (0, 2, 1, 0)
    baseline = 3 ** (len(gaps) - 1)
    assert rho_profile_gap(gaps) == tuple(baseline + value for value in all_A_values(gaps))


def test_small_row_audit_is_exact_and_streams() -> None:
    output = io.StringIO()
    result = audit_row(
        2,
        2,
        progress_interval=1,
        heartbeat_seconds=1000.0,
        output=output,
    )

    assert result.words == 3
    assert result.pairs_checked == 3
    assert result.nonbalanced_words == 2
    assert result.any_oriented_failures == 0
    assert result.plateau_failures == 0
    assert all(stats.comparisons > 0 for stats in result.stats.values())
    assert "PROGRESS row=(2,2)" in output.getvalue()


def test_first_numerical_exchange_failure_row() -> None:
    result = audit_row(2, 4)

    assert result.stats["m_additive"].failures == 4
    assert result.stats["m_log_product"].failures == 4
    assert result.stats["adjacent_additive"].failures == 4
    assert result.stats["adjacent_log_product"].failures == 4
    assert result.stats["m_additive"].first is not None
    assert result.stats["m_additive"].first.deficit == 2
    assert result.any_oriented_failures == 0
    assert result.plateau_failures == 0
