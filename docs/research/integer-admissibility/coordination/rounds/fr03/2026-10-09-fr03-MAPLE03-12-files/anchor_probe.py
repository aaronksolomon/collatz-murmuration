"""Exact bounded MAPLE03/12 test; see the preregistered repository run.md."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json
import platform
import sys
import time

U = 137528045312
Z = 80448749305
N = U + Z
ROOT = (1 << 71) + 3
BSTAR = F(21218888209, 10)
T = 2048
DEPTH = 54
START = time.monotonic()
COUNTS = {"transitions": 0, "series_terms": 0, "histories": 0}
RESULT = {"status": "started", "checkpoints": [], "counts": COUNTS,
          "domain": {"u": U, "z": Z, "n": N, "x": ROOT,
                     "source_phase": T, "source_height": 0,
                     "residue": 1531, "modulus": 2304,
                     "clock_buffer": 1024, "depth": DEPTH}}


def rat(q: F) -> dict:
    return {"numerator": str(q.numerator), "denominator": str(q.denominator)}


def check_limit() -> None:
    if time.monotonic() - START > 30:
        raise RuntimeError("preregistered 30-second wall bound")
    if COUNTS["transitions"] > 240 or COUNTS["series_terms"] > 256:
        raise RuntimeError("preregistered operation bound")


def save(path: Path, checkpoint: str) -> None:
    check_limit()
    RESULT["checkpoints"].append(checkpoint)
    RESULT["seconds"] = time.monotonic() - START
    path.write_text(json.dumps(RESULT, indent=2) + "\n", encoding="utf-8")


def m(t: int) -> int:
    return t * N // U


def bit(t: int) -> int:
    return (t + 1) * Z // U - t * Z // U


def valuation(a: int) -> int:
    if a <= 0:
        raise ValueError("valuation expects a positive integer")
    return (a & -a).bit_length() - 1


def transition(x: int) -> tuple[int, int]:
    assert x > 0 and x % 2 == 1
    a = 3 * x + 1
    e = valuation(a)
    y = a >> e
    COUNTS["transitions"] += 1
    assert y.bit_length() <= 8192
    check_limit()
    return e, y


def choices(y: int) -> list[int]:
    assert y > 1 and y % 2 == 1 and y % 3 != 0
    base = [2, 4, 6] if y % 3 == 1 else [3, 5, 7]
    es = [e for e in base if ((1 << e) * y) % 9 in (4, 7)]
    assert len(es) == 2
    return es


def inverse(y: int, e: int) -> int:
    a = (1 << e) * y - 1
    assert a % 3 == 0
    x = a // 3
    COUNTS["transitions"] += 1
    assert x > y and x % 2 == 1 and x % 3 != 0
    assert 3 * x + 1 == (1 << e) * y
    assert valuation(3 * x + 1) == e and x.bit_length() <= 8192
    check_limit()
    return x


def log_bounds(a: int) -> tuple[F, F]:
    t = F(a - 1, a + 1)
    power = t
    total = F(0)
    for k in range(128):
        total += 2 * power / (2 * k + 1)
        power *= t * t
        COUNTS["series_terms"] += 1
        check_limit()
    tail = 2 * power / (257 * (1 - t * t))
    return total, total + tail


def backward(source: int, phase: int, height: int, a: F,
             branch: str) -> dict:
    assert branch in ("smaller", "larger")
    p = F(source) / a - ROOT
    assert 0 < p < BSTAR and p > 1 / a
    states = [source]
    phases = [phase]
    heights = [height]
    es = []
    b = m(phase) - height
    source_a = a
    source_p = p
    for _ in range(DEPTH):
        opts = choices(source)
        e = opts[0 if branch == "smaller" else 1]
        prev = inverse(source, e)
        phase -= 1
        height += e - 1 - bit(phase)
        b -= e
        a *= F(1 << e, 3)
        p -= 1 / (3 * a)
        assert F(prev) / a - ROOT == p
        assert b == m(phase) - height and b >= phase
        assert height >= 0 and prev >= 1 << 71
        assert 0 < p < BSTAR
        states.append(prev)
        phases.append(phase)
        heights.append(height)
        es.append(e)
        source = prev
    zeros = sum(1 - bit(j) for j in range(phase, phase + DEPTH))
    changes = sum(heights[i + 1] != heights[i] for i in range(DEPTH))
    assert zeros in (22, 23) and changes >= zeros
    assert source_p - p < 1 / source_a
    COUNTS["histories"] += 1
    return {"branch": branch, "start_phase": phase, "end_phase": phase + DEPTH,
            "states_chronological": list(reversed(states)),
            "heights_chronological": list(reversed(heights)),
            "exponents_chronological": list(reversed(es)),
            "mechanical_zeros": zeros, "bridge_changes": changes,
            "min_height": min(heights), "max_height": max(heights),
            "all_root_height_guards_B_ge_phase": True,
            "all_states_floor_odd_prime_to_three": True,
            "all_exact_fine_phase_clocks_between_0_and_Bstar": True,
            "first_clock": rat(p), "last_clock": rat(source_p)}


def main(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    RESULT["code_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    RESULT["python"] = platform.python_version()
    RESULT["platform"] = platform.platform()
    lo2, hi2 = log_bounds(2)
    lo3, hi3 = log_bounds(3)
    dlo, dhi = N * lo2 - U * hi3, N * hi2 - U * lo3
    assert 0 < dlo <= dhi < 1
    assert ROOT * dlo > BSTAR
    assert dhi / (1 - dhi) < F(1, 1 << 40)
    assert U * dhi / lo2 < F(1, 4)
    RESULT["scalar_certificate"] = {"d_lo": rat(dlo), "d_hi": rat(dhi),
        "delta_x_gt_Bstar": True, "delta_lt_2pow_minus40": True,
        "u_log2_Lambda_lt_quarter": True}
    save(path, "exact scalar enclosure passed")
    a = F(3 ** T, 1 << m(T))
    threshold = a * (ROOT + 1024)
    j = (threshold - 1531) // 2304 + 1
    x = 1531 + 2304 * j
    assert x > threshold and x - 2304 <= threshold
    assert x % 256 == 251 and x % 9 == 1 and x % 288 == 91
    source_x = x
    states, hs, aa, pp, word = [x], [0], [a], [F(x) / a - ROOT], []
    for i in range(5):
        e, x = transition(x)
        h = hs[-1] + bit(T + i) - (e - 1)
        a = aa[-1] * F(3, 1 << e)
        p = F(x) / a - ROOT
        assert h >= 0 and x >= 1 << 71 and x % 3 != 0
        assert p == pp[-1] + 1 / (3 * aa[-1]) and 0 < p < BSTAR
        states.append(x); hs.append(h); aa.append(a); pp.append(p); word.append(e)
    assert word == [1, 2, 1, 2, 1]
    y = states[2]
    assert y == (9 * source_x + 5) // 8 and y % 288 == 283
    assert states[4] == (81 * source_x + 85) // 64
    RESULT["forward"] = {"source": source_x, "second_source": y,
        "states": states, "heights": hs, "exponents": word,
        "first_clock": rat(pp[0]), "last_clock": rat(pp[-1]),
        "complete_blocks": [{"r": 1, "ell": 1, "Q": 0}] * 2}
    save(path, "same-root two complete resets passed")
    RESULT["histories"] = []
    for idx in (0, 2):
        for branch in ("smaller", "larger"):
            item = backward(states[idx], T + idx, hs[idx], aa[idx], branch)
            item["source_label"] = "X" if idx == 0 else "Y"
            RESULT["histories"].append(item)
            save(path, "backward " + item["source_label"] + " " + branch)
    candidates = []
    for e_last in choices(y):
        v = inverse(y, e_last)
        for e_first in choices(v):
            old = inverse(v, e_first)
            candidates.append({"state_at_phase_t": old,
                               "exponents": [e_first, e_last],
                               "equals_fixed_X": old == source_x})
    assert len(candidates) == 4 and not any(q["equals_fixed_X"] for q in candidates)
    RESULT["anchor_test"] = {"required_earlier_reset": source_x,
        "actual_required_suffix": [1, 2], "all_depth2_candidates": candidates,
        "compatible_positive_gap_backward_histories": 0}
    root_x = ROOT
    root_height = 0
    root_word = []
    for i in range(2):
        e, root_x = transition(root_x)
        root_height += bit(i) - (e - 1)
        root_word.append(e)
    assert root_word == [1, 4] and root_height == -2
    RESULT["known_omitted_root_head_gate"] = {"exponents": root_word,
                                              "L_2": root_height,
                                              "licensed_root": False}
    RESULT["status"] = "completed"
    RESULT["claim_scope"] = ("Four exact local histories pass; the fixed shared reset anchor rejects "
        "the all-positive-gap class. No original global ARR mass, licensed head or cycle is constructed.")
    save(path, "all finite checks passed; shared-anchor rejection retained")
    print(json.dumps({"status": RESULT["status"], "source_X": source_x, "source_Y": y,
        "forward_word": word, "history_changes": [h["bridge_changes"] for h in RESULT["histories"]],
        "history_max_heights": [h["max_height"] for h in RESULT["histories"]],
        "anchor_hits": 0, "counts": COUNTS, "seconds": RESULT["seconds"],
        "code_sha256": RESULT["code_sha256"]}, indent=2))


if __name__ == "__main__":
    destination = Path(sys.argv[1]) if len(sys.argv) == 2 else Path("results.json")
    try:
        main(destination)
    except Exception as exc:
        RESULT["status"] = "failed"
        RESULT["failure"] = {"type": type(exc).__name__, "message": str(exc)}
        RESULT["seconds"] = time.monotonic() - START
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(RESULT, indent=2) + "\n", encoding="utf-8")
        raise
