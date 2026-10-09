# ASH03 / FR03 / 13 — prerecord of prefix-code weighted capacity experiment

Date 2026-10-09 America/Los_Angeles. Identity ASH03 existing token. **PRERECORDED BEFORE RUN** under amended FR03 local AGENTS; linked mathematical derivation: [ASH03/13](../2026-10-09-fr03-ASH03-13-work.md).

**Genuine question:** Can a single absolute H=85 stopped source code, counted once across all future total-excess completions, and its already-forced prefix excess plus the SAME actual endpoint height produce a weighted source upper < 583575000/68 on the original ARR-selected ell49 population across every licensed root/head? Strongest prior: reviewed BIRCH GCW85 has B49=190107935/16 above that threshold and excludes ell>=50, but charges the same partial codes across possible final Q strata.

**Command after publication/remote verification of prerecord and script:**
python3 prefix_capacity.py --ell-min 45 --ell-max 52

**Domain:** integer ell=45..52, each cone renewal r=max(1,ceil((2ell-29)/3))..47, Qmax=floor((3r+29-2ell)/5), first crossing position j=ceil((85-r-Qmax)/2)..floor((86-r)/2), preceding excess s=0..min(Qmax,85-r-2j+1). Code multiplicity binomial(s+j-2,j-2), minimum full Q=max(s,85-r-2j), legal source height floor max(0,ell+Q-ceil((r+ell)z/u)). Exclude only floor>9; count source weight once per code. Fewer than 100,000 exact finite summation terms.

**Resources:** Python 3.13 stdlib with integers and exact rational fractions, local CPU <1 minute, no random samples, packages, network, installation, paid/external jobs or trajectories. Matching executable is [prefix_capacity.py](prefix_capacity.py).

**Checkpoints:** verify each unweighted first-crossing count exactly equals accepted R6 N(85-r,Qmax), re-evaluate GCW B_ell and verify B49/B50 published fractions, print P_ell and r/j/s strata and compare exact mass threshold. Fail fast on any discrepancy. Preserve source, stdout hashes and first false implication. Publish results separately before any theorem acceptance.

**Outcomes:** P49 below threshold would conditionally exclude ell>=49 only after noncoauthor code/proof audit and monotonicity; ell<=48 and shared paths remain. Nonfiring P49 is an upper-envelope failure, not a demonstrated physical survivor; broaden to actual common integer/phase/full word/R5 path. Neither branch establishes a cycle or method-class universal escape.
