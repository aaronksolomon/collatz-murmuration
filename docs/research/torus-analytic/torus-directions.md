# Torus-Based Exploration: ×2 and ×3 Dynamics

The analytic content of the torus program — the exact cycle closure equation,
the exponential squeeze on trajectory values, and the new $\Xi$ and $\theta$
coordinates — is now developed in `torus-cycle-closure-equation.md`.  This note
retains the embedding setup, Furstenberg context, and visual exploration targets.

## Core Idea

For any positive integer $N$ in a Collatz orbit, map it to the 2D torus
$(\mathbb{R}/\mathbb{Z})^2$ via

```math
N \;\mapsto\; (\{\log_2 N\},\; \{\log_3 N\}),
```

where $\{\cdot\}$ denotes fractional part. This embeds every trajectory value
as a point on the unit square with periodic boundary conditions.

## What The Two Operations Do

Ignoring the additive `+1` term (valid approximation for large $N$):

| step | operation | x-shift | y-shift |
|---|---|---|---|
| even | $N \to N/2$ | $-1 \equiv 0$ | $-\log_3 2 \equiv 1-\log_3 2 \approx 0.369$ |
| odd | $N \to (3N+1)/2 \approx 3N/2$ | $\log_2 3 - 1 \approx 0.585$ | $1-\log_3 2 \approx 0.369$ |

Two observations fall out immediately:

1. **Both steps share the same y-component** $(1-\log_3 2 \bmod 1)$. Every
   accelerated step moves $y$ by the same irrational amount, while $x$ only
   advances on odd steps. The trajectory is a kind of partial skew product on
   the torus.

2. **The multiplicative shadow cannot close exactly.** If the additive `+1`
   terms are discarded, returning to the same torus displacement after $(n,u)$
   steps would require $u\log_2 3\in\mathbb{Z}$, which is ruled out by
   irrationality of $\log_2 3$.  Actual Collatz dynamics includes the additive
   terms, so this is not a proof against cycles.  It is a geometric restatement
   of the near-approximant condition $2^n \approx 3^u$, i.e. small
   $|D(n,u)|$.

## Connection to Furstenberg's Theorem

This construction sits near the Furstenberg $\times 2, \times 3$ framework.
Furstenberg proved the topological rigidity statement: a closed infinite subset
of $[0,1)$ invariant under both $x\mapsto2x\bmod1$ and
$x\mapsto3x\bmod1$ must be the whole circle.  The stronger measure-rigidity
statement for all non-atomic jointly invariant measures is Furstenberg's
conjecture, with important partial results under additional hypotheses.

The Collatz trajectory does not directly give a jointly invariant set or
measure, but it interleaves division by `2`, multiplication by `3`, and additive
corrections.  The useful lesson is the same incompatibility between the powers
of `2` and `3`, not a direct application of Furstenberg rigidity.

The torus viewpoint gives a concrete null hypothesis:

> Long unconstrained Collatz trajectory samples should look close to uniform on
> the torus unless an arithmetic selection rule is imposing structure. Deviations
> from uniformity in near-return or high-floor cohorts would be the signal to
> study.

## Open Explorations

### Visual / empirical first steps

1. **Plot trajectories on the torus.** Take the best near-return integer
   witnesses and plot their torus paths $(\{\log_2 x_k\}, \{\log_3 x_k\})$.
   Compare against a random baseline and the AB word trajectory on the same
   row. Does near-return selection produce visible clustering, banding, or
   directional structure?

2. **Torus displacement as a 2D return statistic.** The net torus displacement
   after $(n, u)$ steps in the multiplicative approximation is
   $(u\log_2 3 \bmod 1,\ -n\log_3 2 \bmod 1)$. This is related to the
   existing scalar row-quality bits, but as a 2D vector it may reveal structure
   the 1D gap misses. Near-return winners should cluster near $(0, 0)$ on this
   displacement torus.

3. **Closed orbits in the 5x+1 case.** Actual verified `5x+1` cycles have
   known parity words and coordinates. On the analogous torus
   $(\{\log_2 x\}, \{\log_5 x\})$, these are honest finite closed point sets
   with polygonal paths if consecutive points are joined. Plotting them may
   show whether certain parity words have visible geometry, complementing the
   arithmetic picture in `../generalized-cycles/generalized-cycle-row-guided-hits.md`.

4. **Winding structure.** Count how many times a trajectory winds around each
   torus direction before dropping below its seed. Near-cycle candidates
   would have small net winding displacement. Connecting winding count to the
   $(n, u)$ row data is an immediate check.

### Analytic / structural questions

5. **Equidistribution test on near-return winners.** Use uniform distribution
   as the empirical null model. Test whether the torus coordinates of
   near-return integer winners deviate significantly from uniform. If not,
   near-neutrality is just selecting points near the return region and no extra
   structure is present. If yes, arithmetic concentration is occurring and the
   torus is revealing it.

6. **Transfer operator on torus functions.** The Koopman operator for the
   joint $(\times 2, \times 3)$-action on torus functions has spectrum
   governed by Lebesgue measure. For constrained word families (high-floor,
   AB-like), the Fourier coefficients of the trajectory distribution on the
   torus are the natural spectral objects. This is the continuous-torus version
   of the discrete residue-distribution question in `analytic-residue-bridge.md`:
   instead of $\rho_0(b) \bmod p^a$, one asks for Fourier coefficients on the
   real torus. Both questions reduce to whether structured word families exhibit
   residue or frequency bias relative to the uniform baseline.

7. **AB word as a low-discrepancy curve.** The AB / mechanical word is the
   extremal low-discrepancy parity sequence in the fixed-row setting. On the
   torus, a low-discrepancy sequence in parity should correspond to a trajectory
   that winds evenly: a torus curve with small discrepancy in the
   Weyl-equidistribution sense. Quantifying this and comparing it to
   non-AB near-return trajectories may explain why AB is extremal from a
   torus-geometric viewpoint.

## Relationship to Existing Threads

- `analytic-residue-bridge.md`: the finite residue question ($\rho_0(b) \bmod p^a$)
  is the arithmetic shadow of the continuous torus Fourier question. Both ask
  whether structured word classes exhibit frequency bias.
- `../generalized-cycles/generalized-cycle-row-guided-hits.md`: the `5x+1` closed orbits are the
  concrete examples for the closed-point-set exploration (point 3 above).
- `../surveys/sequence-structure-survey.md`: torus displacement as a 2D return statistic
  is a candidate coordinate for the cross-family comparison panel.
- `../surveys/near-neutral-trajectories.md`: the integer near-return witnesses are the
  primary data source for the empirical torus plots.
- `../ab-minimax/ab-minimax-proof.md`: the AB word's extremal status may have a torus
  interpretation via low-discrepancy curves (point 7 above).

## Difficulty Note

The full Furstenberg conjecture (measure rigidity for joint invariant measures
in higher-dimensional settings) remains open in general. The connection to
Collatz does not automatically make any part easier. The immediate value of
this direction is **visual and exploratory**: plotting trajectories, comparing
near-return winners to the torus uniform distribution, and examining `5x+1`
closed orbits are all computationally accessible and have not been done in
this project. Pictures may precede theorems by a significant margin.

## Suggested First Artifact

A small notebook that plots:

1. The torus path $(\{\log_2 x_k\}, \{\log_3 x_k\})$ for the top 5 near-return
   integer witnesses from `tmp/integer_near_cycles/`;
2. A random baseline trajectory of the same length;
3. The AB word trajectory at the same row.

This would immediately show whether torus clustering is visible and give a
concrete geometric object to anchor further work.
