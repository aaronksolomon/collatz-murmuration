# Unified Local Ladder and Slack Envelope

Date: 2026-06-10

Status: reoriented exploration note.  The original "whole word space
characterization" is probably too ambitious as the next theorem target.  The
useful version is an **envelope theorem**: combine global local-ladder order,
finite-shell deficit templates near AB, and conditional slack bounds for the
high-floor region.

## Main Reorientation

The strong dream was:

> for every fixed-row word $b$, express $M(b)$ and profile slack as an explicit
> function of the distance from $b$ to the AB necklace.

That is too strong for the current machinery.  It asks for a closed
two-coordinate model of the entire row.  The evidence and proofs support a more
reachable target:

> near the top of the row, every dangerous word lies in a small AB-local shell;
> inside each finite shell, local ladder templates give certified
> $1/n$-scale deficits; slack improvements are then bounded conditionally on
> remaining in that high-floor shell.

This is still strong knowledge of the word system.  It would say that the
Collatz-relevant frontier is not an arbitrary part of the row: it is organized
by a finite collection of AB-local move templates.

## Three Different Slacks

The word "slack" is doing several jobs in the current project.  A unified note
should keep them separate.

1. **Local-ladder transfer slack.**  In `rho-local-ladder-proof-work.md`, with
   $\widetilde F_i(\boldsymbol\gamma)=F_i(\boldsymbol\gamma)-3^{u-1}$, a legal oriented transfer raises
   $\rho_{\min}$ when

```math
\widetilde F_q(\boldsymbol\gamma)>2\min_i \widetilde F_i(\boldsymbol\gamma).
```

This is the root-switch slack needed to prove an ascent step.

2. **Green AB-well slack.**  In `../ab-minimax/ab-h2-large-row-deficit-proof.md`, a
   Hamming-`2` comparison is proof-friendly when the comparison coordinate is
   an AB minimum well:

```math
\rho_s(A)=\rho_{\min}(A).
```

The endpoint certificate records this as `slack*n=0`.

3. **Scale/cap profile slack.**  In the scale/cap tools, `profile_slack_bits`
   means

```math
\text{profile_cap_bits}(b)-M(b),
```

where the cap is a run-profile correction bound.  This is not the same object
as cyclic $\rho$-spread

```math
\Xi_\rho(b)=\log_2\frac{\max_j\rho_j(b)}{\min_j\rho_j(b)}.
```

A unified theorem should eventually relate these quantities, but it should not
treat them as interchangeable.

## What Existing Work Actually Gives

### Global endpoint

`../ab-minimax/ab-minimax-proof.md` proves that the AB / balanced mechanical necklace is the
fixed-row maximizer of

```math
M(b)=\min_j\log_2\frac{\rho_j(b)}{D(n,u)}.
```

This is the global top of the landscape.

### Local ascent structure

`rho-local-ladder-proof-work.md` identifies the right local-ladder conjecture:
every nonbalanced gap necklace should admit a legal adjacent unit transfer
that strictly raises $\rho_{\min}$.  If closed, this gives a directed ascent
path from every word to AB.

This does **not** by itself give a uniform bit gap per step.  It gives order,
not scale.

### Quantitative first shell

`../ab-minimax/ab-h2-large-row-deficit-proof.md` gives the first genuinely quantitative
near-AB shell:

- exact two-impulse comparisons factor into a bridge coefficient, a tail
  transfer product, and AB-well slack;
- zero-slack templates are separated from the `100` edge by product
  monotonicity and explicit primitive ratios;
- the stable positive-slack templates `1`, `101`, large-row `1011`, and
  primitive `101100` are separated by closed algebraic inequalities;
- the remaining theorem hygiene is a finite template-cover normal form plus a
  finite small-block audit boundary.

This is a real theorem shape.  It is the model for Hamming-`4`, Hamming-`6`,
and other finite shells.

### Empirical high-floor slack separation

`../integer-supply/integer-tree-cylinder-program.md` and the AB-local optimizer probes show a
consistent separation:

```text
high floor / candidate-minimum edge
  -> AB-local, small weighted move cost, Hamming 0 or 2 first

large profile slack
  -> lower floor, larger weighted displacement, run-profile drift
```

The exact small-row data already show that high-floor filtering sharply reduces
`profile_slack_bits`, while all-row max-slack witnesses live at lower floor.

## What Was Too Strong In The Original Note

### H2 cleanup is not a global tree

The predecessor-one cleanup route is a local Hamming-`2` routing device.  It
does not define a canonical parent for every fixed-row word, and it does not
prove that every word reaches AB by the same cleanup rule.

The right global object is the gap-necklace local ladder from
`rho-local-ladder-proof-work.md`.  That ladder may define an ascent graph on
the whole row once the slack-existence lemma is closed.

### Hamming distance is not the only useful metric

Cyclic Hamming distance from AB is a good coarse diagnostic, but the AB-weighted
mismatch cost used by the scale/cap probes is more proof-facing.  It records
where the removed and inserted bits sit in the AB reciprocal-prefix profile.

A theorem based only on Hamming distance would discard exactly the leverage
information used in the H2 Green product bounds.

### Uniform per-step $c/n$ is unproved

The H2 bound controls the last finite shell before AB.  A global local-ladder
step far from AB can have different arc products and multi-impulse
cancellations.  It may still be positive, but a uniform $c/n$ lower bound at
all depths is a separate theorem.

### Slack is not monotone along the ladder

Even if every local-ladder step raises $M$, the scale/cap slack or cyclic
$\rho$-spread can move in either direction.  Slack should be treated as a
conditional frontier quantity:

```math
\sup\{\text{slack}(b): M(b)\ge M(A)-\Delta\},
```

not as a quantity that necessarily decreases along every ascent path.

## A Meaningful Theorem Target

### Target A: finite-shell deficit envelope

Fix a closed positive-denominator density strip and assume

```math
\Lambda=n-u\log_2 3\le\Lambda_0.
```

For each fixed AB-local shell size $S$, define

```math
\Delta_S(n,u)
=
M(A)-\max\{M(b): b\ne A,\ b\in\mathcal{B}_S(A)\},
```

where $\mathcal{B}_S(A)$ is a proof-defined AB-local ball, preferably using
swap count plus AB-weighted mismatch cost.

The finite-shell envelope theorem would prove:

```math
\Delta_S(n,u)\ge \frac{c_S}{n},
```

with $c_S>0$ depending on $S$, the density strip, and $\Lambda_0$, but not on
$n$.

H2 is the first case.  The next cases should be Hamming-`4` and the
run-extrema-preserving slack classes already seen in the AB-local optimizer.

### Target B: localization of the dangerous frontier

For high-floor / low-loss cohorts, prove a localization statement:

```math
M(b)\ge M(A)-\frac{C}{n}
\quad\Longrightarrow\quad
b\in\mathcal{B}_S(A)
```

for some finite $S=S(C)$ and weighted-cost budget.  This is weaker than a
complete row characterization but much closer to the scale/cap program: it
says the only words relevant to the symbolic obstruction are in a finite local
template family.

### Target C: conditional slack envelope

For the same high-floor region, prove a bound of the form

```math
\text{profile_slack_bits}(b)\le \sigma_S
```

or

```math
\Xi_\rho(b)\le \xi_S
```

for all words in $\mathcal{B}_S(A)$ satisfying the high-floor condition.  The
important point is conditionality: all-row max-slack words are allowed to be
large, because they have already fallen away from the candidate-minimum edge.

## Exact Calibration

A quick exact enumeration grouped words by cyclic Hamming distance from AB and
recorded the best candidate-minimum deficit.  The slack columns in this table
use the scale/cap `profile_slack_bits` quantity.  In the small rows checked,
the candidate-minimum edge does move downward with Hamming distance:

| row | Hamming distance | count | best deficit $\times n$ | floor at best candidate | slack at best candidate | all-row max slack in shell | floor at max slack |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(12,7)$ | `2` | `264` | `1.13749` | `0.9364` | `0.1706` | `0.8772` | `0.4889` |
| $(12,7)$ | `4` | `516` | `2.59017` | `0.8610` | `0.1053` | `0.8064` | `0.4606` |
| $(16,10)$ | `2` | `448` | `1.21960` | `0.9485` | `0.1405` | `0.8808` | `0.5415` |
| $(16,10)$ | `4` | `3632` | `2.44009` | `0.8997` | `0.1111` | `0.9848` | `0.4504` |
| $(16,10)$ | `6` | `3920` | `3.97548` | `0.8418` | `0.2071` | `0.9837` | `0.4359` |
| $(20,12)$ | `2` | `480` | `1.63532` | `0.9449` | `0.1143` | `1.192` | `0.4124` |
| $(20,12)$ | `4` | `9060` | `2.85872` | `0.9057` | `0.0810` | `1.523` | `0.2768` |
| $(20,12)$ | `6` | `50080` | `4.37922` | `0.8592` | `0.0549` | `1.568` | `0.2789` |
| $(20,12)$ | `8` | `66345` | `5.51269` | `0.8261` | `0` | `1.550` | `0.2633` |

This supports a finite-shell deficit envelope.  It also warns against a single
monotone slack ladder: max slack in a distance shell can be large even when the
best candidate-minimum word in that shell has small slack.

The exact shell-envelope probe now records this distinction directly:

- `tools/probe_unified_ladder_slack_envelope.py`
- `working_data/unified_ladder_slack_envelope_exact_rows_12_20_20260610.md`

For each Hamming shell it reports the best candidate-minimum witness, best
`profile_slack_bits` witness, and largest cyclic $\rho$-spread witness.  The
first run shows that the high-floor shell edge is carried by the familiar
`dm=-1, d1=+1, d0=+1` and nearby run-extrema-preserving templates, while
all-row max-slack and max-spread witnesses usually have much lower floor and
larger run-profile drift.

## First Concrete Probe

The next useful probe extension should not attempt to prove the whole row at
once.  It should build the envelope data needed for the three targets above at
larger rows or larger AB-local balls.

For exact rows and AB-local sampled rows, compute:

1. cyclic Hamming distance and AB-weighted mismatch cost from AB;
2. candidate deficit $n(M(A)-M(b))$;
3. `profile_slack_bits`;
4. cyclic spread $\Xi_\rho(b)$;
5. move/run signature (`dm`, `d1`, `d0`);
6. best candidate-minimum and best slack witnesses in each shell.

The report should answer:

- Does the best candidate deficit by shell grow with weighted cost?
- Which finite move templates attain the shell edge?
- In high-floor cohorts, do best-slack witnesses remain run-extrema-preserving?
- Where does slack decouple from the candidate-minimum edge?

This probe would directly decide whether Hamming-`4` is the next proof surface
or whether a different finite shell is the real obstruction.

## Proof Strategy

The theorem path should be staged:

1. Close H2 fully by stating the template-cover normal form and finite
   small-block audit boundary as a clean theorem.
2. Prove a finite-shell H4 envelope by decomposing words into certified H2
   templates plus interaction terms.
3. Add a localization lemma showing high-floor / low-loss words must lie in a
   bounded AB-weighted local ball.
4. Prove a conditional slack envelope inside that ball.
5. Only then revisit a whole-row local-ladder theorem as a global ordering
   result.

This keeps the ambitious unified picture alive without making it the next
blocking claim.

## Summary

The meaningful goal is not a closed-form characterization of every word in the
row.  The meaningful goal is a **unified envelope**:

- AB is the global maximum.
- The local ladder gives an ascent order toward AB.
- Finite AB-local shells have explicit $1/n$ deficit bounds.
- High-floor words are localized to those finite shells.
- Slack is bounded conditionally inside the high-floor localized region, while
  lower-floor max-slack words are treated as a separate branch.

That theorem package would be strong, realistic, and directly useful for the
cycle-bounding program.
