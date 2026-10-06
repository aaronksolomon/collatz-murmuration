"""Exact fixed-panel replay of CFOX1's CR03-R0 same-rise exchange.

No roots or legal words are searched: there are five prescribed legal
completions and one prescribed CRT rounding per row. Large values are
regenerable from the row and code; hashes are identifiers, not proof.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import resource
import sys
import time
from fractions import Fraction
from typing import Any

ROWS = ((65, 41), (485, 306), (24727, 15601), (301994, 190537))
P = "111101100101111"
V = "1010"
Q = (1 << 15) * 27
START = time.process_time()
ITERATIONS = 0
OUT = Path("data")


def require(ok: bool, label: str) -> None:
    if not ok:
        raise ArithmeticError(label)


def limits() -> None:
    if time.process_time() - START > 120:
        raise TimeoutError("120 CPU second limit")
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 256 * 1024:
        raise MemoryError("256 MiB RSS limit (Linux units)")
    if ITERATIONS > 500000:
        raise RuntimeError("500000 full-row iteration limit")


def event(kind: str, **kwargs: Any) -> None:
    obj = {"event": kind, "cpu_seconds": time.process_time() - START, **kwargs}
    with (OUT / "checkpoints.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, sort_keys=True) + "\n")
        f.flush()
    print(json.dumps(obj, sort_keys=True), flush=True)


def ident(n: int) -> dict[str, Any]:
    if n.bit_length() <= 64:
        return {"value": n, "bits": n.bit_length()}
    b = abs(n).to_bytes((abs(n).bit_length() + 7) // 8, "big")
    return {"sign": 1 if n >= 0 else -1, "bits": abs(n).bit_length(),
            "sha256_abs_be": hashlib.sha256(b).hexdigest()}


def word_rho(word: str) -> int:
    r = 0
    for j, bit in enumerate(word):
        if bit == "1":
            r = 3 * r + (1 << j)
    return r


def trajectory(x: int, word: str) -> list[int]:
    vals = [x]
    for bit in word:
        require(x % 2 == int(bit), "actual parity word mismatch")
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        vals.append(x)
    return vals


def odd_next(x: int) -> int:
    a = 3 * x + 1
    return a // (a & -a)


def exponent(x: int) -> int:
    return ((3 * x + 1) & -(3 * x + 1)).bit_length() - 1


def height(t: int, d: int, u: int) -> int:
    t %= u
    return int(2 <= t < d or 9 <= t < u + 3 - d)


def zeros(d: int, u: int) -> list[int]:
    return [0, 1] + list(range(d, 9)) + list(range(u + 3 - d, u))


def ceil_log_ratio(num: int, den: int) -> int:
    k = max(0, num.bit_length() - den.bit_length())
    while (1 << k) * den < num:
        k += 1
    while k and (1 << (k - 1)) * den >= num:
        k -= 1
    return k


def fixed_data() -> dict[str, Any]:
    rp = (-word_rho(P) * pow(3 ** P.count("1"), -1, 1 << 15)) % (1 << 15)
    xi = rp + (1 << 15) * (((1 - rp) * pow(1 << 15, -1, 27)) % 27)
    require(xi % (1 << 15) == rp and xi % 27 == 1, "CRT")
    coeff = [(Fraction(16, 9), Fraction(-7, 9))]
    for bit in V + P:
        a, b = coeff[-1]
        coeff.append((3 * a / 2, (3 * b + 1) / 2) if bit == "1"
                     else (a / 2, b / 2))
    bounds = [Fraction(0)] + [-b / a for a, b in coeff]
    for i, (a, b) in enumerate(coeff):
        for c, d in coeff[i + 1:]:
            require(a != c, "different finite physical times have equal slopes")
            bounds.append(abs(b - d) / abs(a - c))
    maximum = max(bounds)
    threshold = maximum.numerator // maximum.denominator + 2
    return {"P": P, "V": V, "entrance_P": rp, "CRT_residue": xi,
            "CRT_modulus": Q, "finite_threshold": threshold,
            "threshold_max_ratio": [maximum.numerator, maximum.denominator],
            "finite_physical_states": len(coeff)}


def check_row(n: int, u: int, fixed: dict[str, Any]) -> dict[str, Any]:
    global ITERATIONS
    event("row_start", n=n, u=u)
    aa, bb = pow(3, u), 1 << n
    dd = bb - aa
    result: dict[str, Any] = {"n": n, "u": u, "D": ident(dd)}
    if not (u >= 16 and dd > 1 and math.gcd(n, u) == 1 and 5 * n < 8 * u):
        result["status"] = "outside_core_or_template_domain"
        return result
    m = lambda t: (t * n) // u
    a = lambda t: m(t + 1) - m(t) - 1
    require(a(1) == a(8) == 1, "prescribed rise edge not legal")
    require([m(t) for t in range(11)] == [0, 1, 3, 4, 6, 7, 9, 11, 12, 14, 15],
            "fixed mechanical head")
    require(m(u - 4) == n - 7 and m(u - 3) == n - 5, "fixed mechanical tail")
    mech = 0
    for t in range(u):
        mech = 3 * mech + (1 << m(t))
        ITERATIONS += 1
        if t % 4096 == 0:
            limits()
            if t:
                event("horner", n=n, t=t)
    limits()
    om = lambda t: (1 << m(t)) * pow(3, u - 1 - t)
    rr: dict[int, int] = {}
    for d in range(4, 9):
        zz = zeros(d, u)
        require(len(zz) == len(set(zz)) == 8, "zero histogram")
        require(all(height(t, d, u) == 0 for t in zz), "zero support")
        require(d - 2 + (u + 3 - d) - 9 == u - 8, "height-one histogram")
        numerator = mech + sum(om(t) for t in zz)
        require(numerator % 2 == 0, "legal profile numerator is nonintegral")
        rr[d] = numerator // 2
    pref = {d: sum((1 << (m(t) - height(t, d, u))) * pow(3, 7 - t)
                   for t in range(8)) for d in (5, 6, 7)}
    require(4 * pref[5] + 3 * pref[7] == 7 * pref[6], "prefix moment cancellation")
    require((4 * rr[5] + 3 * rr[7]) % 7 == 0, "mixture numerator divisibility")
    mix = (4 * rr[5] + 3 * rr[7]) // 7
    gap = rr[6] - mix
    require(256 * gap == 9 * bb, "root-width identity")
    require(mix > rr[5], "extra-generation isolated root comparison")
    positions = {m(t) - height(t, 6, u) for t in range(11)}
    require("".join("1" if j in positions else "0" for j in range(15)) == P,
            "center-source P")
    xi = fixed["CRT_residue"]
    x = xi + Q * ((mix - dd * xi) // (dd * Q) + 1)
    gate = 512 * Q * dd <= 9 * aa
    inside = mix < dd * x < rr[6]
    old_depth = ceil_log_ratio(12 * mech + dd, 2 * dd)
    result.update({"delta_approx": dd / aa, "sufficient_gate": gate,
                   "one_rounded_root": x, "actual_interval_hit": inside,
                   "above_finite_threshold": x > fixed["finite_threshold"],
                   "root_interval_width_approx": gap / dd,
                   "root_interval_lower_approx": mix / dd,
                   "profile_numerators": {str(d): ident(v) for d, v in rr.items()},
                   "mixture_numerator": ident(mix), "mech_numerator": ident(mech),
                   "old_DX_R1_depth": old_depth,
                   "old_DX_R1_rejects": n > 5 * old_depth - 1,
                   "template_checks": "passed", "carrier_count": 5})
    if not inside or x <= fixed["finite_threshold"]:
        result["status"] = "template_pass_one_CRT_root_not_a_witness"
        return result
    require(x % 27 == 1 and x % 4 == 3, "root pins")
    lower = aa + bb // 4 - 3 * (1 << (u - 1))
    require(lower <= dd * x <= mech, "PS stratum hull")
    require((mech - dd * x) * 12 > (u - 8) * aa, "sigma root-loss gate")
    require((mech - dd * x) * 9 > 2 * aa, "rise root-loss gate")
    ell0 = ceil_log_ratio(2 * mech, dd)
    require(8 < 2 * ell0 + 1, "sufficient low-height entropy gate")
    require(2 <= n - u - 1 and 2 <= u - 8, "rise metadata")
    require((16 * x - 7) % 9 == 0, "suffix pin")
    tr = trajectory((16 * x - 7) // 9, V + P)
    require(tr[4] == x, "finite seam root")
    require(all(v > 0 and v % 3 for v in tr), "positive unit finite trajectory")
    require(len(set(tr)) == len(tr), "finite trajectory distinctness")
    A = [0, 1, 2, 8, 9, u - 1]
    O = [1, 8]
    anchors = {t: tr[4 + m(t) - height(t, 6, u)] for t in A if t != u - 1}
    anchors[u - 1] = tr[2]
    require(all(v % 2 for v in anchors.values()), "anchor oddness")
    require(len(set(anchors.values())) == 6, "anchor distinctness")
    require(len({odd_next(v) for v in anchors.values()}) == 6, "OddNext injection")
    endpoints = [trajectory(anchors[t], "11")[-1] for t in O]
    require(len(set(endpoints)) == 2, "observed actual endpoint injection")
    tau = Fraction(dd * x - mix, gap)
    require(0 < tau < 1, "strict mixture")
    weights = (4 * (1 - tau) / 7, tau, 3 * (1 - tau) / 7)
    source = lambda t: sum((weights[k] * Fraction(1, 1 << height(t, 5 + k, u))
                           for k in range(3)), Fraction(0))
    require(sum(weights) == 1, "positive same-record combination")
    C = 14 * tau.denominator * dd
    require(C.bit_length() <= 800000, "integer bit limit")
    special = {5, 6, u - 4, u - 3}
    yscaled: dict[int, int] = {}
    for t in special:
        val = source(t) * C
        require(val.denominator == 1, "source common denominator")
        yscaled[t] = val.numerator
    state = x * C
    for t in range(u):
        if t in anchors:
            require(state * (1 << height(t, 6, u)) == anchors[t] * C,
                    f"common Green anchor {t}")
        yc = yscaled.get(t, C // (1 << height(t, 6, u)))
        num = 3 * state + yc
        div = 1 << (1 + a(t))
        require(num % div == 0, f"scaled Green divisibility {t}")
        state = num // div
        require(state > 0 and state.bit_length() <= 800000, "positive bounded Green state")
        ITERATIONS += 1
        if t % 4096 == 0:
            limits()
            if t:
                event("green", n=n, t=t)
    require(state == x * C, "full common Green closure")
    pre_receipt = []
    for s in A:
        t = (s - 1) % u
        hs = height(s, 6, u)
        geometric = {height(t, d, u) for d in range(4, 9)}
        allowed = sorted(h for h in geometric if 1 + a(t) + h - hs >= 1
                         and (pow(2, 1 + a(t) + h - hs, 9) * anchors[s]) % 9 in (4, 7))
        require(bool(allowed), f"empty original PRE {s}")
        require(Fraction(1, 1 << max(allowed)) <= source(t) <= Fraction(1, 1 << min(allowed)),
                f"original PRE source interval {s}")
        require(all(height(t, d, u) in allowed for d in (5, 6, 7)),
                f"stronger supported-profile PRE {s}")
        pre_receipt.append({"anchor": s, "predecessor": t, "allowed_heights": allowed})
    augmented = {t: height(t, 6, u) for t in A}
    new: dict[int, int] = {}
    for t in A:
        i = (t + 1) % u
        h = height(t, 6, u) + 1 + a(t) - exponent(anchors[t])
        require(h >= 0 and source(i) == Fraction(1, 1 << h), f"successor source {t}")
        require(all(height(i, d, u) == h for d in (5, 6, 7)), "support-conditioned successor")
        if i in anchors:
            require(h == augmented[i] and odd_next(anchors[t]) == anchors[i], "old successor")
        else:
            new[i] = h
        augmented[i] = h
    ordered = sorted(augmented)
    variation = 0
    for j, p in enumerate(ordered):
        q = ordered[(j + 1) % len(ordered)]
        qlift = q if q > p else q + u
        difference = augmented[q] - augmented[p]
        require(difference <= m(qlift) - m(p) - (qlift - p), "joint mechanical capacity")
        variation += max(0, difference)
    require(variation <= 2, "shared rise screen")
    require(new == {3: 1, 10: 1}, "new successor inventory")
    require(len(new) <= (u - 8) - 2, "residual histogram")
    Z = (16 * x - 7) // 9
    allowed2 = [h for h in (0, 1) if (pow(2, 1 + h, 9) * Z) % 9 in (4, 7)]
    require(0 not in allowed2, "second backward generation cannot permit height zero")
    isolated = [d for d in range(4, 9) if height(u - 2, d, u) == 0
                and height(u - 3, d, u) == 1]
    require(isolated == [5] and rr[5] != dd * x, "whole-fiber rejection after backward step")
    result.update({"status": "complete_CR03_R0_witness", "g": 1, "H": 1, "R": 2,
                   "histogram": [8, u - 8], "O": O, "A": A,
                   "anchor_states": {str(t): v for t, v in anchors.items()},
                   "observed_endpoints": endpoints, "new_successors": new,
                   "PRE": pre_receipt, "second_PRE_allowed": allowed2,
                   "second_PRE_isolated_completion": isolated,
                   "whole_strengthened_fiber_empty": True,
                   "tau_numerator": ident(tau.numerator), "tau_denominator": ident(tau.denominator),
                   "common_green_checks": u, "full_seed_checks": "passed",
                   "support_conditioned_neighbors": "passed", "global_prior_survival": False})
    return result


def main() -> int:
    global OUT
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("data"))
    args = parser.parse_args()
    OUT = args.out
    OUT.mkdir(parents=True, exist_ok=True)
    summary: dict[str, Any] = {"shared_model": "CR03-R0",
        "receipt_blob": "c2def7037eb14af137ecbab37418a8b5ce92b75e",
        "interpreter": sys.version, "platform": platform.platform(),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "fixed": fixed_data(), "rows": [], "status": "running"}
    try:
        for n, u in ROWS:
            row = check_row(n, u, summary["fixed"])
            summary["rows"].append(row)
            event("row_complete", n=n, u=u, status=row["status"])
            (OUT / "receipt.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
        summary["status"] = "complete"
    except Exception as exc:
        summary["status"] = "failed_or_partial"
        summary["failure"] = {"type": type(exc).__name__, "clause": str(exc)}
        event("failure", **summary["failure"])
    summary["iterations"] = ITERATIONS
    summary["cpu_seconds"] = time.process_time() - START
    summary["rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (OUT / "receipt.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    event("terminal", status=summary["status"], iterations=ITERATIONS)
    return 0 if summary["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
