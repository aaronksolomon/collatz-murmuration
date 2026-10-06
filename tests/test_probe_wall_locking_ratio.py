from tools.probe_wall_locking_ratio import locking_metrics


def test_locking_metrics_reports_consistent_ratio() -> None:
    row = locking_metrics(n=233, u=147, epsilon_text="0.010512395993")
    assert int(row["grid_phase"]) > 0
    assert "/" in str(row["grid_gap"])
    assert abs(float(row["log2_x_lock"]) - float(row["log2_m_A"]) - float(row["log2_theta_lock"])) < 1e-10
    assert int(row["theta_below_one"]) == (float(row["log2_theta_lock"]) < 0)
