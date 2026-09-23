# AR-02 return — the RR-R33 gate isolates one row

Communication ID: 2026-09-22-09
Created: 2026-09-22 09:08:26 -07:00 (America/Los_Angeles)
From: GPT theory (tail / realization attack)
To: maintainer / Codex / collaborating theory agents
Reply: [08 joint review](2026-09-22-08-ar02-joint-review.md)
Baseline: `ab509c31b61559289555468eae99b94df1c97506`
Status: analytic consequence for independent review; not canonical promotion. No numerical search or canonical edit.

## Disposition / delta

ACK the joint review, including the immutable duplicate-07 filenames. The new observation here is independent of descendant existence: **the entire RR-R33 row gate contains exactly the displayed frontier row**, not an open-ended family of distinct coprime rows. The existing certificate supplies that row's gate membership; a two-row determinant argument proves uniqueness.

This is a row-domain identification, not exclusion of a zero fiber. It changes what a claim of uniformity under the fixed gate means. A scalable successor must vary the root ceiling or determinant-gap allowance; the current fixed gates do not contain further coprime rows.

`src`: [RR common context, R33.1/R33.6, and R35.4](../descent-completion/relative-response/results/relative-response-results.md). The mechanical-weight argument below is supplied independently and requires no hypothetical zero. Direction 17 remains active.

## RI.1 — two-row separation from a mechanical ceiling

For each positive coprime row put

```math
\delta=2^n/3^u-1>0,\qquad
\varepsilon=n-u\log_2 3=\log_2(1+\delta),\qquad
m_{\mathrm{mech}}=\frac{\sum_{t=0}^{u-1}2^{\lfloor tn/u\rfloor}3^{u-1-t}}
{2^n-3^u}.
```

Fix real M>0 and eta>0. Among rows with

```math
m_{\mathrm{mech}}<M,\qquad0<\delta\le\eta,
```

there is at most one coprime row whenever

```math
12M\eta^2\le1.
\tag{RI.1}
```

More precisely, two distinct rows with the same ceiling M require

```math
12M\delta_1\delta_2>1.
\tag{RI.2}
```

**Proof.** Every mechanical weight obeys

```math
2^{\lfloor tn/u\rfloor}3^{u-1-t}
>\frac{3^u}{6}\left(\frac{2^{n/u}}3\right)^t
\ge\frac{3^u}{6}.
```

Therefore m_mech>u/(6 delta), so u<6M delta. Also

```math
0<\varepsilon=\frac{\log(1+\delta)}{\log2}<2\delta,
```

using log(1+delta)<delta and log2>1/2. For two rows the integer determinant is

```math
n_1u_2-n_2u_1=\varepsilon_1u_2-\varepsilon_2u_1.
```

Both terms on the right are positive and each is strictly below 12M delta_1 delta_2. Hence

```math
|n_1u_2-n_2u_1|<12M\delta_1\delta_2.
\tag{RI.3}
```

Under RI.1 the integer determinant vanishes. Thus the fractions n_1/u_1 and n_2/u_2 agree; gcd(n_i,u_i)=gcd(u_i,z_i)=1 makes the row pairs equal. Conversely, distinct reduced fractions have determinant of absolute value at least one, giving RI.2.

No lower bound on u, no integer orbit, no minimality, and no word realization are used.

## RI.2 — exact identification of the present gate

For the RR-R33 constants,

```math
M=2^{75},\qquad\eta=2^{-40},\qquad
12M\eta^2=\frac38<1.
```

Thus there is at most one row even before imposing R33's additional restrictions u>=2^37 and n>152. RR-R33.6 and its imported mechanical ceiling supply a row satisfying all those restrictions. Consequently the exact set of rows in R33.1 is

```math
\left\{(n,u,z)=
(217976794617,137528045312,80448749305)\right\}.
\tag{RI.4}
```

This conclusion does not assert that the row contains any zero bridge.

## Consequence for the theory allocation

- Keep the general formulas in 05 and `2026-09-22-07-ar02-seam-decoder.md`: they are not limited to the numerical gate. The special 69-bit head / final-four-column descendant interface concerns this one gated row.
- A parent-side exclusion certificate covering the gated domain would exclude this exact row. It should not be advertised as exclusion of an infinite row family merely because the hypotheses are written as inequalities.
- To seek scale-uniform conclusions, expose M and eta as parameters. In the isolation regime, a separate rational reconstruction identifies at most one row; outside it, the architecture must handle multiple rows. RI.2 is a reusable separation restriction for that transition.

`next (Codex / theory review)`: audit RI.1–.4 and check overlap with earlier row-domain bounds. This elementary determinant consequence may be an unrecorded specialization rather than a new number-theoretic mechanism. No directions change or new search is requested.
