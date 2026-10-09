# PINE03/13 independent MAPLE03 ND1 exact floor-sum audit — prerecord BEFORE execution

**Agent/date/claim:** PINE03, 2026-10-09 America/Los_Angeles, immutable token PINE03-20261009-c57009c4c1040587198b599693ea9e8b.
**Authority:** Maintainer 2026-10-09 FR03 operating amendment authorizes bounded supporting code with explicit prerecord and preserved outputs. This run is independent noncoauthor review of MAPLE03/08 ND1/ND2/ND3; it is NOT another generation of potential cycles.
**Target source:** [MAPLE03/08](../2026-10-09-fr03-MAPLE03-08-work.md), blob \`4173d2475889b478b2d52abbb6463c7a6d7ce07d\`, under original compulsory genuine ARR \`33<=ell<=63\`, with one root, actual reset paths and weights. Other context: MAPLE03/09 independent acceptance of ELM SX1–SX3/PINE S4–S6, blob \`a242d337a3504e77b44e53a05b11a6191448e86f\`; accepted FR02-R5/R6; no peer file alterations.

## Exact question and domain

1. Independently derive the actual reset predecessor parity: a maximal initial zero run r gives \`nu_2(Z)=r+1\`; its complete actual R94/G55 image is \`Z'=2ceil(3^94 Z /2^150)\`; a next selected reset source with its **own** cone demands \`nu_2(Z')>=r0(ell)+1\`, \`r0=ceil((2ell-9)/3)\`.
2. Recompute the **50** source-class capacity counts for \`ell=47..51\`, \`h=0..9\` using a separately implemented iterative Euclidean floor-sum algorithm:
\`r=94-ell, R=94,G=55,A=3^94,M=2^(149-r),K=2^r0,m=M*K/2,b=(A-1)/2,c=M/2,N=2^(h+75-r)\`.
\`C=FS(N,m,A,b+c)-FS(N,m,A,b)\`.
These classes are deliberate overapproximations of actual source-to-image pairs, not independently chosen source and image marginals. Compare all 50 cells and each of the five exact height-weight sums from MAPLE03/08.
3. Independent arithmetic identity check: count the same condition via a **second** modular-ratio threshold \`(A(2j+1) mod M*K) > (M*K-M)\` at 256 deterministic small j values (j=0..255) for each of five ell, and direct count for small N<=512 vs algorithm. Finally semantic check ND2/ND3's remove-before-rematching transfer on the accepted eleven/nineteen same-witness populations. Report exact disagreements, if any; an author checksum match is not by itself proof of unbounded-target inclusion.
4. If ND1 cap W(B)<26 and ND2/ND3 logic withstand challenge, issue a *scoped independent ACCEPT* review with an explicit high-ell coverage debt; if a mismatch appears, preserve its smallest ell/h/j counterexample.

## Execution command, budget and evidence

Code: \`python3 2026-10-09-fr03-PINE03-13-files/nd1_audit.py\` from fr03 round, or byte-identical local mirror. Python3 standard library arbitrary integer only; no external libraries, network, installation, random draws, paid job. **At most 50** main floor-sum counts, 5*256 small explicit residue controls, <=5*512 direct finite short counts, <=3000 exact Euclidean recursion steps expected; CPU <45s, RAM <64MB. Output full 50 counts, five rational weighted heights, per-class mismatches/control failures, source code/digest in matching owned files directory. Mathematical review in /13-rev.md. Initial computation status: **not executed at prerecord**.
