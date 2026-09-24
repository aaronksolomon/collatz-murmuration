# CR-02 launch — zero-sensitive forcing on one common parent carrier

- File type: `launch`
- Round ID: `cr02`
- Adopted: 2026-09-23
- Status: round contract launched; lane assignments and `CR02-R0` remain pending
- Program interface: IA17 X-GEOM / X-INTEGER / X-ARITH with a paired
  C-MODEL audit
- Authority: maintainer-approved synthesis of the CR-02 proposal, current
  prior-result map and R0 clarification

This is the sole live launch contract for CR-02. It supersedes the three
proposal files formerly in this folder; those versions remain recoverable in
Git history. It does not itself dispatch an agent, authorize a computation or
external model call, promote a theorem, or change IA17.

## Disposition, target and stopping boundary

Use one shared carrier and comparator, not three similar but incomparable
models. Reuse the fixed-boundary legal-middle carrier family and require every
forcing, coverage and adversarial return to cite the same frozen mathematical
revision.

The principal target is a parameterized, zero-necessary restriction that makes
the inherited transport/repayment machinery reject, or a precise surviving
family of the combined relaxation with its first missing discrete condition.
Neither another conditional transported-Hall rule nor another weak PS-hull
counterfamily is the objective. A new coverage theorem using an existing test
is substantive progress when the old test is credited correctly.

The round may return:

1. a quantified zero-sensitive forcing or coverage theorem;
2. a genuinely stronger discrete rule with an old-model feasible witness;
3. a sharp method limit for the exact frozen combined model.

It must not infer full-row exclusion, neutral-child existence, noncoprime
transfer or a strategy change without separately proving those obligations.

## Available layers and joint obligation

| Layer | Available now | CR-02 obligation |
|---|---|---|
| Exact parent family | PS.1–PS.3: canonical legal middles between fixed physical boundaries, exact root target, integer cut pins and attained hull endpoints | Select one parameterized family and its partial-data refinements |
| Sound relaxation components | GC-R3–R9, DX-R18–R23, applicable RR results and the CR-01 transport/cost boundaries | Compose them on one common source/state witness at one declared information budget |
| Useful zero-sensitive forcing | Not supplied by CR-01 | Prove unavoidable demand, an integer-compatible placement restriction or a discrete middle cut with exact scope; otherwise return a survivor of the frozen combined model |

Joint carrier certification is the first mathematical task. A demonstrated
nontrivial carrier with a new exclusion margin is not assumed.

## Mathematical seed

Work first on the positive coprime common domain

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D=2^n-3^u>1,
\qquad
\mathcal Z_{u,z}
=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
```

The root is the canonical maximum-walk root, not an assumed orbit minimum.
Signed and noncoprime transfer remain separate. No prime-$D$ supply, fixed
mechanical-root cap or RR-R33 singleton gate is built into this seed.

### Terminal-gap strata

Every canonical word starts $11$ and has a terminal odd step followed by
$g$ zeros. Define

```math
\mathscr C_g(n,u)
=\{L\in\mathcal L_{u,z}:w(L)=11\,W\,10^g\},
\qquad 1\le g\le z.
\tag{CR02-C1}
```

These strata partition the legal language. The case $g=1$ is the first
comparison slice because it is the fixed-boundary family used by RR-R39; it is
not zero-necessary by itself. Every omitted $g$-stratum remains an explicit
coverage debt.

The boundary pins are

```math
x\equiv3\pmod4,
\qquad
2^{g+1}x\equiv1\pmod3.
\tag{CR02-C2}
```

### Observation record

A partial record $\theta$ may contain a height histogram $c_h$; temporal
height anchors $A$ with values $h_t$; length-$\ell$ factors $W_t$ at
selected starts $t\in O\subseteq A$; and explicitly licensed additional
data. Require $0,u-1\in A$, $h_0=0$, $h_{u-1}=g-1$ and one common
physical horizon $1\le\ell<n$. The physical start is
$j_t=\lfloor tn/u\rfloor-h_t$.

Let $\mathscr C_\theta$ contain the legal profiles matching that record.
It does not impose $D\mid\rho$, prescribe a full orbit or assert
nonemptiness. The PS hull and boundary pins supply a root set
$J_\theta$ containing every zero root in $\mathscr C_\theta$.

Record what the combined observations reconstruct. Full-word recovery, root
enumeration or exact-profile flooring is not a new forcing mechanism merely
because it is expressed through different observations.

### Common witness and integer states

Let $\mathscr P_\theta$ begin with the full capped anchored histogram hull
from GC-R5, including its signed support inequalities, intersected with

```math
2^{a_t}y_{t+1}\ge y_t.
\tag{CR02-C3}
```

Anchors fix $y_t=2^{-h_t}$. Add only explicitly derived consequences of the
observed factors and other partial data. Every genuine source
$y_t=2^{-L_t}$ from $\mathscr C_\theta$ must remain in
$\mathscr P_\theta$.

For one candidate $x\in J_\theta$, use one common vector:

```math
\begin{aligned}
v&=\operatorname{Green}(y), & y&\in\mathscr P_\theta,\\
v_0&=x, & x_t&=2^{h_t}v_t\in\mathbb Z_{>0}
\quad(t\in A).
\end{aligned}
\tag{CR02-C4}
```

Require anchored states to be odd, prime to three and pairwise distinct. At
observed starts require

```math
x_t\equiv\operatorname{ent}(W_t)\pmod{2^\ell},
\qquad
T^\ell(x_t)
=\operatorname{end}(W_t)
+3^{|W_t|_1}
\frac{x_t-\operatorname{ent}(W_t)}{2^\ell}.
\tag{CR02-C5}
```

These are actual integer segments. Impose transported endpoint distinctness
and every applicable CR-01 inventory, gap and repair consequence on the same
witness. OddNext injectivity is a necessary inventory condition; a prescribed
successor or stationarity needs an additional witness.

The first soundness obligation is

```math
L\in\mathcal Z_{u,z}\cap\mathscr C_\theta
\Longrightarrow
x_L\in J_\theta
\quad\text{and}\quad
\mathscr R_{\mathrm{base}}(\theta,x_L)\ne\varnothing.
\tag{CR02-C6}
```

The witness is $y=2^{-L}$, its Green response and the same anchored cycle
states. Do not use one source for placement ceilings and another for transition
demand or repayment.

## Forcing, separation and coverage targets

For the observed odd states define

```math
\operatorname{Rep}_O(x_\bullet)
=\sum_{t\in O}
\log\!\left(1+\frac{1}{3x_t}\right).
\tag{CR02-F1}
```

On the same frozen witness system, derive a certified common-placement upper
bound $\operatorname{Budget}_\theta(x)$ and a necessary transported-integer
lower bound $\operatorname{Demand}_\theta(x)$. A sufficient separator is

```math
\operatorname{Demand}_\theta(x)
>
\operatorname{Budget}_\theta(x).
\tag{CR02-F2}
```

The inventory must be declared full or proper. A proper subproduct is strictly
smaller than $\Lambda_{n,u}$; do not replace it by the complete product or
turn an interior subset gap into a full-cycle gap. Preserve all common-grid,
common-cap and no-double-charge hypotheses.

If repayment is absorbed, a new discrete cut $\Phi_\theta$ is admissible
only with a direct soundness proof. Strictness requires an actual baseline
witness:

```math
\mathscr R_{\mathrm{base}}(\theta,x)\ne\varnothing,
\qquad
\mathscr R_{\mathrm{base}}(\theta,x)
\cap\Phi_\theta=\varnothing.
\tag{CR02-S1}
```

For row-family coverage, with $\Theta_{\mathrm{policy}}(L)$ denoting the
records selected from $L$, the required quantifiers are

```math
\begin{gathered}
\forall L\in\mathcal Z_{u,z}\quad
\exists\theta\in\Theta_{\mathrm{policy}}(L):
L\in\mathscr C_\theta,\\
\forall\theta\ \text{in the claimed covering class}\quad
\forall x\in J_\theta:
\mathscr R_{\mathrm{reject}}(\theta,x)=\varnothing.
\end{gathered}
\tag{CR02-COV}
```

The unrestricted availability of observation records does not prove that the
selected records lie in the rejected subclass.

## Claim-to-prior-result map

This is a repository-prior comparison, not an external-literature novelty
certificate. A target marked strengthening or unresolved is not established.

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta required | Disposition / owner |
|---|---|---|---|---|
| Terminal-gap carrier, cut pins and attained middle hull | PS.1–PS.3; RR-R19/R22 | specialization | None for the partition; a restrictive joint consequence needs its own proof | Reuse; carrier owner unassigned |
| Polynomial fixed-row candidate window and decoding | SDP-R18g.13–.14, SDP-R18h.9–.10; DX-R5/R6/R18.7 | duplicate; operation accounting is a corollary | No new polynomial-decision claim | Absorb as explanatory note |
| Zero-sensitive support and factor restrictions | DX-R18.2/.4/.6/.8; RR-R29 | duplicate import | A necessary population or placement law connecting them to transport cost | Reuse; carrier/coverage owner unassigned |
| Signed anchored placement, capped envelopes and height-one comparator | GC-R3–R7 | duplicate import | A multi-height/discrete restriction or new zero-necessary coverage | Reuse; carrier and forcing owners unassigned |
| Nonmerging, repair, image flow and wide-domain boundary | DX-R19, DX-R22–R23 | duplicate import | Force their restrictive hypotheses on a zero-facing carrier, or prove a nonredundant joint consequence | Reuse; forcing owner unassigned |
| Extremal inventory, common-grid optimizer and first repayment gaps | DX-R20–R21 | duplicate import | New unavoidable demand or coverage with all grid/cap restrictions retained | Reuse; forcing owner unassigned |
| Green-product and exact-floor absorption | GC-R8–R9 | duplicate method-limit import | An integer/discrete inference not absorbed by these models | Reuse as stop tests; adversarial owner unassigned |
| Stationary kernel, variance and legal-hull survivor | RR-R26, RR-R36–R39 | duplicate import | A survivor or new restriction for the same strengthened carrier | Reuse as comparator; adversarial owner unassigned |
| C1–C6 common source/state/transport lift | PS + GC-R3–R9 + DX-R19–R23 | unresolved composition | Certify soundness and the simultaneous strongest comparator | Audit; carrier owner unassigned |
| F2 demand/budget excess or S1 discrete cut | This launch; DX-R19–R23; GC-R8–R9; PS | strengthening target, unproved | Identify the necessary zero/integer/discrete premise that forces strict rejection | Candidate; forcing owner unassigned |
| COV rejected covering class | IA17 §1; existing PS and DX rejection interfaces | unresolved coverage theorem | Prove every zero in scope enters a rejected subclass | Candidate; carrier/coverage owner unassigned |

## CR02-R0 shared-object freeze gate

Exploration may begin before `CR02-R0` is frozen. No returned cross-lane
forcing, coverage, strictness or method-limit claim may be described as a result
about the shared CR-02 carrier unless it cites the exact `CR02-Rk` revision
used.

The designated carrier owner freezes `CR02-R0` in its first substantive
typed primary document. The receipt must instantiate:

1. the domain, covered $g$-strata and parameter range;
2. the observation record, selection policy
   $\Theta_{\mathrm{policy}}$ and reconstruction budget;
3. the exact candidate set $J_\theta$ and boundary pins;
4. one common witness/state system and every constraint defining
   $\mathscr R_{\mathrm{base}}^{R0}$;
5. a proof or source for the CR02-C6 soundness inclusion;
6. a complete inherited-comparator ledger marking each relevant restriction
   `imposed`, `implied`, `inapplicable` or `omitted`;
7. the observed inventory $O$, repayment objective, budget, demand and
   charging/no-double-charge rules;
8. deliberate relaxations, nonvacuity controls and the exact coverage boundary;
9. the source baseline and current claim-to-prior-result map revision.

At minimum the comparator ledger audits GC-R3–R9, DX-R19–R23, PS carrier
constraints and applicable RR/CR-01 cycle and transport limits. The phrase
“strongest baseline” is unavailable until that ledger is complete.

Advance to `CR02-R1`, `CR02-R2`, and so on when the mathematical domain,
observation policy, candidate set, witness system, feasible constraints,
comparator inventory, objective, charging rule, soundness inclusion or asserted
coverage boundary changes materially. Link repairs, proof-status changes and
prose corrections do not advance the revision. A result proved for an older
revision is never silently upgraded.

## Collaboration roles

| Remit | Principal output | Shared dependency |
|---|---|---|
| Carrier/coverage | Freeze CR02-R0; prove C6; derive sound domains and same-source budgets; locate the selection/coverage debt | Does not assume congestion |
| Forcing/discrete cut | Prove F2 from mandatory structure, or S1 from one named discrete refinement; distinguish strictness from coverage | Uses the exact frozen revision |
| Adversary/limits | Construct a parameterized witness of that same combined relaxation, or prove the inference absorbed; expose the first unsupported premise | Retains root, placement, integer and actual-segment clauses |

Persistent agent IDs are assigned independently of these remits. No remit is
assigned by this launch contract.

## Controls and outcome tree

TIGR1-H1 is a control for the weak hull/stationary-block model, not automatically
for C4–C5. CFOX/RABT merging segments are genuine local controls but are not
automatically co-placed in one legal parent. A countermodel limits only the
explicit relaxation it satisfies.

| Outcome | Durable payload | Successor or terminal disposition |
|---|---|---|
| Seed unsound, inconsistent or reconstructive | Smallest violated inclusion or recovered information | Repair only those clauses; advance the shared revision if mathematical content changes |
| Inherited test already rejects | Exact old-source certificate and parameter/coverage range | Prove broader zero-necessary coverage; credit the inherited test |
| Forcing or discrete strictness succeeds | Analytic inequality/cut, hypotheses, witness where required and uncovered strata | Discharge COV or retain the exact new restriction |
| Proposed cost is absorbed | Explicit derivation and hypothesis scope | Test one missing discrete/internal clause on the same carrier; otherwise record a terminal limit |
| Capacities remain wide or repair too small | Common feasible assignments and exact non-firing margin | Quantify the cost of avoiding congestion or export the strengthened model limit |
| Adversary survives the complete comparator | One common witness family and first omitted constraint | Select that omitted constraint or record insufficiency of the frozen model |
| Only full reconstruction settles the trial | Exact decoder, input-size model and scope | Record the implementation boundary; do not authorize a larger enumeration |
| Local gain lacks coverage | Exact excluded subclass and uncovered stratum/selection implication | Continue coverage work within the same carrier family |

Finite laboratories may be useful controls but are not proved transitions.
No enlargement of an old census is authorized by this launch.

## Launch state and next actions

The CR-02 round contract is launched, but no worker lane is assigned or active.
The maintainer may assign persistent agent instances to the three remits. The
carrier/coverage owner then publishes `CR02-R0`; forcing and adversarial lanes
may explore in parallel but must pin returned claims to the frozen revision they
actually establish.

Any code execution follows the standing bounded-run contract and requires the
lane's own `run.md`. Long, expensive, scope-expanding or external-model work
still requires explicit authorization.

## Sources

- [IA17 direction](../../../directions/ia-directions-17.md)
- [PS.1–PS.3 parent separator](../ar02/2026-09-22-10-ar02-parent-separator.md)
- [Relative-response results](../../../descent-completion/relative-response/results/relative-response-results.md)
- [Signed-descent-polygon results](../../../descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md)
- [DX factor results](../../../direct-exclusion/preimage-cover/results/DX-factor-results.md)
- [DX transport results](../../../direct-exclusion/preimage-cover/results/DX-transport-results.md)
- [GC response results](../../../direct-exclusion/geometric-complexity/results/GC-response-results.md)
- [GC repayment boundaries](../../../direct-exclusion/geometric-complexity/results/GC-repayment-boundary-results.md)
- [RR cycle-kernel results](../../../descent-completion/relative-response/results/relative-response-cycle-kernel-results.md)
- [Coordination contract](../../AGENTS.md)

Historical source proposals are preserved in Git commits `2924b54`,
`e7f55c7` and `a18dd46`; they are not live dependencies.
