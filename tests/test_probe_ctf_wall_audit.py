from tools.probe_ctf_wall_audit import bridge_wall


def test_bridge_wall_matches_small_exact_cylinder() -> None:
    result = bridge_wall((0, 0, 1, 0), n=5, u=3)
    assert result == {
        "entrance": 23,
        "endpoint": 20,
        "wall": 3,
        "representative": 3,
        "wall_lift": 0,
        "loss": 4,
        "mechanical_numerator": 23,
        "translation_numerator": 19,
        "denominator": 5,
    }
