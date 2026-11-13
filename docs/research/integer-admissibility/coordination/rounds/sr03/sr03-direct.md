# SR03 — Integer trajectories: placement, recovery and return

Status: **PRELAUNCH scientific selection**, 2026-11-12; not research authorization.
[Operating contract and required heuristics intake](AGENTS.md).
[Preparation and review](2026-11-12-sr03-CPR1-01-prop.md).

## Common discovery question

What organizes an actual integer trajectory's ability to leave its starting
scale, recover it, and return close to its starting value? Which freedoms of
rational profiles survive realization at ordinary integers, and how do word
structure, native address, depth and elapsed time interact?

**The immediate objective is new understanding.** An explanatory theorem,
unexpected construction, useful representation or sharp counterexample can be
a principal result without an exclusion gain or better precision bound. Keep
cycle exclusion as a background application, with any transfer stated explicitly.
Do not assume that recovery incurs an unavoidable loss, that normalized closest
precision tends to zero for all starts, or that this round must settle either.

The shared objects are actual positive integer paths of the shortcut map
$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, with chronological words.
Rational paths and separately native pieces are useful labeled controls, not
substitutes for a connected integer witness. The moderate row $(10456,6597)$
remains a concrete calibration case; it is not the only permitted object.
No imported convergence basin, external period/local-minimum floor or future
peak bound. Generic neutral-source existence remains inactive. Individually
proved terminating families remain valid constructions; their eventual arrival
at $1,2$ does not invalidate observations before that arrival.

## What SR02 has already changed

Use the [canonical source map](sr03-prior-map.md), including all hypotheses.
Three boundaries sharpen the opportunity:

- **Time and depth:** for each fixed $0<b<\ln3/\ln(3/2)$, SRRP-R2 already gives
  vanishing normalized closest precision in the horizon
  $\lfloor b\log_2x\rfloor$, as the start grows. R3 controls the
  first-descent observation window. R4 says that fixed positive normalized precision
  attained in subpolynomial time requires a low visited odd source and a
  subsequent net recovery beyond every fixed power of that source. It does
  not forbid such recovery; longer attaining times remain another possibility.
- **Structure:** SRRP-R5–R9 control specified fixed-dictionary languages.
  These bounds have real coverage and real limits. Changing dictionaries,
  fragment counts beyond the proved range, and correlations among transitions
  are not automatically controlled. A whole-word period cannot be substituted
  for a fixed dictionary while ignoring its changing constants and guards.
- **Construction:** SRRF gives true all-time families. Relative error can tend
  to zero and unnormalized bit precision can diverge while normalized precision
  tends to zero. Thus “closer” has several distinct scales. These families are
  controls and possible ingredients, not evidence for a universal limit.

These are asymptotic or class-specific theorems, not evaluated onset bounds for
the moderate row. Canonical root/minimum caps do not cap every state or peak.

## Open directions, with room to discover

1. **Recovery on the same path.** Study the actual descent and recovery portions
   jointly: what histories permit a small visited source to recover a much
   larger scale, and which restrict the eventual placement of that endpoint?
   A useful conditional law, sharp construction or missing coupling is enough;
   a universal future-peak bound is not the assigned prerequisite. Explore
   longer times as well as the subpolynomial-time alternative.
2. **Small addresses in long words.** Explain how word structure controls a
   small native entrance relative to its modulus and rational root. Compare
   correlated words or admissible transformations with declared quantities held
   fixed. SRRP-R2.3 already makes every unbounded family with fixed positive
   normalized precision
   eventually use least positive native representatives; selecting least lifts
   alone is not a new mechanism. Separate an exact decoder from a structural
   restriction or construction governing its outputs across words.
3. **Constructive families beyond the existing grammars.** Let structure vary
   and try to realize connected descent/recovery or new return behavior.
   Constructions with low normalized precision can still reveal a new mechanism.
   Test what changes when dictionary, fragment count, terminal grammar or scale
   varies; retain all parameter dependence and actual parity compatibility.
   Merely escaping a theorem's hypotheses is not a mathematical achievement.
4. **Joint placement under lawful changes.** Keep incoming history, outgoing
   valuation, numerical location and forced successor on the SAME integer
   values. Investigate a coupling, compensation law or retained free parameter
   beyond known CRT, product and seam identities. The moderate row supplies a
   strong rational control and a native-placement test case, not a census task.
5. **An independent question from the wider IA portfolio.** Explore an
   intuitively promising alternative: for example inverse-history geometry,
   phase-sensitive arithmetic, repayment/selector structure or a genuinely
   row-selective spectral idea. Choose one concrete question with a strongest
   prior and a useful adverse outcome. Do not force it into the precision metric
   or the leading mechanism; generic neutral-source existence stays inactive.

Board starting angles are fluid. Generalize, simplify, change coordinates or
construct an adversary when that exposes more structure. A new effect within a
known low-precision class can be valuable; a reproof of low precision alone is
not new. The lead compares information gained, not the number of constraints.

## Precision and evidence discipline

Use SRRP's definitions: for $x>2$, $E_n=|T^n(x)-x|$ and positive error,

```math
\operatorname{Prec}(x;E_n)=\log_2(x/E_n),\qquad
\operatorname{Qual}(x;E_n)=\frac{\log_2(x/E_n)}{\log_2x}.
```

These correspond to informal endpoint $P,Q$; $Q^*$ uses the minimum error over
all positive times. Preserve exact returns as $+\infty$, unit misses as quality
$1$, and negative endpoint quality. A finite-horizon lower error bound does
not upper-bound all-time quality. A single attained endpoint can establish a
lower bound on all-time quality without knowing the future.

Track start scale, elapsed time, visited depth/peak, word structure and signed
endpoint error separately when relevant. Do not prescribe a feature catalogue.
For statistical claims declare the population and selection: word-uniform,
integer-start and structured-family measures differ. A population with
$n/\log_2x$ near one is already inside R2's asymptotic horizon; broad low-quality
scatter there is not independent support for an unrestricted conjecture.
Finite small starts calibrate definitions and mechanisms, not growing-scale
claims. Do not filter away inconvenient exceptions or exact returns.

Bounded code after invocation may discriminate a named theory question under
local AGENTS. No default numerical study is required. Compare against exact
affine/lattice null models before running; a new plot or regression on variables
that reconstruct the endpoint is not a new explanation.

## Outcomes and continuation

| Discriminator | Preserve | Next question or terminal conclusion |
|---|---|---|
| A coupling or explanatory law survives adversarial testing | Exact domain, proof or stated debt, sharp examples and strongest-prior delta | Ask which hypotheses are necessary; generalize or test transfer to the moderate row only where justified. |
| A native construction defeats the proposed law | Connected word/path or scalable family, all paid conditions and failure mechanism | Derive the compensating relation or classify the retained freedom; a stronger law must address this witness. |
| An effect is absorbed by an identity or known theorem | Exact equivalence and first lost distinction | End that novelty claim; investigate a named extra condition or change representation. |
| A model keeps rational or disconnected controls but cannot realize them natively | One common witness and exact first unmet condition | Study that realization step; failure of one template is not impossibility of all realization. |
| A measure/probe cannot distinguish the alternatives | Selection/censoring record and analytic null | End the tested inference; propose one concrete changed observable or use a symbolic family, without automatic search expansion. |
| A route stalls without a new result | Smallest unresolved implication and strongest surviving example | Change to another in-scope direction; do not rename absence of progress a method theorem. |

Return the strongest development, its serious challenge, what changed in our
picture, and at most three precise next questions. Separate proof, conjecture,
finite evidence, review and adoption. Closure relevance may be unknown: say so.
