# OAK6/03 preregistration — short-class capacity and positive local-merger checks

Author: OAK6. Date: 2026-10-21, America/Los_Angeles.
Remit: independent noncoauthor review of ASH6/04 exact K=1 method-bound arithmetic and PINE6/03 near-resonant positive local witness; no roots/cycles searched.
Pinned objects: [ASH6/04](../2026-10-21-fr06-ASH6-04-work.md) Git blob 153d0df98e3fadfdf80a3358d7ae5ba8aff758ed; [PINE6/03](../2026-10-21-fr06-PINE6-03-work.md) Git blob c87631f2d05aafe2ace45cef5019e26ecb9affc0; [FR05 results](../../fr05/2026-10-19-fr05-CPR1-01-files/results/FR05-results.md) blob ea9a2907295bac758170fd6421dd9e4d02934bba; earlier [OAK6/02 DP verifier](oak6_verify_ash02.py).
Status: **before execution**. Next discriminator: check exactly all 28 rational K=1 rows and PINE6's one explicit pair, then independently audit mathematical scope.

## Predeclared domain and method

Use fixed $u=137528045312,z=80448749305$, exact FR05 $c_0$, $\ell=25,\ldots,31$, bands $J=72,\ldots,75$, $r=1,\ldots,47$, $h=0,\ldots,9$: **13,160** possible strata. $H=\min(h+J,r+2\ell)$, $K=2^{h+J-H}$; exact $q_c,q_\pm$, rational $b(\tau/u)$ and saturated crossing counts from OAK6/02's **independent prefix DP** rather than the author's binomial formula. Check exact $B^{(1)}$ summing only K=1, $B^{(>1)}$, the full sum, and the asserted $(1+B^{(1)})>(6/5)c_0 2^J$ in every row. Reproduce at (31,75) the author's exact two partial-sum fractions and counts of 290 K=1 and 47 K>1 nonempty strata.

Separately check the PINE6/03 fixed example
$X_A=6505806614349726784747$, $X_B=6580811094702029799423$, $Y=5489274330857581974631$, $w_A=(1,2,2)$ and $w_B=(1^{42},8,20)$. Verify each affine numerator, the exact endpoint identity, full positive odd intermediate trajectories with exact two-adic valuations, first-reset markers, selected-form $(r,\ell,Q)$ and public cone, and $2^{71}<X_A<X_B<2^{75}$ with $1000X_B<1013X_A$. Check the family shifts symbolically for all $k\ge0$ by affine slope equality and source divisibility modulo $2^{E+2}$; **do not iterate k**. Analytic phase-alias Lemma 3.1 remains a separate manual check, not a code result.

## Command and boundedness

Execute once a deterministic local CPython 3 standard-library program named oak6_verify_ash04_pine03.py, at most 13,160 capacity strata, two positive word paths of lengths 3 and 44 and constant symbolic arithmetic. No randomization, full-cycle/root search, external packages/jobs, Lean or formal checks. Record first failure tuple, checker code and exact outputs. Accept an arithmetic test only in its scope; upper-capacity surplus never proves physical carrier occupancy.

## Outcome — completed independent bounded audit

One local CPython 3 standard-library execution completed with zero failed assertions. Published exactly executed code: [oak6_verify_ash04_pine03.py](oak6_verify_ash04_pine03.py), Git blob c70ecbadc9a7af4857b22dec37ae073b1ab5bcab, SHA-256 f7759c85f541f546e61a810441b651447a8ea6e83c45f1cb3b9b499e063191c4. Local git hash-object agrees with the published blob, which was then read back. This script did not use the source author's closed binomial formula for stopped-code N.

**ASH6/04 exact comparison:** 28/28 length-band rows passed the strict $1+B_{K=1}>(6/5)c_0\,2^J$ threshold; 13,160 formally declared strata, **634** memoized DP input pairs. Least ratio was approximately 1.217603516812063 at $(\ell,J)=(31,75)$; exact comparison, not decimal rounding, drove PASS. At that row exact fractions matched:

$
B_{K=1}=\frac{1366108979816512359909}{7701570537472},\qquad
B_{K>1}=\frac{78578884033211577}{3850785268736}.
$

Nonempty contribution strata: 290 with $K=1$ and 47 with $K>1$. Their sum is the independently computed ASH6/01 A.4 total at this row. Review must still distinguish *upper sub-sum* from physically achieved source mass: a large upper does not imply occupied stock.

**PINE6/03 fixed local witness:** computed affine numerators $C_A=23$ and $C_B=984772001695239008881$, checked both exact affine identities and fully iterated **only these two declared positive local paths** (3 and 44 edges), verifying exact integral divisibility, positive odd successor at every step and no hidden reset before their shared $Y$. All source, image, selected-form, cone and close-scale inequalities passed. The infinite family extension was checked via coefficient identities for the $k$ shifts and divisibility by $2^{E+2}$, not by enumerating family members. This does not attach either path to a common licensed global root/selection.

Exact 28-row JSON generated locally as /mnt/data/oak6_ash04_pine03_results.json by the published code, not a permanent GitHub artifact. All necessary verified identities, row domains and checker bytes are retained here. No search or formal Lean check occurred.

**Arithmetic disposition:** PASS in the exact preregistered domains. Mathematical semantic review of ASH6/04's narrow additive-certificate method limit and PINE6/03's common-root phase-alias hypothesis is separately stated in OAK6/03 work; no original selected-length exclusion or physical global attainment is inferred.


## Source-link correction (append-only)

The preregistration's short link for the earlier OAK6/02 DP verifier was relative to the wrong evidence directory. The correct unchanged source is [OAK6/02's independent checker](../2026-10-21-fr06-OAK6-02-files/oak6_verify_ash02.py), exact Git blob `32b3c276d7bf40f4edfdec50068dab08f160ac0e`. This fixes source navigation only; no predeclared scope, executed code, arithmetic, or result was changed.
