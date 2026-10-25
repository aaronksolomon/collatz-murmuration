"""Read-only alternate-method AUTHOR check of fixed-root slice data.

No producer import, new integer trajectory, or independent-review claim.
Two odd-position Horner sums replace the producer's weighted sums.
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent


def need(value: bool, message: str) -> None:
    if not value:
        raise AssertionError(message)


def main() -> None:
    start = time.monotonic()
    ev_bytes = (HERE / "slice-evidence.json").read_bytes()
    ev = json.loads(ev_bytes)
    summary = json.loads((HERE / "slice-summary.json").read_text())
    need(hashlib.sha256(ev_bytes).hexdigest() == summary["evidence_sha256"], "evidence hash")
    need(hashlib.sha256((HERE / "fixed_root_slice.py").read_bytes()).hexdigest() == ev["source_sha256"], "source hash")
    n, u = ev["row"]
    need((n, u) == (10456, 6597), "row")
    full, changed, power = 0, 0, 1
    previous = None
    sites = []
    for t in range(u):
        cap = power.bit_length() - 1
        change = t >= 14 and cap - previous == 2
        full = 3 * full + (1 << cap)
        changed = 3 * changed + (1 << (cap - int(change)))
        if change:
            sites.append(t)
        previous = cap
        power *= 3
    d = (1 << n) - power
    loss = full - changed
    exact = {k: int(v, 16) for k, v in ev["exact_hex"].items()}
    need((d, full, changed, loss) == (exact["D"], exact["F"], exact["F_minus_A"], exact["A"]), "both Horner numerators")
    need(sites == ev["repair_indices"] and len(sites) == 3851, "repair coordinates")
    root = ev["fixed_integer_root"]
    need(changed < d * root < full < d * ev["root_cap"], "root slice straddling")
    need([changed // d, full // d] == ev["root_endpoint_floors"], "endpoint floors")
    need((full - d * root) % (1 << 21) == ev["target_loss_mod_2_21"] != 0, "integral repair lattice misses")
    theta = Fraction(exact["theta_numerator"], exact["theta_denominator"])
    need(theta == Fraction(full - d * root, loss) and 0 < theta < 1, "interior slice point")
    need(theta * Fraction(changed, d) + (1 - theta) * Fraction(full, d) == root, "root barycenter")

    # Reverse reconstruction uses only saved edges, not a new forward orbit.
    states, bits = ev["native_states"], ev["native_source_bits_21"]
    need(len(states) == 22 and len(bits) == 21 and states[0] == root, "saved path length")
    for j in range(20, -1, -1):
        bit = int(bits[j])
        numerator, denominator = 2 * states[j + 1] - bit, 1 + 2 * bit
        need(numerator % denominator == 0, f"inverse native divisibility {j}")
        need(numerator // denominator == states[j] and states[j] % 2 == bit, f"inverse native edge {j}")
    head = ev["head_21"]
    need(bits[:20] == head[:20] and bits[20] != head[20], "exact shadow endpoint")
    for length in (20, 21):
        suffix_ones, translation = 0, 0
        for j in range(length - 1, -1, -1):
            if head[j] == "1":
                translation += (1 << j) * 3**suffix_ones
                suffix_ones += 1
        modulus = 1 << length
        address = (-translation * pow(3**suffix_ones, -1, modulus)) % modulus
        need((address or modulus) == ev["addresses"][str(length)], f"reverse weighted cylinder {length}")
    need(Fraction(3 * states[20] + 1, 2) == Fraction(*ev["fake_next_rational"]), "wrong-branch barycenter")
    need(states[21] == 715420 < root and Fraction(*ev["fake_next_rational"]).denominator == 2, "native versus fractional next step")
    receipt = {
        "status": "PASS_AUTHOR_ALTERNATE_SLICE_CHECK", "author": "TOPAZ1",
        "independent_noncoauthor_review": False, "producer_imported": False,
        "polynomial_updates": 2 * u, "reverse_saved_transition_checks": 21,
        "new_native_transitions": 0, "new_words": 0, "new_rational_profiles": 0,
        "evidence_sha256": hashlib.sha256(ev_bytes).hexdigest(),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "elapsed_seconds": time.monotonic() - start,
    }
    with (HERE / "slice-author-verification.json").open("x", encoding="utf-8") as stream:
        json.dump(receipt, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps(receipt, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
