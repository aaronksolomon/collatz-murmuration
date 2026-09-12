# Whole-Fiber Cover And Escape Audit

Date: 2026-09-08

Status: symbolic integration as `TRA-S29`–`TRA-S32` and corollary `TRA-S28a`; clear escape-direction
proposal preserved in the work ledger, without canonical strategy promotion.

## Source And Dependencies

The received “Whole-carrier covers versus escape from the synchronization
frontier” is preserved unchanged at
[2026-09-08-cover-return.txt](./snapshots/2026-09-08-cover-return.txt),
SHA-256 `5ddcf2cec8e231782ec569e00ad710f5b14e618728ad210a7f05272e744ef95a`.

The [results](./tra-sync-results.md#tra-s28a-upper-window-invariance-of-monotone-reachability)
import `TRA-S12` for exact hidden membership and positive prehistories,
`TRA-S15`–`TRA-S16` for incoming order and windows, `TRA-S20` for elementary
ternary lifting, and `TRA-S23a` for canonical prefix geometry. No outside
literature or numerical computation is needed for these proofs.

## Claim Disposition

| Received claim | Verified promotion and boundary |
|---|---|
| Theorem 1: surviving upward cone and reachability are window-invariant | Existing `TRA-S28` supplies the cone identity; `TRA-S28a` adds the explicit reachability consequence. Positivity is already automatic; extra lower bounds above one or nonmonotone predicates are not covered. |
| Theorem 2: thin same-residue intervals contain only endpoints | `TRA-S29`, proved over every word in the positional interval, then intersected with any retained prior. No chart or splice-closure limitation remains for this interval claim. |
| Theorem 3: arbitrarily large covers | `TRA-S30`, proved for complete fixed-composition residue fibers and compatible positive integer terminals. Calling these actual proper observation carriers without a realization proof would overstate scope. |
| Small witness with three excursions | Exact symbolic specialization of `TRA-S30`, including numerators and entrances. The twelve-word count is a product count; the cover theorem proves residue exclusion without an enumeration probe. |
| Theorem 4: first-one escape | `TRA-S31`, proved. The escape is outside the specified endpoint interval, so it coexists with the cover obstruction and prevents using this family as an SC2 counterexample. |
| Canonical escape preservation | `TRA-S31`, conditional on admission of the constructed pair after a fixed canonical prefix in the ordinary cut prior. The exact ceilings preserve the escape; extra nonlocal restrictions need separate checking. No joint hard-carrier embedding is supplied. |
| Theorem 5: thin collision with upper gaps at most two | `TRA-S32`, proved. The valuation induction forces a leading scaled unit-gap switch and zero surplus. The actual upper word must be two-spaced; merely being bounded above by a two-spaced ceiling is insufficient. |
| Proposed small-escape obligation | Open proposal, recorded with branches in Entry 28. It replaces the proposed interpolation target as the sharper question, but does not itself change adopted directions. |

## Proof Verification

For the thin-cover theorem, a greatest differing one-index with unit
position difference contributes the unique lowest power of three. Its
valuation is strictly below the retained modulus exponent. The last moving
one's lower/middle/upper position therefore admits only the two endpoints.
Every monotone endpoint-to-endpoint path stays in their positional interval;
this is exactly why the complete-fiber cover excludes outside-chart
interpolation but not an upward escape to an incomparable destination.

In the unbounded family the period of two modulo
$3^{m+\operatorname{Surp}-1}$ is
$2\cdot3^{m+\operatorname{Surp}-2}$, established directly by the prior
valuation lemma. The final exponent exists because its prescribed residue
is a unit. The geometric sum of the earlier contributions cancels it.
Spacing separates the excursions, and the common-terminal congruence gives
positive histories by backward induction. The context depth is $m-1$;
this is a different family from the equal-effective-depth `TRA-S26` chart.

The first-one escape moves by $2\cdot3^{\operatorname{Surp}}$, less than
the next one-position. Its numerator difference has exactly the required
ternary valuation. In an ordinary canonical embedding, the second ceiling
admits the upper endpoint, and consecutive ceilings differ by at most two;
this leaves enough first-coordinate room for the escape. This is an
implication about any admitted embedding, not its existence.

For two-spaced rigidity, the final two-step shift must cancel with the
preceding one. Lower-word validity and upper spacing force their gap to be
two. At each earlier valuation level, cancellation forces another moving
one and gap one: gap two would produce a factor five instead of three.
The final valuation is exactly that of a leading scaled unit-gap switch,
forcing zero surplus. Unchanged leading ones cannot remain; leading zeros
can. The suffix remains common and must still obey the hypothesis.

## Symbol Reconciliation

The canonical glossary was checked; all new operators remain local.

| Received notation | Integrated notation |
|---|---|
| $\mathscr H,\mathscr H^V$ | $\operatorname{Hidden}_\tau,\operatorname{Hidden}_\tau^V$ |
| $\operatorname{PreIn}(H),\operatorname{PreState}_j(H)$ | Existing terminal-explicit $\operatorname{PreIn}_H(x_*),\operatorname{PreState}_{H,j}(x_*)$ |
| $\Omega,\sigma$ | Existing $\operatorname{Prior}_\tau$ and exact `TRA-S12` congruence; no new cross-determinant or support-symbol meaning |
| comparison $K$, escape $J$ | $\widetilde H$, $H^{\mathrm{esc}}$ |
| generic $\mathscr H$ for the unrestricted construction | $\operatorname{Fib}(H^-)$, explicitly not an asserted observation carrier |
| $a_i,p_i(H)$ | Local positions $\ell_i$, established $\operatorname{OnePos}_i(H)$ |
| period $\Pi$, modulus $M$, geometric sum $R_m$ | Local $\operatorname{Step}$ and explicit powers/sum; avoid parity projection and cylinder residue families |
| escape length $h$, local rank $r$ | $\ell_{\mathrm{esc}}$, local integer $m$ |
| canonical ceilings $C_i$ | $\operatorname{OneCeil}_i$ |
| proof sum $S$, upper positions $C_i$ | Explicit sum and local $\operatorname{Pos}_i$; no sheet indeterminate reuse |
| reachability cutoff $r$ | Local integer $k$ in $\operatorname{Reach}_k$ |

## Direction And Compute Boundary

The source clearly proposes small legal upward escape as the next theory
question. A large prescribed-endpoint cover does not refute that property;
its counterfamily explicitly escapes. Upper windows only select the starting
histories on which this question is tested. A failure witness must exclude
all one- and two-excursion upward exits over the complete retained carrier,
not merely over a chart or endpoint interval. The source also correctly
retains target equality, frontier size and search complexity as separate
debts even if an escape theorem succeeds.

The proposal and expected success, adversarial and non-firing dispositions
are preserved in the append-only work ledger. No canonical directions,
packets, navigation, heuristics or compute companions are reconciled. No run
was launched. The historical 23 carriers remain target-excluded and are
mentioned only as possible finite geometry controls, not new hard survivors.

## Concurrent Local Overlap

During final checks, concurrent local work added `TRA-S27` (forward entrance
sieve) and `TRA-S28` (upper cones and minimum excursion arity). Those results
are preserved. The received cone theorem is imported from `TRA-S28`, with
only its explicit reachability corollary added as `TRA-S28a`; the genuinely
new cover, counterfamily, escape and rigidity results use `TRA-S29`–`TRA-S32`.
The unrelated forward-sieve result is not attributed to this GPT return.

## Validation

Source/snapshot byte equality and SHA-256 were checked. After reconciling
concurrent additions, all 125 displayed equation tags were unique; the four
new theorem groups and reachability corollary were indexed. New local links,
math fences, whitespace and ledger sequencing through Entry 28 passed, as did
`git diff --check`. These are document checks; no numerical probe or test
suite was run.
