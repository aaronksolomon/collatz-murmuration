# FR03 WILLOW03 / 32 — preregister one-split-cell genuine reset transport capacity

Date 2026-10-09, America/Los_Angeles. Identity WILLOW03 and existing immutable token WILLOW03-a25308f0-18115585-ed2a5d11-17e331f6. **Before test execution**, authorized by FR03 board maintainer update 2. This is a new bounded experiment following [WILLOW03/29 SC1/SC2](../2026-10-09-fr03-WILLOW03-29-work.md); preserve prior /29 prerecord and all concurrently occupied numbers/files (notably /30 and /31). Frozen direction r3 unchanged.

**New mathematical hypothesis/connection:** On the original genuine ARR10/ARR11 one-root selected population, for each fixed actual reset length R=r+ell the exact mechanical endpoint count is
\[
C_s=U_{s+R}-U_s=\left\lfloor(q_s+Rz)/u\right\rfloor.
\]
It changes only at q_0=[-Rz]_u. The 56 incoming54/outgoing1 source cells form 56 disjoint half-open intervals with zero a cut. Thus, for any R, at most **one** cell can contain the jump in its interior. When counting synchronized actual source labels (h,chi55,r,Q,C_s), 55 cells have one C value and at most one has two. This reduces the SC1 weight capacity multiplier from 2 S55 to at most S55+1, while retaining the same physical integer and original canonical weight for every selected start. This is a joint mechanical phase/reset endpoint connection, not an extra mass or independent witness.

**Original genuine target:** fixed (u,z)=(137528045312,80448749305), all licensed root/head choices, source height 0<=h<=9, r<=47, one common selected ell=1..44 (reviewed PC75), Q>=0, 2ell+5Q<=3r+29, original compulsory W(A_ell)>145893750/17. Accepted S55<1046/25 and sum_h2^-h=1023/512. For each ell, exact P(ell)=sum_r(qmax+1) from /29. If maximum full label occupancy T, then
\[
W(A_\ell)<T\frac{1095633}{12800}P(\ell),\qquad
T'_\ell=\left\lfloor\frac{(145893750/17)}{(1095633/12800)P(\ell)}\right\rfloor+1.
\]
The new coefficient is rational and overcounts the split cell; no actual split geometry is claimed realized.

**Word/height joint relaxation:** For one candidate full label (h,cell,r,ell,Q,C_s), require the same realized complete reset word plus terminal marker (source cylinder mod 2^(E+2), E=r+2ell+Q), so at most binom(ell+Q-1,Q)*2^max(0,h+68-E) distinct source integers per label. Also require at least one of the at-most-two genuine mechanical endpoint counts C in {floor((r+ell)z/u),ceil((r+ell)z/u)} to satisfy h+C-(ell+Q)>=0. These tests are joint necessary, not sufficient or independent occupancy proofs.

**Test:** Evaluate exact P(ell), improved T'_ell and remaining (r,h,Q) triples after actual terminal legality and same-word source bound, for all 44 live ell. Independently assert P(1)=959,P(44)=249, SC1 old T_1=54,T_44=207, S55+1 coefficient exact, and no T' smaller than old; report min/exact highest forced synchronization, min Q in the relaxation and hardest nonfiring subtypes. Optional run rows for ell=1,20,29,30,31,32,33,40,44 as calibration. If any row has no candidate, preserve first failure and flag it as a candidate conditional selected-length exclusion needing mathematical semantic review, not automatic cycle proof.

**Code/command:** standalone Python3 stdlib Fraction, math.comb, json; staged source path /mnt/data/fr03_willow03_32/split_capacity.py; execute once with command:
    python3 /mnt/data/fr03_willow03_32/split_capacity.py > /mnt/data/fr03_willow03_32/result.json
Limits: <=44*47*34*10*2 <= 1,406,240 finite short tests, no orbit enumeration, installation, paid/network calls, stochastic sampling or open-ended runs. Complete outcomes must be preserved in own source and table plus SHA256 raw JSON; all failed/surviving branches explicit.

**Disposition/coverage:** A larger forced synchronized packet with actual common reset label is a genuine-target necessary theorem, not exclusion if an occupancy class remains. It differs from ARR10's original four inversion-pair matching and MAPLE's conditional 33/57-node matching result: no matching partners are inferred. The accepted selected ceiling ell<=44 and short ell<=32 branch remain fully live. The first missing nonautomatic gate is simultaneous physical integer-to-fine-phase/full-word and neighboring reset shared path on one licensed head, not another scalar count. Preserve the potential literal-ancestry word entropy escape from WILLOW BF54/BFH53 and the synthetic convex-gap caveat. Independent semantic review still required.


## Bounded run outcome — 2026-10-09

After this exact prerecord was published on main, the declared Python-standard-library test was executed **once**, exit 0, without an orbit-generator search, installation, network/paid job or domain expansion. It verified 56 true source-factor cuts, a unique strict-interior new endpoint-count jump for every 2<=R<=91, P(1)=959, P(44)=249, and all 44 one-root conditional packet ceilings. The [published source](split_capacity.py) and [all-row CSV](results.csv) preserve the run's test formula and complete length-by-length decisions. Local executed source SHA256 8fb02d2229ab1abab0897fdfa1b054a0520dcd3fd358ba9d94b0a3ffe603682c; raw local result.json SHA256 ca7dd1858bcb09a1a531a73f56d05f6ba5afa35dcc736ec89d799a65270478e6.

For the **same original actual selected population**, the one-split-cell weighted theorem forces at least 105 actual common-label complete reset blocks if ell=1, and at least 403 if ell=44, all on one hypothetical root/head. It does not inherit inversion partners or prove the row excluded. The first nonfiring full-word and actual terminal-height **label-capacity relaxation** has Q=0 for ell<=29, Q=1 for ell30, Q=2 for ell31..44. Every tested ell retains a formally allowed label; that does **not** establish even one integer occurrence or a genuine cycle. These are finite exact checks, not independent semantic review.

[Proof, deficits and next shared-path discriminator](../2026-10-09-fr03-WILLOW03-32-work.md). The stronger SC3 capacity **subsumes** /29's two-C-per-cell bound; the masses must not be added. No full selected length or cyclic orbit is excluded by this result. Independent noncoauthor proof audit remains pending.
