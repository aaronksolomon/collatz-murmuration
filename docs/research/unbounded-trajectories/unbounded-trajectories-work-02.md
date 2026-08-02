# Unbounded Trajectories — Work Ledger 02

Date opened: 2026-07-15

Status: active append-only work ledger

This is the active successor to
[`unbounded-trajectories-work.md`](./unbounded-trajectories-work.md).  The first
volume remains the historical record through the initial prefix-ceiling probes,
AB-envelope correction, active-limiter accounting round, and IA
reorientation.

New entries begin with `Entry 1` and are appended sequentially at EOF.  Exact
claims and bounded computational results are promoted to
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md);
forward strategy is maintained in
[`prefix-no-drop-ceiling-directions.md`](./prefix-no-drop-ceiling-directions.md).
Raw probe records and factual summaries remain under
`working_data/unbounded_trajectories/`.

## Seed Context

### Problem

For a finite parity word $w$ of length $n$ with $u$ one-bits,

```math
T_w(x_0)=\frac{3^ux_0+\rho(w)}{2^n}.
```

At every positive-denominator prefix time $t$, define

```math
D_t=2^t-3^{u_t}>0,
\qquad
P_t(w)=\frac{\rho(w[:t])}{D_t}.
```

For the declared prefix set $\mathcal S(w)$,

```math
F_{\mathrm{eff}}(w)
=
\min_{t\in\mathcal S(w)}P_t(w).
```

If all selected prefixes remain above the window start, then
$x_0\le F_{\mathrm{eff}}(w)$.  The objective is to turn useful windows from a
hypothetical least-start unbounded trajectory into either cumulative descent
or rigidity incompatible with a nonperiodic integer orbit.

### Established Inputs

The governing results file records:

- the prefix affine identity and positive-denominator ceiling;
- the effective no-drop implication;
- the active-limiter accounting identity on its shared prefix domain;
- prefix-cylinder pinning modulo $2^n$;
- the exact finite effective-extremality census on $43$ declared rows;
- the five-seed loss-avoidance panel;
- the handoff smoke diagnostic and active-limiter sign calibration.

Two corrections are fixed:

1. raw endpoint ceiling is not AB-extremal because of finite boundary
   artifacts; $F_{\mathrm{eff}}$ is the surviving comparison quantity;
2. limiter migration is nonnegative, but the active-compression term can be
   negative and is not a monotone obstruction without another inequality.

No established result excludes an unbounded trajectory.

### IA Boundary

Current IA supplies reusable affine, parity-cylinder, AB-envelope, and Green-
response infrastructure.  Its canonical rooted cycle loss, legal bridge
language, and sparse residue nonattainment are cycle-specific.  An exact
state/phase repeat obtained here creates a cycle candidate; its discharge
depends on a cycle theorem proved for that candidate's class.

The verified basin $X_{\mathrm{known}}$ becomes relevant only after an actual
trajectory entry below it is proved.  A small effective ceiling is a constraint
on the window start, not itself an attained orbit value.

### Current Work Order

1. State a proof-facing ending-zero boundary convention for effective AB or
   replacement-envelope extremality.
2. Determine whether the existing $n\le32$ exact panel certifies that precise
   convention or requires a corrected finite rerun.
3. Formulate one deterministic useful-window selection rule for a least-start
   unbounded trajectory.
4. Derive exact overlap bookkeeping before treating effective losses as
   cumulative.
5. Specify a falsifiable multiscale rigidity certificate using limiter phases,
   prefix transport, and exact nested residues.
6. Keep any terminal cycle handoff conditional on the cycle theorem actually
   available.

### Computation Discipline

Each computation must answer one stated structural question and preserve its
exact domain, selection policy, streamed records, logs, and factual summary.
Do not use a compute entry to choose the proof architecture.  Add one compact
ledger entry after a computation round is complete, not one entry per run.

## Entry 1 — 2026-08-01 — Open-Shadow And Signed-Descent Reorientation

### Request And Scope

The user asked to resume the unbounded-trajectory problem ahead of a possible
closure of the coprime and noncoprime IA obstruction branches, using the latest
IA methodology and especially the signed-descent-polygon mechanics. The round
was authorized to derive, conjecture, and run theorem-facing probes, and to
establish the standard results, empirical-results, work-ledger, and source
stack.

This entry records the theory round. It does not reconcile the canonical
directions file, IA debt matrices, root TODOs, state packets, or navigation.

### Audit Of The July Starting Point

The July prefix-ceiling work remains useful provenance, but four limitations
prevented it from serving as the current theorem-facing architecture:

1. all five “above $10^{15}$” starts lie below the now imported verified basin
   $2^{71}$;
2. the sampled windows were not uniformly selected as actual no-drop
   future-minimum excursions;
3. the strict-winner extremality falsifier did not test whether non-AB words
   co-maximize the declared statistic; and
4. the handoff smoke compared shallow local residues, not a global CRT large
   enough to determine a state.

The older active-limiter sign correction was retained: limiter migration is
nonnegative, but active compression can be negative. The current results keep
the exact July identities as UT-R1--UT-R5 while superseding
$F_{\mathrm{eff}}$ theorem-facing with the defect-sensitive floor lift and
rational shadow.

### Exact Theory Return And Audit

Parallel open-ended theory and independent algebra audits produced the
following promoted chain. Every item was rechecked against the current AB,
cycle-bounds, CRF, selector-phase, and SDP result statements before promotion.

| Result | Status | Content retained |
|---|---|---|
| UT-R6 | Proved | A least unbounded start has a canonical strictly rising ladder of odd suffix minima; its trajectory tends to infinity and has no repeats. |
| UT-R7 | Proved | For a ladder excursion, $\rho_t=D_tm+2^tH_t$ with the parity-sharp interior height $H_t\ge d+1+w_t$; positive and negative $D_t$ have explicitly different inequality directions. |
| UT-R8 | Proved using imported AB/CB/CC results | The rational periodic shadow strictly dominates every state of a positive-$D$ no-drop excursion, so $x<m(w)\le M(n,u)<0.211n^{14.3}$ for $n\ge4$; CRF bridge loss and support walls transfer without divisibility. |
| UT-R9 | Proved | A first positive-$D$ prefix is an ending-zero, top-row, near-resonant crossing; its resolved factors are injective, its sufficiently long word is nonmechanical, and for $n\ge505$ its quarter-cut suffix pins the internal state exactly. |
| UT-R10 | Proved using Siefken Proposition 31 | The suffix ladder aligns exactly with finite $\Psi_+$ segments. Positive total bare deficit on a no-drop segment obeys $N^{-13.3}\le\Delta\ln2<k/r_{\min}$ and hence $r_{\min}<kN^{13.3}$. |
| UT-R11 | Computer-assisted proved | The only nondecreasing positive-denominator one-block $\Psi_+$ transition is the fixed point $1\mapsto1$; every such block from $r>1$ strictly descends. |
| UT-R12 | Proved | The open descent path matrix has rectangular Smith form all ones. Cyclic torsion appears only on closure, and its open residual is the endpoint charge $D\mid(x_n-x_0)$. A two-sided descent word pins a centered state modulo $2^{N_+}3^{P_-}$. |

The central new comparison is UT-R8:

```math
X_t-x_t
=
\frac{3^{u_t}}{2^t}
\frac{2^n(x_n-x_0)}D>0.
```

It repairs the July concern that cyclic minimax could not be used on a finite
trajectory. The cyclic word is used only to construct a positive rational
comparison profile; neither integer closure nor cyclic divisibility is
assumed.

The principal SDP boundary is equally important. For the open path matrix,
the first- and last-deleted maximal minors are respectively powers of two and
three, so their gcd is one. IA torsion is created by closing the path. In the
physical word,

```math
\rho(w)=Dx_0+2^n(x_n-x_0),
```

and therefore the cyclic obstruction vanishes precisely when the endpoint
displacement is zero modulo $D$. Closing both IA obstruction branches does not
by itself exclude an open rising trajectory.

### Proved One-Block Reduction Before Computation

For one $\Psi_+$ block, positive $D_{p,h}$ and nondecrease give

```math
D_{p,h}M\le2^h-1,
\qquad
h=\left\lceil p\log_2\frac32\right\rceil.
```

CC-R11 then gives

```math
2^p<1000(2p)^{13.3},
```

which fails at $p=200$ and increasingly thereafter. Thus the proposed
one-block statement was reduced before execution to the exact finite domain
$1\le p\le199$.

### Open Claims And Proposed Research Interfaces

The theory pass proposed the following debts. They are recorded as open and
have not been promoted into the canonical directions file:

1. exclude an infinite supercritical ballot tail
   $u_t>t/\lambda_3$ at every future-minimum prefix;
2. prove positive total bare deficit on a useful multi-block no-drop segment,
   or control a genuine additive-correction rescue;
3. quantify the loss below $M(n,u)$ forced by pairwise distinct resolved
   factors;
4. translate that factor complexity into bridge support, coarea, SDP cell
   count, or semimodule generator excess;
5. manufacture endpoint-charge zero or direct descent rather than importing
   cyclic IA nonvanishing; and
6. seek a generalized tight-ray return theorem for $2^pM-1$ with controlled
   odd quotient $M$.

These claims define the residual boundary; they are not a research-direction
selection or an unbounded-trajectory exclusion.

### Documentation Disposition

The theorem chain was promoted to
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md),
the source locators to [`sources.md`](./sources.md), and finite observational
findings to
[`unbounded-trajectories-emp-results.md`](./unbounded-trajectories-emp-results.md).
The July directions file was intentionally left unchanged pending an explicit
strategy-reconciliation request.

## Entry 2 — 2026-08-01 — Exact Open-Descent Computation Round

### Structural Questions

The completed round tested two narrowly stated questions:

1. On two exhaustive odd-start panels, can a no-drop prefix of the exact
   positive descent map $\Psi_+$ survive when its cumulative bare multiplier
   is not expanding?
2. On the analytically exhaustive one-block exponent domain, which
   positive-denominator blocks can fail to decrease?

### Implementation And Verification

The shared exact transition logic is in
[`collatz/syracuse_descent.py`](../../../collatz/syracuse_descent.py).
The streaming probes are
[`tools/probe_syracuse_first_descent.py`](../../../tools/probe_syracuse_first_descent.py)
and
[`tools/probe_syracuse_one_block_classifier.py`](../../../tools/probe_syracuse_one_block_classifier.py).
Both use arbitrary-precision integer arithmetic and stream row records,
events, checkpoints, metadata, summaries, and visible progress.

Focused tests completed:

```text
tests/test_probe_syracuse_first_descent.py: 4 passed
tests/test_probe_syracuse_one_block_classifier.py: 3 passed
```

The full repository suite was not run, in accordance with repository policy.

### Detached Runs And Results

All runs used the required detached `screen -dmS NAME /bin/zsh SCRIPT`
pattern with stdout and stderr combined in durable logs.

| Session | Exact domain | Completed finding |
|---|---|---|
| `collatz_ut_psi_2p22` | All $2{,}097{,}151$ odd starts $3\le r\le2^{22}-1$ | Every start reached a smaller $\Psi_+$ state; $1{,}560{,}526$ no-drop prefixes were all bare expanding; zero correction rescues. |
| `collatz_ut_psi_hi` | All $2{,}097{,}152$ odd starts $2^{71}+1\le r\le2^{71}+2^{22}-1$ | Every start reached a smaller $\Psi_+$ state; $1{,}561{,}198$ no-drop prefixes were all bare expanding; zero correction rescues. |
| `collatz_ut_oneblock` | Every exponent $1\le p\le199$ and every odd quotient surviving the exact size gate | The unique nondecreasing positive-$D$ solution was $(p,h,M,r,r')=(1,1,1,1,1)$. |

The low panel completed $3{,}657{,}677$ transitions. Its longest first descent
used $52$ steps from $4{,}053{,}039$, and its largest state was
$155{,}679{,}475{,}405$.

The above-basin panel completed $3{,}658{,}350$ transitions. Its longest first
descent used $61$ steps from
$2{,}361{,}183{,}241{,}434{,}826{,}214{,}171$, and its largest state was
$377{,}661{,}727{,}190{,}860{,}783{,}362{,}585{,}463$.

The one-block classifier completed all $199$ exponent rows. Only one odd
quotient survived any exact size gate, and it was the fixed point recorded
above. Combined with Entry 1's analytic cutoff, this discharged UT-R11.

### Artifacts And Boundary

The single reviewed multi-run report is
[`syracuse_first_descent_20260801_summary.md`](../../../working_data/unbounded_trajectories/syracuse_first_descent_20260801_summary.md).
It records every command, launcher, session name, raw CSV, log, live summary,
and SHA-256 checksum.

The two panels are finite exhaustive domains, not a uniform first-descent
theorem. In particular, zero observed correction rescues does not exclude one
at a larger state or longer multi-block horizon. The one-block result is
uniform only because its finite CSV certificate is coupled to the separate
analytic reduction.

## Entry 3 — 2026-08-01 — Independent Proof And Artifact Audit

Two independent read-only audits checked the promoted theorem chain and the
probe/document stack. Their concrete findings were repaired in the current
results, sources, empirical-results, index, tools, tests, and consolidated
summary.

### Mathematical Repairs And Sharpening

1. The CB-R3 strict strip excludes top-row boundary cases with $n/u=2$.
   UT-R8 now handles $(n,u)=(4,2),(6,3)$ directly by their all-$A$ value
   $M(n,u)=1$. For a rising first crossing, lengths $n\le4$ are impossible;
   the remaining boundary pair $(6,3)$ is incompatible with
   $n=\lceil u\lambda_3\rceil$. Thus UT-R9 invokes CB-R3 only in its proved
   strict range.
2. The one-block height estimate now uses

   ```math
   -\log_2(1-2^{-p})\le1,
   ```

   retaining the strict preceding inequality at $p=1$.
3. Returning from the conservative CC-R11 reduction to the stronger absolute
   UT-S2 statement gives, with $N=p+h$,

   ```math
   \frac12N^{-13.3}2^N\le D_{p,h}<2^h,
   \qquad
   2^p<2(2p)^{13.3}.
   ```

   This already fails at $p=128$ and increasingly thereafter. The analytic
   domain is therefore $p\le127$; the completed run through $p=199$ contains
   $72$ extra certificate rows.
4. The factor-complexity onset was made explicit. The elementary bounds
   $\beta_{\mathrm{rec}}<0.37$ and
   $0.211n^{14.3}+1<n^{14.5}$ prove $B_n<n/2$ for every $n\ge1400$.
5. The asymptotic endpoint-charge comparison was restricted explicitly to the
   first-crossing top row where UT-R9's height cap applies.

### Documentation And Artifact Repairs

The empirical definition now excludes the empty prefix, the CRF source map is
assigned to UT-R8 where it is used, and the results file contains the compact
external bibliography required beside the full source register. Bařina Table
10 remains the strict $2^{71}$ locator without attributing the same wording to
the conclusion.

The consolidated report now records all exact `screen -dmS` launches and
status-check commands. Per-run Markdown files are named `*_status.md` and are
streaming checkpoint/status artifacts; the sole reviewed multi-run
`*summary*.md` is
[`syracuse_first_descent_20260801_summary.md`](../../../working_data/unbounded_trajectories/syracuse_first_descent_20260801_summary.md).
The description of the census now says two disjoint panels totaling more than
four million starts, not one consecutive interval.

The artifact audit independently matched every checksum, command, domain,
cardinality, transition total, no-drop total, extremum, completion flag, local
link, and the cross-document $n\ge1400$ statement.
