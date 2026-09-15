# Odd-Suffix Return Audit

Date: 2026-09-09

Status: symbolic verification and promotion of `TRA-S47`–`TRA-S52`, with
finiteness corollary `TRA-S52a`. No numerical run or strategy reconciliation.

## Source And Imports

The received “Odd-suffix stabilization and the remaining growing-slack
obstruction” is preserved unchanged in
[2026-09-09-odd-suffix-return.txt](./snapshots/2026-09-09-odd-suffix-return.txt),
SHA-256 `cf5afc8ba6f37fc689ca4fae0737bdc7bc2a91bb472d6b7a755139ab767707f9`.

The [integrated results](./tra-sync-results.md#odd-suffix-context) import
`TRA-S12` for terminal-compatible positive histories and exact closure,
`TRA-S28` for surviving upper cones, `TRA-S41` for complete unpadded dense
fibers and `TRA-S43` for their integer parametrization. The denominator
estimate is the existing `CC-R11` import, under the standing positive
coprime row hypotheses. The received external transducer analogy supplies
no premise: all automaton proofs here are self-contained, and no external
complexity assertion or literature result is promoted.

## Disposition And Corrections

| Received claim | Integrated disposition |
|---|---|
| Theorem 1: exact finite suffix interface | `TRA-S47`, proved for the whole unrestricted upward cone. Monotone displacement constraints, all carry integrality and the shifted full head modulus are retained. |
| Theorem 2: two recurrent modes | `TRA-S48`, proved. A recurrent state at displacement at least two is unreachable; every other non-mode path is in a finite acyclic graph. The trivial zero-slack case is handled separately. |
| Small-slack stabilization at suffix length two | Proved inside `TRA-S48`. Reverse first displacement four gives carry five and cannot continue integrally; no empirical enumeration is needed. |
| Theorem 3: shifted one-slot head is impossible | `TRA-S49`, proved with a complete six-bit symbolic decision tree. No cycle-classification import is needed. |
| Theorem 4: odd-suffix cone persistence | `TRA-S50`, proved using `TRA-S41`. The cone includes the baseline; its strict upper part has one word at surplus zero or one, and is empty at higher surplus. |
| Root/critical-exit capacity | `TRA-S51`, proved with explicit endpoint windows and first-critical overshoot. The real-valued optimization of the critical weight is a relaxation, not an integer realization claim. |
| Two growing shadows and rate gap | `TRA-S52`, proved. Received (33) is a weakening of the two lower estimates, not literally equivalent to them; the integrated proof corrects that wording. |
| Fixed-slack effective finiteness | `TRA-S52a`, proved using `CC-R11`. The full component window is required to bound the extension beyond the first critical prefix. The finite domain is not claimed empty or computationally affordable. |
| Proposed fixed-slack realization audit | Unrun proposal. An empty audit for suffix length at least two and slack one through five would exclude only that declared slice (and its declared prior), not all fixed slacks or the suffix-length-one cases. |
| Growing-slack transient interfaces | Open direction proposal preserved in the work ledger. No uniform finite-state model, bounded escape theorem or actual hard-carrier survivor is established. |

## Detailed Checks

The carry identity has the correct right-to-left order: after all suffix
ones the original numerator difference is $3^m$ times the head difference
plus $2^{N_0}$ times the final carry. All carry denominators are powers of
three; once a negative valuation appears, subsequent transitions cannot
remove it. Thus the head residue test neither omits fractional-carry paths
nor accidentally accepts them.

For stabilization, the proof must distinguish a recurrent graph state
from merely having the same numerical carry. Along a path to the fixed
state at label $d$, all prior labels are at least $d$; first arrival at
its carry must use a larger label. The congruence forces exactly $d$
steps, whose minimal accumulated carry is already too large for $d\ge2$.
The two surviving recurrent modes cannot be exited into exceptional paths,
so the exceptional language is finite, rather than just having finitely
many acyclic graph components. The interface $(1,1)$ description is used
only for suffix length at least two; the one-letter displacement word
$2$ has initial displacement two.

For the head barrier, the six-bit decision tree starts at 67. A first one
can occur only at positions five, three or one, leaving 33, 25 or 23;
only the latter two admit a further one, leaving nine or eight. Head order
requires at least two tail ones, excludes the eight leaf, and makes the
nine leaf force a numerator divisible by three for a nonempty-one prefix.
This proves impossibility without a probe.

For the window argument, maximizing the root/exit bound over real critical
weight gives the stated root rate. The dense core followed by an actual
odd run forces $3^{2k+2}j-2^{m+5}b=1$ and terminal
$(3^{m+1}b-1)/2^\ell$. The two positive integer parameters provide
independent lower estimates. Their convex combination gives a terminal
rate strictly above the root capacity rate. The constant simplifies exactly
to $9+\lambda_3\operatorname{Surp}-(5+\operatorname{Surp})/\lambda_3$.

An extension of the observed component with weight equal to surplus has
length at most $\log_2V+2\operatorname{Surp}$, using its positive endpoint
and bounded entrance. Substitution gives the row inequality; the integrated
corollary spells out the constants left implicit in received (40).
Combining with the logarithmic denominator estimate is an effective finite
reduction, not a new finite certificate. `TRA-S46` concerns zero padding
without the added odd run and cannot discharge this obligation.

## Canonical Symbol Reconciliation

The canonical glossary was checked. New operators remain local; existing
persistent bases are not reassigned.

| Received | Integrated |
|---|---|
| head word $A$, head length $a$, head weight $h$ | $H_{\mathrm{head}}$, explicitly head-local $N_0,U_0$; preserve critical weight $A$ and bridge-level $h$ |
| suffix length $t$ | local integer $m$; preserve temporal phase $t$ |
| surplus $S$ | existing $\operatorname{Surp}$; preserve sheet indeterminate $S$ |
| comparison word $Z$, head word $R$ | $\widetilde W$, $\widetilde H_{\mathrm{head}}$; avoid zero/response and cylinder families |
| cone $\mathcal U_S$ | $\operatorname{UpFib}_{\operatorname{Surp}}$ |
| $\delta_i$, carries $C_j$, interface $r$ | $\operatorname{Shift}_i$, $\operatorname{SufCarry}_j$, $\operatorname{Room}$ |
| graph $\Delta$, exceptional set $\mathcal E_\ell$, threshold $T_\ell$ | descriptive shift coordinate, $\operatorname{SufExceptions}_\ell$, $\operatorname{StabLen}(\ell)$ |
| rates $\gamma,\beta,\kappa,\chi,\Delta$ | $\operatorname{RootRate},\operatorname{DefRate}$, explicit $1-\lambda_3^{-1}$, $\operatorname{TermRate},\operatorname{RateGap}$ |
| constant $C_S$ | $\operatorname{OddConst}(\operatorname{Surp})$ |
| extra shadow parameter $m$ | local positive integer $b$, after renaming odd-run length to $m$ |
| component extension $e$ | $\operatorname{ExtLen}$; preserve valuation depth $e$ |
| proposed $\widehat T(Q)$ | established $\operatorname{CompState}_\tau(Q)$ in the ledger's realization question |

## Governance

The complete source proposal, theorem limits and successor questions are
recorded in one new work-ledger entry. The proposed fixed-slack audit is not
authorized by receipt of this return; no thresholds, preregistration, probe
or external-agent prompt are generated. Current directions, packets,
heuristics, navigation and manuscript remain untouched by this integration.
The numerical-bounding prohibition remains in force except for bounds
clearly supplying a generic row-exclusion mechanism; the present analytic
inequalities are retained as a family-wide finite-reduction mechanism.

## Validation

Source and snapshot are byte-identical with the recorded SHA-256. All six
new result groups and the finiteness corollary are indexed; the results file
has 217 unique displayed equation tags. New local links, math fences,
whitespace and sequential ledger numbering through Entry 39 pass, as does
`git diff --check`. No probe, numerical audit or test suite was run.
