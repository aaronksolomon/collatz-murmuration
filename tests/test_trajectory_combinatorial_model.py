import pytest

from tools.trajectory_combinatorial_model import (
    RowRateModel,
    binary_entropy,
    binary_kl_half,
    cyclic_run_density_cost,
)


def test_binary_entropy_and_row_cost_are_zero_at_trivial_centers() -> None:
    assert binary_entropy(0.0) == 0.0
    assert binary_entropy(1.0) == 0.0
    assert binary_kl_half(0.5) == pytest.approx(0.0)


def test_cyclic_run_density_cost_is_zero_at_typical_density() -> None:
    p = 0.63
    typical = p * (1.0 - p)

    assert cyclic_run_density_cost(p, typical) == pytest.approx(0.0, abs=1e-12)
    assert cyclic_run_density_cost(p, 1.0 - p) > 0.0


def test_row_rate_model_combines_row_and_m_costs() -> None:
    model = RowRateModel(row=(317, 200), target_ab_fraction=0.70)

    assert model.odd_density == pytest.approx(200 / 317)
    assert model.typical_m_density == pytest.approx((200 / 317) * (117 / 317))
    assert model.combined_target_cost == pytest.approx(
        model.row_cost + model.target_m_cost
    )
