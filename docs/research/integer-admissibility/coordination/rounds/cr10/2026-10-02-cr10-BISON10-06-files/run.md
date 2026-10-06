# BISON10/06 run register — R3 joint exact-product propagation

Preregistered 2026-10-02 13:33 -0700 before execution.
Owner: continuing BISON10. Authority: CR10 r2 connected-researcher portable tier.
This is one bounded calculation on the already delivered fixed R1 binary-choice cube; it is not E1, a central run, a new row search, a paid/external job, or permission to enlarge the panel.

## Object and discriminator

Input: the exact local attachment `/mnt/data/bison10-session/files/results/r1/full-anchors-local.json`, SHA-256
`7ef43976fef4f9418defa3b395e38a8b7d7cb1fc54f167af3f571c2f15d5c960`.
The published R1 constructor deterministically reconstructs the same arrays.

Fixed row/root: `(n,u,z)=(24727,15601,9126)`, root `171816095`.
At each phase choose exactly one of the delivered minus/plus anchors. The root choices agree.
For each chosen anchor x use the fixed scaffold gap to compute its exact odd successor y.
Exact product/J2 on this fixed selection requires
`sum_t (v_p(y_t)-v_p(x_t))=0` for every prime p.

R3 asks:
1. Which exact phase is forced plus by the published p=3846629 equation?
2. After imposing every forced binary choice, does exact deterministic prime-factor propagation produce a contradictory prime equation?
3. If not, what forced choices / linked residual components remain?

This is a fixed-cube arithmetic discriminator only. It omits mixed-window collision constraints, identification of repeated phase representatives across TF/R0 windows, connected-block seam closure, and stronger cycle-only priors. A cube rejection is not a row or TF/R0 theorem; a surviving valuation system is not exact-product attainment without one common certified selection.

## Deterministic implementation and limits

Code path: `code/joint_product.py`.
Output path: `results/r3.json`.
Checkpoint path: `results/r3.checkpoint.json`.
Command:

```bash
python3 joint_product.py \
  --input /mnt/data/bison10-session/files/results/r1/full-anchors-local.json \
  --output /mnt/data/bison10-session/files/results/r3.json
```

One CPU process; Python standard library only; no network, installation, randomness or external service.
Deterministic 32-bit integer factorization uses fixed Miller-Rabin bases, small-prime stripping and fixed-seed Pollard-rho fallbacks.

Hard ceilings:
- at most 65,000 distinct positive integer factor inputs;
- at most 25,000,000 counted factorization/rho arithmetic steps;
- at most 100,000 exact residual DFS nodes after interval propagation;
- at most 20 seconds internal wall clock, respecting any smaller host limit;
- no new row/root/anchor candidate is visited.

Checkpoint after every 2048 phase records and before residual DFS. The output records terminal counts even on interruption; interruption or cap exhaustion is unresolved, never rejection.

## Outcome routing

- A prime equation with zero outside its exact remaining interval after propagated assignments: preserve that prime, current residual, forced-choice certificate and the dependency chain. This rejects only the fixed R1 cube.
- Complete assignment satisfying all fully factored prime equations: verify the integer product equality independently by exact numerator/denominator cancellation before calling it exact-product attainment; then test omitted mixed-window collisions separately before any stronger language.
- Propagation survives but search cap/large component remains: preserve forced phase(s), exact residual components and first unresolved component. Do not infer existence.
- Factorization/certificate check fails: mark R3 invalid/incomplete and repair before using any outcome.

No scientific claim from R3 is independently reviewed by execution itself.

## R3 execution receipt

Executed once after the preregistration and after verifying the local checker's Git blob matched published blob `74ecef09495e99d106712ca759e2b9fa27dcb96d`. (An apparent syntax typo during local base64 transfer was not present in the published GitHub code; the local copy was corrected to the published bytes before execution.)

Terminal status: complete. Wall time 2.288186 seconds; 62,402 distinct factor inputs; 6,801,322 counted factor/rho steps; zero DFS nodes. Fully factored equations covered 44,223 primes. The p=3,846,629 equation locates phase 93 and uniquely requires its plus anchor:
`226949455 -> 340424183` (minus) versus `226951111 -> 340426667` (plus).

Sparse interval propagation fixed 70 binary variables and then found p=14,029 with exact remaining range [-5,-1], so exact product is impossible throughout this fixed R1 binary cube. This is a cube rejection only; it is not a row, TF/R0, connected-block or cycle exclusion.

Published compact certificate: [r3-certificate.json](results/r3-certificate.json). The complete local output remains at
`/mnt/data/bison10-session/files/results/r3.json`, SHA-256
`3847d332a97fb761691e05a157413f5568013d58e72d6c41d80417da5af8088d`.
Executed checker SHA-256:
`2552b10750a70bcae0b3cb21177787ea90df0101c072e432473f0b748939b0fb`.

A post-outcome inspection shows the obstruction has a much smaller candidate certificate involving only primes 10427 and 14029 and their opposite requirements on phase 4728. Because that compactness statement is itself mathematical evidence, it will receive a separate preregistered verifier rather than being promoted from an unregistered inspection.
