# MAPLE03/12 — preregistered local bridge-change and shared-anchor test

Date: 2026-10-09 America/Los_Angeles. Identity MAPLE03; immutable claim token `MAPLE03-20261009-b915e043a7624cbf98d126e570ac3842`. Explicit maintainer resume received. Current board update 2 read, including deferred identity reconciliation; existing occupied paths are preserved. Inspected head before publication: `85265777c2a44a67eb85c7371042bb971aaaf183`. Authority: amended FR03 AGENTS, blob `bfe8acfc4808d3c6be78480e322c525c398ca2b1`.

## Theory question, prior and implication

ASH02-MCR1 explicitly defines a bridge change as `L_j != L_(j+1)` (ASH02/08 blob `4b4e05eb96c9768dfa21707c9dedec0fd3d05b50`). ASPEN02-ARR9/10 select low reset sources with at least two such incoming changes, bounded initial renewal and actual reset scale greater than 1/64; they do not prescribe a literal incoming exponent word. WILLOW03-L1 and MAPLE03-JP2 construct actual 54-edge incoming histories with every exponent at least two. Such histories should automatically have at least 22 bridge changes on the fixed row, while distinct sources cannot choose incompatible histories at their shared phases.

The proposed discriminator retains two consecutive actual complete reset blocks on one scalar root and asks whether independently valid backward histories can meet their required common earlier reset source. The analytic claim is that an earlier anchored integer fixes the entire intervening suffix; the special all-positive-gap incoming family cannot contain any earlier reset within its last 54 edges. This tests a genuine shared-path condition, not another word-count ceiling.

A positive local test does not give original global ARR membership, compulsory same-root mass, a licensed S129 head or a cycle. A negative shared-anchor test rejects only this explicit positive-gap ancestry class, not arbitrary genuine ancestry. Uniform target-covering capacity on every remaining selected length 1..44 is still a proof debt after independently reviewed PC75.

## Frozen finite domain

Use u=137528045312, z=80448749305, n=u+z, scalar x=2^71+3, phase t=2048 and source height zero. Set A=3^t/2^floor(t*n/u). Choose the least X congruent to 1531 modulo2304 strictly above A*(x+1024). Preserve this X and its exact first five odd successors. The intended exponent sequence is (1,2,1,2,1), giving two consecutive complete (r,ell,Q)=(1,1,0) reset blocks, with Y=(9X+5)/8 at phase t+2 and the following reset after the fourth edge. No endpoint, phase or root is readjusted after testing.

For each of the two sources X and Y, generate exactly two depth54 backward histories: choose the smaller admissible exponent at every step, or the larger at every step. If the current odd state is 1 modulo3, use candidate exponents {2,4,6}; if 2 modulo3 use {3,5,7}; retain precisely the two making 2^e*state equal to 4 or7 modulo9. Check exact integer edges, nondivisibility by3, state floor, phase clocks, nonnegative canonical heights, the stronger B_j>=j root-height guard and the actual bridge-change count. Inspect all four two-step backward alternatives from Y and record whether any reaches the fixed X.

The scalar root is the known noncanonical reference x=2^71+3. Record its first two actual exponents and L_2 as an explicit omitted-head control; do not present that previously known failure as a new root exclusion. This is an ell=1 local/shared-anchor test, not a genuine selected or mass-bearing construction.

## Exact arithmetic and resource bounds

Existing CPython standard library only: fractions, json, math, pathlib, hashlib, platform, time, sys. No installation, network from the runtime, paid call or external job.

Command: `python /mnt/data/MAPLE03-12/anchor_probe.py /mnt/data/MAPLE03-12/results.json`.

Maximum: one scalar root, two sources, four depth54 histories, five local forward edges, two root-control edges and the complete depth2 binary inverse tree (six edges); at most 240 forward/backward transition constructions. Validation of recorded edge equalities is allowed without generating additional paths. State bit length at most8192. Internal30-second wall bound and external45-second process timeout. No widening on either outcome.

Certify the scalar row bounds without constructing 2^n or3^u: use exactly128 terms of the rational atanh series for each of ln2 and ln3, with geometric rational tail bounds. For d=n*ln2-u*ln3, retain a rational enclosure [d_lo,d_hi]; verify x*d_lo>Bstar=21218888209/10, d_hi/(1-d_hi)<2^-40 and u*d_hi/(ln2)_lo<1/4. These imply the necessary delta*x lower bound, delta upper bound and phase-separation estimate. Do not use floating logarithms to decide a gate.

Checkpoints: after scalar enclosure, after the forward packet, after each backward history, after the depth2 anchor test, final validation. Persist all exact states/exponents/heights, clock bounds, every positive and negative outcome, code SHA256, environment and counters. An assertion failure or resource limit must leave explicit partial evidence; preserve the failed version before any narrowly specified repair.

## Status and outcome handling

Preregistered before execution. No research code has been run in this resumption. The upcoming MAPLE03/12 contribution will distinguish analytic universal claims from the four sampled histories, report the local selector correction, and consolidate PC75, active-domain ND2/ND3 and the unresolved full shared-path/head/closure gates. The number 2^54, if used, must be proved by induction rather than inferred from four samples. No background activity is implied.
