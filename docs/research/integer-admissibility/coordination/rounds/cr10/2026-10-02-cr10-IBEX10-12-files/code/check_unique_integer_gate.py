#!/usr/bin/env python3
import argparse, json, math, os, resource, signal
from fractions import Fraction

MAX_CPU = 30
MAX_AS = 256 * 1024 * 1024
MAX_VISITS = 20000
MIN_U = 1 << 40
MAX_U = 1 << 56
MAX_ROWS = 8
MAX_CF = 100
MAX_PREFIX_T = 256
SERIES_N = 220

visits = 0

def visit(k=1):
    global visits
    visits += k
    if visits > MAX_VISITS:
        raise RuntimeError("visit cap exceeded")

def set_limits():
    resource.setrlimit(resource.RLIMIT_CPU, (MAX_CPU, MAX_CPU))
    resource.setrlimit(resource.RLIMIT_AS, (MAX_AS, MAX_AS))
    signal.alarm(30)

def ln_bounds_int(x, N=SERIES_N):
    y = Fraction(x - 1, x + 1)
    y2 = y * y
    term = y
    s = Fraction(0)
    for k in range(N + 1):
        visit()
        s += term / (2 * k + 1)
        term *= y2
    low = 2 * s
    first_pow = y ** (2 * N + 3)
    tail = 2 * first_pow / ((2 * N + 3) * (1 - y2))
    return low, low + tail

def cf_terms(x):
    out = []
    while x.denominator != 1 and len(out) < MAX_CF:
        a = x.numerator // x.denominator
        out.append(a)
        x = 1 / (x - a)
    if len(out) < MAX_CF:
        out.append(x.numerator // x.denominator)
    return out

def convergents(terms):
    p_m2, p_m1 = 0, 1
    q_m2, q_m1 = 1, 0
    out = []
    for a in terms:
        p = a * p_m1 + p_m2
        q = a * q_m1 + q_m2
        out.append((p, q))
        p_m2, p_m1 = p_m1, p
        q_m2, q_m1 = q_m1, q
    return out

def eps_bounds(t, p, q, P, Q, lam_lo, lam_hi):
    A = t * p - P
    B = t * q - Q
    return Fraction(A) - B * lam_hi, Fraction(A) - B * lam_lo, A, B

def minimal_t(p, q, P, Q, lam_lo, lam_hi):
    def status(t):
        lo, hi, A, B = eps_bounds(t, p, q, P, Q, lam_lo, lam_hi)
        if lo <= 0:
            return "uncertain", lo, hi, A, B
        if lo * lo * B >= 1:
            return "success", lo, hi, A, B
        if hi * hi * B < 1:
            return "fail", lo, hi, A, B
        return "uncertain", lo, hi, A, B

    hi_t = 2
    while True:
        visit()
        st, *_ = status(hi_t)
        if st == "success":
            break
        if st == "uncertain":
            raise RuntimeError("lambda interval too wide at HC4 threshold")
        hi_t *= 2
        if hi_t > 10**12:
            raise RuntimeError("HC4 threshold runaway")
    lo_t = 2
    if status(lo_t)[0] == "success":
        t = 2
    else:
        left, right = 2, hi_t
        while left + 1 < right:
            visit()
            mid = (left + right) // 2
            st, *_ = status(mid)
            if st == "success":
                right = mid
            elif st == "fail":
                left = mid
            else:
                raise RuntimeError("lambda interval too wide in HC4 binary search")
        t = right
    st, elo, ehi, n, u = status(t)
    if st != "success":
        raise RuntimeError("minimal t not certified success")
    if t > 2:
        pst = status(t - 1)[0]
        if pst != "fail":
            raise RuntimeError("minimal t predecessor not certified failure")
    return t, elo, ehi, n, u

def frac_summary(x):
    # Exact sign/order is retained internally; output a compact outward decimal-like ratio.
    return {
        "num_bits": x.numerator.bit_length(),
        "den_bits": x.denominator.bit_length(),
        "ratio_18": format(x.numerator / x.denominator, ".18e"),
    }

def mechanical_prefix_rho(n, u, tau):
    rho = 0
    for s in range(tau):
        visit()
        m = (s * n) // u
        rho = 3 * rho + (1 << m)
    return rho

def v2(x):
    return (x & -x).bit_length() - 1

def fixed_head(n, u, t0):
    z = n - u
    def a(t):
        return ((t + 1) * z) // u - (t * z) // u
    L = [0] * (t0 + 32)
    L[t0] = 1
    cur = 1
    edge = t0
    while cur < 4:
        if edge + 1 >= len(L):
            L.extend([0] * 32)
        if a(edge) == 1:
            cur += 1
        L[edge + 1] = cur
        edge += 1
    while a(edge) != 1:
        if edge + 1 >= len(L):
            L.extend([0] * 32)
        L[edge + 1] = 4
        edge += 1
    d = edge
    if d + 1 >= len(L):
        L.extend([0] * 32)
    L[d + 1] = 0
    s = d + 1
    while a(s) != 0:
        s += 1
    expected = []
    for t in range(d + 1):
        visit()
        expected.append(a(t) + L[t] - L[t + 1])
    return d, s, expected

def follow_head(x, expected):
    state = x
    for t, gexp in enumerate(expected):
        visit()
        if state <= 0 or state % 2 == 0:
            return {"passed": False, "first_failure": "nonpositive_or_even_state", "phase": t}
        y = 3 * state + 1
        gact = v2(y) - 1
        if gact != gexp:
            return {
                "passed": False,
                "first_failure": "gap_mismatch",
                "phase": t,
                "expected_gap": gexp,
                "actual_gap": gact,
            }
        state = y >> (gact + 1)
    return {"passed": True, "end_state": state, "phases_checked": len(expected)}

def row_gate(n, u, eps_lo, eps_hi):
    z = n - u
    # nearest-upper certification
    if not (eps_lo > 0 and eps_hi < 1):
        return {"invalid": "epsilon interval does not certify 0<epsilon<1"}
    # delta=2^epsilon-1 with x=ln2*epsilon and x <= delta <= x/(1-x)
    ln2_lo, ln2_hi = LN2
    xlo = ln2_lo * eps_lo
    xhi = ln2_hi * eps_hi
    if not (0 < xlo <= xhi < 1):
        return {"invalid": "exp bound precondition failed"}
    delta_lo = xlo
    delta_hi = xhi / (1 - xhi)
    M_lo = Fraction(u, 1) / (6 * delta_hi)
    M_hi = Fraction(2 * u, 1) / (3 * delta_lo)

    possible = []
    started = False
    for t in range(2, MAX_PREFIX_T + 1):
        visit()
        Uprev = ((t - 1) * z) // u
        Ut = (t * z) // u
        if Ut - Uprev != 1:
            continue
        mt = t + Ut
        j = mt - 1
        H = 1 << j
        if not started and H > M_lo:
            started = True
        if started:
            possible.append(t)
        if started and H > M_hi:
            break
    if not possible or len(possible) > 12:
        return {
            "invalid": "coarse M interval failed to localize t0",
            "possible_t0_count": len(possible),
            "M_lo": frac_summary(M_lo),
            "M_hi": frac_summary(M_hi),
        }

    entries = []
    for t0 in possible:
        visit()
        Ut = (t0 * z) // u
        mt = t0 + Ut
        j0 = mt - 1
        c = Ut - 1
        rhoP = mechanical_prefix_rho(n, u, t0)
        mod = 1 << j0
        inv3 = pow(pow(3, t0, mod), -1, mod)
        xc = (-rhoP * inv3) % mod
        if xc < (1 << 71):
            disp = "empty_below_basin"
        elif Fraction(xc, 1) > M_hi:
            disp = "empty_above_M_upper"
        elif Fraction(xc, 1) <= M_lo:
            disp = "definite_inside_coarse_window"
        else:
            disp = "ambiguous_vs_M"
        ent = {
            "t0": t0, "c": c, "j0": j0, "xc": xc,
            "xc_bits": xc.bit_length(), "xc_mod3": xc % 3,
            "disposition": disp,
        }
        if disp == "definite_inside_coarse_window":
            if xc % 3 == 0:
                ent["head"] = {"passed": False, "first_failure": "root_divisible_by_3"}
            else:
                d, s, expected = fixed_head(n, u, t0)
                ent["fixed_head_d"] = d
                ent["fixed_head_s"] = s
                ent["head"] = follow_head(xc, expected)
        entries.append(ent)

    if all(e["disposition"].startswith("empty_") for e in entries):
        overall = "certified_empty_for_all_possible_t0"
    elif len(entries) == 1 and entries[0]["disposition"] == "definite_inside_coarse_window":
        overall = "definite_unique_candidate"
    else:
        overall = "unresolved_coarse_M_or_t0"
    return {
        "M_lo": frac_summary(M_lo),
        "M_hi": frac_summary(M_hi),
        "possible_t0": entries,
        "overall": overall,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    set_limits()

    global LN2
    LN2 = ln_bounds_int(2)
    ln3 = ln_bounds_int(3)
    lam_lo = ln3[0] / LN2[1]
    lam_hi = ln3[1] / LN2[0]
    if not lam_lo < lam_hi:
        raise RuntimeError("bad lambda interval")

    cf_lo = cf_terms(lam_lo)
    cf_hi = cf_terms(lam_hi)
    common = []
    for a, b in zip(cf_lo, cf_hi):
        if a != b:
            break
        common.append(a)
    conv = convergents(common)

    rows = []
    pairs_seen = 0
    for i in range(1, len(conv)):
        p, q = conv[i]
        P, Q = conv[i - 1]
        cur = Fraction(p, q)
        prev = Fraction(P, Q)
        if not (cur > lam_hi and prev < lam_lo):
            continue
        if p * Q - q * P != 1:
            raise RuntimeError("upper/lower determinant is not +1")
        pairs_seen += 1
        t, elo, ehi, n, u = minimal_t(p, q, P, Q, lam_lo, lam_hi)
        if u < MIN_U:
            continue
        if u > MAX_U:
            break
        if math.gcd(n, u) != 1:
            raise RuntimeError("HC4 row not coprime")
        gate = row_gate(n, u, elo, ehi)
        rows.append({
            "pair_index": i,
            "upper": [p, q], "lower": [P, Q], "t": t,
            "n": n, "u": u, "z": n-u,
            "epsilon_lo": frac_summary(elo),
            "epsilon_hi": frac_summary(ehi),
            "criticality_product_lo": frac_summary(elo * elo * u),
            "criticality_product_hi": frac_summary(ehi * ehi * u),
            "gate": gate,
        })
        os.makedirs(os.path.dirname(args.output), exist_ok=True)
        checkpoint = {
            "status": "checkpoint", "rows": rows, "visits": visits,
            "cf_common_terms": len(common), "pairs_seen": pairs_seen,
        }
        with open(args.output + ".checkpoint.json", "w") as f:
            json.dump(checkpoint, f, indent=2)
        if len(rows) >= MAX_ROWS:
            break

    result = {
        "status": "passed",
        "limits": {
            "min_u": MIN_U, "max_u": MAX_U, "max_rows": MAX_ROWS,
            "max_visits": MAX_VISITS, "series_N": SERIES_N,
        },
        "lambda_interval": {"lo": frac_summary(lam_lo), "hi": frac_summary(lam_hi)},
        "cf_common_terms": len(common),
        "pairs_seen": pairs_seen,
        "rows": rows,
        "visits": visits,
    }
    with open(args.output, "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps({
        "status": "passed", "rows": len(rows), "visits": visits,
        "outcomes": [r["gate"].get("overall", r["gate"].get("invalid")) for r in rows],
        "u": [r["u"] for r in rows],
    }))

if __name__ == "__main__":
    main()
