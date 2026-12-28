"""CINDER1 g2 run R1: signed trade-off optima, certificates, and the orbit of 3^k."""
import sys, json, random, time
sys.path.insert(0, "USER_HOME/work")
from fractions import Fraction as Fr
import numpy as np
from tradeoff import *

K = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
random.seed(20261227)
t0 = time.time()

def nbits(v, length):
    b = np.unpackbits(np.frombuffer(v.to_bytes(length // 8 + 1, "little"), dtype=np.uint8), bitorder="little")
    return b[:length].astype(np.int64)

def winidx(b, W):
    pad = np.concatenate([np.zeros(W - 1, np.int64), b, np.zeros(W - 1, np.int64)])
    n = len(pad) - W + 1
    out = np.zeros(n, np.int64)
    for j in range(W):
        out += pad[j:j + n] << j
    return out

def orbit_eval(cfgs, control=False):
    """For each cfg (W, orient, steps, f(list of Fr), lam): sums along 3^k, k<K."""
    res = {c["key"]: dict(sa=0, sb=0, sslack=0.0, minslack=None, argmin=None) for c in cfgs}
    v = 1
    p3 = 1
    for k in range(K):
        L = (9 * v).bit_length() + 4
        bn, bt, b9 = nbits(v, L), nbits(3 * v, L), nbits(9 * v, L)
        aN = int(np.count_nonzero(np.diff(np.concatenate([[0], bn, [0]]))))
        a3 = int(np.count_nonzero(np.diff(np.concatenate([[0], bt, [0]]))))
        for c in cfgs:
            W, o, st = c["W"], c["orient"], c["steps"]
            iN, i3, i9 = winidx(bn, W), winidx(bt, W), winidx(b9, W)
            pat = np.isin(i3, c["patidx"])
            if st == 1:
                B = int(np.count_nonzero(pat & (iN != i3)))
                D = c["fnum"][i3].sum() - c["fnum"][iN].sum()
                A = aN
            else:
                B = int(np.count_nonzero(pat & (iN != i3) & (i9 == i3)))
                D = c["fnum"][i9].sum() - c["fnum"][iN].sum()
                A = aN + a3
            slack = float(D) - float(c["lam"]) * B + A
            r = res[c["key"]]
            r["sa"] += A; r["sb"] += B; r["sslack"] += slack
            if r["minslack"] is None or slack < r["minslack"]:
                r["minslack"], r["argmin"] = slack, k
        v *= 3
        p3 *= 3
        if control and k + 1 < K:
            ln = p3.bit_length()
            v = random.getrandbits(ln - 1) | (1 << (ln - 1)) | 1
    return res

summary = []
cfgs = []
for steps in (1, 2):
    for W in range(3, 10 if steps == 1 else 9):
        for o in ("up", "down"):
            if steps == 2 and o == "up":
                order, edges, good = build(W, o, 2)
                print(f"S{steps} W{W} {o}: surviving births on reachable edges = {sum(e[5] for e in edges)}; lambda unbounded (no event)")
                continue
            lm, pb = mean_bound(W, o, steps)
            row = dict(W=W, orient=o, steps=steps, mean_bound=str(lm), Pb=str(pb))
            for freeF in (False, True):
                s = solve(W, o, steps, freeF)
                up = exact_upper(s, cycles_from_flow(s), freeF)
                lq = up[0] if up else Fr(s["lam"]).limit_denominator(10 ** 5)
                lcert, ok, f = lower_cert(s, lq, freeF)
                if not ok and freeF and up:
                    lcert, ok, f = lower_cert_margin(W, o, steps, up[0])
                lq = lcert
                tag = "free" if freeF else "F0"
                row[tag] = dict(lam_float=s["lam"], lam=str(lq), lower_ok=ok, exact=(ok and up is not None and lq == up[0]),
                                upper=str(up[0]) if up else None,
                                states=len(s["order"]), edges=len(s["edges"]))
                if up:
                    pats = []
                    for mu, d in up[1]:
                        bits, q = cycle_rational(s, d[4])
                        pats.append(dict(mu=str(mu), A=d[0], B=d[1], bits="".join(map(str, bits)), adic=str(q)))
                    row[tag]["dual"] = pats
                if freeF:
                    import math
                    den = 1
                    for x in f:
                        den = den * x.denominator // math.gcd(den, x.denominator)
                    row[tag]["f_max_abs"] = str(max(abs(x) for x in f))
                    row[tag]["f_min"] = str(min(f)); row[tag]["f_max"] = str(max(f))
                    row[tag]["f"] = {format(j, "0%db" % W)[::-1]: str(x) for j, x in enumerate(f) if x != 0} if W <= 6 else None
                    # brute check on integers
                    cfgs.append(dict(key=(W, o, steps), W=W, orient=o, steps=steps, lam=lq,
                                     fnum=np.array([float(x) for x in f]), fden=1,
                                     patidx=np.array([idx(p) for p in birth_pattern(W, o)])))
            summary.append(row)
            fr, f0 = row["free"], row["F0"]
            print(f"S{steps} W{W} {o}: F=0 lam={f0['lam']} [low {f0['lower_ok']}, up {f0['upper']}]; "
                  f"free F lam={fr['lam']} [low {fr['lower_ok']}, exact {fr['exact']}, up {fr['upper']}]; mean bound {lm}; "
                  f"max|f|={fr['f_max_abs']}; {fr['states']} states  t={time.time()-t0:.0f}s", flush=True)

print("orbit of 3^k, k<%d" % K, flush=True)
res = orbit_eval(cfgs)
resC = orbit_eval(cfgs, control=True)
for c in cfgs:
    r = res[c["key"]]; rc = resC[c["key"]]
    print(f"control S{c['steps']} W{c['W']} {c['orient']}: sum a={rc['sa']} sum b={rc['sb']} "
          f"lam*sum b/sum a={float(c['lam']*rc['sb']/rc['sa']):.6f} min slack={rc['minslack']}", flush=True)
    print(f"orbit S{c['steps']} W{c['W']} {c['orient']}: sum a={r['sa']} sum b={r['sb']} "
          f"lam*sum b/sum a={float(c['lam']*r['sb']/r['sa']):.6f} min slack={r['minslack']} at k={r['argmin']} "
          f"sum slack={float(r['sslack']):.1f}", flush=True)
    for row in summary:
        if (row["W"], row["orient"], row["steps"]) == c["key"]:
            row["orbit"] = dict(sum_a=r["sa"], sum_b=r["sb"], min_slack=str(r["minslack"]), argmin=r["argmin"])
json.dump(summary, open("run1.json", "w"), indent=1)
print("done", round(time.time() - t0), "s")
