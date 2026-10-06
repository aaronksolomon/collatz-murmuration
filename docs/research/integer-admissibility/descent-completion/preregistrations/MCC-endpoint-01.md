# Nonclosing endpoint controls — 01

Date: 2026-09-19. Status: preregistered before research execution.
User authorization: continued common-parent exclusion and method-limit work
with bounded informative probes. Owner: descent and completion; Direction 02,
nodes B3/B4, with model discrepancies routed to B5.

## Question and fixed population

Can an unconditioned small rational panel realize a nonclosing two-bit-matched
full-period survivor, and what happens when its endpoint is used as another
bounded candidate? The preceding low-height panel had no such survivor.
The present target is the endpoint graph, not another child catalogue or a
search for positive full zeros.

First replay the three recorded `(27,17)` controls: carry-5 parent, its
supplied child, and certified cap 2, using the exact profiles in the previous
`probe-01/parents.jsonl`. Then use the following eight parents, in displayed
row order and increasing $c$:

```math
(n,u)\in\{(46,29),(65,41)\},\quad z=n-u,\quad c\in\{0,1,2,3\},
\qquad L_0=L_u=0,\quad L_t=(\lfloor tz/u\rfloor-c)_+\ (0<t<u).
```

No sampling, adaptive parent selection, or child enumeration. Record each
parent's legality, $D$, numerator, phase, exact root $x=p/q$, $S=S_+(I(L))$,
$E=E(I(L))$, $M=\lfloor E/D\rfloor$, and all $n$ rational orbit states.
An unexpected phase-zero parent halts interpretation for independent audit.

## Observations and exact checks

For each $1\le m\le M$, use reduced-numerator parity on odd-denominator
rationals, starting at $y=x+4m$. Read at most $n+2$ bits. Reject at the first
physical prefix length $N\le n$ outside

```math
\lceil Nu/n\rceil\le |\operatorname{Par}_N(y)|_1
\le |w(L)[0:N]|_1.
```

If a complete first word passes, reconstruct $K$ from its one positions and
independently verify legal containment and the word numerator. Record empty,
unchanged and proper children separately. Compute removed mass $R$ both from
the numerator difference and the positive cell sum. Record the endpoint at
time $n$ and compare the next two bits with the initial two bits.

For each nonempty-child two-bit match record

```math
F_L(m)=\frac{T^n(x+4m)-x}{4}=\frac{3^um+R}{2^n},
\qquad F_L(m)-m=\frac{R-mD}{2^n}.
```

Check $F_L(m)\in[1,M]_{\mathbb Z}$, the exact fixed-point equivalence
$F_L(m)=m\iff R=mD$, and
$|F_L(m)-m|\le\lfloor E/2^n\rfloor$. Bounded reentry is a known algebraic
consequence, not a measured new property. Classify the target as a first-word
failure, return-bit failure, empty-child match, nonempty nonclosing match,
or fixed match. Preserve every edge and collision fiber. On completed parents,
record all directed cycles and paths to classified sinks; on partial parents,
unprocessed target classifications remain unknown.

For rational controls, $R=mD$ makes the child have the parent's phase;
it does not make that phase zero. The weaker predicate $D\mid R$ alone
does not identify the fixed-point multiplier.

Compute the exact possible landing register

```math
\mathcal A_L=\{(j,r):1\le j<n,\ r=(X_j^{\mathrm{ph}}-x)/4
\in[1,M]_{\mathbb Z}\}.
```

At each slot check the necessary denominator condition
$q\mid3^{|w(L)[0:j]|_1}-2^j$. An empty register makes landing counts
structurally zero; do not interpret that as a statement about integral parents.
Any actual nonempty-child landing must satisfy RR-R28's strict rejection
clock for its target: $2<\operatorname{FirstBad}_L(r)\le n-j<n$.

Record the known mass gates $S<2^n$ and $E<2^n$, and for each multiplier the
nonzero integer defects $d$ allowed by $0\le mD+2^nd\le E$. These are
necessary arithmetic capacity tests only. Trace the fixed panel within its
ceilings even when a mass gate excludes nonclosure, retaining neutral controls
and first-failure data. Do not use a later matching depth to select candidates.

## Ceilings and durability

Eleven parents; at most 4,096 trials per parent, 20,000 trials overall,
1,500,000 physical steps and 180 seconds. A per-parent ceiling leaves its
untested suffix explicit and permits the next fixed parent if global limits
remain. No automatic extension or retry. Read-only model/unit-test fixtures
may use the three existing controls; they do not search the experimental rows.

Run detached with `screen`. Before launch, record the exact command, source
hashes, session and status checks in the owning operational manifest. Put
outputs under `working_data/descent-completion/mcc-barrier/endpoint-01/`.
Stream and flush each accepted trial, including its observed prefix, first
failure, fractions, surviving child and endpoint data. Retain parent preflight,
orbit/landing records, edge/collision/cycle records and a CSV multiplier table.
Emit progress and checkpoint the current parent, multiplier, bit and counters
at least every two seconds. Interruption must preserve usable partial records.

## Outcomes and successors

| Discriminator | Preserved payload | Successor or terminal conclusion |
|---|---|---|
| Any control, phase, mass, parity, reentry or RR-R28 disagreement | Exact parent/trial/word and both sides of the identity | B5 audit; no mechanism interpretation until resolved. |
| Arithmetic mass capacity is absent, or only neutral/no matched survivors occur | Exact mass gates, full tested multiplier and first-failure partition | Terminal finite non-firing outcome; export the specific legal-attainment question $0<K<L$, $1\le m\le M$, $R_L(K)-mD\in2^n\mathbb Z\setminus\{0\}$ with the recorded prefix and interval constraints. No larger panel is automatically authorized. |
| Nonclosing matches occur with empty landing registers | Exact edges and rational denominator/slot obstruction | Landing remains untested; classify the collected nonlanding graph. The separate landing debt is attaining $R_L(K)=2^nr-3^um$ for an actually available $(j,r)$. |
| Distinct sources share an endpoint | The complete collision fiber, child masses and target class | B3 falsifies unit capacity only in that recorded class. A nonlanding collision does not refute landing-specific injectivity. Preserve the omitted full-zero restriction. |
| A nontrivial return cycle occurs | Ordered multipliers, all child words and exact affine cycle closure | B3 tests phase-independent termination; preserve the rational denominator. This is not a positive integer cycle. |
| Nonclosing edges occur without collision or nontrivial cycle | Completed graphs, classified terminal candidates, available slots and defects | Supporting calibration only; export the explicitly scoped injectivity/acyclicity question for the fixed family. No universal charging bound follows. |
| Empty-child or unchanged-child exceptional behavior | Exact boundary word, mass and endpoint | Preserve that separate class; export the legal-attainment question with its correct $K=0$ or $K=L$ scope. Do not apply the nonempty exposure bound to $K=0$. |
| Resource ceiling or interruption | Completed components and explicit unknown intervals/targets | Terminal partial scope; no complete absence, closure or maximum-capacity claim for unfinished parents. |

Expected adverse outcome: sparse or absent nonclosing matches, or no possible
parent landing slots. Either remains useful only with the stated exact
construction debt and preserved arithmetic/prefix restrictions. All numerical
outcomes are supporting evidence on rational controls. Optional Bokeh displays
read the completed data without further selection or search.
