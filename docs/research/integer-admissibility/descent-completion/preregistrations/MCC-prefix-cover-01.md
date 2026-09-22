# Common-parent prefix covers — 01

Date: 2026-09-19. Status: preregistered before computation. User authorization:
the continuing common-parent theory campaign and bounded informative probes.
Owner: descent and completion; Direction 02, nodes B3/B4.

## Question and exact population

The first arithmetic theory return proposes an exact short-prefix population
bound and a sharp query-tree cost. Does the already selected control panel
fail through the minimum-cost mechanical head, broader early rejection, or
long surviving trajectories? This measures the shape and cost of the actual
common-parent failure trees, without selecting any additional parent.

Use exactly the fourteen completely enumerated parents in the existing
joint-failure panel on $(n,u)=(27,17)$, and all their bounded multipliers
$1\le m\le m_{\max}(L)$. There are 167 parent–multiplier pairs. The one
factor-rejected, unenumerated growth parent is excluded. All parents have
nonzero phase; no integer-cycle interpretation is permitted.

For an odd-denominator rational $y$, parity means the parity of its reduced
numerator. Set $T(y)=y/2$ for even parity and $(3y+1)/2$ for odd parity.
Each trial starts at $y_0=\rho(w(L))/D+4m$. It remains a rational trial under
this explicitly defined map. Use exact fractions throughout.

## Observations and records

For each physical prefix length $N\le n$, a descendant prefix must have
one-count between $\lceil Nu/n\rceil$ and the parent's first-$N$ one-count,
at every prefix. Reject at the first violation. If the complete first word
passes, find it in the saved complete contained-child catalog; absence is a
model error. Then compare the next $b_*:=\max(1,\lceil\log_2(u/3)\rceil)=3$
bits with the first three bits. Reject at the first disagreement or record
full acceptance. Preserve the actual start/end fractions and test

```math
T^n(y_0)-y_0=4\bigl(S_+(I(L)\setminus I(K))-mD\bigr)/2^n.
```

Agreement of acceptance with exact neutral attainment is a checked predicate,
not an unannounced extension of RR-R18's integer-parent scope. A discrepancy
halts interpretation and is sent back as an exact rational-domain question.

The mandatory initial bits are $11$. A query node is each distinct occupied
prefix immediately before reading the next bit; unary nodes count. A
rejecting leaf is a distinct observed first-failure prefix. Record total
query-node count $C$, rejecting-leaf count $R$, maximum observed depth $d$,
acceptance leaves and each edge with its carried multiplier set.
Do not contract unary chains or merge nodes into a DAG when reporting costs.

Independently compute the descendant-prefix counts $N_b(L)$ by the two-sided
one-count corridor DP, for $2\le b\le b_0=2+\lfloor\log_2m_{\max}\rfloor$.
Check those counts against prefixes from the saved complete child catalog.
Record actual trial occupancy and its progression floor/ceiling bounds,
$\operatorname{EarlyBot}_b$, $j_*:=\min_{L_t>0}j_t(L)$, and
$r=1+\lfloor\log_2m_{\max}\rfloor$. For complete rejecting trees compare
$C\ge\sum_{b=2}^{b_0}N_b\ge r$ and the minimum-cost criterion
$C=r\iff j_*>b_0$. A tree with an accepted trial is not a rejection cover.

## Ceilings, streaming and branches

No sampling or adaptive extension: fourteen parents, 167 trials, at most
30 physical bits per trial, at most 5,010 trial-step records, 60 seconds.
Write parent, trial, step, prefix-count and tree records durably as produced;
flush every trial and emit/checkpoint progress at least every second.
Preserve exact arguments, input hashes, last accepted parent/trial/step and
terminal counters. Launch detached with `screen`; outputs and logs belong
under `working_data/descent-completion/mcc-barrier/prefix-01/`.
The campaign manifest records the exact command and session before launch.

| Discriminator | Preserved payload | Successor / conclusion |
|---|---|---|
| Prefix catalog, affine identity or audited cost bound disagrees | Exact parent, trial fraction, first conflicting prefix and both counts | B5 audit of implementation or rational extension; no downstream interpretation until resolved. |
| All rejected controls fail at the minimum cost | Exact valuation partition and tree | Known threshold mechanism; B3 retains the zero-specific early-support question. |
| Nonminimum covers still reject every trial early | Complete trees, depth/cost distribution, exact occupied corridor prefixes | Phase-blind early rejection remains compatible with registered DX passage; B3 asks for the missing integer-orbit coupling, without a reconstruction claim. |
| Some failed trials require a full period or matched continuation | Their exact prefixes, endpoint differences and failure bit | B1 retains the smallest observed late-failure mechanism; finite depth is not a general complexity lower bound. |
| Acceptance matches known neutral children | Matched trial/child and exact mass identity | Positive calibration only; no new neutral child or MCC inference. |
| Acceptance and neutral attainment differ | Exact signed defect and rational start/end | B5: explicit domain-extension question, not a counterexample to integer-parent RR results. |
| Interruption or ceiling | Accepted rows and last checkpoint | Partial finite outcome; unprocessed trials are unclassified. |

Expected adverse outcome: the unit-gcd controls have nonminimum trees but
can still fail well before full reconstruction. The certified cap should
realize the already understood early-head mechanism, and the carry-5 pair
should supply the sole accepted trial. Every branch is compared only within
the recorded nonzero-phase population. Optional Bokeh trees and tables read
these outputs; they perform no further search.
