# MCC Carry And Erosion Return Audit

Date: 2026-09-18. Status: completed algebraic, notation, overlap and fixed-fixture
review. No strategy reconciliation or new exploratory probe.

## Receipt And Verification Boundary

The supplied GPT conversation excerpt is preserved verbatim in
[2026-09-18-MCC-return.txt](../../snapshots/2026-09-18-MCC-return.txt).
The date is receipt date. Its SHA-256 is
`8ed8bbf979e88435df818b4794ef27d54af0d0249aa757f2cd8a5239bfeab2ce`. The prior conversation
and the linked `verification_results.json` and `verify_mcc_lemmas.py` were not
supplied; `sandbox:/mnt/data/...` links name another session's artifacts and are
not available attachments here.

The claimed 35-row, 1,228-bridge, 59,252-pair and 2,382-erosion panel is therefore
**reported, not independently reproduced**. None of the promoted results uses
those counts as a premise. The two specified calibrations are independently
verified, including reconstruction of the positive pair from its two numerators.

Promoted statements and complete proofs are in
[RR-R13–RR-R16](../../results/relative-response-results.md#rr-r13-clipped-height-erosion-and-shallow-checksum).
The source theorems checked for overlap are `RR-R1`–`RR-R12`, `OAC-R3`,
`OAC-R16`, `OAC-R18`, `RWZ-R6`, and `SDP-R18e`–`SDP-R18j`.

## Claim Disposition

| Received item | Verified status and repair | Repository disposition |
|---|---|---|
| §1: gap poset survives changing sign of D | Correct; geometry uses u,z, not determinant sign | Explicit sign override in `RR-R16` |
| §1: -17 exposed zero with no neutral child | Correct; two component filter spectra prove the failure of the sign-uniform implication | `RR-R16`; fixed-fixture check |
| §2: relative heights, legality, numerator/mass identity | Already `RR-R2`, OAC/SDP containment and mass identities | Imported, not repromoted |
| §2: endpoint divisibility gives the integral odd orbit | Already canonical admissibility and the direct denominator proof in `RR-R3` | Imported |
| Lemma 1: integer carry iff neutral child; positive response | Already `RR-R1`–`RR-R3`, actually valid as a same-phase criterion at any legal positive parent | Retain full-zero premise only for absolute-zero child inference |
| §4: uniform gauge, localization problem | Uniform response already `RR-R4`; anchored nonconstant existence remains open | Work entry, not a new theorem |
| §4: primitive state vector and volume 1/D | Correct elementary consequences of the state equation and `RR-R1` determinant | Work entry with derivations; no existence inference |
| Lemma 2: first binary valuation, last ternary divisor, odd-depth exactness | Already `OAC-R3` and `RWZ-R6`; temporal translation verified | Source-preserving clauses in `RR-R14` |
| Eq. (11): no-neutral-child certificate | Correct; use the sharper proper-removal ceiling floor(E/D), not merely floor(S/D) | `RR-R14.3`; no parent-zero exclusion follows automatically |
| Lemma 3: strict depth/state bound and combined support bound | Correct; anchor gives strictness. Also holds for positive rational parent states when the pair is neutral | `RR-R14.2` |
| Lemma 4 and multilayer checksums | Correct; exact recurrence and zero-parent equivalence | `RR-R13` |
| Eq. (15): two-contact erasure failure | Requires the standing full-zero parent hypothesis; not an unconditional statement about nonzero fibers | Explicit hypothesis in `RR-R13.4` |
| Proper erosion | Requires 1<=h<ht(L); larger h reaches the mechanical child | Explicit boundary in `RR-R13`; empty mechanical phase imported as nonzero |
| Eq. (19): initial multiplier forces a trajectory | Correct for the supplied positive integral parent and the stated rejection tests | `RR-R15`; terminal valuation must be computed, not imposed by assigning zero |
| Lemma 5: quantized mass error forces closure in a narrow corridor | Correct after retaining all survival/integrality/terminal conditions | `RR-R15`; telescope proved without assuming periodic response |
| §8: positive nonzero-phase carry-5 pair | Exact numerators decode legal comparable profiles; response integral, parent not full zero | Reusable lab calibration and fixed tests; not a newly promoted empirical result |
| §8: a non-gauge integral localization theorem would finish the mechanism | Open proposal, not a proved or adopted direction | Work entry with precise survivor/anchor debt |

An actual exposed positive full-zero parent satisfying a no-descendant certificate
would refute MCC. “Direct exclusion” is a remaining proof obligation showing such
parents do not exist; it is not a way to dismiss an exhibited counterexample.

## Symbol Reconciliation

The [canonical glossary](../../../../reference/ia-canonical-symbol-glossary.md)
and the existing `RR` common context govern the translation. New erosion
operators are family-local; no global symbol reservation is added.

| Received symbol | Integrated symbol / meaning |
|---|---|
| $(u,z)$ row pair | $(n,u,z)$ with $n=u+z$, matching lab $(n,u)$ inputs |
| $p_t$ | $j_t(L)$, physical odd position; not the zero-prefix coordinate $\mathfrak p_t(L)$ |
| $A_t$ | $2^{j_t(L)}3^{u-1-t}=\omega_t2^{-L_t}$; $\omega_t$ remains the mechanical weight |
| $d_t=L_t-K_t$ | $k_t=L_t-K_t$; $d$ remains the row gcd |
| $m=S_+(F)$, $r$ with $m=rD$ | $S_+(F)$ and $m$ with $S_+(F)=mD$; notebook carry coordinate $m$ |
| $B_L$ / $\mathcal B_L$ | Canonical odd transfer $\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}$ |
| cyclic $c_t$ | $\operatorname{Resp}_{L,t}(\mathbf k)$; not physical cylinder carry $\kappa_j$ |
| noncyclic $c_0,\ldots,c_u$ | Finite trial response $f_0,\ldots,f_u$ in `RR-R15`; becomes $\operatorname{Resp}$ only after closing |
| $x_t,y_t$ | $X_t^{\mathrm{odd}}(L),X_t^{\mathrm{odd}}(K)$ |
| $Z(L)$, contact set | $\{t:L_t=0\}$; not full-zero family $\mathcal Z_{u,z}$ |
| $K^{(h)}$ | $\operatorname{Erode}_h(L)=(L-h)_+$, family-local |
| $\mathcal C_h(L)$ | $\operatorname{Chk}^{\mathrm{er}}_h(L)$, family-local shallow checksum |
| $t_-,t_+$ | $t_{\mathrm{first}}(F),t_{\mathrm{last}}(F)$ |
| $h=\max d_t$ | Local $H=\max k_t$ in the depth bound; erosion $h$ remains its integer parameter |
| $R_I=\lfloor S_+(I)/D\rfloor$ | $\lfloor E(I)/D\rfloor$ for a nonempty proper retained child |

The signed example displays a cyclic length-u height tuple in the receipt. The
integrated endpoint-marked representation appends $L_u=L_0=0$. This is a coordinate
convention, not a different profile.

## Exact Positive Calibration

On $(n,u,z)=(27,17,10)$, $D=5077565$, the supplied numerators uniquely reconstruct

```math
\begin{aligned}
L&=(0,0,1,0,1,1,1,2,2,2,2,1,2,2,3,2,3,0),\\
K&=(0,0,0,0,0,0,1,1,0,1,1,1,2,2,2,2,2,0),\\
w(L)&=111011101110110011110110000,\\
w(K)&=110110111010111011101101000,\\
\rho(L)&=240396043,\qquad \rho(K)=341947343,\\
\rho(K)-\rho(L)&=20D,\qquad
[\rho(L)]_D=[\rho(K)]_D=1750488\ne0,\\
\operatorname{Resp}_L(L-K)
&=(20,30,45,34,51,77,58,87,131,99,149,56,84,126,189,142,213).
\end{aligned}
```

The parent has 25 cells, the child 15, and the removed filter has six minimal
generators and mass $5D$. Its gap set is
$\{3,6,12,16,19,22,29,32,38,41\}$. This verifies a supplied exact witness, not
a search result. The numerator decoder reads the low binary bit, subtracts
$3^{u-1}$ when that bit is one, divides by two, and decreases the remaining
one-count when appropriate; it reconstructs the displayed words with zero
remainder and the specified row counts.

## Connection To The Notebook Work

The [DC work entry 2](../../../work/DC-work-01.md#entry-2--focused-higher-carry-notebook-controls)
records four seven-cell, nonzero-phase parents on the same row and 15 live
capacity/seam/gcd targets with no exact subset hit. Those observations remain
unchanged. The new pair is outside that tiny-parent sample and has a ten-cell
removed filter. It demonstrates an attained carry on the same row, not an
inconsistency with that sample or a full-zero parent.

The positive pair is a valuable success control for `RR-R2` response integrality
and OAC-R16 threshold-decomposition code. The signed atom is a scope-failure
control, not an input silently admitted into the positive-only `Row` class.

For eroded descendants in a nonzero notebook fiber, the correct test is
$\operatorname{Chk}^{\mathrm{er}}_h(L)\equiv(2^h-1)\rho(L)\pmod D$. Testing a zero checksum instead asks a
different question unless the parent is full-zero. Likewise the notebook's
scalar mass defect $e=[S_+(F)]_D$ is not a coordinate of the vector response.
They encode the same full-D neutrality obstruction via the root numerator
$4S_+(F)$, but their real magnitudes and geometry differ.

The finite closing lemma controls the much larger mass-error quantum
$2^{n-2}$; on this row it is $33554432$. A small scalar defect in a plot does not
supply the integer trajectory or terminal anchor required to use that quantum.
No saved parent is asserted to have an integral odd-state orbit.

## Verification And Incorporation

[Focused tests](../../../../../../../tests/test_mcc_theory_return.py) verify the
signed factorization, reconstructed positive pair and all its response
coordinates, fixed-profile erosion identities including empty-child boundaries,
first/last-contact arithmetic, and the noncyclic telescope. These finite checks
support the audit; the proofs above them establish the general statements.
The external claimed panel is not represented as reproduced.

Validation: `tests/test_mcc_theory_return.py` and `tests/test_mcc_paths.py`
pass together (16 tests); Ruff lint and formatting checks pass for the touched
helper and new test module. No full test suite was run.

[Reusable helpers](../../../../../../../collatz/mcc_theory.py) expose the positive
pair, exact relative response, legal erosion and checksum. The existing notebook
has user modifications and is left untouched. Results and the theory index are
updated; directions, state packets, manuscript and global symbol reservations
are not reconciled by this receipt.
