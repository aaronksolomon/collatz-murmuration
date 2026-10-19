# FIR5/11 — preregistered short-selected-prefix three-observation calibration

**Author:** FIR5, 2026-10-18 America/Los_Angeles. **Status at creation:** preregistered before any FIR5/11 finite executable candidate test. **Remit:** investigate CPR1/08's partial-record variable-start objection beyond MAPLE-M16's unselected reset, not to infer FR05 exclusion.

## Frozen domain and execution plan

Fix the adopted FR04 row \((u,z)=(137528045312,80448749305)\), local absolute index \(s=u/2\), canonical initial height \(h_s=3\), and a *true local* reset packet with 30 consecutive exponent-one edges, then \(e_{s+30}=2\), \(e_{s+31}=1\) (hence a first following reset at \(s+31\), corresponding to local \(r=30,\ell=1,Q=0\)). For the exact integer source family
\[
X_s(t)=2^{31}(5+8t)-1,\quad 0\le t\le255,\quad t\in\mathbb Z,
\]
run the actual accelerated positive-odd Collatz map for exactly **35 outgoing edges** per \(t\). Check the frozen 30,2,1 prefix; retain only candidates with \(3\nmid X_s(t)\), so a positive odd incoming predecessor with exponent two or three exists, and with nonnegative canonical heights under \(B_s=s+\lfloor sz/u\rfloor-3\) on the entire incoming-one/outgoing-35 local path.

For every retained candidate record, set the three further observations to the **exact** valuations \((e_{s+32},e_{s+33},e_{s+34})\). Compare exact target triples from \(\{1,2,3,4\}^3\) only. For each contiguous integer \(t\)-window \([a,a+5]\subseteq[0,255]\), test if all three two-observation conjunctions are nonempty among the **same** retained records but the three-observation conjunction is empty. Return at most the lexicographically first such window/target after first minimizing the three selected witness indices' diameter; if no result, retain full null and do not increase the bounds automatically. Also check the exact source/word calculations of reported witnesses independently by algebra in the work file.

A "successful" result is a **finite local partial-observation counterconfiguration** only. It will not prove one actual FR04 root/head attaches these source integers, nor original ARR selection, H8, 27–44 coverage, any target-scale matching or an occupied-capacity upper. It is useful only if a separate analytic construction places the *entire six-point t-window* inside one genuine-scale root-clock strip **without an artificially narrower numerical source cut** and preserves the incoming reset marker and physical floor.

**Resources:** Python 3 standard library, at most 256 initial integers, 35 accelerated steps each, at most 250 windows and 64 triples per window; exact Python integer arithmetic; no full-cycle enumeration, external jobs, Lean/Lake or repeated enlargement. Runtime environment the ChatGPT container's local Python interpreter (or equivalent). **Fixed successor:** if no candidate, return scoped finite limitation and pivot to analytic root–code attachment; if candidate, prove exact integer valuations, prefix/canonical gate, root-clock embedding and identify the earliest missing genuine FR04 gate. No theorem follows from counts alone.

## Execution outcome

To be appended only after the bounded run.

**Executed 2026-10-18, same preregistered finite limits.** Standard-library CPython via local container: 256 \`t\` values, exactly 35 true outgoing odd steps per non-divisible-by-three source; finite 6-consecutive-index windows and \(\{1,2,3,4\}^3\) target observations. No expanded domain, compilation, network search or full-orbit scan. All arithmetic integer-exact. Of the 256 source parameters, **170** pass \(3\nmid X_s\) and the local canonical-height test (the 30,2,1 prefix passes for every parameter). The exhaustive finite discriminator recorded **55 witness-tuple/window/target entries**. Lexicographically selected after minimizing witness-index diameter:

\[
\boxed{a=9,\quad (A,B,C)=(1,1,1),\quad
t_{\mathrm{AB}}=11,\quad t_{\mathrm{AC}}=13,\quad t_{\mathrm{BC}}=14.}
\]

| \(t\) | Exact source \(2^{31}(5+8t)-1\) | \((e_{s+32},e_{s+33},e_{s+34})\) | Minimum local height | Last six exponents \(e_{s+29},\ldots,e_{s+34}\) |
|---:|---:|---|---:|---|
| 11 | 199715979263 | (1,1,3) | 3 | (1,2,1,1,1,3) |
| 13 | 234075717631 | (1,2,1) | 3 | (1,2,1,1,2,1) |
| 14 | 251255586815 | (3,1,1) | 3 | (1,2,1,3,1,1) |

**Executed algorithm (equivalent standard-library listing; no trajectory sampling):**

~~~python
from itertools import product

u, z = 137528045312, 80448749305
valid = []
for t in range(256):
    X0 = (2**31) * (5 + 8*t) - 1
    if X0 % 3 == 0:
        continue
    X, es, total, minimum = X0, [], 0, 3
    for j in range(35):
        v = 3*X + 1
        e = (v & -v).bit_length() - 1
        X = v >> e
        es.append(e)
        total += e-1
        height = 3 + (u//2 + (j+1)*z)//u - total
        minimum = min(minimum, height)
    assert tuple(es[:32]) == (1,)*30 + (2,1)
    if minimum >= 0:
        valid.append((t, X0, tuple(es[32:35]), minimum, tuple(es)))
by_t = {v[0]: v for v in valid}
results = []
for a in range(251):
    window = [by_t[t] for t in range(a,a+6) if t in by_t]
    for target in product(range(1,5), repeat=3):
        if any(v[2] == target for v in window):
            continue
        A, B, C = target
        ab = [v for v in window if v[2][:2] == (A,B)]
        ac = [v for v in window if v[2][0] == A and v[2][2] == C]
        bc = [v for v in window if v[2][1:] == (B,C)]
        for v1, v2, v3 in product(ab, ac, bc):
            indices = (v1[0], v2[0], v3[0])
            results.append((max(indices)-min(indices), a, target, indices))
results.sort()
print(len(valid), len(results), results[0])
~~~

Output: \`170 55 (3, 9, (1, 1, 1), (11, 13, 14))\`.

**Postrun exact arithmetic audit for the proposed analytic root-clock embedding, not a second search:** With \(S=2^{34}\), the exact rational comparison
\[
\frac{89\cdot11}{10^{14}}(2^{73}-2^{60}-13)
> 5S+2^{29}=86436216832
\]
has left-hand floor \(92452648633\); margin floor \(6016431801\). Also \(192S/11<2^{60}\) and \(\frac{89}{10^{14}}(2^{73}-2^{60}-13)>21218888209/10\). These elementary bounds are checked by cross multiplication and appear as analytic proof steps in the accompanying owned work; the executed finite panel alone supplies no original FR04 target-covering claim.

**Disposition:** successful at the declared *partial-observation calibration* discriminator. Exact symbolic proof, modulo-64/8 classification, one actual coarse-root clock-window construction and the omitted full FR04 root/head/ARR inclusion are documented in FIR5/11 work. No enlargement is authorized by this outcome.
