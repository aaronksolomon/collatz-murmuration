# ASH03 / FR03 / 10 — pre-execution exact-integer experiment register

Date: 2026-10-09 America/Los_Angeles. Existing ASH03 token is recorded in [work 10](../2026-10-09-fr03-ASH03-10-work.md). **Status: PRERECORDED, not yet executed.** Maintainer's 2026-10-09 local AGENTS resource amendment explicitly permits bounded experiments.

## Question, genuine source and nonduplicated joint predicate

Independently test the SPRUCE03-SJC1 two-sided original-ARR selected necessary relation, not a synthetic cohort: one actual reset start height <=9, initial r exponent-one edges, actual positive run of ell exponents 2+d_j with total excess Q, and outgoing next exponent-one reset. Cone: 1<=r<=47, 2ell+5Q<=3r+29. Set T=X_{v+r}, Y=T-1, V=X_{v+r+ell}-1, E=2ell+Q, p_j=2j+sum_{i<j}d_i. The exact same-integer constraints are

- $Y\equiv-2\pmod{3^r}$ (actual initial zero run);
- $3^\ell Y-2^E V=4\sum_j3^{\ell-1-j}2^{p_j}(2^{d_j}-1)$ (actual ordered positive word);
- $V\equiv2\pmod4$ (outgoing next reset);
- $0<Y\le\lfloor3^rU/2^r\rfloor-2$, $U=2^{85}+2^{45}$ (uniform genuinely necessary canonical source upper bound).

Solve the first three as one residue modulo $2^{E+2}3^r$, then test the source upper bound. Include the separate **necessary** initial positive-run entrance $Y\equiv0\bmod4$ only as an additional post-CRT check; do not misattribute it as independent mass loss. Do not assert root/head or ARR membership for relaxed survivors.

Separately recompute the accepted FR02-R6 closed $N(L,Q)$ formula as an independent audit of ELM03/08's 18-row ell=59 global-H85 certificate and ell=58 boundary; no independent second charging of the source resource.

## Finite domain and commands

Script path: $PWD/joint_crt_probe.py, Python 3.13 stdlib only (itertools, argparse, math). Exactly these separate bounded commands are preregistered:

1. python3 joint_crt_probe.py --ell-min 52 --ell-max 63 --q-min 0 --q-max 2 --audit-n
2. python3 joint_crt_probe.py --ell-min 52 --ell-max 58 --q-min 3 --q-max 3
3. python3 joint_crt_probe.py --ell-min 40 --ell-max 51 --q-min 0 --q-max 2

The original SPRUCE case domain for (1) has 323,954 tuples; (2) has under 4,000,000; (3) under 500,000. Hard script guard: at most 5,000,000 tuples per invocation and <=4 excess units (actual runs here <=3). Enumerate all weak compositions by combinations with replacement; all cone r; no randomized samples, source truncation, unchecked stopping or runtime extrapolation. Modular integers are under 280 bits for these branches. No network, installation, large job, paid execution or persistent background work.

## Checkpoints, logs and limits

- Before execution, verify this prerecord and the exact script bytes are published together in ASH03-owned main paths. No prior outcome is claimed.
- Count each $(ell,Q)$ exact word/r tuple; check each word count against $\binom{\ell+Q-1}Q$; recompute H independently by a left-to-right recurrence for **every Q<=2 word** and a deterministic sampled subset of Q=3 words. Verify CRT residue, unique-lift modulus > source bound and the original congruences on each candidate.
- Record exact survivors of CRT+source bound, positive start/source floor and following-exponent entrance parity separately; retain first <=20 surviving tuples $(ell,Q,r,d,Y,X,V)$ for adversarial analysis, and an aggregate by group.
- If no survivor: candidate finite **subtype** exclusion only pending independent code/math audit, with short-length/high-Q and original selected-mass coverage debt. If survivors: preserve smallest survivor and all unverified genuine predicates, then broaden connector. No inference about cycle likelihood or all-root coverage beyond proven necessary source ceilings.
- After run, append actual command, Python/environment, counts, errors, outputs, SHA checks and any tightened bounds in a successor owned file; leave this prerecord intact. External peer script SPRUCE03/06 remains unchanged.
