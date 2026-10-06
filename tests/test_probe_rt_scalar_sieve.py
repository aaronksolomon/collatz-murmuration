from tools.probe_rt_scalar_sieve import (
    _peak_period_candidates,
    best_scalar_candidate,
    scalar_margin,
)


def test_peak_candidates_find_bruteforce_maximum() -> None:
    capital_u, capital_v, effective_source = 32, 27, 500
    period_upper = 20
    candidates = _peak_period_candidates(
        capital_u=capital_u,
        capital_v=capital_v,
        effective_source=effective_source,
        period_upper=period_upper,
    )
    best_candidate = max(
        scalar_margin(
            capital_u=capital_u,
            capital_v=capital_v,
            effective_source=effective_source,
            period=period,
        )
        for period in candidates
    )
    brute_force = max(
        scalar_margin(
            capital_u=capital_u,
            capital_v=capital_v,
            effective_source=effective_source,
            period=period,
        )
        for period in range(2, period_upper + 1)
    )
    assert best_candidate == brute_force


def test_row_13_8_fails_the_scalar_sieve() -> None:
    candidate = best_scalar_candidate(
        capital_u=2**13,
        capital_v=3**8,
        rho_mech=14_501,
        lift=0,
    )
    assert not candidate.survives
