from tools.probe_rt_c6_motif_transport import load_target_signatures, transport_signature


def test_transport_signature_uses_only_declared_local_fields(tmp_path) -> None:
    edge = {
        "m_i": 1,
        "m_next": 2,
        "nu_i": 1,
        "source_q": -3,
        "source_type": "h0_to_h2",
    }
    next_edge = {
        "m_i": 2,
        "m_next": 1,
        "nu_i": 2,
        "source_q": 2,
        "source_type": "h2_to_h1",
    }
    assert transport_signature(edge, next_edge) == (
        1,
        2,
        1,
        1,
        2,
        -3,
        2,
        "h0_to_h2",
        "h2_to_h1",
    )

    motif = {
        "strengthens_first_bound": True,
        "edge": edge,
        "next_edge": next_edge,
    }
    path = tmp_path / "motifs.jsonl"
    path.write_text(__import__("json").dumps(motif) + "\n", encoding="utf-8")
    assert list(load_target_signatures(path)) == [transport_signature(edge, next_edge)]
