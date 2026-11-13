# SR03 — Coupled arithmetic and integer trajectory behavior

Status: **PRELAUNCH scientific selection**, 2026-11-12; not research authorization.
[Operating contract and required heuristics intake](AGENTS.md).
[Preparation and review](2026-11-12-sr03-CPR1-01-prop.md).

## Common discovery question

What organizes an actual integer trajectory's ability to leave its starting
scale, recover it, and return close to its starting value? Which freedoms of
rational profiles survive realization at ordinary integers, and how do word
structure, native address, depth and elapsed time interact?

The broad aspiration is to understand behavior: how symbolic itineraries,
arithmetic admission and numerical growth couple; which structures emerge from
that coupling; what constrains them; and what our available information can or
cannot determine. The detailed laboratory remains SR's native placement,
descent/recovery and return, with the moderate row as its reference case.
General families and connections to broader mathematics should illuminate a
specific SR mechanism or limitation; no unrelated program is opened here.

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

An early shared challenge is **simultaneous native attainment**: can a declared
family approach several successive fragment length/height allowances while
each forced exit is the next native entrance? Compare the attainable region
with the SRRP-R5/R6 envelope, stating the class and what "approach" means.
A construction explaining compensation and a proved deficit are equally useful.
Composing admission congruences into one cylinder is already available; the
new relation must concern attainable height, placement or a scalable family.
This is a concrete opportunity, not a compulsory architecture for every lane.
One useful formulation varies a middle between prescribed head/tail structures:
finite-word native compatibility is already available, so ask which entrance
scales, intermediate low states and endpoint return qualities can coexist.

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
5. **An independent mathematical connection applied to SR.** Choose one SR
   question that could benefit from Diophantine approximation, prime/valuation
   structure, congruence correlations, inverse-history geometry, or another
   relevant branch of mathematics. Identify the exact objects and hypotheses
   to translate, the prospective information gained, and the first obstruction
   to applying the proposed tool. SRRP's logarithmic separation is an existing
   Diophantine input to build on or compare with. A precise failed transfer or
   useful replacement question is valuable; a thematic analogy or literature
   catalogue alone is not. Keep this lane independent of the leading mechanism
   and precision metric, but grounded in SR. Follow the reference rules linked
   in the prior map for external claims; generic neutral-source existence stays
   inactive. Whether deeper external tools are essential remains an open
   research judgment, not an imported premise.

Board starting angles are fluid. Generalize, simplify, change coordinates or
construct an adversary when that exposes more structure. A new effect within a
known low-precision class can be valuable; a reproof of low precision alone is
not new. The lead compares information gained, not the number of constraints.

For a word comparison or repair, declare what stays fixed, what may vary, and
what must hold together within each witness. A fixed integer start and forward
length already determine the unique parity word. Useful comparisons may fix a
signature, scale interval or selected boundary data while letting entrances or
other quantities vary; same-value consistency within one witness does not demand
identical starts across all compared witnesses.

An invertible representation can be valuable when it exposes a composition law,
uniform estimate, order relation or constructive parameter. Identify that gain;
the fact that it retains full information is not grounds for pruning it. Only
recomputing the endpoint predicate supplies no new conclusion.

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
Prefix-admission plots compare possible entrances as constraints accumulate;
they are not successive states of one trajectory. The optional IACN1 controls
in the prior map show why plateaus, root scale and selection matter: a strong
linear fit alone supplies neither a uniform growth law nor a return-quality bound.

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
| An external mathematical connection applies, or fails at a specific hypothesis | Exact theorem/source, SR translation and applicable conclusion or unmet premise | Derive the SR consequence, or ask for the restricted missing statement; end a connection that supplies no relevant information. |
| A measure/probe cannot distinguish the alternatives | Selection/censoring record and analytic null | End the tested inference; propose one concrete changed observable or use a symbolic family, without automatic search expansion. |
| A route stalls without a new result | Smallest unresolved implication and strongest surviving example | Change to another in-scope direction; do not rename absence of progress a method theorem. |

Return the strongest development, its serious challenge, what changed in our
understanding of SR behavior and coupling, and at most three precise next
questions. Distinguish an established limitation of a specified information or
method class from a question we simply cannot yet answer. Separate proof, conjecture,
finite evidence, review and adoption. Closure relevance may be unknown: say so.
For each principal claim, its author and reviewer identify the closest external
predecessor through a targeted source comparison, or record the unresolved
comparison explicitly. This belongs to every lane; JASPER retains an independent
research question rather than becoming the team's literature service.
