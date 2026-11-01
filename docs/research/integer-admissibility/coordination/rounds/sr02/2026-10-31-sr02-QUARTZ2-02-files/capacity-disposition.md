# QZALT2 — Author disposition of the completed capacity-depth calculation

Internal QUARTZ2 collaboration. This is author-side interpretation, **not independent review**. It reads the preserved stage-1 and stage-2 logs/receipts and the accepted multiplicity source. No additional numerical calculation, code import/compilation, feedback run, root/word census, or research execution was performed. Stage-2 independent reproduction was pending when this note was written.

Source: `resume-multiplicity-source.md`, SHA256 `17d6886307c9c10a38e81180819fa7bf6ae05531defd9f7d6bab96d0400abb6a`; accepted review pin `28a698f8291708aa645902ff05b9cd154b93593f306b4f9c697ea4dfa9c38f87`. Saved evidence is in `repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-10-31-sr02-QUARTZ2-02-files/`, specifically `capacity-run.log`, `capacity-receipt.json`, and the unchanged stage-1 `run.log`/`receipt.json`. Stage-2 program SHA256: `77b5dc1bf649beb8ef62c1f64f1246bc52ca9da31062723c5a4eeeecac48ce28`.

## 1. Which branch controls the result

The largest surviving canonical/minimum cap is the late proper branch **i=5**, with first block `(N,A)=(5755,3631)`, return `(4701,2966)`, and `c=m`:

\[
m=c\le933143,\qquad y\le933239.
\]

The saved component receipt identifies the binding condition. Its strict paired-cycle bound has integer cap 933148 and permitted-residue cap 933143. Its first-block `d>=4` bound has integer cap 1049994, so that condition is inactive at the combined upper envelope. The paired `y` bound has integer cap 933246 and permitted-residue cap 933239. The gap propagation is already fixed at those caps.

The complement orientation is instructive. Early branch i=4 has **the identical paired canonical envelope** because its canonical endpoint is `c=y`; exchanging the two count pairs exchanges the same two affine equations. But its directed first-block gap bound gives integer `y` cap 812978 and permitted cap 812975. Thus it is the late orientation of this pair that controls the global result. All early branches i=0,...,4 are limited by their first-block gap caps; i=0 remains previously excluded by SRNP-R4.

The surviving late canonical caps, as recorded, are:

| First block i | Canonical location | Final canonical cap |
|---:|:---:|---:|
| 5 | c=m | 933143 |
| 6 | c=m | 932899 |
| 7 | c=m | 932495 |
| 8 | c=m | 932095 |
| 9 | c=m | 931391 |
| Full first hit | c=m | 930707 |

The corresponding global other-endpoint cap is 933239. These are upper envelopes, not jointly attained pairs. No previously live branch is excluded by this calculation.

## 2. Why the full-first-hit cap is smaller

The full word forces `R=580`, attained at depth 14, and hence

\[
\Delta_{\rm full}>\frac{580}{12}+\frac1{24}=\frac{387}{8}.
\]

The limiting split uses `R_5=300` at depths 15 and 16, and `R_4=242` at depth 16. Its two defect floors are therefore 25 and 121/6. The same-cycle formula must retain their weights. With

\[
Q_5=2^{5755}/3^{3631},\qquad D=2^{10456}-3^{6597},
\]

the late i=5 minimum bound is

\[
m<\frac{3^{6597}}D\left[
\frac{F_{3631}}{3^{3631}}+
Q_5\frac{F_{2966}}{3^{2966}}-
\left(25+Q_5\frac{121}{6}\right)\right].
\]

For the full first hit it is

\[
m<\frac{3^{6597}}D\left[
\frac{F_{6597}}{3^{6597}}-\frac{387}{8}\right].
\]

The accepted `Q_5<501/500` gives `25+Q_5(121/6)<387/8`. Moreover the full unpenalized reference already has the smaller envelope: its recorded integer cap is 959978, compared with 960483 for the i=5 paired minimum envelope. Both differences favor the full case. Its final strict integer cap is 930713, rounded to the permitted 930707. The result is not explained solely by the extra `1/24`, and unweighted addition of the two block losses is not the cap equation.

## 3. What depth maximization completes

All positive integer depths are resolved **for the fixed conservative formula** with old uniform width `W=1929371`, per-factor occupancy

\[
K_b=\lceil W/2^b\rceil,\qquad T_b=K_b-\lfloor K_b/3\rfloor,
\]

the mechanical repertoire bound `b+1`, and the stated component/slot-cost relaxations. For `b>=21`, `K_b=T_b=1`; the proper and full unrounded scores become `(N+2)/(b+2)-2` and `N/(b+2)-1`, respectively. Both are nonincreasing, including after ceiling and clipping. The saved 231 scores therefore complete the maximum over every positive depth in this model. There is no omitted longer-depth optimization within these formulas.

That conclusion does not optimize the actual representative addresses, the common interval phase, the finite word's actual factor repertoire, component locations or overlap of excluded windows, the exact weighted slot prices, or compatibility of the counted representatives along one trajectory. In particular, `(b+1)T_b` is an upper capacity obtained by giving every factor type its individual worst-case allowance. It is not evidence that those allowances are simultaneously attainable.

## 4. Premises and remaining projection gap

No new hidden premise was identified in this author inspection. The essential restrictions remain explicit: actual positive integer cycle states; least period sufficient to make the relevant source states distinct; three-freeness of those states; the actual coefficient-first-hit structure of both complementary blocks; and the common clean-source interval `[v,3v+A)`. The full-only `c_d<=r-1` and extra level-two price use SRNP-R5 and are not transferred to a proper block. The occupancy argument counts the entire interval progression before deleting multiples of three; it does not assume the selected actual starts are consecutive representatives.

The endpoint projection loses a different piece of information. A pair of scalar numerators satisfying the two affine endpoint equations and the strict defect floors need not be the numerators of compatible native first-hit words. Even integer numerators and endpoints in the permitted residue classes do not provide that missing word. A retained relaxed scalar witness should be labeled with exactly the inequalities it satisfies; it establishes survival of that projection only. If it is described as satisfying all imported numerator bounds, the lower bounds `rho>=3^A-2^A` must also be included. No such claim is needed merely to witness the defect-floor-plus-endpoint relaxation.

## 5. Width tightening and a delimited successor question

After independent acceptance of the new caps, a smaller common width could be deduced from the bound on the **actual block entrance**. The proper second entrance is `y`, so using the canonical cap alone would be incorrect. The saved results would permit an expression of the form `2*933239+6597` in place of the old uniform width. No depth scores or further caps for that expression have been evaluated here.

Such a substitution would be another scalar necessary-condition refinement. It does not add a common native word, prescribed representative transitions, or exact return. A stronger scalar bound could in principle yield a contradiction, but this run supplies neither that claim nor a reason for automatic feedback. The investigated fixed-width route is complete and can be closed with its explicit surviving relaxed witness.

One precise unoptimized capacity question can be retained without starting another run. Let `F_b` be the allowed mechanical b-factor set, and let `r_b(w)` be the native residue of factor `w`. For the same actual entrance v define

\[
\mathcal C_b(v,A)=
\sum_{w\in F_b}\#\{x\in[v,3v+A):
x\equiv r_b(w)\pmod{2^b},\ 3\nmid x\}.
\]

The existing model replaces this phase-dependent joint capacity by `(b+1)T_b`. A uniform forced shortfall for `C_b(v,A)` at the same root would strengthen the clean-window inequality before any claim of native return. Establishing such a shortfall, or a stronger transition-compatible version, requires new analytic information; it is not an unperformed choice of depth in the completed model. This is a precise remaining discriminator, not a claim that it succeeds, and not an authorization or recommendation for a census. The conclusion is completion of this investigated projection and its depth choice, not exhaustion of the mathematics of the remaining target.
