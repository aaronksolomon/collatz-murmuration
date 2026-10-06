# Space--Scale Rigidity Directions 01 — Adversarial Quick-Fail Program

Date: 2026-08-09

Maintained through: 2026-08-10

Status: frozen after the QF0--QF1 stopping audit; superseded at IA level by
Direction 10; not a proof claim

Governing IA direction:
[`IA Direction 09`](../../directions/ia-directions-09.md)

Governing results:
[`space-scale-rigidity-results.md`](../space-scale-rigidity-results.md)

Governing ledger:
[`space-scale-rigidity-work.md`](../space-scale-rigidity-work.md)

## 1. Objective

Try to kill the proposed space--scale wall architecture before developing a
large theorem stack. The program attacks, in this order,

```math
\text{new information}
\longrightarrow
\text{boundary charge}
\longrightarrow
\text{recurrence}
\longrightarrow
\text{proper reduction}.
```

Each arrow must be supplied as an exact candidate statement with executable
hypotheses and conclusion. A probe may refute that statement; it must not
infer the failure of every possible wall theorem from a proxy or a finite
sample.

The fixed-row program itself closes only under the stopping conditions in IA
Direction 09.

## 2. Exact Probe Domain

Fix a common-context row $(u,z)$ and write

```math
G=\operatorname{coker}\mathsf A,
\qquad
|G|=D=2^{u+z}-3^u.
```

Enumerate the legal languages

```math
\mathscr E_{u,z}
=
\bigsqcup_{H=1}^{z}\mathscr E_{u,z}^{(H)}
```

directly as nested, interlacing mask chains. For
$\mathbf e^\bullet\in\mathscr E_{u,z}^{(H)}$, reconstruct only through the
proved maps in `SSR-R1`--`SSR-R3`:

```math
\kappa_h:=[\mathbf q^{[h]}]
=[\mathbf e^{[h]}]+2\kappa_{h-1},
\qquad
\mathbf q^{[h]}=\sigma(\kappa_h),
```

```math
\mathbf s^{[h]}
=
\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]}).
```

Let $J_h$ be the Knight-coordinate superlevel set from `IA-R2.27` and define
the exact boundary-event set

```math
\mathcal B(\mathbf e^\bullet)
:=
\left\{
(h,r):
\mathbf1_{J_h}(r)\ne\mathbf1_{J_h}(r-z)
\right\}.
\tag{SSR-D01.1}
```

Then

```math
B(\mathbf e^\bullet)
:=|\mathcal B(\mathbf e^\bullet)|
=\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)
\le2z.
\tag{SSR-D01.2}
```

No residual, carry, boundary, or target coordinate may be sampled
independently of a legal mask chain.

## 3. Candidate Activity Contract

Every activity proposal must declare a tuple

```math
\mathfrak A
=
(F_{\mathfrak A},\mathcal X_{\mathfrak A},w_{\mathfrak A},
\mathcal R_{\mathfrak A},C_{\mathfrak A},
\mathcal S_{\mathfrak A},\mathcal D_{\mathfrak A}),
\tag{SSR-D01.3}
```

where, for each legal chain:

- $F_{\mathfrak A}$ is the exact information observable or activity word
  claimed to contain more than the endpoint class;
- $\mathcal X_{\mathfrak A}$ is its finite set of activity events;
- $w_{\mathfrak A}:\mathcal X_{\mathfrak A}\to\mathbb Q_{>0}$ gives exact
  event weights;
- $\mathcal R_{\mathfrak A}\subseteq
  \mathcal X_{\mathfrak A}\times\mathcal B$ gives every boundary event to
  which an activity event is allowed to charge;
- $C_{\mathfrak A}:\mathcal B\to\mathbb Q_{>0}$ gives boundary capacities;
- $\mathcal S_{\mathfrak A}$ is the exact recurrence state map; and
- $\mathcal D_{\mathfrak A}$ is the claimed legal reduction constructor and
  verifier.

It must also state whether its theorem is asserted for every legal chain,
only a height-minimal zero-fiber chain, or an arbitrary transported target.
These domains are not interchangeable.

An activity that is specified only verbally, or whose recurrence/reduction
conclusion cannot be checked from exact integers, does not enter computation.

## 4. Quick-Fail Sequence

### SSR-QF0 — Symbolic Information Audit

Before enumeration, simplify the candidate using `SSR-R1`--`SSR-R4` and test
whether there exists a map $\psi_{\mathfrak A}$ such that

```math
F_{\mathfrak A}(\mathbf e^\bullet)
=
\psi_{\mathfrak A}
(\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)).
\tag{SSR-D01.4}
```

If this identity is proved and the proposal supplies no additional
positivity, recurrence, or order restriction, reject the candidate as an
endpoint lift. Record the derivation; do not run a larger probe.

If symbolic factorization is unresolved, exact enumeration groups chains by
their endpoint class. A pair

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
=
\operatorname{Obs}_{\mathrm{mask}}(\mathbf f^\bullet),
\qquad
F_{\mathfrak A}(\mathbf e^\bullet)
\ne
F_{\mathfrak A}(\mathbf f^\bullet)
\tag{SSR-D01.5}
```

refutes endpoint factorization for that row. Rowwise constancy is finite
evidence only and is not promoted as a general factorization theorem.

### SSR-QF1 — Unrestricted Capacity Failure

Test the necessary global capacity inequality

```math
\sum_{x\in\mathcal X_{\mathfrak A}}w_{\mathfrak A}(x)
\le
\sum_{b\in\mathcal B}C_{\mathfrak A}(b).
\tag{SSR-D01.6}
```

One exact chain in the proposal's declared hypothesis domain violating
SSR-D01.6 refutes the proposed charging theorem even when every activity
event may use every boundary event. This is the cheapest computational
failure and precedes all locality analysis.

### SSR-QF2 — Exact Hall-Deficiency Certificate

If the total capacity test survives, form the bipartite charge graph declared
by $\mathcal R_{\mathfrak A}$. Search for
$X\subseteq\mathcal X_{\mathfrak A}$ with

```math
\sum_{x\in X}w_{\mathfrak A}(x)
>
\sum_{b\in N_{\mathcal R}(X)}C_{\mathfrak A}(b).
\tag{SSR-D01.7}
```

Such an $X$, its neighbor set, and the exact deficit are a certificate that
no allowed bounded-capacity charge exists. Use max-flow/min-cut to produce a
minimal witness. Test unrestricted charge first, then only the temporal,
Knight, height, or mixed locality radii explicitly claimed by the theory.

Do not widen a failed radius after seeing the data without opening a new
candidate contract.

### SSR-QF3 — Recurrence Without The Claimed Reduction

For every exact collision

```math
\mathcal S_{\mathfrak A}(p)
=
\mathcal S_{\mathfrak A}(q),
\qquad p\ne q,
\tag{SSR-D01.8}
```

run the declared constructor $\mathcal D_{\mathfrak A}(p,q)$. Verify its
output from scratch as a legal mask chain and verify the exact promised
conclusion: zero obstruction, proper temporal power, lower terminal
component, legal neutral subfilter, or nonzero excluding holonomy.

A repeated state for which the constructor fails, returns the original
object, violates mask interlacing, or misses its claimed obstruction class is
an exact counterexample to that recurrence implication. “No reduction” may
only mean failure of the declared finite reduction library; it is never a
universal claim.

### SSR-QF4 — Adversarial Pseudotower Search

If a candidate survives QF0--QF3 on the exact atlas, search legal chains
lexicographically for:

1. maximal unrestricted or Hall capacity deficit;
2. maximal reuse of the same boundary neighborhood;
3. maximal number of full-order intermediate classes
   $\operatorname{ord}(\kappa_h)=D$;
4. maximal recurrence count under $\mathcal S_{\mathfrak A}$;
5. minimal number of successful declared reductions; and
6. maximal height followed by minimal boundary budget.

Keep the full exact witness, not only the score. A nonterminal pseudotower
falsifies only implications whose hypotheses it satisfies. It is not evidence
of a terminal hit. A transported-target example is admissible only when the
candidate theorem quantifies over arbitrary targets.

### SSR-QF5 — Held-Out Scaling And Family Extraction

Replay every surviving inequality and every failure certificate on larger
held-out coprime rows. Attempt to express recurrent worst cases as an exact
parameterized mask family. A finite trend is a probe outcome. Only a proved
family with verified legality and unbounded parameter range can trigger the
asymptotic pseudotower stopping rule in IA Direction 09.

## 5. Initial Candidate Battery

The first implementation may evaluate the following exact observables as
hostile baselines, without treating any of them as the canonical D1 activity:

```math
\begin{aligned}
X_{\mathrm{class}}
&:=\{h:[\mathbf e^{[h]}]\ne0\},\\
X_{\mathrm{full}}
&:=\{h:\operatorname{ord}(\kappa_h)=D\},\\
X_{\mathrm{res}}
&:=\{h:\mathbf q^{[h]}\ne2\mathbf q^{[h-1]}\},\\
X_{\mathrm{carry}}
&:=\{(h,t):s_t^{[h]}\ne0\}.
\end{aligned}
\tag{SSR-D01.9}
```

For each baseline, $F_{\mathfrak A}$ is its complete ordered event-indicator
word, not merely its cardinality. First test unit weights and unrestricted
unit boundary capacity. Local charge graphs are added only after a theory
statement fixes their permitted neighborhoods. Failure of all four baselines
rejects these naive activities, not D1 in full generality.

## 6. Execution Order And Scale

1. Build one reusable exact legal-mask enumerator and SSR reconstruction
   verifier.
2. Start with all common-context coprime rows with $u+z\le18$, recording the
   exact number of legal chains before raising the bound.
3. Run QF0 and QF1 for the baseline battery. Stop a candidate at its first
   exact failure.
4. Implement QF2 only for candidates surviving unrestricted capacity.
5. Implement QF3 only after a recurrence state and reduction constructor are
   supplied exactly.
6. Run branch-and-bound or reproducibly seeded adversarial sampling on larger
   rows only after the exact atlas identifies a surviving predicate.
7. Reserve one declared held-out row band for QF5; do not tune thresholds on
   it.

The starting bound is a latency target, not a mathematical scope claim. Raise
it adaptively according to the observed rational-Catalan language size and
streamed run rate.

## 7. Required Statistics And Certificates

For every completed round report, by row and in aggregate:

- $u,z,n,D$, enumeration mode, seed if sampled, and accepted chain count;
- counts by height, boundary budget, endpoint class, and residual order;
- endpoint-fiber multiplicities and QF0 collision counts;
- activity-event totals and exact QF1 deficit distribution;
- max-flow value, minimum-cut deficit, and minimal QF2 witnesses;
- recurrence-state multiplicities and QF3 constructor outcomes;
- counts for every declared reduction type;
- lexicographic QF4 extrema with complete legal mask-chain witnesses; and
- stopped, failed, surviving, partial, or inconclusive status for each
  candidate contract.

Raw accepted rows, counters, worst-so-far witnesses, arguments, and seeds must
stream to `working_data/`. Each completed round receives one compact factual
handoff in `prompts/` containing the precise symbolic computation, full
statistics, and interesting cases without interpretation.

## 8. Decision Rules

- **Kill a candidate immediately:** a symbolic endpoint factorization with no
  extra constraint, one in-domain capacity violation, one Hall-deficiency
  certificate, or one recurrence collision defeating its declared reduction.
- **Continue a candidate:** it survives the exact atlas with its preregistered
  constants and produces no certificate. Survival is not confirmation.
- **Escalate to theory:** a candidate survives held-out rows and has a stable
  exact extremal pattern worth proving or refuting as a family.
- **Close the fixed-row program:** only a proved IA Direction-09 stopping
  condition, never a finite null result or the failure of the baseline
  battery.
- **Do not rescue by proxy drift:** changing activity, locality, capacity,
  recurrence state, or reduction type creates a new versioned candidate.

## 9. Completed Round-One Disposition

The exact $u+z\le18$ atlas is recorded in the
[`QF0--QF1 compute return`](../prompts/ssr-qf01-compute-return-2026-08-10.md).
It contains $5{,}840$ positive legal chains and no terminal hit.

1. The raw carry-support activity fails unrestricted unit boundary capacity
   on $5{,}572$ chains, with maximum deficit $50$. This rejects universal
   unit-capacity charging for that baseline on the full legal-chain domain.
   It does not test a terminal-conditioned theorem.
2. Class, full-order, and residual-change activities have at most one event
   per height. Independently of the finite data,

   ```math
   |X_{\mathfrak A}|
   \le H
   \le\operatorname{rise}(L)
   =\frac12|\mathcal B|.
   ```

   They therefore cannot by raw event count exceed the boundary budget. No
   QF2 locality graph can repair this missing global mass.
3. All $51$ endpoint collisions have different heights and different words
   for all four baselines. Thus endpoint-only factorization fails on those
   rows, but the panel supplies no same-height endpoint collision.

## 10. Immediate Next Step

No QF2 computation is active. The next theory proposal must supply a new
versioned candidate contract satisfying one of these exact alternatives:

- an aggregated or weighted carry activity whose total capacity inequality
  is plausible and whose weights have a proved transport meaning;
- more than one nonredundant event per height without reverting to raw carry
  support; or
- a terminal/first-hit hypothesis that materially changes the charging law,
  together with an executable surrogate or exact implication test.

Only then instantiate its allowed charge graph and run QF1--QF2. Do not widen
the row panel merely to accumulate more failures of the four disposed
baselines. Recurrence and reduction search remain gated on an exact state map
and constructor.
