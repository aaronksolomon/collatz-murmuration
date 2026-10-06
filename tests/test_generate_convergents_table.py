from tools.generate_convergents_table import select_epoch_rows


def test_select_epoch_rows_chooses_first_row_per_epoch_and_last_row() -> None:
    records = [
        {
            "n": 3,
            "u": 2,
            "v": 1,
            "row_type": "a",
            "k": 1,
            "j": 0,
            "epsilon": 1.0,
            "log2_abs_eps": -1.0,
            "D_positive": True,
            "hercher_covered": True,
            "ab_envelope_est": "cold",
            "notes": "r1",
        },
        {
            "n": 11,
            "u": 7,
            "v": 4,
            "row_type": "b",
            "k": 2,
            "j": 0,
            "epsilon": 0.5,
            "log2_abs_eps": -2.0,
            "D_positive": True,
            "hercher_covered": True,
            "ab_envelope_est": "cold",
            "notes": "r2",
        },
        {
            "n": 105,
            "u": 66,
            "v": 39,
            "row_type": "c",
            "k": 3,
            "j": 0,
            "epsilon": 0.25,
            "log2_abs_eps": -3.0,
            "D_positive": True,
            "hercher_covered": True,
            "ab_envelope_est": "cold",
            "notes": "r3",
        },
    ]

    epochs = select_epoch_rows(records, epoch_base=10, positive_only=True)

    assert [row["n"] for row in epochs] == [3, 11, 105]
    assert [row["epoch_threshold_n"] for row in epochs] == [1, 10, 100]
