from tools.probe_sza_rank_three_holonomy import normalize_candidate


def test_rank_three_normalization_matches_rooted_holonomy() -> None:
    source = {
        "denominator": "1631",
        "arcs": (
            '[{"A":32,"B":27,"index":0,"phases":[1,2,3],"q":23,"start":1,"stop":4},'
            '{"A":8,"B":9,"index":1,"phases":[4,5],"q":5,"start":4,"stop":6},'
            '{"A":32,"B":27,"index":2,"phases":[6,7,0],"q":31,"start":6,"stop":1}]'
        ),
    }
    candidate = {
        "central_arc": "1",
        "backward_amplitude": "107",
        "closure_defect": "612",
    }
    result = normalize_candidate(candidate, source)
    assert result["window_dyadic"] == 256
    assert result["normalized_holonomy"] == 156672
    assert result["rooted_holonomy"] == 156672
    assert result["identity_valid"] == 1
