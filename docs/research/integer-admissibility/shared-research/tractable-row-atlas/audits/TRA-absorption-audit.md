# Critical-Root Absorption Return Audit

Date: 2026-09-07

Status: symbolic review complete; `TRA-S9`–`TRA-S12` promoted with
explicit subsystem and information-scope qualifications. No probe run.

## Source And Ownership

The user supplied “Critical-root absorption and a bounded basis for proper
carriers” as the follow-up to the compact hard-corner prompt. The return is
preserved byte-for-byte at
[2026-09-07-absorption-return.txt](./snapshots/2026-09-07-absorption-return.txt),
SHA-256
`386e02434cbece0de9320b357d15bc1f31e9a94ad1ea6c57138880c71af9f7f1`.

The established TRA root-observation workspace owns this continuation:
it extends `TRA-S6`–`TRA-S8` from individual roots and policy cores to
arbitrary compatible atomic transcripts. It does not require a new workspace
or transfer ownership to relative-response theory. The normalized statements
and full proofs are in [tra-sync-results.md](./tra-sync-results.md).

## Claim Disposition

| Received claim | Verification and disposition |
|---|---|
| Rational ternary observation identity, equations (5)–(7) | Correct for every physical word, not just zeros. $\gcd(D,6)=1$ makes all rational residues legitimate; concatenate and use `XRS-R39`. Retained in `TRA-S9`. |
| Monotone critical endpoints and precision dominance, (8)–(9) | Correct for arbitrary critical types: positive cumulative charges give nondecreasing endpoints. No equal-prefix-length or common-type premise is needed. |
| Component and interior-query absorption, (3), (10) | Correct once the union omits a bit and is unwrapped. A prefix contained for one compatible word is fixed for all because its first stopping point is determined by known bits. `TRA-S9`. |
| At most two components and four-observation basis, (4), (11)–(13) | Correct uniform structural bound. Properness supplies an unobserved cut; each critical interval has charge $>u$, total charge is $<3u$. Minimal interval-cover argument verified. `TRA-S10`. |
| Basis preserves the physical carrier under a fixed prior | Correct: the selected observations preserve all decoded bits and each component's earliest ternary residue; omitted observations are then derived on the same prior. No new words are silently added. |
| Component progression/window equivalence, (14) | Correct for joined observed-prefix itineraries, congruences, agreement and common windows. Hidden edges, closure and primitive-state distinctness are not part of this displayed subsystem. `TRA-S11`. |
| Four-observation certificate representation, (15) | Correct for certificates determined by those observations and their derived arithmetic. Not a four-query policy, runtime bound, or compression of independently supplied evidence. `TRA-S11`. |
| Exact one-component hidden-word carrier, (16) | Correct with prior rotated together with the physical word; earliest ternary modulus is $3^{u-A}$, which can exceed the remaining suffix modulus. `TRA-S12`. |
| Positive integer prehistories, (17)–(18) | Correct. Expanded the compressed backward-divisibility argument into a parity-preserving induction; a positive terminal integer and full divisibility imply positive integer predecessors for the prescribed word. `TRA-S12`. |
| Entrance progression and closure identity, (19)–(20) | Correct under the singleton component-state premise. The received $\rho(H_*)$ is only a scalar closure target; it must not suggest a realizing word exists. Renamed `CloseNum`. |
| Incoming-state separation, (21) | Open. Preserved in the work ledger only; neither absorption nor prehistory integrality proves separation or a uniform cycle exclusion. |

## Symbol Reconciliation

No global registry change is needed. Existing canonical objects retain their
names; all new descriptive operators are family-local and defined at use.

| Received symbol | Integrated form | Reason |
|---|---|---|
| physical root $r$ | $j$, earliest root $j_0$ | $r$ is reserved for Knight rank |
| threshold $\mathcal H$ | $u+d_2$, $d_2=n-\log_2D$ | Existing critical-depth definition |
| charge $\omega_j$ | explicit $1+w_j$ | Avoid an unrelated mechanical-weight alias |
| $\xi_r(w)$ | $X_j(w)=\rho(w^{(j)})/D$ | Exactly the canonical rational fixed coordinate |
| $\mathcal O_r(w)$ | $\operatorname{CritObs}_j(w)$ | Distinguish observation values from their bit union |
| $I_r$, $\mathcal O(\tau)$ | $\operatorname{PrefArc}_j$, $\operatorname{ObsBits}(\tau)$ | Do not reuse the legal ideal $I$ for an arc |
| $C_\tau$ | $\mathcal C_\tau$ | Physical observation carrier, consistent with `TRA-S6`–`S8` |
| $R_2(Q)$ | $\operatorname{PrefState}_q(Q)$ | Existing canonical prefix-state residue operator |
| $\widehat T_Q$ | $\operatorname{CompState}_\tau(Q)$ | Specify the transcript-dependent component subsystem |
| $\mathscr H$ | $\operatorname{Hidden}_\tau$ | Prior-restricted hidden-word set |
| $\eta_H$ | $\operatorname{PreIn}_H(x_*)$ | Integer entrance of the hidden prehistory, not a Green repayment |
| $\rho(H_*)$ | $\operatorname{CloseNum}_Q(x_*)$ | Integer target only; no word $H_*$ is asserted |

The suffix count $U_j=u-A_j$ is explicitly local and is not the mechanical
temporal floor $U_t$. The index on $Y_i^Q$ is a local offset along one
decoded physical word, not a temporal odd-step coordinate.

## Proof Checks And Boundaries

1. The ternary transport multiplies available precision by $3^B$; division
   by $2^\ell$ loses no ternary precision. Endpoint monotonicity gives
   exactly $U_j\le U_{j_0}+B$. This applies on every carrier word even
   when there is no compatible hypothetical integer state.
2. Each minimal cover retains the earliest root in each component. Three
   pairwise disjoint intervals are impossible, and five minimally selected
   intervals would supply the disjoint odd-indexed triple. The proof does
   not assert four is optimal. It is a combinatorial representation theorem,
   not a numerical row-bound search.
3. Adjacent half-open prefix arcs share a state at their exit/entrance even
   when they share no bit. Joined agreement is necessary for the component
   arithmetic equivalence. The original windows include exits, so no endpoint
   constraint is lost. Primitive distinctness may be checked on the retained
   assignments; it must not be inferred merely from the CRT progression.
4. The hidden congruence retains modulus $3^{U_0}$ with
   $U_0-U=B_Q-A\ge0$. Dividing the difference between the actual and target
   hidden numerators by $3^U$ gives exactly the claimed entrance precision,
   including modulus one when the exponent difference is zero.
5. Backward induction treats final bit zero by $x\mapsto2x$ and final bit
   one by $x\mapsto(2x-1)/3$. In the latter case divisibility excludes
   $x=1$; the predecessor is positive odd and the remaining numerator has
   one fewer ternary factor. This verifies actual integer parity at every
   step, not just rational affine inversion. The all-zero and empty residual
   words are included in the induction.
6. A singleton *necessary* component state is not a decoded physical word.
   Multiple hidden prehistories can remain; their unseen states need not obey
   further windows or distinctness. The closure identity is an exact
   reduction, not a separation certificate. Two-component choices stay coupled
   by the same prior and hidden connections.

## Integration Scope

Added `TRA-S9`–`TRA-S12`, one sequential ledger entry, this audit, the
verbatim source, and four theory-index entries. The existing theorem
statements and previous ledger entries are preserved. Canonical directions,
state packets/deltas, heuristics, navigation, manuscript, compute plans and
empirical layers are not reconciled by this ordinary theory integration.
No numerical search, new bounding program, or external model execution was
performed. The proposed incoming-state separation remains an unadopted theory
question in the ledger.

Validation passed: exact attachment/snapshot byte comparison and digest,
local links, mathematical fence balance, new math delimiters, equation-tag
uniqueness, all four new index entries, sequential ledger numbering, and
`git diff --check`. Verification of the claims was symbolic; no numerical
panel or test-suite run was used as proof evidence.
