# SR02 successor direction — closest native return

Status: maintainer-authorized exploratory wave, 2026-11-01; operational on
actual maintainer resume, after preparation review. Supersedes the fixed-row-only
search selection in [direct 01](sr02-direct.md), whose frozen bytes and theorem
scopes remain unchanged. [Operating contract](AGENTS.md) and required heuristics
intake continue. This local selection does not revise the IA program direction.

## Question and freedom of approach

How closely can an ordinary positive integer orbit return to its own starting
value, allowing the return time and native word to vary? What buys return
precision, what obstructs it, and which measure or domain best exposes that
mechanism? Challenge the proposed measure and conjecture before optimizing them.
A useful outcome can be a constructive family, an inequality, an informative
counterexample, a better formulation, or a precise method limit. No positive
answer to the maintainer's intuition is presumed. Keep an independent global
balance/alternative-representation lane open; do not require every route to use
periodic fragments, fixed words, first-hit seams or the product formula.

General positive integer starts and varying row counts are authorized analytic
exploration here. SR02's (10456,6597) row remains a calibration case and separate
exclusion target, not a restriction on every adversarial construction. No basin,
external cycle-length/local-minimum floor or generic neutral-source existence
may be imported to settle that target. Observed convergence of individual probe
orbits is evidence about those orbits, not a global convergence assumption.

## Provisional measurement contract — definitions, not canonical results

Use the shortcut map: even x goes to x/2, odd x to (3x+1)/2. For integer X>2,
exclude time zero and define the all-time closest-return distance and its
finite-horizon observation:

```math
E_*(X)=\min_{k\ge1}|T^k(X)-X|,\qquad
E_L(X)=\min_{1\le k\le L}|T^k(X)-X|.
```

The all-time minimum exists as a minimum of a nonempty set of nonnegative
integers even without convergence; its attainment time need not be known.
For positive E define wave-local (not canonical reserved) labels

```math
H(X)=\log_2X,\qquad P(X;E)=\log_2(X/E),\qquad
Q(X;E)=1-\frac{\log_2E}{\log_2X}.
```

Record zero error as EXACT RETURN separately, never suppress it by defining
only nonclosing paths. For integer nonzero error Q<=1; Q=1 means a miss of one,
not closure. For these closest-return measures with L>=1, the first step
already has error below X, so nonclosing precision satisfies 0<Q<=1.
An arbitrary selected endpoint can instead have negative Q; do not clip it. Numerical closeness
is not literal leading-bit agreement or two-adic agreement. Record the earliest
minimizing time, its odd count, row detuning, signed residual, starting height
and peak height. Keep the exact integers, not only rounded logarithms.

A finite run has E_L>=E_* and, while both are positive, Q_L<=Q_*: it establishes
an attained closeness, not an upper bound on all-time precision. Reaching the
known 1–2 cycle or repeating any state exhausts the future distinct states and
allows an all-time minimum to be certified from that orbit; retain all states
up to that point. Hitting a resource limit or first descent does not. A repeat
of another state is not a return to X; distinguish entering a cycle from being
on it. X=1,2 are excluded known trivial starts. Report censored runs explicitly.

First-descent/excursion, odd-state, bounded-horizon, fixed-row and all-time
variants may reveal different mechanisms; justify their relationship rather
than declaring them interchangeable. A hypothetical nontrivial cycle can be
rooted at its minimum, but arbitrary starts need not have that property.

## Intuition to challenge, not an assumed theorem

The suggested all-start scale hypothesis is Q(X;E_*(X))->0 as X grows, with
exact returns treated separately. A genuinely exclusion-bearing formulation
would instead bound E_*(X)>=X^(1-epsilon(X)) uniformly in return time, with
epsilon(X)->0, on a precisely named domain INCLUDING possible closures.
An eventual bound leaves smaller starts unresolved. A typical-case claim,
sampling trend, fixed-word limit and uniform worst-case claim are different.
Q->0 permits relative error tending to zero subpolynomially; it does not imply
constant or worsening relative error. Growth of length, height and detuning
must be separated. Ordinary affine scaling at a fixed word is not evidence
for a uniform changing-word theorem.

Try to defeat the strong intuition: seek sequences with Q bounded away from
zero, or stronger precision at controlled height/length. Check easy path
families, inverse constructions and observation artifacts before building a
large search. A counterfamily would be a principal success, not an unwanted
outcome. If the conjecture fails, identify the mechanism and a useful revised
question without silently restricting away its counterexamples.

## Outcomes, priors and resources

Use the [prior map](sr02-prior-map.md) for adopted context, and the current
board's exact return links for later candidates. JASPER2/04's fixed-word shadow
and disagreement clock and QUARTZ2/02's compensation family are scoped controls,
not established optimal returns. New unreviewed claims retain their review debts.
TOPAZ2/02's joint fragment-capacity theorem remains the lead consolidation item;
this exploration neither promotes it nor extends its class by analogy.

For high precision: preserve the exact native witness/family, acquisition cost,
coverage and missing closure condition. For poor precision: distinguish a
proved family limit from search failure and explain construction bias. For a
re-encoded closure identity: record absorption and pursue another mechanism.
For a censored probe: preserve partial evidence and make no all-time inference.
New scalar measures alone are not new restrictions.

Bounded owned experiments after actual resume are allowed under existing
preregistration rules: exact question, domain/start selection, integer-size and
native-update limits, runtime limits, stopping/censoring rules, adverse outcomes,
code and evidence. No default census or automatic horizon/height escalation;
no paid/external jobs or Lean checks. Collaborate at material checkpoints, reuse
unchanged reviews, and obtain noncoauthor review of material new claims. No
all-agent barrier or return after a first failed idea. Codex retains canonical
integration and promotion-critical reproduction.
