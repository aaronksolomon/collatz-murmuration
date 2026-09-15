# EIS Adversarial Interval Sample Preregistration

Date: 2026-08-17

Status: authorized sampled probe; no theorem, empirical result, or cycle claim

Governing direction:
[`IA Direction 11`](../../directions/ia-directions-11.md#8-computation-gate-and-decision-rules)

## Question

The completed exact panel found only two flat-$D$ collision pairs through
$u+z\le23$, both on $(u,z)=(13,8)$ and both minimal two-component signed
circuits. Small rows may be exceptional. This probe asks whether exact
uniform controls and an explicitly biased high-row search find additional
low-support `EIS-R2` circuits, or large proper-divisor synchronization of
endpoint differences, on a fixed multiscale row panel.

This is not another exhaustive endpoint census. It samples ordered legal
profile pairs and their meet--join intervals directly.

## Fixed Row Panel

Use the odd size bands

```math
n\in\{31,47,63,95,127,191,255,383,511,767,1023,1535,2047,
4095,9999,19999\}.
```

At each band retain the distinct valid rows selected by these deterministic
rules:

1. **diagonal:** the valid row nearest $u=(n+1)/2$;
2. **middle:** the valid row nearest $u=3n/5$;
3. **critical:** the valid row nearest and below $u=n/\log_2 3$.

Here validity means

```math
0<z=n-u<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1.
```

Ties in the nearest-row search test the lower $u$ first. Duplicate rows
within a band are removed. The realized rows and exact $D$ values are written
to the metadata/checkpoint before the first sample.

## Exact Uniform Control

For a fixed coprime row, draw a labeled weak composition of $z$ into $u$
parts exactly uniformly by stars and bars. Apply the unique coprime
maximum-walk root and decode its legal bridge. Every legal profile has
exactly $u$ weak-composition preimages, so this is an exact uniform draw from
$\mathcal J_{u,z}$.

Draw two profiles independently. Their coordinatewise meet $K$ and join $U$
give the exact profile-pair weighting in `EIS-R2`. Retain:

- $500$ uniform ordered pairs per row for $n<4000$;
- $2$ uniform ordered pairs per stress row for $n\ge4000$.

Every uniform pair receives the exact compressed connected-component
decomposition of $U\setminus K$ and an exact signed-circuit check through
support two among the smallest $128$ components by
$(|C|,\operatorname{span}(C),\min C)$.

## Adversarial Discovery Chain

Seed each row from its best uniform pair under

```math
\left(
\mathbf 1_{E_D(I)=E_D(J)},
\operatorname{bitlength}\gcd(D,E_D(I)-E_D(J))
\right).
```

At every proposal choose one side and one nonterminal bridge phase uniformly,
then choose uniformly among the other heights preserving both adjacent legal
step inequalities. Accept a nondecreasing score; independently accept a
worse legal proposal with probability $0.02$. Every $10{,}000$ proposals,
replace one side by a fresh exact uniform profile with probability $1/2$.

Run:

- $100{,}000$ proposals per row for $n<4000$;
- $20{,}000$ proposals per stress row for $n\ge4000$.

The endpoint is updated exactly after a single-phase mutation. No floating
residue distance and no factorization of $D$ is used. A proper gcd is
supporting synchronization data; only gcd $D$ is a full endpoint collision.

Every new row-best interval receives an exact circuit check through support
four. The live chain receives an exact check through support three every
$1{,}000$ proposals below the stress cutoff and every $5{,}000$ proposals at
or above it. Every row-final interval receives a check through support four.
All checks use at most the fixed $128$ smallest components; truncation is
recorded and cannot support an absence claim about larger components.

## Component Arithmetic

For $K\subseteq U$, each residue column of $U\setminus K$ is a half-open
height interval. Vertical $+u$ edges connect a nonempty column internally,
and neighboring phase columns are joined exactly when their height intervals
overlap after the $+z$ carry. This gives the connected components without
materializing every gap cell.

For inverse Knight unit $\alpha$ and $q=\alpha^u=2^{-1}\pmod D$, a column
at residue $r$ with levels $a\le \ell<b$ has exact weight

```math
(\alpha-1)\alpha^r\,2(q^a-q^b)\pmod D.
```

Every retained analysis must reverify that the signed sum of its component
weights equals $E_D(I)-E_D(J)$. Failure is an implementation error and stops
the run.

## Null, Competing Structure, And Retention

The independent-uniform calibration gives pair-collision probability $1/D$
only as a null reference. The adversarial chain is a discovery process and
never estimates row frequency.

The competing finite outcomes are:

1. no sampled full-$D$ circuit and no row-stable proper-divisor concentration;
2. repeated low-support circuits across multiple size bands or row families;
3. only isolated row-specific circuits, retaining the present exceptional-row
   interpretation; or
4. stable large proper-divisor coverage without full-$D$ equality, supporting
   the CRT synchronization interface rather than a flat collision law.

Retain every uniform analysis, every scheduled adversarial analysis, every
new row best, and every distinct circuit or endpoint-collision witness. Report
rowwise proposal, acceptance, analysis, truncation, circuit, and gcd counters.
No absence claim extends beyond the fixed rows, budgets, retained component
cap, or checked support.

## Launch Record

- first launch: `eis_adv_01`; stopped before sampling when Python's default
  integer-string limit rejected high-row determinant metadata
- corrected session: `eis_adv_02`; the probe explicitly permits exact
  high-row integer serialization
- wrapper: `tools/run_eis_adv_intervals.zsh`
- output prefix:
  `working_data/endpoint-image-tractability/EIS-adv-02`
- log: `working_data/endpoint-image-tractability/EIS-adv-02.log`
- status: `screen -ls | rg eis_adv_02`
