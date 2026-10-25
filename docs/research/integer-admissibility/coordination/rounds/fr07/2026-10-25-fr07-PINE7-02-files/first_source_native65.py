#!/usr/bin/env python3
"""Fixed PINE7/02 section-13 first source; exactly65 physical native steps.

Standard library only. Execute only after the separate preregistration signal.
Mathematical inputs are fixed; --output is the only option. Arithmetic and JSON
ordering are deterministic; timestamps/version/RSS are runtime provenance.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import resource
import sys

N, U, Z = 217976794617, 137528045312, 80448749305
X0, S0, H0, P0 = (1 << 73) - 1, 30000, 0, 4096
LO, HI = 33709842709, 57079296007
K, CANDIDATES, SCALE = 65, 12, 10**18
MEMORY_LIMIT, EVIDENCE_LIMIT = 256 * 1024**2, 200 * 1024
WORK = "2026-10-25-fr07-PINE7-02-work.md"


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def enclosure(num, den):
    """Closed outward18-decimal interval; omit huge exact rational integers."""
    g = math.gcd(num, den)
    num, den = num // g, den // g
    require(num > 0 and den > 0, "Expected positive rational")
    lower, rem = divmod(num * SCALE, den)
    upper = lower + bool(rem)
    require(lower * den <= num * SCALE <= upper * den, "Invalid enclosure")
    def decimal(v):
        whole, fraction = divmod(v, SCALE)
        return f"{whole}.{fraction:018d}"
    return {"lower": decimal(lower), "upper": decimal(upper),
            "closed_interval": True, "decimal_places": 18,
            "scaled_lower_numerator": str(lower),
            "scaled_upper_numerator": str(upper), "denominator": str(SCALE),
            "reduced_numerator_bits": num.bit_length(),
            "reduced_denominator_bits": den.bit_length()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    output = parser.parse_args().output
    if output.exists() or output.is_symlink():
        parser.error(f"Refusing to overwrite existing evidence: {output}")
    if not output.parent.is_dir():
        parser.error("Output parent directory must already exist")
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT, MEMORY_LIMIT))
    started = utc()
    script_path = Path(__file__).resolve()
    script_bytes = script_path.read_bytes()
    work_bytes = (script_path.parent.parent / WORK).read_bytes()
    lines = work_bytes.splitlines(keepends=True)
    starts = [i for i, line in enumerate(lines) if line.startswith(b"## 13.")]
    require(len(starts) == 1, "Expected one section-13 heading")
    start = starts[0]
    stop = next((i for i in range(start + 1, len(lines))
                 if lines[i].startswith(b"## ")), len(lines))
    section_bytes = b"".join(lines[start:stop])
    require(N == U + Z and math.gcd(U, Z) == 1, "Fixed row guard failed")
    require(X0 % 4 == 3 and X0 % 3 != 0, "Fixed root guard failed")

    trials = []
    s = q = None
    for t in range(S0 + 800, S0 + 800 + CANDIDATES):
        phase = (t * Z) % U
        good = LO < phase < HI
        trials.append({"index": t, "phase": phase, "in_open_I": good})
        if good:
            s, q = t, phase
            break
    require(s is not None, "No admissible phase in the fixed12 candidates")
    require(all(not r["in_open_I"] for r in trials[:-1]), "Phase minimality failed")

    # Exact A = 3**s / 2**B; no construction or approximation of Lambda.
    mechanical_U = (s * Z) // U
    B = s + mechanical_U
    an, ad = pow(3, s), 1 << B
    require(ad < an < 2 * ad, "A is not strictly between1 and2")
    threshold = an * (X0 + P0 + 4)
    threshold_floor = threshold // ad
    first_integer = threshold_floor + 1
    X = first_integer + ((27 - first_integer) % 32)
    source_candidates = 1
    if X % 3 == 0:
        X += 32
        source_candidates += 1
    previous = X - 32
    if previous % 3 == 0:
        previous -= 32
    require(X % 32 == 27 and X % 3 != 0, "Source residue guard failed")
    require(previous % 32 == 27 and previous % 3 != 0, "Previous residue guard failed")
    require(previous * ad <= threshold < X * ad, "Exact source minimality failed")
    pn, pd = X * ad - X0 * an, an
    require(4100 * pd < pn < 4164 * pd, "Strict4100<P<4164 guard failed")
    require(X > X0, "Initial source is not above the root")

    def odd_address(v, k, a, walk):
        if v % 2 == 0:
            return None
        index = s + a
        phase = (index * Z) % U
        height, rem = divmod(walk - phase, U)
        require(rem == 0 and walk == q + N * a - U * k, "Odd-address identity failed")
        return {"index": index, "offset": a, "phase": phase, "height": height}

    trace, bits = [], []
    v, a, walk = X, 0, q
    first_negative = first_negative_odd_height = first_below = None
    for k in range(1, K + 1):
        before, old_a, old_walk = v, a, walk
        bit = v % 2
        bits.append(str(bit))
        v = (3 * v + 1) // 2 if bit else v // 2
        a += bit
        walk = q + N * a - U * k
        require(v > 0 and walk == old_walk + (Z if bit else -U), "Native update failed")
        address = odd_address(v, k, a, walk)
        trace.append({"step": k, "input": str(before), "output": str(v),
                      "input_parity": bit, "output_parity": v % 2,
                      "odd_count_before": old_a, "odd_count_after": a,
                      "H_before": old_walk, "H_after": walk,
                      "input_odd_address": odd_address(before, k - 1, old_a, old_walk),
                      "output_odd_address": address})
        state = {"physical_time": k, "integer": str(v), "parity": v % 2,
                 "odd_count": a, "H": walk, "odd_address": address}
        if first_negative is None and walk < 0:
            first_negative = state
        if first_negative_odd_height is None and address is not None and address["height"] < 0:
            first_negative_odd_height = state
        if first_below is None and v < X0:
            first_below = state
        # Deliberately continue all65 steps after either kind of failure.
    word = "".join(bits)
    require(len(trace) == K and word.count("1") == a, "Step counter failed")
    require(word[:5] == "11011", "Exact11011 guard failed")
    times = [i for i, bit in enumerate(bits) if bit == "1"]
    exponents = [times[i + 1] - times[i] for i in range(3)]
    require(exponents == [1, 2, 1], "Exact reset packet/following edge failed")
    image = int(trace[2]["output"])
    require(image % 4 == 3, "Packet image reset guard failed")
    outcome = "PASS" if first_negative is None and first_below is None else "FAIL"
    try:
        raw_rss = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        rss = {"raw": raw_rss, "unit": "KiB" if sys.platform.startswith("linux")
               else ("bytes" if sys.platform == "darwin" else "platform-dependent")}
    except (AttributeError, OSError, ValueError):
        rss = None

    evidence = {
        "schema": "fr07.pine7.first_source_native65.v1", "outcome": outcome,
        "scope": "One fixed first marked source; no original matching capacity conclusion",
        "provenance": {
            "script_filename": script_path.name, "script_sha256": digest(script_bytes),
            "work_filename": WORK, "work_sha256": digest(work_bytes),
            "section13_sha256": digest(section_bytes),
            "python_version": sys.version, "platform": sys.platform,
            "utc_start": started, "utc_end": None,
            "end_timestamp_scope": "After arithmetic, before JSON serialization/write",
            "RLIMIT_AS_soft_hard_bytes": list(resource.getrlimit(resource.RLIMIT_AS)),
            "peak_RSS": rss, "evidence_byte_limit": EVIDENCE_LIMIT,
            "third_party_dependencies": [], "network_access": False,
            "floating_point_arithmetic": False, "Lambda_constructed": False},
        "domain": {"n": N, "u": U, "z": Z, "x0": str(X0),
                   "x0_definition": "2^73-1", "h": H0, "p0": P0, "s0": S0,
                   "open_phase_interval": [LO, HI], "phase_search_start": S0 + 800,
                   "maximum_phase_candidates": CANDIDATES, "physical_horizon": K},
        "phase_selection": {"trials": trials, "s1": s, "q": q,
                            "least_index_verified": True, "mechanical_U": mechanical_U,
                            "A_denominator_binary_exponent": B},
        "source_selection": {
            "X": str(X), "X_mod32": X % 32, "X_mod3": X % 3,
            "X_mod2_to65": str(X % (1 << 65)), "X_mod524288": X % 524288,
            "old_Q11_356891_mod524288": X % 524288 == 356891,
            "threshold_floor": str(threshold_floor), "previous_admissible_X": str(previous),
            "previous_at_or_below_threshold_and_X_strictly_above_verified": True,
            "strict4100_lt_P_lt4164_verified": True,
            "A_definition": "3^s1/2^(s1+floor(s1*z/u))", "A": enclosure(an, ad),
            "P_definition": "X/A-x0", "P": enclosure(pn, pd)},
        "native65": {
            "map": "odd:(3*v+1)/2; even:v/2", "H_formula": "q+n*a-u*k",
            "integer_encoding": "Numerical states and large residues are decimal strings",
            "initial": {"integer": str(X), "physical_time": 0, "odd_count": 0,
                        "H": q, "odd_address": odd_address(X, 0, 0, q)},
            "transitions": trace, "input_parity_word": word,
            "first_five_bits": word[:5], "first_three_native_exponents": exponents,
            "complete_packet": {"word": [1, 2], "r": 1, "ell": 1, "Q": 0,
                                "R": 2, "E": 3, "image": str(image), "image_mod4": 3,
                                "following_native_exponent": 1,
                                "derived_from_registered_trace_only": True},
            "first_H_lt0": first_negative,
            "first_negative_actual_odd_state_height": first_negative_odd_height,
            "first_integer_lt_x0": first_below,
            "canonical_outcome": "PASS" if first_negative is None else "FAIL",
            "actual_odd_height_outcome": "PASS" if first_negative_odd_height is None else "FAIL",
            "numerical_outcome": "PASS" if first_below is None else "FAIL",
            "completed_all65_transitions_even_after_failure": True},
        "counters": {"roots": 1, "marked_sources": 1, "phase_candidates": len(trials),
                     "source_congruence_candidates": source_candidates,
                     "physical_transitions": len(trace), "physical_states": len(trace) + 1,
                     "canonical_floor_states_checked": len(trace) + 1,
                     "numerical_floor_states_checked": len(trace) + 1,
                     "odd_inputs": a, "even_inputs": K - a,
                     "completed_odd_to_odd_edges": a if v % 2 else a - 1}}
    evidence["provenance"]["utc_end"] = utc()
    data = (json.dumps(evidence, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")
    require(len(data) <= EVIDENCE_LIMIT, "Evidence exceeds200KiB")
    with output.open("xb") as handle:  # Exclusive creation also prevents racing overwrites.
        handle.write(data)
    print(json.dumps({"output": str(output), "outcome": outcome,
                      "bytes": len(data), "s1": s, "physical_steps": len(trace)}, sort_keys=True))


if __name__ == "__main__":
    main()
