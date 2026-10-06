from tools.probe_rt_short_carry_decoder import centered_residue, decode_short_carry


def test_short_carry_decoder_accepts_exact_affine_potential() -> None:
    mathsf_u = 32
    mathsf_v = 27
    potential = (0, 1, 1, 0)
    defects = tuple(
        7 + mathsf_u * potential[(index + 1) % 4] - mathsf_v * potential[index]
        for index in range(4)
    )

    decoded = decode_short_carry(defects=defects, mathsf_u=mathsf_u, mathsf_v=mathsf_v, carry_bound=1)

    assert decoded["constant_intercept"]
    assert decoded["carries"] == (1, 0, -1, 0)
    assert decoded["potential"] == potential
    assert decoded["intercepts"] == (7, 7, 7, 7)
    assert centered_residue(4, 5) == -1


def test_short_carry_decoder_reaches_and_rejects_nonconstant_intercept() -> None:
    decoded = decode_short_carry(defects=(1024, 4212), mathsf_u=8192, mathsf_v=6561, carry_bound=1)

    assert decoded["carries"] == (1, -1)
    assert decoded["potential"] == (0, 1)
    assert decoded["intercepts"] == (-7168, 10773)
    assert not decoded["constant_intercept"]
    assert decoded["first_intercept_change"] == 0
