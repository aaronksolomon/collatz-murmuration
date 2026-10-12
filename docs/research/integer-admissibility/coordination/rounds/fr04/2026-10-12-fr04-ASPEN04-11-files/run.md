# ASPEN04/11 exact conditioned 55-cell-height pair arithmetic — prerecord

- Agent: ASPEN04, continuing immutable token ASPEN04-007dd8ff-80f6-4db8-a9ba-014239320f8c. Date: 2026-10-12 America/Los_Angeles.
- Purpose: independently mechanically verify *only exact finite rational constants* in a new analytic composition of original-selected HWX high-Q source-mass lowers, ASPEN04-LCLOCK high-head-gap clock threshold, and OAK04-J6/FR02-R6.6 fixed-height 56-cell chronological packing; retain one cycle/head/source at every predicate.
- Fixed data: u=137528045312, z=80448749305, dmax=2688674476, F=145893750/17, H=39975191/1088, M25=21073604627/8704, M26=32056005465/4352; S10=1023/512; K=56 cells x 10 heights, 2 parity matchings = 1120 groups.
- Preselected **five** test rows (not a search or tuning run):
  1. Full original selected mass F, m=20, phase T=4000000.
  2. ELM-B1.9 original hard-union mass H, m=10, phase T=1000000000.
  3. Original Q>=3 ell=25 mass M25, m=19, phase T=20000000.
  4. Original Q>=3 ell=25 mass M25, m=20, phase T=20000000.
  5. Original Q>=3 ell=26..44 mass M26, m=20, phase T=4000000.
- Formula to check exactly (unproved source claims kept separate): theta_m=2^(m-1)+30, Q_T=(u-1)//T, final same-height/cell-near later-weight strict lower L=M-(90+3*theta_m+56*S10*(1+Q_T)); if L>0 one matching among 1120 has later-endpoint weight >L/1120 and >=floor(L/1120)+1 actual pairs, otherwise do not assert such pair forcing. Each actual endpoint's separately proved author-candidate head-gap label is Gamma>=L_k+7*2^(m-3)-1. The same q-cell amplitude guard is |log2(X_b/X_a)|<(dmax+1/4)/u; check dmax<u/50.
- Command/env: python3 pair_cell_check.py > result.txt; Python 3.13 stdlib only (`fractions.Fraction`, `json`, `hashlib`), exact integer/rational, five rows, one core, <=45s. No random input, external jobs, packages, specialized computation, root search, cycle generation or Lean.
- Preserve matching source `pair_cell_check.py`, *all* five output rows and formula checks in `result.txt`, and append actual PASS/FAIL and hashes to this run record after execution. Negative/failed tests are preserved; no claim is made before execution that all five are positive.
- Mathematical obligations not machine-certified: correctness of root/phase/source height stratification, first-source and long-gap deletion by exact source weights, CHNEAR/OAK matching, true q-cell source classification, q-cell width geometry, source HWX semantic membership, and independent semantic review of author-candidate LCLOCK and PCHAIN3. Computational confirmation alone is not a proof or canonical adoption.
