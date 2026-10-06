from decimal import Decimal

import pytest

from tools.verify_aop_followup import (
    evaluated_bounds,
    v2,
    verify_displayed_truncations,
    verify_local_cylinders,
)


def test_v2_rejects_nonpositive_values() -> None:
    with pytest.raises(ValueError, match="positive"):
        v2(0)


def test_local_cylinder_identities_exhaustively() -> None:
    assert verify_local_cylinders(10_000) == 3_332


def test_promoted_decimals_are_downward_truncations() -> None:
    values = verify_displayed_truncations()
    assert values == evaluated_bounds()
    assert values["ground_u"] > Decimal("2.015377036247e35")
    assert values["ground_rank"] > Decimal("1.586878540675e30")
    assert values["ground_n"] > Decimal("3.194297027267e35")
    assert values["unit_u"] > Decimal("4.021882121243e23")
    assert values["unit_rank"] > Decimal("2.479242403506e22")
