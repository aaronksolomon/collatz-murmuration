# Torus Cycle Closure Equation

## Overview

This note develops a reformulation of the Collatz integer cycle condition as an
exact equation on the log-2 / log-3 torus.  The reformulation produces:

1. an exact scalar identity that every integer cycle must satisfy;
2. an exponential squeeze between that identity and near-critical row supply that
   constrains minimum trajectory values;
3. a torus address map from parity words to the circle, which places the AB
   minimax word and integer-supplied words in a common geometric frame;
4. a new cross-domain quality measure $\Xi$ that is computable from saved
   trajectory data and is independent of the existing AB floor and Q bits
   coordinates.

The derivation uses no approximations.  The connection to near-critical rows,
the AB floor suppression, and the integer-supply program is structural, not
heuristic.

## The Torus Map

Embed every positive integer $N$ in a trajectory on the 2-torus via

```math
N \;\mapsto\; (\theta_2, \theta_3) = (\{\log_2 N\},\; \{\log_3 N\})
\;\in\; (\mathbb{R}/\mathbb{Z})^2.
```

The accelerated Collatz map acts as a skew product.  Write
$\alpha = \log_2 3 - 1 \approx 0.585$ and $\beta = 1 - \log_3 2 \approx 0.369$.
In the large-$N$ limit (additive `+1` negligible):

- Even step ($N \to N/2$): $\theta_2$ is unchanged; $\theta_3 \mapsto \{\theta_3 + \beta\}$.
- Odd step ($N \to (3N+1)/2$): $\theta_2 \mapsto \{\theta_2 + \alpha\}$; $\theta_3 \mapsto \{\theta_3 + \beta\}$.

Both steps share the same $\theta_3$ shift $\beta$; only odd steps advance
$\theta_2$.  The trajectory is a skew product over an irrational base rotation.
For a length-$n$ word with $u$ odd steps, the pure-multiplicative torus
displacement is $(u\alpha \bmod 1,\; n\beta \bmod 1)$.  For a cycle this
displacement must vanish, which requires $u\alpha \in \mathbb{Z}$, i.e.
$u\log_2 3 \in \mathbb{Z}$, which is ruled out by irrationality.  The `+1`
corrections are what allow the displacement to close; quantifying them is the
central object of this note.

## Derivation Of The Closure Equation

For the accelerated map, every step is either a division by $2$ (even) or the
map $N \mapsto (3N+1)/2$ (odd).  For an integer cycle of length $n$ with $u$
odd steps at positions $j_1 < \cdots < j_u$ (writing $N_{j_k}$ for the value
at the $k$-th odd step):

```math
\frac{N_n}{N_0}
  = \prod_{j=0}^{n-1} \frac{N_{j+1}}{N_j}
  = \prod_{j:\text{even}} \frac{1}{2}
    \cdot \prod_{j:\text{odd}} \frac{3N_j+1}{2N_j}.
```

For a cycle $N_n = N_0$, so the product equals 1:

```math
2^{-(n-u)} \cdot 2^{-u} \cdot \prod_{j:\text{odd}} \frac{3N_j+1}{N_j} = 1,
```

giving the **exact cycle identity**

```math
\prod_{j:\text{odd}} \frac{3N_j+1}{N_j} = 2^n.
```

Taking $\log_2$ and splitting the product into the pure-multiplicative factor
$3^u$ and additive corrections:

```math
u\log_2 3 + \sum_{j:\text{odd}} \log_2\!\left(1 + \frac{1}{3N_j}\right) = n.
```

Rearranging using $D = 2^n - 3^u$:

```math
\boxed{
\sum_{j:\text{odd}} \log_2\!\left(1 + \frac{1}{3N_j}\right)
= \log_2\!\left(\frac{2^n}{3^u}\right)
= \log_2\!\left(1 + \frac{D}{3^u}\right).
}
```

This is the **torus cycle closure equation**.  No approximation has been made.
The left side is a sum of computable, positive terms; the right side is fully
determined by the row $(n,u)$.

## Two New Coordinates

### The Torus Gap $\Xi$

For any integer trajectory window with parity word $b$ of length $n$ starting
at $N_0$, define

```math
\Xi(b, N_0) = \sum_{j:\text{odd}} \log_2\!\left(1 + \frac{1}{3N_j}\right),
\qquad
R(n,u) = \log_2\!\left(1 + \frac{D}{3^u}\right).
```

An integer cycle satisfies $\Xi = R$ exactly.  A near-return trajectory
satisfies $\Xi \approx R$ when $N_n \approx N_0$, but the equation reveals
how much of the discrepancy is additive-correction deficit versus endpoint gap.
$\Xi$ is computable from any saved trajectory and does not require computing
$\rho$ or $D \mid \rho$; it uses only the trajectory values themselves.

The coordinate $\Xi$ is independent of the AB floor ratio and of the Q bits
return measure by construction: AB floor is a property of the parity word
without reference to specific trajectory values, while $\Xi$ depends on actual
$N_j$.

### The Torus Address $\theta(b)$

For each parity word $b$ in row $(n,u)$, define

```math
\theta(b) = \left\{\log_2\!\left(\frac{\rho(b)}{D}\right)\right\}
           = \left\{\log_2 \rho(b) - \log_2 D\right\} \;\in\; [0,1).
```

For an integer cycle with starting value $x_0 = \rho(b)/D \in \mathbb{Z}^+$,
this is exactly $\{\log_2 x_0\}$, the torus $\log_2$ coordinate of the cycle
root.  For non-cycle words, it maps the parity word to the point on the circle
where the candidate starting value would land.

The AB word maximizes $\rho(b)$ among all fixed-row words, so it places at a
definite $\theta$ value determined by $\rho_{\text{AB}}$ and $D$.  The question
of whether integer-supplied words cluster at or avoid specific $\theta$ regions
is a new empirical question not addressed by the existing survey.

## The Exponential Squeeze

For near-critical rows $(n,u)$ with small positive $D \ll 3^u$:

```math
R(n,u) = \log_2\!\left(1 + \frac{D}{3^u}\right)
\;\approx\; \frac{D}{3^u \ln 2}.
```

The left side of the closure equation is bounded below by the largest
individual correction:

```math
\Xi \;\geq\; \log_2\!\left(1 + \frac{1}{3 N_{\max}}\right)
\;\geq\; \frac{1}{3 N_{\max} \ln 2},
```

where $N_{\max}$ is the largest odd-step value.  Combining with $\Xi = R$:

```math
\frac{1}{3 N_{\max}} \;\lesssim\; \frac{D}{3^u},
\qquad\text{i.e.}\qquad
N_{\max} \;\gtrsim\; \frac{3^u}{3 D} = \frac{3^{u-1}}{D}.
```

This is a **lower bound on the peak trajectory value** in terms of the row
discriminant $D$.  For near-critical rows where $3^u \approx 2^n$:

```math
N_{\max} \;\gtrsim\; \frac{2^n}{3D}.
```

For example, for row $(317, 200)$ with $D = 2^{317} - 3^{200}$: any integer
cycle in this row must have at least one trajectory value of order
$2^{317}/(3D)$.  The smaller $D$ is (better Diophantine approximation), the
larger the required peak value.

Symmetrically, the sum $\Xi$ has $u$ terms, each at most
$\log_2(1 + 1/(3 N_{\min}))$ where $N_{\min}$ is the smallest odd-step value.
Combining all $u$ terms:

```math
\Xi \;\leq\; u \cdot \log_2\!\left(1 + \frac{1}{3 N_{\min}}\right)
\;\approx\; \frac{u}{3 N_{\min} \ln 2}.
```

Setting $\Xi = R$:

```math
N_{\min} \;\lesssim\; \frac{u}{3 D \ln 2 / 3^u}
= \frac{u \cdot 3^u}{3 D \ln 2}
\approx \frac{u \cdot 2^n}{3 D \ln 2}.
```

So a cycle must have **both** a very large peak value and, if $u$ is large and
$D$ is small, a trajectory value small enough to supply sufficient correction.
This is not a contradiction in isolation, but it quantifies exactly how the
"tail" of the correction sum must be distributed across the cycle.

## Connection To AB Floor

The AB floor ratio is $r(b) = \rho(b)/2^n$.  The torus address is

```math
\theta(b) = \left\{\log_2 r(b) + n - \log_2 D\right\}
= \left\{\log_2 r(b) - \log_2 D\right\}
```

(since $n$ is an integer).  A word with high AB floor has $r(b) \approx 1$,
so $\theta(b) \approx \{-\log_2 D\}$, and the candidate starting value
$\rho(b)/D \approx 2^n/D$ is exponentially large.  Combined with the squeeze
above, such a starting value forces most odd-step values to be near $2^n/D$
in magnitude, making each $\log_2(1 + 1/(3N_j))$ of order $D/2^n$ — and the
sum $\Xi$ of order $u D/2^n$.  This must equal $R \approx D/3^u \approx D/2^n$,
which requires $u \approx 1$.  But $u \approx 0.63n$ for near-critical rows.

This is the **torus-geometric reading of why high-floor words cannot close**:
the correction sum from a high-floor near-critical trajectory is suppressed by
the small-$D$ scale, while the target $R$ is also small but requires a specific
ratio $u/\text{correction scale}$ that the near-critical row geometry violates.

The argument is not yet a theorem because it assumes the trajectory values stay
near the cycle scale throughout.  The interesting case is when the trajectory
descends steeply before returning, creating large corrections from small
$N_j$ values in the descent.  Whether that descent can exactly supply the
required sum without violating endpoint return is the quantitative question that
torus and AB floor geometry need to address jointly.

## Relationship To Existing Threads

### Integer-Supply Cross-Domain Program

The $\Xi$ coordinate is a new column for the cross-domain dashboard in
`../integer-supply/integer-supply-cross-domain-program.md`.  For saved forward terminals at row
$(317,200)$, computing $\Xi$ alongside the existing AB floor, weighted loss,
Hercher fields, and Q bits would show whether near-return windows that score
well on Q bits are near or far from the closure equation $\Xi = R$.

### Rho Dyadic Cascade

The closure equation $\Xi = R$ uses trajectory values directly, while the rho
cascade uses the symbolic $\rho(b)$ without explicit trajectory values.  The
bridge is the identity $x_0 = \rho(b)/D$: given the cyclic numerator and the
torus address $\theta(b)$, the cascade's statement about $\rho$ geometry
translates into a statement about which $x_0$ values (hence which $\Xi$ targets)
are reachable by structured word families.

### Analytic Residue Bridge

The closure equation $\Xi = R$ is a real-analytic statement (Archimedean side).
The complementary finite-arithmetic statement is $D \mid \rho(b)$ (non-Archimedean
side).  The torus construction here sits on the Archimedean side; the analytic
residue bridge in `analytic-residue-bridge.md` sits on the finite side.  A
complete cycle obstruction would need both sides.  The torus equation provides
a new Archimedean constraint that does not require computing $\rho \bmod D$.

### Torus Directions

The existing `torus-directions.md` sets up the embedding and identifies
visualization targets.  This note provides the main analytic content missing
from that document: the exact equation that governs cycle closure on the torus
and its quantitative consequences.  The empirical first artifact from
`torus-directions.md` (plotting torus paths for near-return witnesses) should
now also include a comparison of $\Xi$ vs $R$ for each plotted trajectory.

## Concrete Experiments

### Experiment 1: $\Xi$ vs $R$ on saved terminals

For each row and saved forward terminal in `working_data/`:

```python
# for each saved (n, u, N_sequence) terminal
Xi = sum(math.log2(1 + 1 / (3 * Nj)) for Nj in odd_step_values)
R  = math.log2(1 + D / 3**u)          # D = 2**n - 3**u
gap = Xi - R
```

Report $\Xi$, $R$, and $\Xi - R$ alongside the existing AB floor and Q bits.
Expected finding: near-return winners have $\Xi - R \approx 0$ by construction
(the endpoint return forces approximate closure), but the distribution of
$\Xi/R$ (the fractional closure ratio) across the trajectory may reveal whether
near-closure is uniform throughout the orbit or concentrated at a small descent.

### Experiment 2: Torus address distribution

For row $(317,200)$ and the saved cross-domain survey pool:

- compute $\theta(b) = \{\log_2(\rho(b)/D)\}$ for supplied words, random
  fixed-row words, and high-floor words;
- plot the distribution on $[0,1)$;
- check whether supplied words avoid or cluster near the AB torus address
  $\theta(b_{\text{AB}}) \approx \{-\log_2 D\}$.

### Experiment 3: Peak value squeeze verification

For each near-return trajectory at row $(317,200)$:

- compute $N_{\max}$ over odd steps;
- check whether $N_{\max} \geq 2^n/(3D)$ as the squeeze predicts;
- check the distribution of odd-step values to see whether the correction sum
  is supported by a single large peak (a "spike" contribution) or spread
  across many steps.

A spike-dominated correction sum would mean the trajectory must contain one
very large value that contributes nearly all of $R$ — a structural constraint
not visible from return quality alone.

## Artifacts

Initial standalone tool:

- `tools/probe_torus_closure_metrics.py` computes $\Xi$, $R$, $\Xi/R$, and
  correction-contribution concentration for saved forward-terminal CSVs.

Further Experiments 1--3 can be implemented as additions to:

- `tools/supply_cross_domain_survey.py` (add $\Xi$, $R$, $\theta$ columns);
- a new notebook `notebooks/nb trees/torus_closure_survey.ipynb` for
  visualization.

Related notes:

- `docs/research/torus-directions.md`
- `docs/research/integer-supply-cross-domain-program.md`
- `docs/research/rho-dyadic-affine-cascade.md`
- `docs/research/analytic-residue-bridge.md`
- `docs/research/near-neutral-trajectories.md`

## Log: First $\Xi/R$ Probe (2026-06-06)

Tool:

- `tools/probe_torus_closure_metrics.py`

Report:

- `working_data/torus_closure_forward_317_200_120k_seed20270603.md`

The first pass scored the saved forward terminals from
`working_data/forward_terminals_317_200_120k_seed20270603.csv`.

Important correction: ordinary near-return quality does **not** imply
$\Xi\approx R$.  For these saved row $(317,200)$ candidates, $Q\approx 7.584$
bits, but $\Xi/R$ is essentially zero:

| rank | floor | $Q$ | $\Xi$ | $R$ | $\Xi/R$ |
|---:|---:|---:|---:|---:|---:|
| $1$ | $0.1734$ | $7.584$ | $1.33\cdot10^{-9}$ | $0.00750$ | $1.78\cdot10^{-7}$ |
| $2$ | $0.0654$ | $7.584$ | $4.55\cdot10^{-14}$ | $0.00750$ | $6.07\cdot10^{-12}$ |
| $3$ | $0.0383$ | $7.584$ | $1.29\cdot10^{-9}$ | $0.00750$ | $1.72\cdot10^{-7}$ |

The identity

```math
\Xi - R = \log_2(N_n/N_0)
```

explains the result: these windows return downward by almost exactly the row's
pure multiplicative deficit, while the additive odd-step corrections are tiny
because the trajectory values are large.  They are near-returns, but not
cycle-like torus closures.

This makes $\Xi/R$ a useful classifier.  It separates:

```text
near-return by endpoint closeness
```

from the stronger condition:

```text
near-return with enough additive correction mass to resemble cycle closure.
```

Next torus pass: compute $\Xi/R$ and correction-concentration shares directly
inside the integer-supply and cylinder-bias surveys, then search for supplied
windows with both nontrivial AB floor and non-negligible $\Xi/R$.
