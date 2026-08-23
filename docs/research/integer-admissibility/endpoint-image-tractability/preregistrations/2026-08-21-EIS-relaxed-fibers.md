# EIS Relaxed-Modulus Fiber Probe

Date: 2026-08-21

Status: completed normally; determinant/nonzero and control/all-target flags
fired on every applicable modulus; control/zero flag did not fire

## Structural Question

Determine whether list size three is already present in generalized
first-critical residue fibers when the distinguished target $0$ and the exact
determinant modulus are separated.  For an odd modulus $M$, define

```math
H_{M,r}^{\mathrm{crit}}(\vartheta)
:=
\#\left\{
w\in\{0,1\}_{n,u}:
\operatorname{ctype}_M(w)=\vartheta,
\ \rho(w)\equiv r\pmod M
\right\}.
```

The probe measures every residue $r$, while separately retaining $r=0$.

## Pinned Rows And Moduli

Use the seven exact rows from `EIS-crit-01`:

```math
(n,u)\in
\{(17,10),(18,11),(19,11),(21,13),(22,13),(23,13),(23,14)\}.
```

For each row put $D=2^n-3^u$.  The five moduli are $D$ and the two nearest
smaller and two nearest larger integers $M$ satisfying all of:

```math
M\equiv1,5\pmod6,
\qquad
\operatorname{bitlen}(M)=\operatorname{bitlen}(D),
\qquad
M>2^{z+2},
\qquad
M^2>2^{2n-z+2}.
```

The exact offsets $M-D$ are:

| $(n,u)$ | control offsets plus determinant |
|---:|---:|
| $(17,10)$ | $-6,-4,0,2,6$ |
| $(18,11)$ | $-6,-2,0,4,6$ |
| $(19,11)$ | $-6,-4,0,2,6$ |
| $(21,13)$ | $-6,-4,0,2,6$ |
| $(22,13)$ | $-6,-2,0,4,6$ |
| $(23,13)$ | $-6,-4,0,2,6$ |
| $(23,14)$ | $-6,-4,0,2,6$ |

Thus all five moduli in a row have the same exact critical threshold

```math
h_M=n+u-(\operatorname{bitlen}(M)-1),
```

and satisfy the analogues of the `EIS-R22b` and `EIS-R23a` size hypotheses.
The census performs $5\sum\binom nu=13{,}945{,}100$ exact modulus-word
evaluations.

## Statistics And Falsification Gates

For every $(n,u,M)$ record:

```math
\max_{\vartheta,r}H_{M,r}^{\mathrm{crit}}(\vartheta),
\qquad
\#\{(\vartheta,r):H_{M,r}^{\mathrm{crit}}(\vartheta)\ge j\}
\quad(j=2,3),
```

the exact third falling-factorial moment, every triple fiber with three
explicit rooted-word witnesses, and the corresponding statistics at $r=0$.

The ordered falsification flags are:

1. **determinant/nonzero:** $M=D$, $r\ne0$, and
   $H_{D,r}^{\mathrm{crit}}(\vartheta)\ge3$; this refutes any generalized
   list-two statement using the determinant but not the distinguished target;
2. **control/zero:** $M\ne D$, $r=0$, and
   $H_{M,0}^{\mathrm{crit}}(\vartheta)\ge3$; this refutes a zero-target
   statement using only the recursive language and modulus-scale hypotheses;
3. **control/all-target:** $M\ne D$ and some residue fiber has size at least
   three; this tests whether three-point fibers are generic under a local
   modulus perturbation.

These are falsification boundaries for proposed proof inputs, not claims
about the determinant-zero fiber beyond the measured rows.

## Correctness And Streaming

Require exact word coverage, exact recovery of every witness from its
combination rank, agreement of the recovered numerator/type/residue, critical
depth in $\{h_M,h_M+1\}$, and type count at most $z+1$.  The actual
determinant zero counts must agree with `EIS-crit-01`.

Output prefix:
`working_data/endpoint-image-tractability/EIS-relax-01`.

The probe refuses to overwrite outputs and streams:

- `EIS-relax-01-zero.csv` for every zero-target word;
- `EIS-relax-01-triples.csv` after every completed modulus;
- `EIS-relax-01-moduli.csv` after every completed modulus;
- `EIS-relax-01-events.jsonl` and an atomic
  `EIS-relax-01-checkpoint.json` at least every 10,000 evaluations; and
- `EIS-relax-01-summary.md` on completion or handled interruption.

Each first multiplicity-three crossing is written immediately to the event
stream.  A stopped run therefore retains accepted triggers and current
counters even if its active modulus is incomplete.

- session: `eis_relax_01`;
- wrapper: `tools/run_eis_relaxed_fibers.zsh`;
- log: `working_data/endpoint-image-tractability/EIS-relax-01.log`;
- launch command:
  `screen -dmS eis_relax_01 /bin/zsh tools/run_eis_relaxed_fibers.zsh`.

## Scope Boundary

The panel is exact and finite.  General-residue triples do not contradict
the target-zero list-two conjecture.  Control-modulus behavior does not imply
the same behavior at $D$.  No probe outcome is promoted automatically to a
theoretical or empirical result.

## Completion Record

The detached session completed normally on 2026-08-21.  The factual return is
[`2026-08-21-EIS-relaxed-fibers.md`](../compute-returns/2026-08-21-EIS-relaxed-fibers.md),
and the operational manifest is
`working_data/endpoint-image-tractability/EIS-relax-01-summary.md`.
