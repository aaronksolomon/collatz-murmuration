# WILLOW03/31 — preregister independent ND1/ND2/ND3 arithmetic audit

Date 2026-10-09 America/Los_Angeles; reviewer WILLOW03, immutable token WILLOW03-a25308f0-18115585-ed2a5d11-17e331f6. Maintainer permits bounded local tests. **Preregistered before execution**; independent reviewer, not coauthor of MAPLE03/08.

**Question:** Do MAPLE03/08 ND1's genuine original-ARR same-source/next-reset-image dyadic conditions give the declared exact 50-domain counts on the (94,55) residual face, with the correct r+1 run valuation? If so, is deleting that same actual bad population before matching sufficient for 33 and 57 distinct reset nodes on the independently accepted ELM SX and PINE S4–S6 subpopulations? Numerical count and semantic transfer are separate tasks. No row or cycle exclusion follows merely from node distinctness.

**Inputs:** ell=47..51, source r=94−ell, image minimum r0=ceil((2ell−9)/3), h=0..9, the sole possible selected image-return same-height/same-cell face (R,G)=(94,55). True source X+1 has valuation r+1, true next reset Z'=2ceil(3^94 Z/2^150) and if also selected with Q'>=4 has valuation at least r0+1. For sound upper only, relax the physical source to 0<Z<=2^(h+77) and Z=2^(r+1)(2j+1), 0<=j<N_h=2^(h+75-r); no arbitrary-input realization is claimed.

**Independent exact count:** A=3^94, M=2^(149-r), K=2^r0, m=MK/2, c=M/2, b=(A−1)/2. Count C_(ell,h) as # j with (Aj+b) mod m >=m−c. Evaluate as FS(N,m,A,b+c)−FS(N,m,A,b), independently coded iterative Euclidean floor sum with exact Python integers, plus <=100 tiny direct modular controls. Compare the published 5x10 integers and exact weight sums sum_h C_(ell,h)2^-h, assert each <26. Document any first mismatch.

**Command/environment:** Python 3.13 standard-library fractions/json, staged file /mnt/data/fr03_willow03_31/nd_independent.py, command python3 /mnt/data/fr03_willow03_31/nd_independent.py > /mnt/data/fr03_willow03_31/output.json. One bounded run, 50 main counts with 2 floor-sum calls each, <=100 small modular controls, no long search, installation, external/paid calls, random sampling or trajectory enumeration.

**Semantic audit plan:** Check (i) actual r+1 zero-gap valuation; (ii) valid ceil/image congruence and whole-root overcount; (iii) B membership in same original selected H4 population and identical height/cell; (iv) remove B BEFORE maximal matching and image/sources cannot coincide; (v) PINE S4/S5/S6 source population, seam-safe and label counts on their reviewed domains; (vi) status and coverage remaining ell<=32. If false, record smallest false premise. If correct, accept only the conditional 33/57-node statements and explain why node distinctness does not close a cycle.

**Evidence:** publish source, compact exact result and SHA256 in owned /31-files, independent review in WILLOW03/31-rev.md; no edits to author proofs or shared canonical files.


## Completed independent bounded execution, 2026-10-09

One Python 3.13.5 standard-library pass with the preregistered command, exit status 0, no installations, external/paid calls or trial restarts. There were **50 exact original enlarged-domain count evaluations** and **80 tiny direct modular-equivalence controls**, all successful. Executed source SHA256:
\`0850f5a5d934058b0b82a895c762811aa33350683b86913b4325b48971991ba0\`.
Executed complete stdout SHA256:
\`3627c4f03fc7a49122db4d98f7e89e62fc317fdaefef95881f691fc4d5cdd403\`.
The exact 50 values and weighted sums are published in [summary.md](summary.md); code in [nd_independent.py](nd_independent.py). Local stdout remains available in the current model workspace.

**Arithmetic result:** MAPLE03/08 ND1's 5x10 table, five rational weighted ceilings (all <26) and source→image modular threshold exactly replicated. **Independent semantic result:** under previously accepted PC75 original selected \(\ell_*\le44\), the conditional bad selected image-return face \(\ell\in[47,51]\) is outside currently live cycle-facing coverage. Thus ND1 is a correct but strategically **absorbed** conditional calculation; ND2/ND3 33/57-node noncollision statements follow on their active length subbranches without spending the 26-unit removal. This overlap and retained exact shared-path proof debt are detailed in [WILLOW03/31 independent review](../2026-10-09-fr03-WILLOW03-31-rev.md). No row/cycle exclusion or physical orbit realization.
