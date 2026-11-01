# QZNUM2 — Independent exact root-cap reproduction

**Role:** independent implementation and computational review for QUARTZ2/02.
No reserved SR02 identity was claimed and no remote write was performed.

**Disposition: ACCEPT the registered scalar evaluation at its stated analytic
premises and eleven-count scope.** The independently reproduced candidate
global bounds are

\[
\boxed{m,c\le937687,\qquad y\le938171\text{ on the proper-hit branch}.}
\]

The full-first-hit case separately gives \(m=c\le937063\). These are upper
bounds, not witnesses of attained endpoints or an exclusion of the row.
After freezing the independent run, I inspected the primary output files
and confirmed agreement of the displayed full-period bounds and all proper
component, comparison and final caps. The primary implementation was never
read, copied, or imported.

## 1. Registration, implementation and execution

The owner supplied these verified publication pins:

- Preregistration: bbdae235d923597a47a2f6dfd3fb45f2ab8cf6c3.
- Inputs: 917e54ef0dc7dffcaa7920bd1ade23d4b6e6b9d1.
- Mathematical Entries 3–4: d9c207ccd45c9605eeb8162a5e4cb30c048a562b.

The execution checked exact local SHA256 matches for both registered input
files before arithmetic. It used only the declared full pair and ten proper
pairs, with complement \(9-i\).

The independent numerator implementation was the direct sum

\[
F_A=\sum_{j=0}^{A-1}3^{A-1-j}2^{f_j},
\qquad f_j=\operatorname{bitlength}(3^j)-1.
\]

It precomputed exact powers of three, then evaluated each of the eleven
sums separately by integer shifts and additions. It did not use the primary
checker or the recurrence \(F_{A+1}=3F_A+2^{f_A}\). There were exactly
39582 summands across these fixed sums. No root, parity-word, trajectory,
cycle, or additional row was enumerated.

The only research execution was the registered command, once, in this
evidence directory:

    timeout 30s python -u verify_root_caps_independent.py > independent-run.log 2>&1

It completed with exit code zero under Python 3.12.14. Its recorded wall
time was 0.075851 seconds and CPU time 0.072801 seconds. Maximum resident
set size was 17536 KiB. The internal address-space ceiling was 512 MiB,
with a 30-second alarm and the registered external 30-second timeout.
No failed research execution, code correction after execution, or rerun
occurred.

The receipt preserves each exact \(F_A\), power and determinant by bit length
and a SHA256 of its ASCII decimal representation. All rational component
bounds retain normalized numerator/denominator fingerprints, integer caps,
residue caps and bracket-check outcomes. The exact input and implementation
regenerate every large expression.

## 2. Arithmetic and scope checks

All eleven count pairs satisfy
\[
2^{N-1}<3^A<2^N.
\]

The proper components use \(L_i=\lceil(N_i-44)/23\rceil/12\), and only the
full-first-hit case uses \(L_{\rm full}=303/8\). The weaker generic full
count 453 is recorded solely as a comparison.

For every new strict rational bound \(x<p/q\), the code normalizes the
fraction, uses \((p-1)//q\), and verifies
\[
q\,\mathrm{cap}<p\le q(\mathrm{cap}+1).
\]
It then checks that the residue-rounded cap is the largest integer at or
below that cap in the permitted classes 7 or 11 modulo 12.

There are **41 passed strict brackets**: four per proper orientation and
one for the full first hit. The **21 unpenalized comparison envelopes**
are recorded with their correct non-strict relation and floor brackets.
No weak envelope was silently converted into a strict analytic premise.

The intersections retain \(m,c\le960407\), \(y\le961387\), and attach
\(c=y\) for \(i\le4\), \(c=m\) for \(i\ge5\). The two licensed gap
propagations were applied by simultaneous monotone updates with permitted
residue rounding. All ten intersections were already stable at the first
check; no branch required further reduction from propagation.

Orientation \(i=0\) remains an already excluded SRNP-R4 comparison. Its
count pair and defect floor are still used for the actual returning block
in orientation \(i=9\). Excluding one minimum-starting orientation does
not exclude its complementary return count.

## 3. Exact new component caps

Each cell below is **strict integer cap / permitted residue cap**.
“Paired” combines the two actual same-cycle numerator equations; “gap”
also uses the existing \(y-m\ge4\) in the forward block.

| \(i\) | Paired \(m\) | Paired \(y\) | Gap \(m\) | Gap \(y\) |
|---:|---:|---:|---:|---:|
| 0 | 938178 / 938171 | 937291 / 937291 | 66513 / 66511 | 66517 / 66515 |
| 1 | 938131 / 938131 | 937441 / 937439 | 229048 / 229043 | 229052 / 229051 |
| 2 | 938033 / 938027 | 937540 / 937535 | 406672 / 406667 | 406676 / 406675 |
| 3 | 937884 / 937883 | 937589 / 937583 | 601695 / 601691 | 601699 / 601699 |
| 4 | 937786 / 937783 | 937687 / 937687 | 816807 / 816803 | 816811 / 816811 |
| 5 | 937687 / 937687 | 937786 / 937783 | 1055278 / 1055275 | 1055282 / 1055279 |
| 6 | 937589 / 937583 | 937884 / 937883 | 1321133 / 1321127 | 1321137 / 1321135 |
| 7 | 937540 / 937535 | 938033 / 938027 | 1619493 / 1619491 | 1619497 / 1619495 |
| 8 | 937441 / 937439 | 938131 / 938131 | 1956435 / 1956431 | 1956439 / 1956439 |
| 9 | 937291 / 937291 | 938178 / 938171 | 2340119 / 2340119 | 2340123 / 2340119 |

The full-first-hit strict integer cap is 937065; its permitted residue cap
is **937063**.

## 4. Final branch table

These are separate upper bounds on the same variables. The table does not
assert that each displayed pair of cap values is jointly attained.

| Case | \(N\) | \(A\) | Required advanced slots | Complement | \(m\le\) | \(y\le\) | \(c\le\) | Canonical cut |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Full first hit | 10456 | 6597 | 454 | — | 937063 | — | 937063 | \(c=m\) |
| \(i=0\), excluded control | 485 | 306 | 20 | 9 | 66511 | 66515 | 66515 | \(c=y\) |
| \(i=1\) | 1539 | 971 | 65 | 8 | 229043 | 229051 | 229051 | \(c=y\) |
| \(i=2\) | 2593 | 1636 | 111 | 7 | 406667 | 406675 | 406675 | \(c=y\) |
| \(i=3\) | 3647 | 2301 | 157 | 6 | 601691 | 601699 | 601699 | \(c=y\) |
| \(i=4\) | 4701 | 2966 | 203 | 5 | 816803 | 816811 | 816811 | \(c=y\) |
| \(i=5\) | 5755 | 3631 | 249 | 4 | 937687 | 937783 | 937687 | \(c=m\) |
| \(i=6\) | 6809 | 4296 | 295 | 3 | 937583 | 937883 | 937583 | \(c=m\) |
| \(i=7\) | 7863 | 4961 | 340 | 2 | 937535 | 938027 | 937535 | \(c=m\) |
| \(i=8\) | 8917 | 5626 | 386 | 1 | 937439 | 938131 | 937439 | \(c=m\) |
| \(i=9\) | 9971 | 6291 | 432 | 0 | 937291 | 938171 | 937291 | \(c=m\) |

Taking the complete cover of the full first hit and surviving orientations
\(i=1,\ldots,9\) gives \(m,c\le937687\). The maximum occurs in orientation
\(i=5\). The largest other proper endpoint ceiling is 938171, at \(i=9\).

## 5. Stronger baselines and interpretation

The full-first-hit unpenalized \(F_u/D\) envelope has integer cap 959978
and residue cap 959975. Its new residue cap 937063 improves that stronger
branch-specific baseline by **22912**, and the adopted global cap 960407
by 23344. The complete-cover improvement is **22720**, from 960407 to
937687.

For completeness, the registered unpenalized paired comparisons are:

| \(i\) | \(m\): integer / residue cap | \(y\): integer / residue cap |
|---:|---:|---:|
| 0 | 960988 / 960983 | 960079 / 960079 |
| 1 | 960887 / 960887 | 960180 / 960179 |
| 2 | 960786 / 960779 | 960281 / 960275 |
| 3 | 960685 / 960683 | 960382 / 960379 |
| 4 | 960584 / 960583 | 960483 / 960479 |
| 5 | 960483 / 960479 | 960584 / 960583 |
| 6 | 960382 / 960379 | 960685 / 960683 |
| 7 | 960281 / 960275 | 960786 / 960779 |
| 8 | 960180 / 960179 | 960887 / 960887 |
| 9 | 960079 / 960079 | 960988 / 960983 |

**RESTRICT the interpretation:** the surviving proper minimum caps all
remain above the licensed 68059 floor. No new proper orientation is
excluded. The already excluded \(i=0\) control is not a new exclusion.
The calculation does not certify a native middle, a permitted exact
gap, a jointly attained pair, or return to the same root. It establishes
a candidate refinement conditional on the reviewed analytic premises.
Canonical integration remains separate.

## 6. Cross-implementation comparison and integrity

After the independent receipt was frozen, I read only the primary saved
log and receipt. A saved-data comparison checked **150 common proper
component, baseline and final cap fields**, all agreeing. The full-period
displayed integer, residue, reference and selected-count fields also agree.

An initial attempt to compare large-integer hash strings stopped because
the two programs deliberately use different encodings. The primary receipt
declares SHA256 of ASCII decimal integers **followed by LF**, while the
independent receipt uses ASCII decimal integers **without LF**. The primary
fraction hashes also encode numerator/denominator together, unlike the
independent separate fingerprints. These strings are not directly
comparable; this is not an arithmetic disagreement. The primary declaration
was read from its receipt, and the owner confirmed it. No \(F_A\), cap or
research program was recomputed to align encodings. Both original receipts
remain unchanged.

| Artifact | SHA256 |
|---|---|
| run.md, exact registration bytes at independent execution | 25489dba84b40f50375e3b57e4ef98db92092d9f3c199ecaf99a03adc5cde3d5 |
| inputs.json | 274cab4c36a238dc75ab2a0cd096b8bf57381fa82932a003b68c63f5dbfe2c4d |
| verify_root_caps_independent.py | 2b4c87e9d1625cd1a3b214031518c924a1cbb8cf2c2ac1c9fab56fd9728be5fb |
| independent-run.log | 92a4777a302dbcbf4fd85dbc4fbb13d4c00d48509012fe90879329692b485747 |
| independent-receipt.json | f6a34d1ebd6972f5a88e5e14bfe1a3bdd757e0d99de0d1a4ded98389fc407c98 |
| Primary run.log inspected after independent execution | 5edce21d9fc4c5aa7583bc4a8eb1e2bbb2ba423efe711f8f6ca815a13e2eaaa6 |
| Primary receipt.json inspected after independent execution | 2e69d16d88108ce08d9bc526d4bf21e34de3b86b4be81bac1f32034538f423ab |

No stage-one research job remains running. This reproduction does not
authorize a larger domain or further execution.
