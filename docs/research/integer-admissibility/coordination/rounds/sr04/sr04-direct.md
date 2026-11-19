# SR04 — Mechanics of integer realization and return

Status: **ACTIVE — direction frozen at launch**, 2026-11-18.
[Launch freeze](2026-11-18-sr04-CPR1-05-int.md).
[2026-11-18 evidence handoff](2026-11-18-sr04-CPR1-02-int.md) · [Operating contract and required intake](AGENTS.md) · [Source selection](sr04-prior-map.md).

## Discovery question

What determines whether a near-critical real growth pattern can be sustained
by a comparatively small integer, and how does descent alter that compatibility?
Understand how parity admission, ordinary magnitude, word ordering, additive
correction and recovery interact on one actual trajectory. Cycle exclusion is
a background application. The principal objective is discovery of mechanisms,
constructions, explanatory laws and precise limits of our understanding.

The primary laboratory is the shortcut row $(n,u)=(485,306)$. Related families
and controlled variations are welcome when they explain behavior here; do not
silently replace the question by a more convenient row or an asymptotic limit.
The larger SR row $(10456,6597)$ is a possible transfer destination, not another
mandatory assignment. Methods and representations remain open.

## Concrete adversary, not assumed conclusion

Let $x_0=x>2$ be an integer and let $x_{j+1}=T(x_j)$, where $T(z)=z/2$
for even $z$ and $T(z)=(3z+1)/2$ for odd $z$. The target population is

```math
x_j>2\quad(0\le j\le485),\qquad
\sum_{j=0}^{484}\mathbf1_{x_j\text{ odd}}=306.
```

For $E=|x_{485}-x|>0$, use the established endpoint measures

```math
P_{\rm end}=\log_2(x/E),\qquad
Q_{\rm end}=P_{\rm end}/\log_2x.
```

The maintainer's hypothesis is that no member has $Q_{\rm end}>1/10$.
It is **open over this full population**, not a premise or a required outcome.
For a nonzero integer miss, the exact discriminator is

```math
Q_{\rm end}>1/10\quad\Longleftrightarrow\quad E^{10}<x^9.
```

Keep exact closure separately as infinite precision. [SRSM-R6](../../../direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r6)
already excludes it for this whole target: a repetition factor would divide
both 485 and 306, whose gcd is one, and survival excludes the trivial cycle.
The displayed entrance need not be a cycle minimum. Never discard an apparent
exact return without checking it. Endpoint quality at step 485 is not the best
quality at an earlier time or all-time $Q_*$.

**Two valid refutations:** (a) an explicit integer entrance, exact connected
trajectory/word, all conditions checked, and the exact quality inequality;
or (b) a rigorous existence proof for that SAME target population without an
extracted witness. A mapping/counting argument must prove simultaneous native
realization, the fixed counts, survival and endpoint quality, with all collisions
or exceptional sets accounted for. Record whether the proof supplies an explicit
witness or a practically usable extraction procedure; an existence theorem does
not put a plotted trajectory in hand. A rational profile, independently feasible
fragments, a large candidate count, or a failure of a proposed lemma refutes
neither the hypothesis nor its integer conditions. Such controls can still expose
a useful missing dependency.

The full population permits even entrances, entrances divisible by three and
either endpoint parity. Earlier descent below $x$ is allowed. First descent at
step 485 is a separately labeled subclass, not an eligibility requirement.
Eventual arrival at $1,2$ AFTER the window is irrelevant to eligibility; padding
with that cycle is not. Do not import a convergence basin to dismiss the
smaller-start regime.

An elementary control removes one possible false dependency: once an actual
485-step path from $x>2$ has exactly 306 odd sources, affine positivity gives
$x_{485}>(3^{306}/2^{485})x>(500/501)x>2$.
Since $\{1,2\}$ is forward invariant, every earlier state is also above 2.
Thus native realization with these exact counts already entails survival.
Keep survival explicit in the target and in witness verification; this argument
does not validate a merely symbolic word or separately feasible fragments.
The exact row inequality is recorded in the [SRNP common context](../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md).

## Affine baseline and the actual entrance scale

For an actual word $W$, write $y=T_W(x)=x_{485}$ and put

```math
g=1-\frac{3^{306}}{2^{485}}>0,\qquad
P_0=-\log_2g,\qquad X_0=g^{-10}.
```

Here $T_W$ is the chronological affine branch composition and $\xi_W>0$
its rational fixed point. The exact identities are

```math
y=(1-g)x+g\xi_W,\qquad
\frac{|y-x|}{x}=g\left|1-\frac{\xi_W}{x}\right|,\qquad
P_{\rm end}=P_0-\log_2\left|1-\frac{\xi_W}{x}\right|.
```

The row baseline is $P_0\approx9.93478889$ bits. It describes the
negligible-$\xi_W/x$ limit; it is not a universal precision bound.
The identity determines the endpoint once its inputs are known, but does not
explain which word/root/entrance pairs integers attain.

**Unconditional descending-endpoint criterion.** If a target path has $y<x$,
then $0<E=g(x-\xi_W)<gx$. Consequently

```math
y<x,\quad x\le X_0
\quad\Longrightarrow\quad
E^{10}<g^{10}x^{10}\le x^9
\quad\Longrightarrow\quad Q_{\rm end}>1/10.
```

This includes the boundary $x=X_0$ if integral. Its exact scale test is
$(2^{485}-3^{306})^{10}x\le2^{4850}$; the descriptive height
$\log_2X_0\approx99.34788887$ is not a floating-point decision rule.
In this branch the missing implication is native fixed-signature realization
with a descending endpoint at the stated scale. Exceptional root alignment is
not an additional requirement.

### Finite refinement from the published recovery certificate

The [preparation record](2026-11-16-sr04-CPR1-01-prop.md) reports a finite
certificate giving, for target paths with
$B=78533882356<x$, the bound $y<(1023/1024)x$.
Its prior independent replay receipt, checker and exact scope are now published
in [the evidence handoff](2026-11-18-sr04-CPR1-02-int.md). **The following
refinement uses that finite computer-assisted fact, not a general recovery law.**
Combining it with affine positivity gives

```math
x>B\quad\Longrightarrow\quad
\frac1{1024}<\frac{x-y}{x}<g,\qquad P_0<P_{\rm end}<10.
```

| Entrance regime | Consequence under that certificate |
|---|---|
| $2<x\le B$ | The certificate supplies no endpoint direction or quality exclusion. Descending endpoints already satisfy the unconditional criterion above; other endpoints need the exact quality test. |
| $B<x\le X_0$ | **Any native path with the exact 485/306 signature has $Q_{\rm end}>1/10$.** Existence at this scale alone would refute the hypothesis. |
| $X_0<x<2^{100}$ | Native existence and the remaining endpoint-quality condition must be joined. This is the transition interval. |
| $x\ge2^{100}$ | $P_{\rm end}<10\le(1/10)\log_2x$, so $Q_{\rm end}<1/10$. |

This partition does not assert that any of the candidate intervals contains
a target path. A failed generator or bounded attachment search does not prove
an entrance lower bound. It separates ordinary-scale native existence from
the potentially different mechanism of substantial low-state correction and
recovery. Neither account is a proven exhaustive obstruction.

## What to try to explain

Investigate joint behavior: why a lawful change in shape can radically change
the native address; how small entrances sustain many near-critical steps; where
descent makes an arithmetic or dynamical difference to the possible recovery.
Controlled comparisons, solvable families and changes of representation are
welcome. State which features a comparison fixes and which it changes.
One fixed integer entrance has only one actual forward word; changing a
symbolic shape does not preserve that entrance automatically.

An explanatory construction or exact separation can be a principal finding
even when it defeats the suspected barrier. A qualifying witness settles the
0.1 hypothesis negatively, while its mechanism can remain a further question.
A threshold improvement, relabelled affine identity or scatter correlation
alone is not the objective.

The source map records a **finite** canonical-cut specialization for supplied
paths with $x<2^{100}$. It is available now at 485 steps and does not require an
asymptotic onset. Its bounded suffix lift index is an attachment representation,
not existence, a list of suffix words, or an independent residue loss.
Other representations remain welcome.

Do not assume native addresses are random, independent of root size, or large
for every favorable shape. Separate sampling failure from unattainability.
Word-uniform, integer-uniform and engineered-family populations are different.
A counting/existence argument must reach the claimed ordinary-interval scale
after conditioning on the actual return event, with a positive lower bound
after all errors and exceptional sets. Modular mixing alone need not do so.
State what would distinguish competing explanations, including an adverse
outcome. Preserve one serious alternative to the leading explanation.

Broader mathematics may supply new tools: translate exact objects, hypotheses
and consequences before claiming an application of Diophantine, dynamical,
probabilistic or arithmetic results. No particular external theory is mandatory.
An existence argument is welcome on the same footing as constructive work.

## Evidence and return

Use the strongest applicable SR priors with their actual domains. A conditional
argument may analyze a hypothetical precise path without first constructing one.
Keep conditional attachment, proved method limits and unresolved existence distinct.
Research remains open beyond the initial suggested lanes on the board.

Bounded discriminating code is allowed only on actual invocation under AGENTS;
no census, expanded search or paid model dispatch is authorized by launch.
Preserve exact parameters for actual trajectories and lawful comparisons so
Codex can add height, seam, correction and endpoint-precision maps to the existing
closure notebook. Do not fabricate a trajectory visualization for an abstract
existence theorem; explain the proved set and extraction gap instead.

At return state the strongest new mechanism, a serious challenge, what became
newly understandable or predictable after the strongest prior, and the remaining
uncertainty. Bounds may express a mechanism; neither quantity of restrictions
nor proximity to exclusion is the success metric. Reuse independent reviews;
new statements and changed assemblies require independent semantic review.
