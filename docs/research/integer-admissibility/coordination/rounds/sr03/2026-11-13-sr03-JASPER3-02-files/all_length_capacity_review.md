# Independent review — all-length capacity and the explicit profile

Date: 2026-11-14 UTC. Reviewer: scoped internal `prior_audit` helper under JASPER3; no reserved SR03 identity. I did not author the all-length identity, feedback, or explicit profile. This is an analytical review with no code execution, new solver call, population search, or remote write.

## 1. Object and dispositions

I read the actual [profile_capacity_certificate.md](profile_capacity_certificate.md) §§2–4 and parent §8. The supplied checkpoint hashes were `9baa709fa714caad55aca6070519c94279b62969b43e31403ad6878a256c5743` for the companion and `96192995eff51baf519eae68d13e9b8d5d27238b8c220b8a0344a35f758d6b01` for the parent. These are parent-reported identifiers, not hashes independently computed by this reviewer. I also read the registered model definitions in [run.md](run.md) to identify every constraint in the profile claim.

**Final disposition: ACCEPT PC.2–PC.6, the conditional frontier, and the explicit fixed-cap profile optimum, with survival restricted to that stated projection.** The scalar-scope issue in §6 was corrected in the actual companion and parent text, as recorded in §8 below. Acceptance of the capacity profile does not extend to the full canonical scalar interface.

| Object | Disposition |
|---|---|
| All-length identity PC.2 and inequality PC.3 | Accepted for every positive low-episode length; no catalogue premise. |
| Direct feedback from the adopted cap, PC.4–PC.6 | Accepted by hand arithmetic, independently of the finite run. |
| Conditional restrictions at \(h=1274\) | Accepted. |
| PC.7 as one cyclic flag-consistent profile | Accepted. |
| All 35 registered model rows at \(M=893735\) | Accepted for this explicit profile by analytical checks below. |
| Exact minimum 1274 of that capacity projection, without the length cap 12 | Accepted. |
| The assignment \(c=m=M\) as a survivor of the full clean-high scalar interface | Not accepted; it survives only the retained coarsened \(A_{33}\) upper bound. |
| Finite-run execution, its saved certificates, and the other saved witnesses | Outside this analytical receipt; assigned to the separate computation reviewer. |

## 2. The identity has no finite-length hypothesis

Let

\[
n_p(\ell)=\sum_{r=p+1}^{2p}\mathbf1_{\{\ell\ge r\}}
=\min\{p,(\ell-p)_+\}.
\]

For every positive integer \(\ell\),

\[
(\ell-2p)_++n_p(\ell)=(\ell-p)_+,
\qquad
p-n_p(\ell)=\min\{p,(2p-\ell)_+\}.
\]

The first formula follows in the three ranges \(\ell\le p\), \(p<\ell\le2p\), and \(\ell>2p\); the second is the corresponding missing-prefix count. The actual incoming flag subtracts exactly \(s_{i-1}n_p(\ell_i)\). Subtracting its total maximum \(pB\), restoring its deficits, and using

\[
\sum_i(\ell_i-p)_+=u-h-pq+\sum_i(p-\ell_i)_+,
\qquad q=h-B-R,
\]

gives exactly PC.2. The incoming flag is retained throughout. Only its cyclic total equals the total of the outgoing flags. Every term of \(R\) and \(K_p\) is a nonnegative integer.

Consequently the terminal capacity for \(L_{2p}\) and incoming-prefix capacities for \(E_r\) prove PC.3 on the same cycle. Overlap between different prefix counts is part of the defined functional and requires no independence premise. Neither the outgoing \(W_b\) estimate nor the earlier 1240 calibration enters this proof. The /01 bound on low-episode length is unnecessary.

## 3. Direct fixed-row feedback

I independently checked the capacities by writing their exact rational values. The integer upper bounds in the companion are correct; the positive remainders are:

| \(M\) | \(T_6(M)\) | \(H_4(M)\) | \(H_5(M)\) | \(H_6(M)\) |
|---:|---:|---:|---:|---:|
| 915263 | \(293+8777/26244\) | \(847+2945/8748\) | \(291+8777/26244\) | \(107+26273/78732\) |
| 894251 | \(286+24389/26244\) | \(828+1061/8748\) | \(284+24389/26244\) | \(105+15641/78732\) |
| 893735 | \(286+20261/26244\) | \(827+5681/8748\) | \(284+20261/26244\) | \(105+11513/78732\) |

The strict integer capacities sum to 1538, 1503, and 1502. Since \(\mathcal G_3\ge6597-4h\), they give \(h\ge1265\), \(h\ge1274\), and \(h\ge1274\), respectively. Rounding before addition is essential and has been done correctly.

The rank argument retains the adopted \(m\ge c-936\) on all orientations. For \(c\ge890000\), the cross-product difference is indeed

\[
34\cdot56\cdot889064-6597\cdot81\cdot3139=15431233>0.
\]

Thus high slots of rank above 33 must be advanced. Selecting \(H-33\) of those actual slots is legitimate, and they have distinct ranks. The two PC.4 margins agree with the stated \(A_R(k)\) formula. They give \(c<894253\) and \(c<893740\); the permitted canonical classes \(7,11\pmod{12}\) give the stated caps 894251 and 893735. The alternative \(c<890000\) satisfies both conclusions already.

This is a chain of implications about one hypothetical cycle. Each smaller upper bound for \(c\) is also a bound for its same minimum \(m\), and the capacities are increasing functions of that minimum. The estimates replace one another; no two canonical losses are added. The retained conclusion PC.6 therefore follows directly from adopted SRBC and the newly accepted analytical capacities, without the finite optimization as a premise.

At \(h=1274\), the lower identity begins at \(6597-4\cdot1274=1501\), while the summed capacity is at most 1502. Hence \(3R+K_3\le1\). This forces \(R=0\), so every high block has length one or two. A low episode of length one would alone contribute two to the first defect sum and is impossible. At most one length-two episode is possible. An incoming double-high block contributes a defect exceeding one unless the following low episode has length at least five; a length-five exception costs one, and otherwise that length must be at least six. The two kinds of exceptional episode cannot both occur. These are necessary restrictions, not a native realization.

## 4. The displayed word is one profile, not separate histograms

The edge word PC.7 is cyclically consistent: its initial loops remain at flag zero, its one long excursion begins with a 0-to-1 edge and returns through the stated 1-to-0 edge, and each subsequent pair returns from zero to zero. Its final flag matches the initial flag. The edge multiplicities agree with all ten table rows.

The consolidated low-length counts are

\[
\begin{array}{c|rrrrrr}
\ell&3&4&5&6&7&8\\\hline
\#&1&543&180&148&72&107.
\end{array}
\]

They total \(q=1051\) and have weighted length 5323. There are 115 edges of type 01 and 115 of type 10, and 108 edges of type 11. Hence incoming and outgoing double-high totals both equal \(B=223\), and the chosen outgoing high lengths give \(h=q+B=1274\) and \(u=5323+1274=6597\). No excess high state is assigned, so \(R=0\).

The incoming-singleton episodes comprise the four 00 types and the 115 type-01 length-five episodes. Their total is 828. The only positive \(K_3\) term is the single incoming-double-high length-five episode, so \(K_3=1\). Direct episode counting gives exactly the displayed arrays:

\[
L_{1:7}=(4272,3221,2170,1120,613,286,107),
\]

\[
W_{1:6}=(4049,2998,1947,897,505,179),
\qquad E_{1:6}=(828,828,828,827,284,105).
\]

For example, the outgoing nonsingleton counts subtracted from \(L_j\) are 223 for \(j=1,2,3,4\), then 108, 107, and 107 for \(j=5,6,7\). Thus \(W_7=0\). All higher counts in the registered ranges vanish. In particular the four terms of \(\mathcal G_3\) sum to 1502 on this same word, in agreement with \(1501+K_3\).

## 5. All registered rows and the exact projection optimum

The registration has 11 \(L_j\) rows, 11 \(W_j\) rows, 12 \(E_r\) rows, and the nonempty-profile row \(q\ge1\): 35 model rows. The last is not another arithmetic capacity. Balance and total length are the additional equalities, already verified above.

For the nonzero critical counts at \(M=893735\), exact integer capacities are:

| Counts | Integer capacities |
|---|---|
| \(L_6,L_7\) | \(286,107\) |
| \(E_4,E_5,E_6\) | \(827,284,105\) |
| \(W_5,W_6\) | \(525,200\) |

The first five values follow from PC.5 and \(T_7=H_6+2\). For the last two, I checked

\[
C_5=525+\frac{83451}{104976},\qquad
C_6=200+\frac{188427}{314928}.
\]

For the other nonzero counts, the companion's conservative lower bounds on integer capacities are valid. In the \(L\) and \(E\) comparisons one may already compare the numerator \(8M+1=7149881\) against the displayed lower bound times its denominator, before adding the positive constant. For \(W_1,W_2,W_3\), the same check uses \(58M-11=51836619\). For \(W_4\), retaining its constant 28 gives

\[
51836619-1472\cdot34992=328395>0,
\]

so \(C_4>1500\). Every listed count lies below the resulting available integer capacity.

The minimum of the three \(L_j\) bounds is indeed the height-sensitive terminal bound for \(j\le7\). Both difference formulas in the companion are correct. The original-SRBC-minus-terminal difference decreases with \(j\), and at seven it is still

\[
\frac{3128791}{78732}>0.
\]

The coarse-minus-terminal difference is also positive throughout this range. The remaining counts are zero and every corresponding capacity is positive. Finally \(q=1051\ge1\). This verifies all 35 model rows analytically for the single displayed cyclic profile.

For every profile with arbitrary positive low lengths satisfying this same capacity projection, PC.2 and the four rounded capacities force \(h\ge1274\). PC.7 attains 1274 and has maximum length eight. Therefore 1274 is exactly the minimum of the specified projection both with the old length cap 12 and without it. This conclusion concerns the fixed-cap capacity model and does not require that a profile's low states have actual numerical values.

## 6. Initial scalar-scope issue and required qualification

The assignment \(c=m=M=893735\) satisfies the permitted canonical congruence and the retained **coarsened \(A_{33}\) scalar upper bound**. It is not a survivor of the more precise clean-high scalar inequality already present in SRBC.

To check this particular assignment, its equality \(c=m\) gives

\[
s<\frac{6597\cdot81\cdot2203}{56\cdot893735}<24,
\qquad
24\cdot56\cdot893735-6597\cdot81\cdot2203=23991369>0.
\]

Thus clean high ranks are at most 23. At \(h=1274\), the same already available rank pricing permits \(k=1251\) above rank 23. Comparing its bound to the retained one gives

\[
A_{23}(1251)-A_{33}(1241)
=\frac56+\frac{3990}{1603071}>\frac56.
\]

Together with PC.4 this yields \(c<893236+2/3\), rejecting the particular assignment \(c=893735\). This is a falsification of a stronger interpretation of the proposed scalar control, not an extension of the parent's theorem or a new whole-range calibration.

Accordingly, this review required the parent to name the retained \(A_{33}\) bound if describing that assignment, or to remove the assignment as a compatibility assertion. The closing claim that further gain must go beyond the capacity totals and scalar feedback also had to be limited to the **exact projection and coarsening used here**. The profile does not rule out gains from sharper use of the already available minimum-dependent scalar conditioning.

This qualification leaves the all-length theorem, final cap, and exact capacity-projection optimum unchanged. It prevents an abstract capacity witness from being promoted to survival of stronger prior scalar conditions.

## 7. Prior and review boundary

The terminal and incoming-prefix estimates are the earlier reviewed JASPER3/02 components; their predecessor map is in [prior_comparison.md](prior_comparison.md). The generic cylinder, minimum-compatible carrier, and canonical charge are prior. PC.2 is the new explicit incidence identity extracted from the finite certificate and now proved without a length bound. The computation is discovery provenance, not a premise of this proof.

The profile assigns no odd integer state values, native cylinder phases, total shortcut time \(n=10456\), or canonical rank placement. The initially proposed scalar assignment passed only a weakened control, as explained above. No integer orbit, full-prior survivor, whole-row exclusion, or limitation of all band methods follows. The separate reviewer of the saved two-cap computation is responsible for the execution and finite-witness claims in companion §1 and the corresponding historical sentences of parent §8.

## 8. Actual corrected assembly acceptance

After the parent reported the correction, I reread the actual companion's concluding paragraphs and parent §8. The parent-reported corrected hashes are:

- Companion: `001a04414c5de49768cdca8ad769847741c325f24835bc7970d5a73bdecf9d60`.
- Parent: `dbf7b931ec14dacca999af65665d0164e035a9344c3364fb30f0e211ca0facac`.

The companion now explicitly states that the fixed-upper-cap profile assigns no actual \(m,c,d\), does not establish compatibility with every conditional canonical rank inequality, and cannot use \(c=m=M\) as a simultaneous scalar witness. It identifies the rank-23 rejection of that attempted assignment. Its closing scope now allows further gains from conditioning the existing scalar interface on actual values or from retaining native phases and shared-image geometry. Parent §8 preserves the same distinction.

**Correction accepted.** The actual revised text resolves the scope objection. The high-count theorem, cap, all-length proof, and exact fixed-cap capacity-projection optimum are accepted as stated. The historical scalar test in §6 of this receipt records why the correction was necessary; it is not an unresolved objection to the revised theorem or profile claim.
