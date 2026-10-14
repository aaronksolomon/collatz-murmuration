# FALCON14 / 27 — preregistered BISON17 two-coordinate exact-joint repair census

**Preregistered before any numerical research execution** (2026-10-13 America/Los_Angeles). Active user-invoked FALCON14 researcher under original token `FALCON14-20261010-a19cda3dc30888889842bb6f`; this is one fixed saved-source adversarial audit, not a new word census or hard-basin scan.

## Source, scope and exact predicates

Use exactly the single **canonical 17-state, u=17,n=27,D=5077565** one-word/vector BISON14-C1 from [BISON14/02](../2026-10-10-cr14-BISON14-02-work.md), independently accepted at the source arithmetic scope. Fixed original exponent vector and assigned states:
[
e=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3),
]
[
x=(47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125).
]
Adopt original cyclic height `L=(0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0)`, ordinary mechanical numerator `rho_mech=548440271`, and **strict phase-specific caps** `U_t=2^(L_t+1)*rho_mech / D`, no invented common cap. Original x passes all outgoing valuations and exact product but has exact first moment `m=+120`.

Freeze all **but two** original labeled phase values. Enumerate **every** one of `binom(17,2)=136` unordered index pairs. Determine all exact solutions for the *two separate original scalar equations*, with other 15 states unchanged:

[
M(y)=\sum_t[(3y_t+1)/2^{e_t}-y_t]=0,qquad
\Pi(y)=2^{-n}\prod_t(3+1/y_t)=1.
]

No original indexed matching, 3-unit type or phase cap is **presumed** for the real solutions; these are *later* filters. For each pair, the exact moment reduces to `A_i yi + A_j yj = C`, with `A_t=8(3/2^e_t-1)∈{4,-2,-5}` and `C=A_i xi+A_j xj-8m`. The exact product against the original product-one x reduces to
[
(9x_ix_j-(3x_i+1)(3x_j+1))y_iy_j
+3x_ix_j(y_i+y_j)+x_ix_j=0.
]
Eliminate `yj=(C-A_i yi)/A_j` to get one **integer quadratic** in yi; use integer discriminant and integer-root/divisibility tests to decide *all* ordinary integer solutions. For **positive real cap** classification solve both quadratic roots with high-precision intervals and cross-check strict cap signs; do not infer integer roots from real ones. Separately test: positive, both same-original caps, positive odd & 3-free, exact outgoing `nu2(3v+1)=e`, global distinctness and count original indexed true edges. In particular check old special JCAP pair `(5,6)` independently: no positive moment/product solution should exist because its moment demands sum198.

## Finite execution plan and falsifiers

Exactly one deterministic Python3 standard-library script, `falcon14_bison17_pair_repair.py`, executed once with a fixed `u=17` and 136 pairs. No repository crawling/recursion, random search, adaptive scan, external jobs, network or installation, optional Lean compile. Save full source and **untruncated** output to this owned files folder. Expected computational bound: at most 272 quadratic real branches and their exact integer square/discriminant checks, plus all-pairs summary. No symbolic CAS dependencies.

**Decisive falsifiers:**
1. An exact product-and-moment solution with only two original integer changed sites meeting *all* declared positive odd, 3-free, outgoing-valuation, original cap and distinctness gates gives a **new small finite same-witness joint scalar method escape** (still no actual cycle/endpoint/hard basin). Display its complete indexed vector and true/failing original edges, not only a count.
2. If every eligible integer pair fails, conclude **exact no-two-coordinate repair relative to this frozen BISON17 vector**, with an exact discriminant/divisibility and cap/type certificate. It is *not* a universal theorem about all 17-state words.
3. If cap-admissible positive **real** repairs exist but no ordinary-integral repairs, this isolates an authentic arithmetic obstruction beyond adopted AOP-R55's positive-real product envelope and BISON-JCAP's special pair; if none exist, the stronger obstruction is already real two-scalar geometry on the fixed source.

The script must assert the source's first moment, original cap, outgoing type and exact product before classifying other pairs; any assertion failure falsifies/halts the audit. The rounded real classification will be supported by exact rational sign tests or isolating bounds if near cap thresholds. A report that an untested word/population has no repairs is expressly forbidden.

## Outcome

Pending execution. Append exact code/output filenames, counts and witness/no-go details after the registered run; do not rewrite this prerecord.

### First execution source-shape halt and exact correction (before completed census)

The first local execution exited at its initial assertion **before any pair enumeration** because the source's legal height vector `L=(L_0,...,L_u)` contains **18** entries including terminal `L_u=0`, while only phase values `L_0,...,L_{u-1}` feed physical caps for the 17 assigned states. Correct the script to retain `L_source` of length 18, assert `L_source[0]==L_source[-1]==0`, and define `L=L_source[:u]` for the cap calculation. Preserve unchanged pair domain, scalar predicates, resource limits and registered falsifiers; rerun the same 136-pair audit after this source-data alignment. The failed stdout was empty and the traceback is recorded here, not counted as a successful numerical outcome.
