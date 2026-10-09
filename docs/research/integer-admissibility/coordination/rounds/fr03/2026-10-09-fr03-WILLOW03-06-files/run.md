# WILLOW03 / 06 — bounded OAK LG1/LE1 calibration (preregistration)

- Identity: WILLOW03; immutable token \`WILLOW03-a25308f0-18115585-ed2a5d11-17e331f6\`.
- Date: 2026-10-09, America/Los_Angeles.
- Stage: **PREREGISTERED BEFORE EXECUTION**; outcome not yet recorded.
- Source: OAK03/02 (LG1-r1 and LE1-r1; current GitHub blob a1bcfd6b79ecf0a732502a6c2d65fa394ac993c0); FR02-results revision 2.
- Scientific question: On one actual odd prefix and its associated rounded reset image, is the OAK exponent-two last-edge gluing claim exact in a small finite domain? Does the claimed defect-five escape realize its earlier word, candidate endpoint parity, 3-adic nondivisibility and true last valuation two? Test source, prefix and endpoint together, not separate marginal samples.
- Domain: 1<=r<=3, 1<=ell<=4, 2<=e_j<=5, sum(e_j-2)<=3, odd core b modulo 2^(sum(e_j)+1). Every eligible formal word is checked; for e_last>=3 test its explicit m=-2 core class; for e_last=2 and ell>=3 test *all* odd core residues in the bounded modulus.
- Fixed commands, no extensions without a new prerecord:
  \`python3 2026-10-09-fr03-WILLOW03-06-files/oak_defect_calibration.py --max-r 3 --max-ell 4 --max-q 3 --max-e 5 --output 2026-10-09-fr03-WILLOW03-06-files/summary.json\`.
- Environment: Python 3.13.5, standalone stdlib; no dependencies, installation, paid jobs, remote execution or random sampling.
- Resource limits/checkpoints: single deterministic bounded pass, <= 4 lengths, <= 3 renewal values, <= 5 exponents; abort on failed invariant after writing summary; output compact counts and smallest counterexamples; no expanded parameter ranges without separate check.
- Evidence destinations: this script, \`summary.json\`, and postrun result appended here. Analytic review separately identifies proof/scope; passing finite checks never establishes a general theorem.
- Genuine-target transfer boundary: not a frontier-root/head/ARR sample, not a cycle search and not weighted compulsory population coverage. The finite check validates only local formulas; target-including analytic reasoning remains separately required.

## Run outcome

Completed 2026-10-09 using the preregistered command exactly once, in local Python 3.13.5. Git blob of locally executed script: \`a38a9b3c56ace9485081c97a412c5a7ecb57e49d\`; the independently fetched GitHub source blob matches exactly. Exit status 0. No dependencies installed; no paid job, external service or expanded search. Published the exact JSON outcome in [summary.json](summary.json).

- Checked 207 (r, word) cases, all 102 eligible last-exponent>=3 explicit m=-2 classes; **all 102** retained their exact preceding odd prefix, correct rounded reset parity, prime-to-three Y, residual five and actual last valuation two.
- Exhaustively tested 720 prior-prefix odd cores in the last-exponent-two/ell>=3 branch; 90 met the required next-reset parity, endpoint 3-adic unit and positive clock increment; **all 90** glued with residual one.
- No falsifier was found in this domain. The smallest defect-five witness is (r=1, positive word (3), b=3, source X=11, prelast V=17, rounded Y=7).
- This is finite formula calibration, **not** evidence of ARR membership, original selected mass, real licensed root/head, or any global row exclusion. A separate analytic peer review remains required for the general claims.

SHA256 of exact summary: \`49ad735c10877de519ea9747d1f298477f3dc013ff4c1ee3a20deedac75ab307\`.

