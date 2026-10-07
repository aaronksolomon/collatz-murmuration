# MAPLE02 / 17 — independent audit of saturation capacity on the selected bulk population

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 05:52 UTC / 2026-10-06 22:52 PDT.
- Reviewer role: **internal MAPLE02 helper, independent noncoauthor reviewer**. No new FR02 identity, reservation, or claim is made.
- Owning lineage: MAPLE02, immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Disposition: **accepted**, with the selected-population, exact-code, and information-scope qualifications below.
- Method: primary-source inspection and analytic proofs only. No research program, prefix enumeration, experiment, or remote mutation.

## 1. Sources and prior ownership

All source paths are under `docs/research/integer-admissibility/coordination/rounds/fr02/`.

The first four sources below were directly read at commit `c9a4b3ef0fe694209f9f5cdadef93e0a725593be`; their blobs agree with the previously pinned sources.

| Source | Immutable blob | Use |
| --- | --- | --- |
| `2026-10-06-fr02-FIR02-20-work.md` | `e91723db503ead2f6ebd66521f751bcc2e7b08f2` | PC2.1 first-disagreement valuation and PC2.2 saturated-prefix quotient |
| `2026-10-06-fr02-MAPLE02-11-work.md` | `3221aadc05c17afb33c8d1525c7a60adcbe3989d` | PC.1–PC.2 actual bulk mechanical-cell width; common-root and information guards |
| `2026-10-06-fr02-ASPEN02-12-work.md` | `f061f2dad585bed9a1c15f21e59cbe29f6845738` | ARR10 actual selected population, cone, and exact mechanical55 partition |
| `2026-10-06-fr02-ASPEN02-13-work.md` | `fb85285a371a89f0198e21088cece11fd7423996` | ARR11.1 and ARR11.6 retain that population and its compulsory weight |
| `fr02-direct.md` | `c58ea2b48bbd69749294a8dd021af32f78776170` | Previously checked canonical heights, actual integer orbit, least odd period, root range, and all-head scope |

FIR20 owns the saturation quotient and its finite binomial sum. MAPLE11 owns the bulk-cell width transfer and prior actual-prefix capacity. The reviewed addition combines those prior ingredients with a uniform two-parity estimate and the cone-dependent height sum to restrict the same selected positive-run length. No novelty is claimed for the first-disagreement law or the saturated code itself.

The proof does not import FIR's selected clock slab, its height restrictions, its fixed return rung, or its matching. Only the general quotient is transferred to the independently licensed MAPLE bulk interval.

## 2. The unchanged actual population and its source interval

Retain ASPEN ARR10/ARR11's single actual population $\mathcal A_{\ell_*}$. Its relevant properties are

```math
W(\mathcal A_{\ell_*})
>\frac{583575000}{68}>8{,}581{,}985,
\qquad
2\ell_*+5Q\le3r+29,
\qquad
1\le r\le47,\quad 0\le h\le9.
```

Here $r$ is the initial zero-gap run, $\ell_*$ is the complete following positive-run length, and $Q$ is its nonnegative total excess above exponent two. The actual population, inherited conditions, and weight lower bound are not replaced by an independently selected packet.

Partition by $(h,r,\chi_{55})$. Each exact mechanical55 cell lies inside one incoming mechanical54 cell. MAPLE11 PC.2 therefore supplies one ordinary numerical interval $I$ for the actual source states with

```math
\operatorname{diam}I<2^{h+70}.
```

Zero is a cut of the incoming-factor partition, so this is one ordinary interval, with no uncharged angular-wrap component. Its proof uses the full licensed root range and no minimum-root hypothesis.

There are 56 exact mechanical55 cells. Each actual source carries canonical weight

```math
w_t<2^{-h}.
```

Thus a count bound inside one cell gives an actual canonical-weight bound directly; no residue-density product or independent sampling assumption is introduced.

## 3. Saturation erases the stopping entry and all continuations

Write the exact positive-run exponents as $2+d_1,\ldots,2+d_{\ell_*}$ with $d_i\ge0$, and put $S_j=\sum_{i=1}^j d_i$, $S_0=0$. Set

```math
H=h+70,\qquad L=H-r.
```

For two exact words first differing at positive entry $j$, their common prior exponent total is

```math
B_{\mathrm{prev}}=r+2(j-1)+S_{j-1}.
```

At that entry, odd actual successor states imply that the difference of the two predecessor states has exact two-adic valuation $2+\min(d_j,d'_j)$. Pulling back through the common prefix gives

```math
v_2(X-X')
=r+2j+S_{j-1}+\min(d_j,d'_j).
```

This is the FIR20 PC2.1 law in the present coordinates.

Stop at the first $j$ such that

```math
2j+S_j\ge L.
```

A code retains $d_1,\ldots,d_{j-1}$ and one terminal saturation symbol. It does **not** retain the exact value of $d_j$ or any later entry. For fixed retained prefix sum $s=S_{j-1}$, every allowed stopping entry satisfies

```math
d_j\ge\tau,\qquad \tau=\max(0,L-2j-s).
```

All such entries, together with all their continuations, give a single source residue modulo $2^H$. To check this without assuming a later disagreement, the actual state $U$ just before the stopping edge satisfies

```math
3U+1\equiv0\pmod{2^{2+\tau}}.
```

The common prefix consequently makes every difference of source states divisible by

```math
2^{B_{\mathrm{prev}}+2+\tau},
\qquad
B_{\mathrm{prev}}+2+\tau
=r+2j+s+\tau\ge H.
```

The interval width is strictly below $2^H$, so one code contains at most one distinct actual source state. Least odd period converts this to at most one actual source phase.

This argument explicitly covers equal stopping entries with different tails, equal complete words, and distinct oversized stopping entries. It does not assert that every formal code has an integer realization.

## 4. The exact code-count upper bound

Fix an upper excess cap $Q$. If first saturation occurs at $j$, then

```math
\left\lceil\frac{L-Q}{2}\right\rceil
\le j\le
\left\lfloor\frac{L+1}{2}\right\rfloor,
\qquad
0\le S_{j-1}\le\min(Q,L-2j+1).
```

The upper bound on $S_{j-1}$ expresses failure to saturate at $j-1$. Nonnegative entries make every earlier prefix unsaturated as well. The lower bound on $j$ ensures the required stopping excess can fit under the total cap.

Counting the possible retained prefixes by the standard composition identity gives FIR20's bound

```math
N(L,Q)=
\sum_{j=\lceil(L-Q)/2\rceil}^{\lfloor(L+1)/2\rfloor}
\binom{\min(Q,L-2j+1)+j-1}{j-1}.
```

Under the application below, $L\ge23$, $Q\le7$, and the lower index is at least eight. No empty-prefix convention at $j=1$ is required.

This counts a possible overcollection of codes. A code with no actual continuation remains harmless in an upper bound. It covers the union of every actual total excess at most $Q$, rather than summing capacities once for each exact excess value.

## 5. Uniform bound: the two parity cases

For $L\ge23$ and $0\le Q\le7$, put

```math
S=\left\lfloor\frac{L+Q}{2}\right\rfloor.
```

Then $S-Q\ge8$.

If $L+Q=2S+1$ is odd, the code sum is

```math
N(L,Q)=
\binom SQ+\binom{S-1}{Q-2}
+\binom{S-2}{Q-4}+\cdots,
```

where the sum stops before the lower index becomes negative.

For consecutive terms of this form the ratio is

```math
\frac{\binom{n-1}{k-2}}{\binom nk}
=\frac{k(k-1)}{n(n-k+1)}.
```

As the series progresses, both $k/n$ and $(k-1)/(n-k+1)$ decrease. Every ratio is therefore at most

```math
\rho=\frac{Q(Q-1)}{S(S-Q+1)}
\le\frac{Q(Q-1)}{9(Q+8)}
\le\frac{42}{135}<\frac13.
```

The middle inequality uses $S-Q\ge8$. It is not necessary, or uniformly true, that the denominator $S(S-Q+1)$ alone be at least 135 for every smaller $Q$.

If $L+Q=2S$ is even and $Q\ge1$, the first two code terms combine:

```math
\binom{S-1}{Q}+\binom{S-1}{Q-1}
=\binom SQ.
```

The remaining terms start with $\binom{S-2}{Q-3}$. For $Q\ge3$, the first-tail ratio to the combined leading term is

```math
\frac{\binom{S-2}{Q-3}}{\binom SQ}
=\frac{Q(Q-1)}{S(S-Q+1)}
 \frac{Q-2}{S-1}
\le\rho.
```

Subsequent ratios again have the displayed $(n,k)$ form and are no larger than $\rho$. For $Q=1,2$ this tail is empty; for $Q=0$ the entire sum is one.

Both parities consequently satisfy

```math
N(L,Q)
\le\frac{\binom SQ}{1-\rho}
<\frac32\binom SQ.
```

The proposed non-strict upper bound with coefficient $3/2$ is therefore valid, including $Q=0$.

## 6. All-height weight sum

For fixed $r$ and excess cap $Q$, set

```math
S_h=\left\lfloor\frac{70-r+h+Q}{2}\right\rfloor,
\qquad
S_0=\left\lfloor\frac{70-r+Q}{2}\right\rfloor.
```

Then $S_h\le S_0+\lceil h/2\rceil$ and $S_0-Q\ge8$. The consecutive binomial ratio is bounded by

```math
\frac{\binom{S_0+j+1}{Q}}{\binom{S_0+j}{Q}}
=1+\frac{Q}{S_0+j+1-Q}
\le1+\frac79=\frac{16}{9}.
```

Summing the actual weight capacities over all ten heights gives

```math
\begin{aligned}
\sum_{h=0}^{9}2^{-h}N(70-r+h,Q)
&<
\frac32\binom{S_0}{Q}
 \sum_{h=0}^{\infty}2^{-h}(16/9)^{\lceil h/2\rceil}\\
&=
\frac32\binom{S_0}{Q}
 \left[1+3\sum_{j\ge1}(4/9)^j\right]\\
&=\frac{51}{10}\binom{S_0}{Q}.
\end{aligned}
```

The geometric factor is exactly $17/5$. The finite height range and actual weight inequality justify the strict capacity conclusion.

## 7. Contradiction on the selected face of length at least 66

Assume $\ell_*\ge66$. The unchanged cone gives

```math
35\le r\le47,\qquad
Q\le Q_r:=\left\lfloor\frac{3r-103}{5}\right\rfloor\le7.
```

For every height and renewal length in this range,

```math
23\le L=h+70-r\le44.
```

Saturation occurs by $\lceil L/2\rceil\le22<66\le\ell_*$. Thus every stop occurs strictly within the actual positive run. In particular no later root crossing, change of renewal type, or unseen final successor is needed in the code proof.

With $S_0=\lfloor(70-r+Q_r)/2\rfloor$, the analytic sum over the thirteen possible renewal lengths is

```math
\begin{aligned}
\sum_{r=35}^{47}\binom{S_0}{Q_r}
={}&\binom{17}{0}
+2\binom{17}{1}
+\binom{17}{2}
+\binom{16}{2}
+\binom{16}{3}\\
&+2\binom{16}{4}
+\binom{16}{5}
+\binom{15}{5}
+\binom{15}{6}
+2\binom{15}{7}\\
={}&1+34+136+120+560+3640+4368+3003+5005+12870\\
={}&29{,}737.
\end{aligned}
```

This is a finite symbolic grouping of the cone bounds, not an enumeration of exponent words, aggregate types, residues, or possible integer states.

After summing all 56 mechanical55 cells, the selected population would satisfy

```math
W(\mathcal A_{\ell_*})
<56\cdot\frac{51}{10}\cdot29{,}737
=8{,}492{,}887.2
<8{,}581{,}985.
```

This contradicts the unchanged actual lower weight. Therefore

```math
\boxed{\ell_*\le65.}
```

## 8. Seam, weight, and information qualifications

The argument charges each actual start once within its unique $(h,r,\chi_{55})$ cell. All ten heights and all 56 exact mechanical55 cells are included. The dyadic count is converted using the weight of the source start, not the renewal endpoint.

The canonical root is a reset: the licensed height equations give $e_0=1$ and $e_{u-1}=2+L_{u-1}\ge2$. No root-minimum assumption is made. A complete positive run can end at that root, but its stopping index here is strictly earlier than its end. Thus the inspected actual prefix remains before the seam. The bulk interval proof remains valid across the complete licensed root range and every allowed head.

The positive alphabet is unrestricted except for the already licensed total-excess cap. Formal code feasibility, complete future-word feasibility, and global closure are not asserted. No gain is charged twice against a separate renewal or residue resource.

At the conditioned numerical interval scale, a saturated code can locate at most one actual state. This is a capacity proof, not a claim that the code is a proper nonreconstructive decoder. The bound does not require reconstruction or enumeration of that state.

The conclusion restricts the **same heavy selected length** $\ell_*$ used by ARR10/ARR11. It does not assert that every positive run of a genuine cycle has length at most 65. No independent FIR slab or pair family has been identified with this population, and no full FR02 row exclusion follows.

