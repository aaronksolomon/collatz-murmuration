"""Three preregistered rational rooting controls on row (10456, 6597).

Exact integer decisions only. No ordinary integer orbit or word search.
Reconstruct a saved word using zlib.decompress(base64.b85decode(word_b85)).
"""
from __future__ import annotations
import base64
import hashlib
import json
import math
from pathlib import Path
import time
import zlib

HERE = Path(__file__).resolve().parent
N, U = 10456, 6597
A_N, A_U, B_N, B_U = 4701, 2966, 5755, 3631
LIMIT = 60.0
STARTED = time.monotonic()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)
    if time.monotonic() - STARTED > LIMIT:
        raise TimeoutError("preregistered wall ceiling")


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def word_from_positions(positions: list[int]) -> str:
    require(len(positions) == U, "word odd count")
    require(positions[0] == 0 and positions[-1] < N, "rooted position range")
    require(all(a < b for a, b in zip(positions, positions[1:])), "position order")
    ones = set(positions)
    return "".join("1" if j in ones else "0" for j in range(N))


def affine(word: str) -> int:
    constant, denominator = 0, 1
    for bit in word:
        if bit == "1":
            constant = 3 * constant + denominator
        denominator <<= 1
    return constant


def analyze(name: str, word: str, d: list[int], c: list[int], determinant: int) -> dict:
    require(len(word) == N and word.count("1") == U, "full row word")
    root = affine(word)
    state = root
    least, largest, minimum_at = root, root, []
    maximum_walk, canonical_at, used = 0, [], 0
    phase_hash = hashlib.sha256()
    for j, bit in enumerate(word):
        require(state > 0 and state % 2 == int(bit), "positive native rational branch")
        phase_hash.update((hex(state) + "\n").encode("ascii"))
        if state < least:
            least, minimum_at = state, [j]
        elif state == least:
            minimum_at.append(j)
        largest = max(largest, state)
        walk = U * j - N * used
        if walk > maximum_walk:
            maximum_walk, canonical_at = walk, [j]
        elif walk == maximum_walk:
            canonical_at.append(j)
        state = ((3 * state + determinant) if bit == "1" else state) // 2
        used += int(bit)
    require(state == root and used == U, "rational cyclic return")
    require(len(minimum_at) == len(canonical_at) == 1, "unique root controls")
    mphase, qphase = minimum_at[0], canonical_at[0]
    rotated = word[mphase:] + word[:mphase]
    positions = [j for j, bit in enumerate(rotated) if bit == "1"]
    require(all(p <= d[t] for t, p in enumerate(positions)), "minimum-rooted suffix cap")
    violations = [{"t": t, "j": p, "canonical_cap": c[t], "tail_cap": d[t],
                   "height": U * p - N * t}
                  for t, p in enumerate(positions) if p > c[t]]
    offset = (qphase - mphase) % N
    tcanonical = rotated[:offset].count("1")
    qnum = root
    for bit in word[:qphase]:
        qnum = ((3*qnum + determinant) if bit == "1" else qnum) // 2
    return {
        "name": name,
        "word_b85_zlib": base64.b85encode(zlib.compress(word.encode("ascii"), 9)).decode("ascii"),
        "word_sha256": sha(word.encode("ascii")),
        "root_numerator_hex": hex(root),
        "phase_numerator_stream_sha256": phase_hash.hexdigest(),
        "minimum_phase": mphase, "canonical_phase": qphase,
        "minimum_root_floor": least // determinant,
        "displayed_root_floor": root // determinant,
        "canonical_root_floor": qnum // determinant,
        "canonical_minus_minimum_floor": (qnum - least) // determinant,
        "minimum_numerator_sha256": sha(hex(least).encode("ascii")),
        "canonical_numerator_sha256": sha(hex(qnum).encode("ascii")),
        "canonical_relative_offset": offset,
        "canonical_relative_odd_count": tcanonical,
        "canonical_relative_walk_height": U * offset - N * tcanonical,
        "minimum_canonical_cap_violations": violations,
        "root_integral": root % determinant == 0,
        "reduced_denominator_bit_length": (determinant // math.gcd(root, determinant)).bit_length(),
        "minimum_at_displayed_root": mphase == 0,
        "profile_maximum_bit_length": largest.bit_length(),
        "checked_transitions": N,
    }


def main() -> None:
    p3 = [1]
    for _ in range(U):
        p3.append(3*p3[-1])
    determinant = (1 << N) - p3[U]
    require(math.gcd(N, U) == 1 and determinant > 0, "coprime positive row")
    require((1 << (N-1)) < p3[U] < (1 << N), "detuning in (0,1)")
    c = [N*t//U for t in range(U)]
    d = [N-p3[U-t].bit_length() for t in range(U)]
    require(all(0 <= b-a <= 1 for a, b in zip(c, d)), "one-position cap slack")
    exceptional = [{"t": t, "j": d[t], "canonical_cap": c[t], "height": U*d[t]-N*t}
                   for t in range(U) if d[t] != c[t]]
    crossings = []
    for s in range(1, U):
        j = p3[s].bit_length()
        if j < N and (1 << (N-j)) > p3[U-s]:
            crossings.append({"j": j, "s": s, "walk_height": U*j-N*s})
    require(A_N+B_N == N and A_U+B_U == U, "split counts")
    checks = {
        "lower_neighbor": (1 << 1054) < p3[665],
        "A_positive": p3[A_U] < (1 << A_N),
        "B_positive": p3[B_U] < (1 << B_N),
        "A_Farey_determinant": 665*A_N-1054*A_U == 1,
        "split_centered_height_one": U*A_N-N*A_U == 1,
    }
    require(all(checks.values()), "split analytic integer premises")
    apos = [A_N*t//A_U for t in range(A_U)]
    aset = set(apos)
    aword = "".join("1" if j in aset else "0" for j in range(A_N))
    bword = "1"*B_U + "0"*(B_N-B_U)
    rho_a, rho_b = affine(aword), affine(bword)
    da, db = (1 << A_N)-p3[A_U], (1 << B_N)-p3[B_U]
    require(rho_b == p3[B_U]-(1 << B_U), "grouped B numerator")
    checks["A_fixed_root_above_B"] = rho_a*db > rho_b*da
    require(checks["A_fixed_root_above_B"], "split orientation")
    words = [("mechanical", word_from_positions(c)),
             ("tail_cap", word_from_positions(d)),
             ("split_A_mechanical_B_grouped", aword+bword)]
    profiles = []
    for name, word in words:
        result = analyze(name, word, d, c, determinant)
        profiles.append(result)
        print(json.dumps({k: v for k, v in result.items()
                          if k not in {"word_b85_zlib", "root_numerator_hex"}}, sort_keys=True), flush=True)
    mechanical_root = int(profiles[0]["root_numerator_hex"], 16)
    # The generic minimum upper bound uses a canonical cut, not equality of roots.
    for row in profiles:
        require(row["minimum_root_floor"] <= mechanical_root//determinant, "universal scalar bound sanity")
    output = {
        "row": [N, U, N-U], "determinant_hex": hex(determinant),
        "canonical_mechanical_root_floor": mechanical_root//determinant,
        "grouped_root_floor": (p3[U]-(1 << U))//determinant,
        "exceptional_caps": exceptional, "proper_positive_coefficient_pairs": crossings,
        "fixed_split_premises": checks, "profiles": profiles,
        "producer_sha256": sha(Path(__file__).read_bytes()),
        "scope": {"full_row_words": 3, "rational_transitions": 3*N,
                  "integer_trajectories": 0, "cap_entries": U, "extra_rows": 0},
        "review_status": "author-generated exact evidence; independent review pending",
    }
    text = json.dumps(output, indent=2, sort_keys=True)+"\n"
    require(len(text.encode()) < 2_000_000, "output ceiling")
    (HERE/"rooting-evidence.json").write_text(text, encoding="utf-8")
    print(json.dumps({"status": "COMPLETE", "exceptional_caps": exceptional,
                      "proper_positive_coefficient_pairs": crossings,
                      "canonical_mechanical_root_floor": mechanical_root//determinant,
                      "grouped_root_floor": output["grouped_root_floor"],
                      "evidence_sha256": sha(text.encode()),
                      "elapsed_seconds": round(time.monotonic()-STARTED, 3)}, sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"status": "FAILED", "error": str(exc)}), flush=True)
        raise
