"""One preregistered fixed-root repair-cube scalar audit; no word census.

TOPAZ1 author computation. The only native path replays 21 previously published
steps of 941051. This does not certify any independent mathematical review.
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent
N, U, ROOT, CAP = 10456, 6597, 941051, 960407


def check(predicate: bool, message: str) -> None:
    if not predicate:
        raise AssertionError(message)


def digest_int(value: int) -> str:
    return hashlib.sha256(format(value, "x").encode("ascii")).hexdigest()


def write_new(name: str, data: dict) -> None:
    with (HERE / name).open("x", encoding="utf-8") as stream:
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write("\n")


def main() -> None:
    started = time.monotonic()
    check(not (HERE / "slice-evidence.json").exists(), "output already exists")
    check(not (HERE / "slice-summary.json").exists(), "summary already exists")
    three_u = 3**U
    determinant = (1 << N) - three_u
    check(determinant > 0 and (1 << (N - 1)) < three_u, "closest positive row")
    check(gcd(N, U) == 1, "coprime row")
    check(665 * N - 1054 * U == 2, "determinant-two bracket")
    check((1 << 1054) < 3**665, "lower neighbor")
    check(665 * determinant < 2 * three_u, "eta < 2/665")

    f_sum, losses, common_gcd = 0, 0, 0
    power3, coefficient = 1, three_u // 3
    caps: list[int] = []
    sites: list[int] = []
    cap_digest = hashlib.sha256()
    for t in range(U):
        cap = power3.bit_length() - 1
        caps.append(cap)
        cap_digest.update(f"{t},{cap}\n".encode("ascii"))
        f_sum += coefficient << cap
        if t >= 14 and cap - caps[t - 1] == 2:
            sites.append(t)
            loss = coefficient << (cap - 1)
            losses += loss
            common_gcd = gcd(common_gcd, loss)
        coefficient //= 3
        power3 *= 3
    check(coefficient == 0 and power3 == three_u, "sum loop endpoints")
    all_sites = [t for t in range(1, U) if caps[t] - caps[t - 1] == 2]
    check(len(all_sites) == 3858 and len(sites) == 3851, "repair counts")
    check([t for t in all_sites if t < 14] == [2, 4, 6, 7, 9, 11, 12], "early repairs")
    check(min(caps[t] - 1 for t in sites) == 21, "first changed bit")
    check(losses % (1 << 21) == 0, "unchanged-prefix repair lattice")

    f_low = f_sum - losses
    check(f_low > 0 and 2 * f_low >= f_sum, "positive half-root bound")
    check(959978 * determinant < f_sum < 959979 * determinant, "inherited F floor")
    check(f_low < ROOT * determinant < f_sum, "fixed-root endpoint straddling")
    check(f_sum < CAP * determinant, "every component root below cap")
    check(12 * losses > len(sites) * three_u, "termwise strict loss lower bound")
    target_loss = f_sum - ROOT * determinant
    check(target_loss % (1 << 21) != 0, "discrete fixed-root fiber rejection")
    theta = Fraction(target_loss, losses)
    check(0 < theta < 1, "strict interior fractional repair point")

    # Only these 21 bits are formed. No full-row bit word is generated.
    first_positions = set(caps[:15])
    head = "".join("1" if j in first_positions else "0" for j in range(21))
    check(head == "110110110101101101011", "saved common head")
    states = [ROOT]
    native_bits = ""
    for _ in range(21):
        x = states[-1]
        bit = x & 1
        native_bits += str(bit)
        states.append((3 * x + 1) // 2 if bit else x // 2)
    check(native_bits[:20] == head[:20], "existing 20-bit native shadow")
    check(native_bits[20] == "0" and head[20] == "1", "next-bit mismatch")
    check(states[19:] == [953893, 1430840, 715420], "published three states")
    check(states[21] < ROOT, "published descent")

    x_low, x_high = Fraction(f_low, determinant), Fraction(f_sum, determinant)
    translation, odd_count = 0, 0
    barycentric_checks = 0
    addresses: dict[str, int] = {}
    for j in range(22):
        if j <= 20:
            lo_j = (3**odd_count * x_low + translation) / (1 << j)
            hi_j = (3**odd_count * x_high + translation) / (1 << j)
            mean = theta * lo_j + (1 - theta) * hi_j
            check(mean == states[j], f"joint barycentric identity at {j}")
            barycentric_checks += 1
        if j in (20, 21):
            modulus = 1 << j
            address = (-translation * pow(3**odd_count, -1, modulus)) % modulus
            addresses[str(j)] = address if address else modulus
        if j == 21:
            fake_next = Fraction(3**odd_count * ROOT + translation, 1 << j)
            break
        if head[j] == "1":
            translation = 3 * translation + (1 << j)
            odd_count += 1
    check(addresses == {"20": 941051, "21": 1989627}, "published cylinders")
    check(fake_next == Fraction(4292521, 2), "half-integral next coordinate")
    check((1 << 20) > CAP and ROOT % 12 in (7, 11), "unique capped native entrance")

    evidence = {
        "row": [N, U], "fixed_integer_root": ROOT, "root_cap": CAP,
        "exact_hex": {"D": hex(determinant), "F": hex(f_sum),
                      "A": hex(losses), "F_minus_A": hex(f_low),
                      "theta_numerator": hex(theta.numerator), "theta_denominator": hex(theta.denominator)},
        "scalar_sha256_hex_text": {"D": digest_int(determinant), "F": digest_int(f_sum), "A": digest_int(losses)},
        "cap_stream_sha256": cap_digest.hexdigest(), "repair_indices": sites,
        "head_21": head, "native_source_bits_21": native_bits, "native_states": states,
        "addresses": addresses, "all_repair_sites": len(all_sites),
        "fixed_head_repair_sites": len(sites), "fractional_slice_dimension": len(sites) - 1,
        "repair_weight_gcd_hex": hex(common_gcd),
        "target_loss_mod_2_21": target_loss % (1 << 21),
        "root_endpoint_floors": [f_low // determinant, f_sum // determinant],
        "fake_next_rational": [fake_next.numerator, fake_next.denominator],
        "barycentric_coordinate_checks": barycentric_checks,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "One fixed-root convex/discrete distinction; no family enumeration or row exclusion",
    }
    write_new("slice-evidence.json", evidence)
    summary = {
        "status": "PASS_FIXED_ROOT_CONVEX_SLICE", "author": "TOPAZ1",
        "independent_noncoauthor_review": False, "row": [N, U], "fixed_root": ROOT,
        "family_size": "2^3851 (analytic, not enumerated)", "fractional_slice_dimension": len(sites) - 1,
        "endpoint_floors": evidence["root_endpoint_floors"],
        "unique_capped_20_bit_root": ROOT, "first_incompatible_transition": 21,
        "actual_next_integer": states[21], "convex_next_coordinate": "4292521/2",
        "target_loss_mod_2_21": evidence["target_loss_mod_2_21"],
        "counters": {"cap_weight_iterations": U, "repair_additions": len(sites),
                     "gcd_comparisons": len(sites), "native_transition_replays": 21,
                     "barycentric_checks": barycentric_checks, "full_words": 0,
                     "new_seed_or_horizon": 0, "rational_transitions": 0},
        "evidence_sha256": hashlib.sha256((HERE / "slice-evidence.json").read_bytes()).hexdigest(),
        "source_sha256": evidence["source_sha256"], "elapsed_seconds": time.monotonic() - started,
    }
    write_new("slice-summary.json", summary)
    print(json.dumps(summary, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
