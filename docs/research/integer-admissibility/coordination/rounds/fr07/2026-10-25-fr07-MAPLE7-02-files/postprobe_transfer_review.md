# Independent post-probe analytic transfer review

Reviewer: auxiliary /root/prefix_destination_review.
Date: 2026-10-26 UTC.
Scope: analytic consequences of the completed fixed P2 probe. No scientific rerun, new family, source census, GitHub write, producer authorship or checker authorship.

## 1. Numerical premises and verdict

I read the independent reconstruction report at
/workspace/scratch/8c26ce0aa8bd/maple7_work/2026-10-25-fr07-MAPLE7-02-files/profile-capacity-check/check.json
and the appended execution/outcome record in the same artifact directory's run.md.

Read/document pins:

- Independent check report Git blob: 9ebccce81dc304772a63a967b724a5cfd1c38b4e.
- Summary artifact Git blob: 72bf9667927be174aeb9ecd10ac9a91f3ac07a85.
- Execution/run record Git blob: d850131ff4d26e894000d09f8be074a3df0fc400.
- Normalized table SHA256 reported by the independent checker: f720e7dbfe114a0b597b33b39ffdf233a5fa7fe2da35ef8b40b558a956ad064b.

The independent report says ACCEPT, reconstructing all83216 descriptions, all3162 saved cell/source pairs, all560 band counts and the global union. Its two altered-input controls were rejected. Producer exit status and source-byte verification are expressly external main-run gates; the checker does not claim to have read the producer.

The numerical premises used here are

~~~math
\eta=1,\qquad |D|=2897,\qquad B=\frac{15413}{512},
~~~

and the per-height maxima

~~~math
(1,2,2,5,9,12,20,33,59,107).
~~~

**Verdict: ACCEPT the core post-probe analytic transfers below.** This is not a fresh implementation audit or rerun. It uses the separately reconstructed output and the previously accepted target coverage. A later assembled published destination needs its own fidelity check.

## 2. Both endpoint restrictions on the same PINE matching

Use PINE's independently accepted phase-aware extraction, work blob799ffd94fd73f588de72fec63262860f96d5b778 and receipt blobc05bb38c2b4826aa1d41c594a3a0d9e22a010ce8. Its entire matching has numerical gaps below x/180000, both endpoints outside C65, original later weight greater than

~~~math
L_\ddagger=\frac{533372417}{94080},
~~~

and the valid height-aware count at least5836·2^h−1.

For the actual G at cell c and height h, the checked bound η=1 gives K_{c,h}≤2^h. Delete only pairs incident to G∩P2. Endpoint-disjointness bounds their number by K_{c,h}; each chronological-later endpoint has original weight below2^{-h}, whether or not it was the profile endpoint.

Thus deletion costs at most one unit of original later weight, and the same retained matching satisfies

~~~math
|\mathscr M_{\rm retained}|
\ge5836\,2^h-1-K_{c,h}
\ge5835\,2^h-1
\ge5834,
~~~

~~~math
W_{\rm later}(\mathscr M_{\rm retained})
>L_\ddagger-1
=\frac{533278337}{94080}
=5668+\frac{32897}{94080}
>5668.
~~~

This does not subtract one pair at every height: the pair allowance is K_{c,h}, while η is the normalized weight allowance. The uniform minimum count occurs at h=0.

Every retained pair is still small-gap and numerically interval-disjoint. Both endpoints avoid C65 and P2, with unchanged root, head, selected length, common group, original weights, native observations and overlap obligations. No matching populations or exit supplies are pooled.

## 3. Why the same B also pays the short target-profile deletion

The existing global decoder bound gives original source-profile weight below B. The target-profile charge requires an additional argument, now supplied correctly.

Suppose s belongs to C and its true reset image t=v_s belongs to P2. The accepted complete-packet lemma forces r≤3 and ell≤3. Consequently its odd-index duration R=r+ell is at most six, so s=t−R lies inside the target's actual incoming54 window.

If h_t=L_t, that actual profile requires every height in the window, including the source height, to lie in {h_t,h_t+1}. Therefore

~~~math
h_s\ge h_t\ge h_{\min}(X_t),
\qquad
w_s<2^{-h_s}\le2^{-h_{\min}(X_t)}.
~~~

The next-reset map is injective, and the target integers are distinct on the least-period cycle. Each decoded target allowance can therefore be charged at most once:

~~~math
W\{s\in C:v_s\in P2\}
\le\sum_{X\in D}2^{-h_{\min}(X)}
=B.
~~~

The actual targets belong to the selected trim, so the low-source decoder and height bands apply. This proof does not identify source and target weights or assume a uniform packet expansion factor. It uses the target's ACTUAL shared incoming window.

For ell≥4 this deleted set is empty by the accepted coupled lemma. Outside images of the O part remain unrestricted.

## 4. Original exit union and the stronger uniform residual

Keep the exact original U_ell of M72.25. For every applicable parent lower L_ell,

~~~math
W(U_\ell)>
L_\ell-B-b_\ell-\tau_\ell,
\qquad
b_\ell=
\begin{cases}
B,&1\le\ell\le3,\\
0,&4\le\ell\le40,
\end{cases}
~~~

with τ_29=903/32, τ_30=1/8 and the other τ values zero. The two profile bad sets may overlap; summing upper allowances is safe. CQ's singleton filter is still imposed only on C at29–40.

At22–24 the parent CUT bound, K<1991/250 and C_B≤253 give

~~~math
W(U_\ell)>
\frac{250F}{1991}-253-\frac{15413}{512},
\qquad F=\frac{145839979}{17}.
~~~

Using the exact accepted parent remainder,

~~~math
\frac{250F}{1991}-253
=1076947+\frac{6350}{33847},
~~~

the residual equals

~~~math
1076917+
\frac{6350\cdot512-53\cdot33847}{33847\cdot512}
=1076917+\frac{1457309}{17329664}
>1076917.
~~~

The arithmetic is correct. At25–31 the stronger parent exceeds1100000; subtracting B and even the larger CQ exception leaves more than1099941, hence a stronger lower. At1–3 the parent F/2 remains much larger after2B. The other mixed and long-length branches are stronger as well.

Therefore the same original retained union satisfies

~~~math
W(U_\ell)>1076917
~~~

for whichever one selected length1–40 occurs, with the stated stronger rational lower in the weakest22–24 branch and all applicable individual formulas retained.

This is a dependent tightening of deletion costs on one existing compulsory source stock. It is not a lower on C alone or O alone, not an upper on the rich complement, and not a selected-length or cycle exclusion.

## 5. Optional refinement and destination boundary

The optional ell=3 packet-factor refinement was not yet available at my initial source read and is not needed for the core transfers accepted above. This receipt will identify any subsequent review of that separate clause explicitly.

The mathematical target-coverage receipt, earlier coupled-lemma/exit reviews and accepted PINE extraction are reused. No numerical program was re-executed or modified, and this receipt does not independently re-review my own earlier CQ premise.

## 6. Subsequent independent review of the sharper incidence charge

The completed optional source is
/workspace/scratch/8c26ce0aa8bd/maple7_work/round2_postprobe_reduction.md,
exact local Git blob784cce003c678ec20ce0562d65f2d02c026e9d3a. Its material contributors are native_capacity_alternative and MAPLE7. I read the complete note and independently checked the new §§2–4 mathematics, PP.4–13.

**Verdict: ACCEPT the sharper analytic source transfer, with no correction.** The source author's producer role is disclosed; its numerical premises are imported from the separate checked result, not independently accepted by that author.

### Local packet restrictions

The positive tail has drop at most one inside the target profile. Hence ell+Q−ceil(ell·z/u)≤1, which gives Q≤1 for ell1/2 and Q=0 for ell3.

For r=3, the initial rise is exactly one and the source must be at target height h. A three-letter mechanical factor with exactly one one and no00 is010. The states after its second and third edges are both h+1 and exhaust the two elevated predecessor sites. The following mechanical letter is one. Returning immediately to h therefore forces the first positive exponent to be three. Subsequent positive edges must have exponent two and mechanical one; no111 permits at most one of them. Thus r=3 forces Q=1 and ell≤2.

The source's aggregate table is consequently a valid outer list. Its scales and pair coefficients are correct. In particular,

~~~math
\max\{1+\min(\alpha,\alpha^{-1})\}
=
\begin{cases}
17/9,&\ell=1,\\
499/256,&\ell=2,3.
\end{cases}
~~~

The weaker scale bounds27/16,81/64,243/256 are also valid; in particular ell3 preimage source weight is bounded by243/256 times the target weight. No listed aggregate is asserted to be attained.

### One charge per actual P2 vertex

For an actual P2 target of height h, both its weight and its C-preimage's weight are below2^{-h}, with exact ratio w_s=αw_t. If α≥1, bound w_s and write w_t=w_s/α. If α≤1, bound w_t and write w_s=αw_t. This proves

~~~math
w_s+w_t<
\bigl(1+\min(\alpha,\alpha^{-1})\bigr)2^{-h}.
~~~

Charge every actual y∈S∩P2 its own exit weight when present and the weight of its C-preimage when present. There is at most one such preimage. These charges cover the union of bad exiting sources; possible duplicate charging only enlarges the upper. Even when y itself is not an exit, the larger pair sum above is a safe allowance. A vertex without a preimage needs only its own dyadic allowance.

Summing once over the distinct actual P2 integers therefore proves

~~~math
W(\mathcal B)<c_\ell B,\qquad
c_\ell=
\begin{cases}
17/9,&\ell=1,\\
499/256,&\ell=2,3,\\
1,&4\le\ell\le40.
\end{cases}
~~~

The final strict comparison also holds for an empty actual charged set because the imported B=15413/512 is positive. No strict zero-to-zero intermediate inequality is needed. Both transition endpoints lie in S, so there is no terminal-root seam correction in the exact weight ratio.

This yields the stronger short-length formula

~~~math
W(U_\ell)>L_\ell-c_\ell B-\tau_\ell.
~~~

It supersedes the coarser2B allowance in §4 of this receipt at lengths1–3. The long-length formula is unchanged, so the exact weakest-branch residual1457309/17329664 and uniform lower1076917 remain valid. The source's long-branch equality

~~~math
F-B=\frac{74669807227}{8704}
~~~

is correct. The new coefficient is a dependent improvement on the same original exit union, not another stock of weight or an upper on its rich complement.

## 7. Narrow arithmetic strengthening from the exact parent branch

MAPLE7 subsequently proposed retaining the exact22–24 parent numerator, rather than first weakening it to F/K−C_B. I independently checked this arithmetic and its monotonicity without execution.

**Verdict: ACCEPT the stronger uniform corollary W(U_ell)>1076944.** The previously accepted1076917 statements remain valid weaker checkpoints.

On22–24, the accepted exact parent and the post-probe deletion give

~~~math
W(U_\ell)>
\frac{F-S_6C_B}{K}-B,
\qquad
S_6<\frac{1400}{197},\quad
K<\frac{1991}{250},\quad
C_B\le253,\quad
B=30+\frac{53}{512}.
~~~

The numerator remains positive after the conservative substitution. For example F>8000000 and1400/197<8, so F−(1400/197)253>8000000−2024>0. The denominator is positive. Thus replacing the numerator by its smaller lower bound and K by its larger upper bound is justified:

~~~math
W(U_\ell)>
\left(F-\frac{1400}{197}\,253\right)\frac{250}{1991}
-\frac{15413}{512}.
~~~

The intermediate arithmetic is exact:

~~~math
197\cdot1991=392227,\qquad
\frac{253\cdot1400\cdot250}{197\cdot1991}
=\frac{88550000}{392227}
=225+\frac{298925}{392227}.
~~~

Using the accepted identity

~~~math
\frac{250F}{1991}-253
=1076947+\frac{6350}{33847},
~~~

the proposed expression therefore equals

~~~math
1076945+\frac{6350}{33847}
-\frac{298925}{392227}
-\frac{53}{512}.
~~~

Both final fraction comparisons hold strictly:

~~~math
4\cdot392227-5\cdot298925=74283>0,
\qquad
512-9\cdot53=35>0.
~~~

Consequently that expression is greater than

~~~math
1076945+\frac{6350}{33847}-\frac45-\frac19
=1076944+\frac4{45}+\frac{6350}{33847}
>1076944.
~~~

There is no CQ exceptional deletion on22–24. The other selected-length branches remain stronger:25–31 retain more than1100000−31−29=1099940, using B<31 and the largest CQ exception below29; the short and mixed branches are much larger after their stated profile charges, and32–40 retain F−B. All comparisons concern the same U_ell, the same original weights and whichever one length is selected.

This is solely a better rounded corollary of the exact parent formula already retained. It introduces no new resource, matching supply, root/word family or numerical execution. A later assembled-destination fidelity check remains separate.

## 8. Exact assembled-destination fidelity — §§12–13 and active orientation

Date: 2026-10-26 UTC. I independently fetched the exact published MAPLE7/02 destination:

- Repository: aaronksolomon/Collatz_Project.
- Path: docs/research/integer-admissibility/coordination/rounds/fr07/2026-10-25-fr07-MAPLE7-02-work.md.
- Commit: ae4a1e26da8aa5269a55063faae2832264cb9e19.
- Returned work blob: 3efeff415c318c6a838a0d62deb70ec3947b7280.
- Reviewed scope: active header/orientation and lead map, plus all of §§12–13.
- This review artifact's pre-append blob: fcda6c787a84b774afdc2164604ccd3992af975d, matching the published analytic source receipt.

**Verdict: ACCEPT exact destination fidelity. No correction is required.**

The published text faithfully assembles the previously accepted source proofs and arithmetic:

1. Section12.1 retains the exact fixed-family output, all ten height maxima, η=1,2897 distinct global integers and B_nat=15413/512. These describe the necessary outer dictionary, not actual occupancy of every candidate.
2. Section12.3 retains the same accepted PINE matching and deletes at most K[c,h] pairs, with original later-weight charge at most K[c,h]2^{-h}≤1. Its height-aware count at least5835·2^h−1≥5834 and exact weight lower533278337/94080=5668+32897/94080 are correct. Every retained pair remains small-gap with both native endpoint predicates. Numerical and short-future disjointness are not promoted to disjoint long chronological bridges.
3. Section13.1 correctly proves the target-side dyadic charge from the actual shared incoming window and next-reset injectivity. It does not equate image and source weights. Outside images of O remain unrestricted.
4. Section13.4 reproduces the accepted r=3 boundary argument, aggregate inventory and one-charge-per-P2-vertex accounting. The coefficients17/9,499/256,499/256 and1 are unchanged, and the entire original U_ell is preserved.
5. The high-length branch remains exactly F−B_nat=74669807227/8704. The29/30 CQ exceptions are retained only on their appropriate C fibers; the stronger parent formulas are preserved before subtracting.
6. Section13.5 retains the positive numerator before enlarging the denominator. Its exact1076945 decomposition, the two fraction comparisons and the conclusion W(U_ell)>1076944 agree with §7 of this receipt. Other length branches remain stronger. The earlier1076917 and995217 checkpoints are valid weaker statements and are not presented as additional resources.
7. The active orientation accurately reports both current demands, their distinct original populations and the still-missing compatible capacity uppers. It does not add matching weight to partition-exit weight or claim a selected-length exclusion.

### Evidence, authorship and review boundaries

I also read the exact numerical-certificate receipt at the same work commit, blob822858d121a0937107291e637f31d781241b5863. Section12 accurately reports its accepted counts, controls, launch/resource figures and external main-run source/exit gates.

The producer author, independent checker author, mathematical coverage reviewer and analytic contributors are distinguished correctly. Independent reconstruction of the producer is expressly not a separate noncoauthor audit of the checker's own code, a separate runtime/hardware check or a formal proof. The shared runtime and host are disclosed. This destination review performs no new implementation audit or scientific execution.

For the strongest-prior status in §12.3, I directly read PINE's independent-profile-native-review.txt, blob2d0d42d935a07d91584bdfee96e1232529e5dc71. It accepts PINE §11 at work blob3a3c60cf63a1b733cd26d4faa81f27b62088c5d8 / commit3adc4a63bde440241f9e72361ef7b5cb86f8a6e2. Thus the stated comparison with the accepted positivity-only5240/>5074 consequence is accurate.

The existing source proofs are reused. I am not a material author of the new incidence refinement or its stronger rounding, and this receipt does not independently re-review my own earlier CQ premise. It also does not certify a rich-complement upper, original ARR realization of an adverse control, or a complete integer cycle.

This completes the requested exact published-destination check for §§12–13 and the active orientation. No GitHub write, scientific rerun, expanded family or new theorem has been introduced by the review.
