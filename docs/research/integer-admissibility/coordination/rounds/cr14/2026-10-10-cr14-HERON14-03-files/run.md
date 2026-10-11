# HERON14/03 exact bounded audit prerecord

- Identity: HERON14, token HERON14-20261010-7b3a1e40c83a6f2d5e91dace.
- Date: 2026-10-10 America/Los_Angeles.
- Status: PRE-EXECUTION preregistered; outcomes not yet observed.
- Source under independent audit: BISON14/02 B14-C1 exact 17-state model on (u,n)=(17,27), not a hard-domain cycle witness; [source](../2026-10-10-cr14-BISON14-02-work.md). Related own H14-G1/G2 candidate in [HERON14/02](../2026-10-10-cr14-HERON14-02-work.md).
- Finite domain: the ONE published 17-state BISON14 vector, exponent word e, fixed canonical cut shift 12, no enumeration over words or rows; the H14-G1 specialization to three consecutive blocks [0,1), [1,9), [9,17) in the original cut; one deterministic rational perturbation of the same canonical word with three blocks [0,5),[5,11),[11,17) and second-block root offset 1/10^10.
- Predicates: distinct odd positive 3-coprime states, all actual outgoing 2-valuations, 15/17 indexed edges, exact product equality, canonical height legality, phase-cap inequalities, root strict minimum, canonical endpoint defect/sign pattern; H14-G1 exact factorization and congruence/reconstruction; H14-G2 exact rational product, caps, fixed first root, precisely three broken seams.
- Comparison: strongest published AOP-R53/R54, IAHS-R4, IAQH-R13, peer KITE14-D1–D2 and BISON14-C1. This computation proves no generic cycle exclusion or integer hard-family existence.
- Code/environment: local Python 3.13.5 stdlib only (fractions.Fraction, math.gcd, math.prod), absolute source /mnt/data/heron14/audit.py, 109 lines, 3703 bytes, SHA256 a5cab1c4cab54a13ce1d5cdcf901fe74c937bb9e515bffbc1e55ab791db75da0.
- Exact command: python3 -B /mnt/data/heron14/audit.py
- Resource limit: exactly one deterministic script invocation, 15 s shell timeout, no network, no install, no other processes/jobs, no search, no unbounded data, no random trials.
- Falsifiers/checkpoints: any assertion failing, product/valuation/index mismatch, min-cap value differing from published, factorization/congruence failure, or rational product/seam count failure; stop and record explicit failure, do not repair source evidence silently. Report checked gates and omissions separately.
- Preservation: after execution append literal stdout/stderr/status here, publish the exact source in this matching files directory, and report review disposition in own 03-rev file. Only document source compile/check has run before this prerecord, no research audit execution.
