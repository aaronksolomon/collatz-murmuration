from tools.probe_correction_budget_bounds import BudgetRecord, build_summary


def record(xi_ratio: float, floor: float, loss: float) -> BudgetRecord:
    return BudgetRecord(
        row=(10, 6),
        seed=1,
        left_index=0,
        word_int=0b1010110011,
        floor_ratio=floor,
        weighted_loss_bits=loss,
        xi_ratio=xi_ratio,
        odd_min_bits=12.0,
        local_min_bits=12.0,
        row_cap_bits=2.0,
        profile_cap_bits=3.0,
        odd_min_over_row_cap_bits=10.0,
        local_min_over_profile_cap_bits=9.0,
        row_bound_xi_ratio=0.01,
        profile_bound_xi_ratio=0.02,
        local_minima=3,
        max_one_run=2,
    )


def test_build_summary_adds_threshold_and_top_xi_cohorts() -> None:
    summary = build_summary(
        row=(10, 6),
        seen=10,
        eligible=8,
        records=(
            record(0.1, 0.05, 4.0),
            record(0.3, 0.15, 2.0),
            record(0.2, 0.2, 3.0),
        ),
        floor_thresholds=(0.1,),
        max_losses=(3.0,),
        top_xi_fractions=(0.5,),
    )

    counts = {cohort.label: cohort.count for cohort in summary.cohorts}
    assert counts["all"] == 3
    assert counts["top Xi/R 0.5"] == 2
    assert counts["floor>=0.1"] == 2
    assert counts["loss<=3"] == 2
