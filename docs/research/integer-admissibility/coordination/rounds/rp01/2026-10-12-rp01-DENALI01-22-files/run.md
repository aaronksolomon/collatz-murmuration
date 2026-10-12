# DENALI01/22 — Knight-rank gadget-price monotonicity preregistration

- Owner: DENALI01, already claimed/resumed RP01 mathematical lead, 2026-10-12 America/Los_Angeles.
- **Status:** preregistered before execution; no numerical work for this experiment has yet run.
- Purpose: adversarially check the exact claimed simplification from the generic degree-eight protected two-site gadget graph to a *path independent-set condition in Knight rank* for (1/2<z/u<2/3), and the strict nearcritical decreasing price law. This is a candidate source-comparison/mechanism check, not an integer-cycle or full-D experiment.
- Sources: canonical CRF-R6, IA-R2.0/R2.26/28, DENALI01/05 legal gadgets and /21 fixed-prefix near-cost, EIGER/05 integer phase-factor capacity.

## Frozen bounded finite domain

Compute the first **at most eight** reduced upper continued-fraction convergents (n/u) of (log_2 3) with (5le ule5000), using Python Decimal precision 70; keep only (0<z=n-u<u), (D>0) and (1/2<z/u<2/3). For each row let (C=2z-u). For every rank (r=1,ldots,C-1), compute (t(r)=r z^{-1}pmod u), mechanical clock (a_t), exact positive weights (omega_t=2^{t+lfloor tz/ufloor}3^{u-1-t}), and proposed height-two gadget price (d(r)=rac12omega_{t-1}+rac34omega_t).

Check: (1) all candidate centers are exactly two-consecutive-a=1 times; (2) distinct centers are never within cyclic temporal distance 1 or 2; (3) eligible rank top [1,C-1] and previous height-one rank [u-z,z-1] bands are disjoint; (4) exact integer identity (d(r)=9omega_t/8); (5) (d(r)>d(r+1)) and exact rational inequality (u(d(r)-d(r+1))<2d(r)) for all adjacent eligible ranks; (6) any deterministic no-adjacent-ranks selected set ({1,3,5,ldots}) (bounded to first (lfloor C/4floor) positions) yields a legal endpoint-zero height-two bridge, nonzero actual internal canonical (q_r=-3) at selected ranks, and positive cost equal to the exact sum of selected prices. For rows with (C>12), test one rank-moving path of k=max(1,floor(C/40)) separated centers from left quarter toward right quarter by moving individual tokens through adjacent eligible ranks; assert no rank conflicts, strictly decreasing cost and per-step rational bound.

## Resource/claims

Standard-library Python only (math, decimal, json), at most eight rows, u<=5000, O(u^2) worst case for cyclic-distance pair check (u<=5000); no downloads/installs/external/paid jobs or Lean checks. Command: `python3 rp01_rank_gadget_probe.py`. Archive source, exact row set, activated checks and all outcomes/first counterexample as a matching -files report. This finite source is a falsifier only; any asymptotic result requires an independent symbolic proof and independent semantic review. Full-D evaluations are **not** part of the declared test.
