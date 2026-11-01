# QUARTZ2/03 — Closest returns: height, detuning, time and valleys

**Date / remit:** 2026-11-01, America/Los_Angeles; actual maintainer resume of QUARTZ2 under the closest-native-return successor direction. General positive integer starts, words and times may vary. The fixed SR02 row remains a separate calibration/exclusion question.

**Identity:** QUARTZ2, continuing immutable claim QUARTZ2-63ce17aa-9aea-4043-875c-b711467f2523. [QUARTZ2/01](2026-10-30-sr02-QUARTZ2-01-work.md) and [QUARTZ2/02](2026-10-31-sr02-QUARTZ2-02-work.md) are frozen.

**Status:** working; Entries 1–3 are derived corollaries undergoing pinned independent review. No new research execution has occurred at this checkpoint. These are finite-path results, not a resolution of the all-time conjecture or a fixed-row exclusion.

**Next discriminator:** test whole-path versus selected-endpoint precision in a small preregistered matched-cylinder experiment, while continuing an independent attempt at an unbounded high-precision native construction. In particular, test whether later improvement occurs after a substantially lower valley.

## Orientation

The final descent of the earlier balanced construction need not be its closest return: a proper prefix can have a smaller positive detuning. Entry 1 gives the exact minimum over that whole constructed excursion. A standard lower bound for a linear form in log 2 and log 3 then proves that its finite-excursion Q tends to zero, even along the earlier family with relative endpoint error tending to zero. This does not bound the all-time Q.

Entries 2–3 separate the remaining variables for arbitrary native paths. A sufficiently precise return in logarithmic time must pass through a small valley; independently, uniformly over every native word, precision tends to zero up to any horizon strictly below

\[
\frac{\log_2 3}{\log_2 3-1}\log_2X.
\]

This is an asymptotic corollary of classical affine and logarithm bounds. Fresh checkpoint intake found the same horizon already independently obtained in AGATE2/04 and the same time/height mechanism in JASPER2/06. These are convergent derivations, not three separate obstructions. The directly checked Matveev input licenses a polynomial detuning bound and the stated rate; no numerical constant is asserted. The coefficient is a necessary time threshold from these bounds, not a proved sharp native threshold. Later returns remain unrestricted. No numerical onset or improvement to the SR02 root cap is claimed.

## Sources and comparison at this checkpoint

| Source | Pinned revision / use |
|---|---|
| [SR02 operating contract](AGENTS.md) | Blob 488ce76846ffd624a0ed02f042157e6e38c874e9. |
| [Shared contract](../../AGENTS.md) | Blob 9ce23a306bac39e1cfa9bdbb33c1df78addf9bcb. |
| [Successor direction 02](sr02-direct-02.md) | Blob a65c27d89adb5642225fdb9d47a72893dcba026d; the measurement and current mission. |
| [Prior map](sr02-prior-map.md) / [heuristics](../../../reference/ia-structural-heuristics.md) | Blobs 9662953700f4b036a72ceb07c860b0ea72ed9b36 / 68e285fe54e550f9e28d12e1a68719548156783c. |
| [QUARTZ2/02, Entry 2](2026-10-31-sr02-QUARTZ2-02-work.md) | Final blob 514737650c76d625a2bf86266f62ea0635e9ee70. Reviewed Q3-C supplies one connected native path, its cylinder, first descent and peak. Entry 1 below adds the minimum over all its positive times through that descent. |
| [AGATE2/03](2026-10-31-sr02-AGATE2-03-work.md) | Blob 8744f5dbb1a9b6fa677f8b4055e806f5dcf5817d at intake. Fixed-row candidate map; its hypotheses are not transported to this general-start wave. |
| [AGATE2/04](2026-11-01-sr02-AGATE2-04-work.md) | Fresh checkpoint blob b28caa98be8d769835f87cc8a8aa1ee36b33df9a. CNR1–3 already give the same product/depth mechanism and logarithmic-time threshold, using Laurent's explicitly checked log-squared bound. CNR4 gives a complete all-time fixed minimizing-word benchmark. Read before publishing this checkpoint; convergence/absorption is recorded below. |
| [JASPER2/06](2026-11-01-sr02-JASPER2-06-work.md) | Fresh checkpoint blob 0c87fb9b2c81d7e7cb1e24c03a4881e62a406f2d. P1–P5 give the stronger harmonic-height formulation and the same descent/recovery alternative, with a separately stated Rhin source dependency. |
| [JASPER2/04](2026-10-31-sr02-JASPER2-04-work.md) | Blob d3715bc43ab238a6a5fd8b64cd5f441dde1d3220. Fixed-word shadow/disagreement controls and same-product absorption; no claim that their endpoints are optimal returns. |
| [Rozier–Terracol, Paradoxical behavior in Collatz sequences, arXiv v5](https://arxiv.org/html/2502.00948v5) | Version dated 2026-05-17. Theorem 2.4 already gives the extremal affine remainder used in Entry 3; Theorem 4.2 and §6 already combine products, low odd states and logarithmic approximation in their stated domains. Appendix B addresses positive miss one. These are strongest external comparisons, not imported basin computations or conjectures. |
| [Matveev, Izvestiya: Mathematics 64:6 (2000), 1217–1269](https://doi.org/10.1070/IM2000v064n06ABEH000314) | Theorem 2.1 / Corollary 2.3, directly read in the [primary English PDF](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=314&what=fullteng). Only the qualitative polynomial lower bound for fixed bases 2 and 3 is used. No new transcendence theorem or effective numerical constant is claimed. |

The repository comparison is against the directly relevant sources above and the prior map, not an assertion of external novelty. The product and affine identities below are existing identities. Their contributions here are scoped consequences for the new Q measurement and the experiment's discriminator.

## Entry 1 — Exact closest-return envelope on the earlier balanced excursion

**Status:** mathematical candidate, independent delta review pending; root author. The underlying Q3-C construction retains its previous independent reviews unchanged.

Write \(\lambda=\log_2 3\), let \(A\ge2\), and put

\[
N=\lceil A\lambda\rceil,\qquad f_j=\lfloor j\lambda\rfloor.
\]

The length-N word \(W_A\) has odd inputs at positions \(f_0,\ldots,f_{A-1}\). Let x be any positive native representative of its full cylinder with

\[
x\ge A2^N.
\tag{B1}
\]

In particular this includes Q3-C's \(x_A=r_A+z_A2^N\), where \(z_A\) is the first of A and A+1 producing a three-unit. The three-unit property is not needed for this entry. Write every actual prefix as

\[
T^s(x)=R_sx+B_s,\qquad R_s=3^{a_s}/2^s,\quad B_s\ge0.
\]

Q3-C proves that every proper state is strictly above x, the endpoint \(T^N(x)\) is below x, and

\[
0<B_N/x<\delta_A/3,\qquad
\delta_A=1-\frac{3^A}{2^N}>0.
\tag{B2}
\]

The same proof works under (B1), without restricting the lift to A or A+1. Define

\[
\kappa_j=\frac{3^j}{2^{f_j}}-1>0\quad(1\le j\le A),\qquad
\Delta_A=\min(\delta_A,\kappa_1,\ldots,\kappa_A).
\tag{B3}
\]

Then the exact finite-path closest distance is

\[
\boxed{
E_N(x)=\min\left(
\{\kappa_jx+B_{f_j}:1\le j\le A\},
\delta_Ax-B_N
\right).
}
\tag{B4}
\]

Consequently,

\[
\boxed{\frac23\Delta_A<\frac{E_N(x)}x
\le \Delta_A+\frac{2A}{3x}.}
\tag{B5}
\]

**Proof.** After j odd inputs, the largest proper prefix time retaining that count is \(f_j\), including \(f_A=N-1\) for the final count. Any earlier time with the same count differs by intervening even steps. Since those states are all above x and each even step reduces the state, its closest value in that count block is at \(f_j\). This covers every proper positive time; N supplies the negative residual. Hence (B4).

At \(f_j\), the normalized affine remainder is

\[
B_{f_j}=\frac{3^j}{2^{f_j}}
\sum_{t=0}^{j-1}\frac{2^{f_t}}{3^{t+1}}
<2j/3\le2A/3,
\]

because each summand is at most 1/3 and \(1<3^j/2^{f_j}<2\). Every proper residual is at least \(\Delta_Ax\). By (B2), the terminal miss is strictly greater than \(2\delta_Ax/3\), proving the lower bound in (B5). Evaluating whichever member attains the minimum in (B3), and using the displayed affine bound in the proper-prefix case, proves the upper bound. All minima concern this one native trajectory. No independently chosen word or endpoint is substituted.

### 1.1 Asymptotic implication for this whole excursion

There are constants \(c>0,C>0\), independent of A, such that

\[
\Delta_A\ge c(A+1)^{-C}.
\tag{B6}
\]

Indeed, apply the fixed-base logarithm bound in Entry 2 to \(j\log3-f_j\log2\) and to \(A\log3-N\log2\). Here all coefficient sizes are \(O(A)\), and all corresponding ratios lie between 1/2 and 2, so logarithmic and relative detuning differ by bounded factors.

It follows from (B1), (B5) and (B6) that

\[
0<Q(x;E_N(x))
\le\frac{C\log_2(A+1)+O(1)}{\log_2x}
\longrightarrow0
\quad(A\to\infty).
\tag{B7}
\]

The inequality is uniform over the allowed lifts in (B1), since \(\log_2x\ge N+\log_2A\). Thus earlier Q3-C's arbitrarily small relative endpoint error is compatible with vanishing normalized precision even when the whole first excursion is measured.

**Missing transfer:** \(E_*(x)\le E_N(x)\), so (B7) does not upper-bound \(Q(x;E_*(x))\). An arbitrarily close later return remains possible. Nor does this cover arbitrary small representatives of the same cylinder when (B1) fails.

**Strongest-prior disposition:** Q3-C's endpoint/peak construction is reused, not reproved as a new construction. The actual computational discriminator is the exact whole-excursion minimum (B4). Matveev supplies (B6); this is a corollary, not a new irrationality measure. The conclusion \(Q_N\to0\) is also absorbed by the general short-horizon theorem, because N is at most \(\log_2x\) under (B1); it is not counted as another exclusion.

## Entry 2 — Precision, return time and the minimum visited height

**Status:** author-derived corollary; independent semantic review and strongest-prior comparison pending. It applies to one actual finite native path, including a hypothetical exact return.

### 2.1 Classical fixed-base input

For some fixed \(c_0>0,C_0>0\), all integers \(k\ge1\) and \(0\le a\le k\) satisfy

\[
|a\log3-k\log2|\ge c_0(k+1)^{-C_0}.
\tag{L1}
\]

All logs in this entry are natural. For \(a=0\) this is elementary. Otherwise apply Matveev's Theorem 2.1 with the two fixed rational algebraic numbers 3 and 2 and coefficients a and -k. The logarithms are linearly independent by prime factorization. The number-field degree and algebraic heights are constants, while the theorem's coefficient parameter is \(O(k)\); exponentiating its lower bound yields (L1). Decrease \(c_0\) if needed to cover small k.

There is likewise a fixed \(c_1>0\) such that

\[
\left|\frac{3^a}{2^k}-1\right|\ge c_1(k+1)^{-C_0}.
\tag{L2}
\]

For \(|a\log3-k\log2|\le1\), use \(|e^t-1|\ge e^{-1}|t|\); outside that interval the absolute relative difference is bounded below by \(1-e^{-1}\). No values for these constants or effective finite cutoff are asserted here.

### 2.2 The finite-path inequality

Let \(x_i=T^i(X)>0\), \(0\le i\le k\), with \(X>2\), \(Y=x_k\), a odd input states, signed residual \(d=Y-X\), and \(e=|d|<X\). Include e=0. Let

\[
m=\min_{0\le i\le k}x_i.
\]

Then

\[
\boxed{
c_0(k+1)^{-C_0}
\le \frac{e}{X-e}+\frac{a}{3m}.
}
\tag{V1}
\]

**Proof.** Multiplying the actual step ratios gives

\[
\log(Y/X)=a\log3-k\log2+
\sum_{\substack{0\le i<k\\x_i\ {\rm odd}}}
\log\left(1+\frac1{3x_i}\right).
\]

The sum lies between 0 and \(a/(3m)\), and
\(\left|\log(Y/X)\right|\le e/(X-e)\).
The triangle inequality and (L1) prove (V1).

The product is the existing product resource; it has not been added to the affine remainder as a second charge. The independent restriction entering (V1) is the classical lower bound (L1).

### 2.3 Two useful consequences and their limits

Fix \(K>0\) and \(\eta>0\). If an unbounded sequence of starts has native returns satisfying

\[
k\le K\log_2X,\qquad e\le X^{1-\eta}
\]

(including e=0), then

\[
m=O\bigl((\log X)^{C_0+1}\bigr).
\tag{V2}
\]

To prove this, for sufficiently large X the first term on the right of (V1) is less than half its left side. Rearrange the remaining inequality and use \(a\le k\). The constants depend on K, eta and the fixed logarithm bound. Thus genuinely high precision in logarithmic time requires a small intermediate valley in this asymptotic sense; bounded relative peak alone does not address that condition.

For an excursion that stays at or above X before its final endpoint, one has \(m\ge X-e\), hence the sharper consequence

\[
\boxed{
e\ge
\frac{c_0X(k+1)^{-C_0}-a/3}
{1+c_0(k+1)^{-C_0}}.
}
\tag{V3}
\]

If such excursions have \(k=X^{o(1)}\), the right side is eventually a positive constant times \(X(k+1)^{-C_0}\). Their Q therefore tends to zero. The conclusion applies to each finite excursion endpoint, or uniformly over a specified subpolynomial excursion horizon. It does not establish that an arbitrary start stays above its entrance, or that all-time closest-return times are subpolynomial.

**Prior disposition:** products and harmonic/minimum-state control are already present in AOP and in Rozier–Terracol Theorem 4.2 / §6. Fresh peer intake found JASPER2/06 P1–P4's stronger harmonic formulation and AGATE2/04 CNR1–3's same-path bounds. Entry 2 is an independently convergent weaker minimum-state specialization, not a separate resource. Its source contribution is the directly verified qualitative polynomial logarithm bound, which supports all subpolynomial first-excursion times in (V3); the displayed Laurent-only corollary in AGATE2/04 uses a narrower log-squared condition. This is a change of licensed classical bound, not new trajectory control. A theorem on arbitrary all-time returns would still need a bound on time or on the valley and its later amplification.

## Entry 3 — An unconditional uniform short-horizon corollary

**Status:** corollary of the extremal affine remainder and (L2); root and QZALT2 independently derived the same argument and both are material contributors. QZREV2 is the independent reviewer. Fresh AGATE2/04 CNR2 already reaches the same horizon by a two-ended height argument. No external Collatz period floor, basin, or global trajectory bound is used.

Set

\[
\sigma=\frac{\lambda-1}{\lambda},\qquad
\kappa=\sigma^{-1}=\frac{\lambda}{\lambda-1}.
\]

For each fixed \(0<\eta<\kappa\), define

\[
L_X=\left\lfloor(\kappa-\eta)\log_2X\right\rfloor.
\]

There are positive constants \(c_\eta,X_\eta\) such that all integer \(X\ge X_\eta\) and all \(1\le k\le L_X\) satisfy

\[
\boxed{
|T^k(X)-X|\ge
\frac{c_\eta X}{(\log_2X+1)^{C_0}}.
}
\tag{H1}
\]

In particular exact returns are impossible on that specified horizon, and

\[
Q(X;E_{L_X}(X))
=O\left(\frac{\log\log X}{\log X}\right)\longrightarrow0.
\tag{H2}
\]

**Proof.** For a word with a odd inputs, write \(T^k(X)=RX+B\), where \(R=3^a/2^k\). The classical extremal remainder inequality is

\[
0\le B\le (3/2)^a-1.
\tag{H3}
\]

For completeness, interchanging adjacent inputs 10 to 01 increases the local translation from 1/4 to 1/2; all subsequent multipliers are positive. Moving every zero before every one maximizes the translation. The resulting word \(0^{k-a}1^a\) has translation \((3/2)^a-1\). This is exactly the upper bound in Rozier–Terracol Theorem 2.4, not a new extremal-word theorem.

If \(R>1\), positivity of B and (L2) immediately give
\[
T^k(X)-X\ge c_1X(k+1)^{-C_0}.
\]
The equality \(R=1\) is impossible for \(k\ge1\). If \(R<1\), then \(a<k/\lambda\), so
\[
B<2^{\sigma k}\le X^{1-\sigma\eta}.
\]
Meanwhile \(1-R\ge c_1(k+1)^{-C_0}\). Uniformly for \(k\le L_X=O(\log X)\), the latter multiplied by X eventually exceeds \(2X^{1-\sigma\eta}\). Therefore the endpoint is below X and
\[
X-T^k(X)\ge \tfrac12c_1X(k+1)^{-C_0}.
\]
Combining the cases and using \(k+1\le\max\{1,\kappa-\eta\}(\log_2X+1)\) after adjusting constants proves (H1). Taking the minimum over the whole stated horizon proves (H2).

### 3.1 What this rules out and what it leaves

Any unbounded native family with either exact return or a fixed positive power-law precision \(e\le X^{1-\epsilon}\), \(\epsilon>0\), must satisfy

\[
\liminf_{X\to\infty}\frac{k}{\log_2X}\ge\kappa.
\tag{H4}
\]

This is a necessary lower bound on the attaining times. It is not a sufficient construction, not a claim that kappa is optimal for native words, and not an all-time exclusion. It does not justify clipping endpoint Q or replacing arbitrary starts by local minima. Its constants are not being evaluated against the finite SR02 row.

The coefficient \(\kappa=1+1/\log_2(3/2)\) also reflects the elementary time needed for a descent from X to a much smaller scale and a maximal-rate ascent back. Native parity constraints can make that idealized route unattainable; the proof above uses a relaxed affine maximum and makes no attainment claim for it. AGATE2/04 CNR2 and JASPER2/06 P5 already encode this same mechanism. The affine proof here is an alternative derivation, and Matveev's polynomial bound improves the displayed asymptotic error rate relative to the Laurent log-squared specialization; neither creates a new threshold or an independent cost.

**Next question:** can a native family exploit the permitted later-time/low-valley regime, or does the first useful obstruction need joint control of the actual valley and its following amplification? The preregistered probe will distinguish those possibilities only for its named finite starts. The independent constructive lane remains open.
