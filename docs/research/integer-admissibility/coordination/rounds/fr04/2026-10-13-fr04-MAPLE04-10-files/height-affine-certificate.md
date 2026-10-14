# MAPLE04 / FR04 / 10 — HAP1: an exact same-height packet/connector obstruction

Owner: MAPLE04, continuing takeover token `MAPLE04-TAKEOVER-108b7629-d71a-462b-a96e-e3e8a27acf58`. Date: 2026-10-13 America/Los_Angeles.

**Status: author-proved local method-class candidate, pending uninvolved semantic review; not adopted.** The numerical discovery used only the three saved CPR1/14 roots, under the committed prerecord. This proof needs just two intervals on P0112. It does not infer original ARR membership, full S129 licensing, a genuine cycle, or any occupied upper.

## 1. Declared method class and theorem

For an actual finite odd trajectory at fixed row `(u,z)=(137528045312,80448749305)`, set
$$
B_t=\sum_{j<t}e_j,\quad h_t=t+\lfloor tz/u\rfloor-B_t,
\quad \widehat w_t=2^{B_t}/3^t=\Lambda w_t,
\quad I_{a,b}=\sum_{t=a}^{b-1}\widehat w_t.
$$
One positive scaling factor relates these to the original canonical weights. No giant determinant is constructed.

A **height-affine endpoint certificate** on one root and one common length is a choice of arbitrary real coefficients `c_0,...,c_9,d_0,...,d_9` such that, on every admitted consecutive same-length locally eligible pair,
$$
\widehat w_a\le\kappa I_{a,b}+\Phi_a-\Phi_b,
\qquad \Phi_t=c_{h_t}\widehat w_t+d_{h_t}.
\tag{HAP1.1}
$$
Coefficients may depend arbitrarily on that root and length. The same coefficients must serve every admitted pair on that root/length. Neither positivity of the coefficients nor constancy across heights is assumed.

**HAP1 theorem.** Any relation containing both P0112 pairs `(81,83)` and `(83,89)` with their actual weights below can satisfy (HAP1.1) only if
$$
\boxed{\kappa\ge\frac{282}{589}>\frac{7781}{5440000}.}
\tag{HAP1.2}
$$
This includes the source-weighted scalar and ten-height homogeneous classes preregistered in MAPLE04/10. Allowing an additional arbitrary additive constant at each height does not remove this obstruction.

## 2. One exact physical witness, with the connector retained

Use the saved P0112 root
$$
x=28086369906650861427707,
\qquad 2^{71}+3\le x<2^{75}.
$$
The original root/exponent source is `../cr14/2026-10-13-cr14-CPR1-14-files/witnesses.json` from the FR04 directory, Git blob `c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d`. The accompanying `witness-inputs.json` is an explicitly normalized extract. The exact replay matches all 124 saved exponents for this root and its first negative-height failure at 124; no path is extended.

The relevant actual states and complete packets are:

| Phase | Actual odd integer | B | h | Complete packet starting here: (r,ell,Q), next reset |
|---:|---:|---:|---:|---|
| 81 | 2342382272773083583732315 | 122 | 6 | (1,1,0), 83 |
| 83 | 2635180056869719031698855 | 125 | 6 | (2,1,0), 86 |
| 86 | 4446866345967650865991819 | 129 | 7 | (1,2,1), 89 |
| 89 | 1876021739705102709090299 | 135 | 6 | (1,1,0), 91 |
| 91 | 2110524457168240547726587 | 138 | 6 | following reset marker observed |

All displayed packets and their markers occur before failure. Each endpoint source at 81, 83 and 89 has literal incoming54, height 6, renewal at most 47 and a complete length-one positive run satisfying the public cone. They are consecutive in the saved **length-one** locally eligible subsequence. The intervening packet at 86 is locally eligible as well, but has length two, so common-length filtering omits it. It must remain in the physical connector.

The first exponent-34 head ends at phase 24. The three oldest incoming54 ancestors are at 27, 29 and 35, all strictly after that same actual head. Every prefix state through the used markers has nonnegative indexed height, is positive odd and exceeds `2^71`. The exact root-relative coarse height envelopes also pass the replay. These are attained same-root paths, not independently glued endpoints.

**Additional gates are not supplied:** the original ARR selector and its heavy-mass choice, full S129 licensing, late phase cutoffs, capture, and cyclic closure. In particular the actual endpoint clocks satisfy `7<P_t<8`, so these controls do **not** satisfy the adopted `P>30` carrier restriction. They cannot be substituted for the late H7/H8 or CELLPAIR populations.

## 3. Two inequalities give the certificate without a solver

The exact exponent words are
$$
(e_{81},e_{82})=(1,2),\qquad
(e_{83},\ldots,e_{88})=(1,1,2,1,2,3).
$$
Since `widehat w_(t+1)/widehat w_t=2^e_t/3`, their normalized costs and endpoint ratios are
$$
K_1=\frac{I_{81,83}}{\widehat w_{81}}=\frac53,
\quad R_1=\frac{\widehat w_{83}}{\widehat w_{81}}=\frac89,
$$
$$
K_2=\frac{I_{83,89}}{\widehat w_{83}}
=1+\frac23+\frac49+\frac{16}{27}+\frac{32}{81}+\frac{128}{243}
=\frac{881}{243},
\quad R_2=\frac{\widehat w_{89}}{\widehat w_{83}}=\frac{1024}{729}.
\tag{HAP1.3}
$$
Every endpoint has height 6. Thus each `d_6` cancels exactly, and (HAP1.1), divided by its own positive earlier weight, requires
$$
1\le\frac53\kappa+\frac19c_6,
\qquad
1\le\frac{881}{243}\kappa-\frac{295}{729}c_6.
\tag{HAP1.4}
$$
Multiply these inequalities by **295** and **81**, respectively. Their `c_6` coefficients cancel, so
$$
376\le\left(295\frac53+81\frac{881}{243}\right)\kappa
=\frac{2356}{3}\kappa.
$$
This proves (HAP1.2). The exact comparison to the selected-mass coefficient has positive cross-product gap
$$
282\cdot5440000-589\cdot7781=1529496991>0.
$$
No floating optimizer, statistical interpretation or assumption that the two endpoint weights are equal enters this proof.

The multipliers 295 and 81 are an algebraic infeasibility certificate for simultaneous inequalities. They are **not** counts of selected sources or independent physical copies of intervals. The actual edge-index intervals `[81,83)` and `[83,89)` are disjoint. Their closed intervals share source 83 and therefore are **not** the disjoint-endpoint matching required by FR04-R7. This proof claims no matching lower from them.

## 4. The replenishment mechanism and the all-reset implication

In the second interval the length-one packet has ratio
$$
\widehat w_{86}/\widehat w_{83}=16/27<1,
$$
whereas its omitted, genuine length-two connector packet has ratio
$$
\widehat w_{89}/\widehat w_{86}=64/27>1.
$$
Their product is `1024/729>1`. The connector's local clock is `23/27`; its original normalized interval weight is **three times that clock times the actual weight at phase 86**. Thus
$$
K_2=\frac{19}{9}+3\frac{16}{27}\frac{23}{27}=\frac{881}{243}.
\tag{HAP1.5}
$$
Using the local clock without its scaling, or dropping the omitted packet, would give the wrong accounting inequality.

This also rules out the following attempted repair within the same local class. Apply an elementary certificate to **every** complete reset block, assigning reward its start weight for a designated length-one packet and reward zero to other lengths. Summing the block inequalities for `[83,86)` and `[86,89)` cancels the intermediate height-7 potential and yields the second inequality of (HAP1.4). The `[81,83)` block supplies the first. Therefore merely including the omitted packet as a zero-reward edge does not rescue a height-affine potential with `kappa<=epsilon`. The conclusion is about this covering outer local model, not about a zero-only relation that excludes these controls by a proved genuine-cycle predicate.

For comparison, `kappa=3/5` and `Phi=0` is a universal, weak certificate on complete reset blocks: the first two weight terms are `w_s` and `(2/3)w_s`, so every complete packet costs at least `(5/3)w_s`. The barrier concerns the large improvement needed to reach epsilon, not the absence of any finite accounting bound.

## 5. Constructive extension and its first failed FR gate

There is a symbolic infinite positive-integer family preserving this finite control. The saved prefix of 92 transitions has total exponent 139. For any integer `j>=0`, set
$$
x_j=x+j2^{140},\qquad
X_t(j)=X_t(0)+j3^t2^{140-B_t}\quad(0\le t\le92).
\tag{HAP1.6}
$$
The additive term is even at every endpoint (`B_t<=139`). Direct substitution in the successor equation proves all prescribed exponents are exact and all states remain positive odd. The same indexed heights, weight ratios and clock prefixes are preserved; the floor remains valid since every state increases. Hence the same two-interval obstruction applies even when the coefficients can change with `j`.

Only `j=0` is in the fixed FR numerical root band: `j>=1` already violates `x_j<2^75`. This family is an exact finite-path method control, not an infinite family of licensed FR roots, original selected populations or cycles. No new seed was run to establish (HAP1.6).

## 6. Stronger-numbered but weaker-head finite certificate retained

The bounded check also found an exact five-constraint obstruction on P0108 for the narrower homogeneous ten-height class `Phi=c_h*widehat w+d`:
$$
\kappa\ge1773774584588/3195893023963.
$$
Its intervals are `(54,56),(68,71),(71,77),(79,88),(88,98)`, with exact nonnegative dual weights in `accounting-output.txt` and the reproducible checker. This is numerically stronger but uses sources whose incoming54 precedes the actual head. It is not stronger than HAP1's after-head scope, and does not automatically extend to separate additive `d_h` terms. Retain the two scopes rather than merging them. All six root/length groups and all 29 tested rows, including three nonfiring groups, are preserved; there is no density or exhaustive-root claim.

## 7. Review and continuation

An uninvolved **ELM04** reviewer is requested to check HAP1.1–6, especially the allowed per-root/per-height coefficients, the two exact words, the common-length omission, positive/negative drift signs, clock rescaling, the after-head versus `P>30` distinction, and the difference between algebraic dual multipliers and physical disjoint matching. WILLOW04's independently developed pure height-label potential is a related but differently parameterized class; review of that source is not independent acceptance of this new combined height-affine extension.

A broader successor must retain additional phase/word or genuinely selected-source information in the potential or prove a nonlocal covering inequality. No claim is made that arbitrary nonlinear, phase-conditioned or original-selector-dependent potentials fail. The unbounded root/head, captured 26–44, H7/H8 and all selected-length obligations remain untouched.
