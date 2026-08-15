# AOP D04 Fast-Fail Sequence 02 Compute Return

Date: 2026-08-14

The radius is literally the number $R$ of optimizer-prefix symbols. The
unrestricted minimum-modulus word $\mathsf B\mathsf A^{R-1}$ has
$M_{\min}=12\cdot4^R$ but fails the coefficient-ballot condition at radius
two; it therefore does not constrain the tested language. The balanced
root-valid word has

```math
M_R^{\mathrm{bal}}=6\cdot4^R2^{\lceil\rho R\rceil}.
```

For the six rows, the balanced-persistence, unrestricted first-miss, and
ballot-exclusion radii are respectively

```math
(25,27,28,29,29,29),\qquad
(34,36,38,38,39,39),\qquad
(34,36,38,38,38,38).
```

Thus there is no off-by-one or counting contradiction; the exclusion exceeds
balanced persistence by $(9,9,10,9,9,9)$ radii, and the last two rows can miss
before the unrestricted threshold because its minimizing word is inadmissible.

On all `34,813` frozen first-hit records in `205` fixed-$K$ groups, the first
coordinatewise least-lift reversal is

```math
(K,D_K)=(3,5),\qquad
(\max d,\#\{d_j>0\},\Delta_K^{\mathrm{mech}},\operatorname{Lift}_K)
:(0,0,0,4)\mapsto(1,1,4/27,2).
```

The same pair reverses each metric separately. Domain boundary: the frozen
bounded-delay shell only.

Exact root-minimum replay of the six optimizer full-return rows examined
`5,212,387` source states beyond radius one, pruned zero ballot-valid
cylinders, and reproduced exclusion radii

```math
(34,36,38,38,38,38).
```

For $B^{(1)}$, the smallest interval excluded at radius $38$ with peak
frontier `1,841,565`; rows two through five each reached `5,000,001` states
at radius $26$. The sixth row was stopped during radius $24$ after those
repeated caps. For the smallest interval,

```math
B^{(2)}:\ 5{,}000{,}001\text{ states at }R=21,
\qquad
B^{(3)}:\ 5{,}000{,}001\text{ states at }R=19.
```

All sharp-profile runs used exact coefficient-ballot order, CRT cylinders,
root-minimum checks, the verified lower basin, and the depth-adjusted ceiling

```math
\frac{(319u+344)/1215-S/12}{2^{\varepsilon_{n,u}}-1}.
```

Artifacts:
`working_data/actual-orbit-packing/d04-fastfail-02/{radius.csv,events.jsonl}`
and `working_data/actual-orbit-packing/d04-depth-03/{radius.csv,events.jsonl,verification.json}`.
SHA-256 values are recorded in `verification.json`. Scope: exact finite
necessary-condition outcomes only; capped or interrupted branches are not
exclusions, and no row-uniform conclusion is made.
