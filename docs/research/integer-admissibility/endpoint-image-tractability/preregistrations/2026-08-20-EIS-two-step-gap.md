# EIS Two-Step-Gap Falsification Pilot

Date: 2026-08-20

Status: completed normally; pinned falsification trigger not met

## Structural Question

Test whether the fixed-modulus positivity in `EIS-R16b` is already
quantitatively too weak on a small growing-modulus panel to support a uniform
two-step Hilbert-gap route to full-$D$ affine mixing.

This pilot does not estimate a full-$D$ zero fiber and does not test
fixed-weight coefficient extraction.

## Exact Statistic

Fix the displayed-row density

```math
p_*:=\frac{137{,}528{,}045{,}312}{217{,}976{,}794{,}617}.
```

For each $M>1$ coprime to $6$, let

```math
W_0(x)=3x+1,
\qquad
W_1(x)=3x+2
\quad\text{on }\mathbb Z/M\mathbb Z,
```

and $A_i=(1-p_*)I+p_*W_i$. Restrict to vectors fixed by $W_0$ and orthogonal
to constants. On that subspace $A_0f=f$, so every unit vector gives

```math
\gamma_2(M,p_*)
\le1-\|A_1f\|_2.
```

Collapse $f$ to the $W_0$-orbit quotient. If $D_0$ is the diagonal orbit-size
matrix and $L_1$ is the quotient Laplacian obtained from the directed edges
$x\mapsto W_1x$, let $\lambda_*(M)$ be the smallest positive eigenvalue of

```math
D_0^{-1/2}L_1D_0^{-1/2}.
```

The primary recorded witness bound is

```math
\Gamma(M)
:=1-\sqrt{1-p_*(1-p_*)\lambda_*(M)},
\qquad
\gamma_2(M,p_*)\le\Gamma(M).
```

The implementation records the returned eigenvector's direct Rayleigh
quotient and residual. The direct quotient, rather than the nominal ordered
eigenvalue alone, defines the reported $\Gamma(M)$.

## Pinned Panel And Strata

Use two deterministic coprime families:

```math
M=2^k-1,
\quad k\in\{3,5,7,9,11,13\},
```

and

```math
M=2^k+1,
\quad k\in\{2,4,6,8,10,12\}.
```

These give $M$ from $5$ through $8191$. Composite moduli are retained; the
operator theorem requires only $\gcd(M,6)=1$.

There is no word-root or necklace convention in this probe: the objects are
the full residue permutations on $\mathbb Z/M\mathbb Z$.

## Null Model

For seeds $0,1,2,3$, conjugate $W_1$ by an independently generated uniform
random relabeling of the $M$ residues. This preserves the exact cycle type of
$W_1$ while removing its arithmetic alignment with the $W_0$ orbit
partition. Record every null witness bound and the per-modulus null median.

The pseudorandom generator is NumPy `PCG64`, seeded separately by
`10_000M+s` for null seed $s$.

## Competing Predictions And Falsification Trigger

- **Uniform-gap-compatible pilot:** the arithmetic witness does not force a
  gap below $10^{-3}$ anywhere on the panel and shows no terminal collapse in
  both strata.
- **Decay signal:** $Gamma(M)$ decreases materially with $M$.
- **Pinned falsification trigger:** at least one modulus with $M\ge1024$ has
  $\Gamma(M)<10^{-3}$.

The trigger falsifies only a comfortably uniform two-step Hilbert-gap route
on this finite panel. It does not prove asymptotic decay, exclude stronger
norms, or refute fixed-weight cancellation.

Also report whether the terminal value in each stratum is at most one eighth
of its initial value. This is a descriptive trend flag, not a second
falsification criterion.

## Correctness And Stop Rules

For each actual and null permutation:

1. verify it is a permutation of all $M$ residues;
2. verify the $W_0$ orbit partition covers each residue exactly once;
3. verify quotient symmetry and zero row sums before normalization;
4. verify the constant normalized vector has residual below $10^{-10}$;
5. require the selected vector to be mean-zero to within $10^{-9}$ and its
   eigen-residual to be at most $10^{-8}$; and
6. require $0\le\Gamma(M)<1$.

Any failed check stops the run after writing a failed checkpoint and event.
The run also stops rather than forming a dense quotient matrix if the number
of $W_0$ orbits exceeds $4096$.

## Outputs And Launch

Output prefix:
`working_data/endpoint-image-tractability/EIS-gap-01`.

The probe streams and flushes:

- `EIS-gap-01-rows.csv` after every actual modulus;
- `EIS-gap-01-nulls.csv` after every null replicate;
- `EIS-gap-01-events.jsonl` at start, before and after each solve, on failure,
  and on completion;
- `EIS-gap-01-checkpoint.json` before each solve and after every accepted
  record; and
- `EIS-gap-01-summary.md` on normal completion.

Pinned launch metadata:

- session: `eis_gap_01`;
- wrapper: `tools/run_eis_two_step_gap.zsh`;
- log: `working_data/endpoint-image-tractability/EIS-gap-01.log`;
- command:
  `screen -dmS eis_gap_01 /bin/zsh tools/run_eis_two_step_gap.zsh`.

The probe refuses to overwrite any output or log. It prints progress for
every solve and a heartbeat during any solve lasting more than two seconds.

## Completion Record

The detached session completed normally on 2026-08-20 with all $12$ moduli
and $48$ null conjugates accepted. The pinned trigger count was zero. The
factual compute return is
[`2026-08-20-EIS-gap-compute.md`](../compute-returns/2026-08-20-EIS-gap-compute.md),
and the operational manifest is
`working_data/endpoint-image-tractability/EIS-gap-01-summary.md`.
