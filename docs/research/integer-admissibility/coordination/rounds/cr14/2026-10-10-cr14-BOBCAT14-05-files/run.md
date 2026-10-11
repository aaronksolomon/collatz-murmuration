# CR14 BOBCAT14/05 — preregistered independent finite BISON-C1 check

- Date/author: 2026-10-10 America/Los_Angeles, BOBCAT14 (verified identity claim).
- Authority: user invoked agent; CR14 local AGENTS allows bounded direct numerical validation when preregistered and preserved.
- Source object: [BISON14/02 B14-C1](../../2026-10-10-cr14-BISON14-02-work.md) as read in CR14, single 17-state signed product-balanced vector, canonical rotation and caps, plus the BOBCAT14-M2 three-block prime-leak split of that same vector.
- Purpose: independently validate the reported exact arithmetic (all outgoing exponents, 15/17 indexed edges, product balance, canonical rotation, phase caps, numerator and endpoint mismatch) and derived three-block transfer calculations, including explicit counterfalsifiers. **Not** a construction proof, large-period transfer or generic cycle-exclusion experiment.
- Frozen input: `x=[175,263,395,593,445,167,251,377,283,221,83,125,47,71,107,161,121]`, `e=[1,1,1,2,3,1,1,2,1,3,1,3,1,1,1,2,2]`, `u=17`, canonical rotation start index 12, two seam boundary indices after entries 8 and 16; three blocks split as I1 indices 0..8, I2 index 9 and I3 indices 10..16. Claimed `rho_mech=548440271`, `rho(e_can)=300148531`, `D=5077565`.
- Command: `python3 validate_bison_c1.py` (pure stdlib, saved into this same files folder after execution).
- Execution: deterministic finite exact integers only, 17 phases, at most 10000 primitive integer operations, no loops searching candidate words, no dependencies, network, installations, paid calls or parallelism; max ~2 seconds, abort if exceeded.
- Test: calculate exact nu2 at each source, all 17 actual T(x), 15/17 edge matches and exact product, cyclic canonical heights `L_t`, root minimum, phase-specific strict cap slack `2^(L_t+1)*rho_mech-D*x`, endpoint numerator, 3-coprime/distinct; split into 3 true-odd-step blocks and derive `(x_1,z_1,x_2,z_2,R,S)`, B numerators, α13=t13 in M2. Print all exact values/failures as machine-readable JSON with `success` and expected-vs-actual; assertion failure aborts any promoted claim.
- Falsifiers: any deviation in exact product, valuation, cap, distinctness, canonical L, or prime-leak data restricts BISON-C1 and BOBCAT-M2. Successful finite check independently verifies the **one stated witness only**, not the general KITE/BISON theorems or cap-valid large basin. Large-cycle floor `X>2^71` expected false and `rho-D*x0` nonzero.
- Outcome: **completed, exact finite check PASS**, 2026-10-10.

Two deterministic executions under the same preregistered single input:
the first run showed exact success; a no-op assertion in the script was
replaced by two explicit closing/broken-seam checks, then the single
input rerun with identical full JSON output. No population extension,
new hypotheses, scaling or stochastic sampling.

Verified:
- 17/17 actual outgoing 2-adic valuations; 15/17 exact indexed matches;
  breaks only `8->9` and `16->0`.
- Direct product equality
  `45926681735521559997077523375609106923520000000`
  on both sides.
- Canonical rotation by 12 is legal with strict minimum root 47;
  `D=5077565`, `rho_mech=548440271`,
  `rho_actual=300148531`;
  all phase caps, minimum exact integer slack `208306667>0`.
- Same-vector three-block true-internal split has starts
  `(175,221,83)`, terminals `(425,83,91)`, with
  `B1=37075,B2=1,R=91,S=83`.
  The first adjacent missing seam ratio is `425/221=25/13`,
  and `alpha_13=t_13=-1`: the denominator prime 13 is
  carried in the fixed third block's terminal R, **not B2**.
- Genuine missing gates: `u=17<512`,
  `min X=47<2^71`, exact endpoint defect
  `rho(e_can)-Dx0=61502976 !=0`, two indexed edges broken.

Executed exact source is [validate_bison_c1.py](validate_bison_c1.py)
(Git blob `373ff4f8152c9f957458e779a3d2d8f4002e2e06`, local
SHA256 `2516ad4e19fc2e2ffa81b9e34e701b225b1da40d402e3e28c961002f9d59b978`);
complete output is [results.json](results.json)
(Git blob `0995f3821cc6d36a2514848b045c4cff3be1934d`,
local SHA256 `15c3c1bb326764234bd43fa004b278a445946e25d97616e7bf20f01ec9087861`).
Both Git blobs verified byte-identical to local executed artifacts
via `git hash-object`. No extra research computation performed.

Exact result interpretation: accepts a **finite, cap-valid, product-balanced,
nonclosing 17-state witness**, independent confirmation of the BISON14/02
numerical claim and a three-block prime-leak calibration. It does
**not** establish a high-basin/cycle-domain escape or generic exclusion.
