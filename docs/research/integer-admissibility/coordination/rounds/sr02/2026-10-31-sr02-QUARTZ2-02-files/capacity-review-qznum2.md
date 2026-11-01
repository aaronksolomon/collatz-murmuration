# QZNUM2 — Independent capacity-depth numerical disposition

**Disposition: ACCEPT the stage-two scalar evaluation and its independent
agreement at the exact registered scope.** This is an independent
implementation and numerical review; the mathematical multiplicity
extension is separately reviewed by QZREV2. No primary stage-two source
was read or imported.

The candidate complete-cover result is

\[
\boxed{m,c\le933143,\qquad y\le933239
\text{ for the other proper-hit endpoint}.}
\]

The full-first-hit case has the stronger bound
\[
\boxed{m=c\le930707.}
\]

The complete-cover cap improves stage one's 937687 by **4544**, and the
adopted 960407 cap by **27264**. No previously surviving branch is
excluded. These are necessary upper envelopes, not attained roots or a
cycle certificate.

## 1. Exact registration and independent execution

The owner released execution after verifying registration commit
3de3183af866775a08377680d0eba67ed3b5ef07 and blob
10e241281682489aa3800f08e4f9928c0e1f8467. Before arithmetic, the independent
program checked exact hashes for the registration, both input files, the
mathematical source and review, its own frozen stage-one helper, and its
own stage-one receipt.

The research execution was exactly once:

    timeout 30s python -u verify_capacity_depths_independent.py > capacity-independent-run.log 2>&1

It completed with exit code zero, without a fault, correction or rerun.
The receipt records 0.109621 seconds wall time, 0.108380 seconds CPU time,
and maximum resident set size 18920 KiB. Both the internal 512-MiB
address-space limit and the 30-second alarm were active, in addition to
the external timeout. Python was 3.12.14.

The program imported only the arithmetic helpers in its own frozen
verify_root_caps_independent.py. It did not call that script's main
function, checkpoint function or receipt-writing function. It independently
implemented the new depth formulas using quotient/remainder ceiling
arithmetic, and again evaluated each \(F_A\) by the direct odd-position
sum. Every resulting \(F_A\) matched its own frozen stage-one fingerprint.
The stage-one source, receipt and log were preserved.

The width remained exactly **1929371**, derived from the old adopted
allowance. Stage-one improved caps entered only comparisons, never the
capacity width or an iterative feedback premise.

## 2. Complete depth comparison

Exactly eleven count pairs and exactly 21 depths per pair were evaluated.
All **231 scores** are retained in capacity-independent-receipt.json,
including:

- \(b,K_b,T_b\);
- the exact unrounded numerator and denominator;
- the unbounded integer ceiling, before clipping;
- the proper/full clipping floor and final score;
- every maximizing depth, including ties.

All 231 ceiling brackets passed. Depth 21 recovered the registered
stage-one slot bound for every pair. The final selected counts are maxima
of constraints on the same support; no bounds across depths were added.
The full-only \(1/24\) increment was applied once, and never to a proper
block.

QZREV2's accepted source proves that depths above 21 cannot improve this
old-width capacity model. No depth above 21 was numerically evaluated.
Thus the finite comparison completes the depth choice within this
specified conservative model, without optimizing actual word-specific
residue alignment or compatible representatives.

| Case | \(N\) | \(A\) | Depth-21 count | Selected \(R\) | All maximizing depths | Strict defect floor \(L\) |
|---|---:|---:|---:|---:|---|---:|
| \(i=0\), excluded control | 485 | 306 | 20 | 20 | 19, 20, 21 | \(5/3\) |
| \(i=1\) | 1539 | 971 | 65 | 71 | 17, 18 | \(71/12\) |
| \(i=2\) | 2593 | 1636 | 111 | 127 | 17 | \(127/12\) |
| \(i=3\) | 3647 | 2301 | 157 | 183 | 16 | \(61/4\) |
| \(i=4\) | 4701 | 2966 | 203 | 242 | 16 | \(121/6\) |
| \(i=5\) | 5755 | 3631 | 249 | 300 | 15, 16 | \(25\) |
| \(i=6\) | 6809 | 4296 | 295 | 362 | 15 | \(181/6\) |
| \(i=7\) | 7863 | 4961 | 340 | 424 | 15 | \(106/3\) |
| \(i=8\) | 8917 | 5626 | 386 | 486 | 15 | \(81/2\) |
| \(i=9\) | 9971 | 6291 | 432 | 549 | 14 | \(183/4\) |
| Full first hit | 10456 | 6597 | 454 | 580 | 14 | \(387/8\) |

The notation means \(\Delta>L\). For the full case,
\(L=580/12+1/24=387/8\). The unchanged \(i=0\) selected count is a recorded
null improvement, not a reason to enlarge the domain.

## 3. Exact component and final caps

All eleven first-hit power predicates passed. The 41 new strict rational
caps passed both sides of their integer brackets, and residue caps were
checked to be maximal in classes 7 or 11 modulo 12.

The following cells are **strict integer cap / permitted residue cap**:

| \(i\) | Paired \(m\) | Paired \(y\) | Gap \(m\) | Gap \(y\) |
|---:|---:|---:|---:|---:|
| 0 | 932273 / 932267 | 931393 / 931391 | 66513 / 66511 | 66517 / 66515 |
| 1 | 932782 / 932779 | 932097 / 932095 | 228537 / 228535 | 228541 / 228539 |
| 2 | 932987 / 932987 | 932498 / 932495 | 405246 / 405239 | 405250 / 405247 |
| 3 | 933192 / 933191 | 932899 / 932899 | 599265 / 599263 | 599269 / 599267 |
| 4 | 933246 / 933239 | 933148 / 933143 | 812974 / 812971 | 812978 / 812975 |
| 5 | 933148 / 933143 | 933246 / 933239 | 1049994 / 1049987 | 1049998 / 1049995 |
| 6 | 932899 / 932899 | 933192 / 933191 | 1313793 / 1313791 | 1313797 / 1313795 |
| 7 | 932498 / 932495 | 932987 / 932987 | 1609729 / 1609727 | 1609733 / 1609727 |
| 8 | 932097 / 932095 | 932782 / 932779 | 1944056 / 1944055 | 1944060 / 1944059 |
| 9 | 931393 / 931391 | 932273 / 932267 | 2324631 / 2324627 | 2324635 / 2324635 |

These intersect only the registered old caps, canonical orientation and
gap inequalities on the same variables. All ten intersections were stable
at their first algebraic propagation check.

| Case | \(m\le\) | \(y\le\) | \(c\le\) | Canonical cut |
|---|---:|---:|---:|---|
| Full first hit | 930707 | — | 930707 | \(c=m\) |
| \(i=0\), excluded control | 66511 | 66515 | 66515 | \(c=y\) |
| \(i=1\) | 228535 | 228539 | 228539 | \(c=y\) |
| \(i=2\) | 405239 | 405247 | 405247 | \(c=y\) |
| \(i=3\) | 599263 | 599267 | 599267 | \(c=y\) |
| \(i=4\) | 812971 | 812975 | 812975 | \(c=y\) |
| \(i=5\) | 933143 | 933239 | 933143 | \(c=m\) |
| \(i=6\) | 932899 | 933191 | 932899 | \(c=m\) |
| \(i=7\) | 932495 | 932987 | 932495 | \(c=m\) |
| \(i=8\) | 932095 | 932779 | 932095 | \(c=m\) |
| \(i=9\) | 931391 | 932267 | 931391 | \(c=m\) |

The full-first-hit strict integer cap before residue rounding is 930713.
Its permitted cap 930707 improves stage one's 937063 by 6356, and its own
unpenalized permitted envelope 959975 by 29268.

The complete surviving cover has maximal \(m,c\) and other-endpoint
ceilings in orientation \(i=5\). All other surviving proper minimum caps
remain above the licensed 68059 floor. The comparison orientation \(i=0\)
was already excluded by SRNP-R4; its count pair remains a valid return
count in the \(i=9\) formulas.

## 4. Saved-evidence comparison with the primary

After freezing the independent receipt, I compared the saved primary
capacity-receipt.json with it. This was evidence maintenance: no capacity
formula, \(F_A\), endpoint bound, or research program was rerun.

The comparison record in capacity-independent-comparison.json reports:

| Compared quantity | Number | Outcome |
|---|---:|---|
| Saved depth-score rows | 231 | All agree |
| All seven primary score fields in every row | 1617 | All agree |
| Complete maximizing-depth sets | 11 | All agree, including ties |
| Selected support counts | 11 | All agree |
| Depth-21 counts | 11 | All agree |
| Defect numerator/denominator fields | 22 | All agree |
| Shared occupancy fields | 63 | All agree |
| Proper component integer/residue cap fields | 80 | All agree |
| Proper final \(m,y,c\) fields | 30 | All agree |
| Full-period cap fields | 4 | All agree |

There are **zero mismatches**. Every primary depth-score field was mapped,
including the negative pre-clipping ceilings.

The two implementations retain their documented fingerprint encodings.
Primary integer/fraction hash inputs include a terminal LF; independent
integer hash inputs do not, and independent fractions retain separate
numerator/denominator fingerprints. These different hash strings were
not compared as though they were the same serialization. Both executed
receipts remain unchanged.

## 5. Interpretation and stopping boundary

**ACCEPT:** the exact selected support floors, same-block defect prices,
component caps, final branch caps, comparison with stage one, and the
complete-cover refinement at the registered mathematical premises.

**RESTRICT:** capacity is an upper allowance for possible representatives,
not proof that they can occur together on the required connected trajectory.
No branch exclusion, native connector, exact return, representative
attainment, canonical adoption, or external novelty is certified here.
Bounds from different depths price the same defect once; none is added to
the earlier stage-one defect as another loss.

The run contains zero native transitions and zero enumerated roots,
words, histories or extra count rows. It introduces no feedback iteration.
No further research execution is planned or running from this review.

## 6. Integrity pins

| Artifact | SHA256 |
|---|---|
| run.md at stage-two execution | 26c9f6525144195547cf16c08af3d63138ab8da8f6dc068beada1838f0d0fc78 |
| capacity-inputs.json | 4cc5b2499b8bd22181743cb22a5b9b023a87ee8a5d0bd8ccf163d165923b1352 |
| multiplicity-source.md | 17d6886307c9c10a38e81180819fa7bf6ae05531defd9f7d6bab96d0400abb6a |
| multiplicity-review.md | 28a698f8291708aa645902ff05b9cd154b93593f306b4f9c697ea4dfa9c38f87 |
| Frozen own helper verify_root_caps_independent.py | 2b4c87e9d1625cd1a3b214031518c924a1cbb8cf2c2ac1c9fab56fd9728be5fb |
| verify_capacity_depths_independent.py | 3f90b8f8cdcd0532124d23c4e0de816f67aea72f8ec43c71bb764b381d634fd5 |
| capacity-independent-run.log | be9d8050cbe0542ec87da2f56ebd5c74ebddd7cf286979ac44eb5ae743ef8d44 |
| capacity-independent-receipt.json | 6047f7fc1cb319dca96988826a2673f2aa02c4e3105497cb037153be3aa44cee |
| capacity-independent-comparison.json | 5ecade1fb7cbbb3c2580788df8ee5973f0bf9301fce9c6f1000145ffe62edab9 |
| Primary capacity-receipt.json, compared after independent run | 8016679459e30d691c97476526f2c38e585be4c130937c882b16da58b38acb17 |
| Primary capacity-run.log | 719d66ce45a15dbb334fb210eec79fe021b2fe83c6a5939233daa5be0f865ea1 |
