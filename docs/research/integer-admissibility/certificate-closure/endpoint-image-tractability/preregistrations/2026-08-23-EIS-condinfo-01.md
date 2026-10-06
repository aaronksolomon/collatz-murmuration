# EIS Conditional Information 01

Date: 2026-08-23

Status: completed `IA12-CDIR-02` Phase-01 postprocessing; all reconciliation,
identity, streaming, and output gates passed

Governing compute direction:
[`IA12-CDIR-02`](../../compute-directions/IA12-CDIR-02.md), Phase 01

## Structural Question

On the pinned predecessor population, which dependency block reduces endpoint
uncertainty beyond its own partition complexity, and is that reduction stable
under conditioning order and modulus controls?

This probe reuses existing streams only. It generates no new words,
necklaces, fibers, or polynomial searches.

## Pinned Inputs And Reconciliation

Read only:

| stage | artifact | SHA-256 | records |
|---|---|---|---:|
| atlas | `EIS-atlas-01-necklaces.jsonl` | `3cee0a809e77e61872ffa1ee802b42175db4e9488ad1a024e6b558632bd618a6` | $124462$ |
| frontier | `EIS-frontier-01-frontier.jsonl` | `f7c4e058e3bdede41f01409b78710676b57e1ea84a8e35329616a067e061764c` | $869$ |
| replica population | `EIS-replica-01-population.jsonl` | `2862825b8ceabdf51147896a5d582187a4406068a4cfc512b2e124b16d720e38` | $245$ |
| replica pairs | `EIS-replica-01-pairs.jsonl` | `18b9997f5a874c16e7f6bb0052901fb020edfbe3092c62689073719955db9e5c` | $3622$ |
| anchored roots | `EIS-anchor-01-roots.jsonl` | `7bb09f74f7f0e3947748825c469712a3560d1a007baa27f810827ac4730fdef7` | $5034$ |
| anchored pairs | `EIS-anchor-01-pairs.jsonl` | `81cfe26eda0dc9302832495c569b36e6e1b9ba0354fdb1454ead797c09980983` | $3622$ |
| nearby moduli | `EIS-relax-01-moduli.csv` | `f5cf502ec7d97df749d71bd66fff2ea1f475e5ca40add28454fea8072acd7062` | $35$ data rows |

Require exact cross-stage reconciliation: the $245$ embedded atlas records,
their global-frontier coordinate classes, all $5{,}034$ selected roots, and
all $3{,}622$ replica/anchor pairs must agree by row, word, root, residue,
numerator, reuse class, and orientation.

For every anchored pair independently verify `EIS-R27`:

```math
\begin{aligned}
C_\Delta^\circ
&=C_\Delta-q\operatorname{CarKer}_{n,u}\\
&=\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-},\\
\deg C_\Delta^\circ
&=\operatorname{span}\operatorname{supp}C_\Delta^\circ
=n-2-d.
\end{aligned}
\tag{EIS-CI.1}
```

The jet depth $d$, centered degree/span, and universal
$q\operatorname{CarKer}_{n,u}$ term are one dependency block.

## Exact Population And Outcomes

Orient every pair as $(w^+,w^-)$ using the anchored stream and emit both
endpoint roles. Thus

```math
\Omega:=\{(\text{pair},s):1\le\text{pair}\le3622,\ 
s\in\{+,-\}\},\qquad |\Omega|=7244.
\tag{EIS-CI.2}
```

For each row use exactly the five moduli pinned by `EIS-relax-01`: the
determinant and its four nearby controls. For endpoint role $s$, the outcome
is

```math
R_M(\text{pair},s):=\rho(w^s)\bmod M.
\tag{EIS-CI.3}
```

Analyze each $(n,u,M)$ panel separately with common context
$(s,\text{reuse class})$; this prevents pair-selection route from being
duplicated in competing blocks. Condition all baseline and refined statistics
on this context.
Record determinant/nearby status, offset, and prime/composite status of $D$.
Report $R_M=0$ separately at every conditioning step. A nonzero matched
determinant fiber is not a zero control.

## Preregistered Dependency Blocks

Use these four indivisible blocks:

1. **critical:** ordered endpoint/partner critical types $(\sigma,k,A)$;
2. **cyclic:** LCP/LCS, Hamming support, support runs, difference/common arc,
   and difference period;
3. **jet-carry:** reverse-jet depth, centered support/degree/sign changes,
   signed-pair-carry sign, and wrap magnitude;
4. **core:** the row-typed primitive signed-carry core identifier.

Primary order:

```math
\text{critical}\to\text{cyclic}\to\text{jet-carry}\to\text{core}.
\tag{EIS-CI.4}
```

No member of the jet/centered block may be counted separately. Target
cofactor and $\gcd(M,\rho)$ are excluded as predictors because they are
functions of the outcome.

## Exact Information Statistics

For a partition $\mathcal F$ of a panel of size $N$, retain every complete
conditioning cell and its residue counts. Compute

```math
\operatorname{Col}(R_M\mid\mathcal F)
:=\sum_{C\in\mathcal F}\sum_{r\bmod M}
|C\cap R_M^{-1}(r)|^2,
\tag{EIS-CI.5}
```

and

```math
H(R_M\mid\mathcal F)
=\frac1N\sum_{C\in\mathcal F}
\left(
|C|\log_2|C|
-\sum_r|C\cap R_M^{-1}(r)|
\log_2|C\cap R_M^{-1}(r)|
\right).
\tag{EIS-CI.6}
```

Preserve the exact cell-size and joint-count histograms, so (EIS-CI.6) is
reconstructible rather than only floating point.

## Order And Adversarial Controls

1. Evaluate all $4!=24$ block orders. For every block report its minimum,
   maximum, and mean exact collision reduction and entropy decrement over
   orders.
2. For each block separately, cyclically shift its labels within each
   endpoint-role/reuse-class stratum in stable pair order. This preserves block
   cardinality and marginals while breaking its pairing with $R_M$.
   Compare observed and shifted univariate collision/entropy gains.
3. Verify invariance of every statistic under three fixed affine bijections
   of the residue labels modulo $M$. This is a correctness control; a global
   target-label bijection cannot itself create information.
4. Record cell count, singleton-cell count, and maximum cell size. A
   high-cardinality block whose observed gain equals its shifted gain is
   classified as partition complexity, not selective endpoint structure.

## Stop Conditions

- If every block has nonpositive observed-minus-shifted collision gain on
  determinant and nearby controls, report target-blind redundancy and stop.
- If a block's contribution ranges from zero to dominant across orders,
  report order dependence; do not promote one favorable ordering.
- If `core` identifies outcomes equally after shifting, report identifier
  saturation and do not interpret it as a primitive-core law.
- If a determinant-only effect disappears on every nearby control, retain
  it as determinant-specific finite structure without extrapolation.
- Any reconciliation or (EIS-CI.1) failure terminates the run.

## Streaming And Outputs

Output prefix:
`working_data/endpoint-image-tractability/EIS-condinfo-01`.

The probe refuses overwrites and streams reconciled endpoint records, full
conditioning cells, events, and checkpoints. Progress and disk state update
at most every $250$ pairs or two seconds. Final tables contain primary-order
statistics, all order increments, block summaries, shifted controls, and row
reconciliation.

- session: `eis_condinfo_01`;
- wrapper: `tools/run_eis_conditional_information.zsh`;
- launch:
  `screen -dmS eis_condinfo_01 /bin/zsh tools/run_eis_conditional_information.zsh`.

## Scope Boundary

The outcome is exact only for the pinned $3{,}622$ collision pairs, their
$7{,}244$ oriented endpoints, and the declared $35$ modulus panels. It is a
dependency diagnostic, not an asymptotic entropy bound, zero-fiber model,
empirical result, theoretical result, or cycle exclusion.
