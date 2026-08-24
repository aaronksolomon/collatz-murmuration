# EIS Full-$D$ Small Balls 01 — Compute Return

Date: 2026-08-24

Status: completed sampled RT-1 discovery probe; supporting evidence only;
held-out panel not opened

Preregistration:
[`EIS Full-D Small Balls 01`](../preregistrations/2026-08-24-EIS-smallball-01.md)

Operational manifest:
`working_data/endpoint-image-tractability/EIS-smallball-01-summary.md`

## Compact Compute Statement

The run drew $4000$ independent exact-uniform legal profiles on each of the
six preregistered discovery rows,

```math
(n,u)=(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),
\tag{EIS-SB-C.1}
```

and evaluated all $6600000$ rooted rotations against the distinguished label
$a_0=0$ and $31$ deterministic translated controls per row. All $24000$
packed canonical profiles were distinct within their rows.

For $D=2^n-3^u$, canonical residue $r_0(L)$, its $n$ rooted rotations
$r_j(L)$, and circular distance $d_D$, the retained counts were

```math
\begin{aligned}
C^{\rm can}_{a,R}&:=\#\{L:d_D(r_0(L),a)\le R\},\\
C^{\rm root}_{a,R}&:=\sum_L\#\{j:d_D(r_j(L),a)\le R\},\\
C^{\rm any}_{a,R}&:=\#\{L:\min_j d_D(r_j(L),a)\le R\}.
\end{aligned}
\tag{EIS-SB-C.2}
```

Every control median below is over $a_1,\ldots,a_{31}$. For any one retained
metric $X$, the reported two-sided deviation rank is

```math
\widetilde X:=\operatorname{med}_{1\le i\le31}X_i,
\qquad
p_{\rm MC}:=
\frac{1+\#\{1\le i\le31:|X_i-\widetilde X|\ge|X_0-\widetilde X|\}}{32}.
```

It is not an independence model for the roots.

For the profile-union statistic $C^{\rm any}_{a,R}$, label $0$ was the unique
low-rank label and had $p_{\rm MC}=1/32$ on all six rows at both fixed radii
$R_8=\lfloor D/2^8\rfloor$ and $R_{12}=\lfloor D/2^{12}\rfloor$. The exact
zero/control-median ratios were

```math
\begin{array}{c|rrrrrr}
(n,u)&(65,41)&(149,94)&(233,147)&(317,200)&(401,253)&(485,306)\\
\hline
C^{\rm any}_{0,R_8}/\operatorname{med}C^{\rm any}_{a_i,R_8}
&0.6634&0.7370&0.7852&0.8482&0.8973&0.9239\\
C^{\rm any}_{0,R_{12}}/\operatorname{med}C^{\rm any}_{a_i,R_{12}}
&0.5669&0.6170&0.6362&0.5662&0.6299&0.6544.
\end{array}
\tag{EIS-SB-C.3}
```

No resolvable cell on any preregistered panel attained the required directed
factor-$2$ effect. Hence the discovery trigger was false, termination was
`discovery_target_indistinguishable`, and the two held-out rows were not
sampled. This termination label denotes failure of the exact trigger; it
does not erase the rank pattern in (EIS-SB-C.3).

## Rooted Mass Versus Profile Union

The fixed-radius rooted totals and profile-union counts were:

| $(n,u)$ | $C^{\rm root}_{0,R_8}$/control median | $C^{\rm any}_{0,R_8}$/control median | $C^{\rm root}_{0,R_{12}}$/control median | $C^{\rm any}_{0,R_{12}}$/control median |
|---:|---:|---:|---:|---:|
| $(65,41)$ | $2048/2044$ | $1078/1625$ | $113/128$ | $72/127$ |
| $(149,94)$ | $4705/4642$ | $2037/2764$ | $279/293$ | $174/282$ |
| $(233,147)$ | $7282/7260$ | $2657/3384$ | $476/450$ | $271/426$ |
| $(317,200)$ | $9946/9921$ | $3123/3682$ | $617/619$ | $325/574$ |
| $(401,253)$ | $12970/12521$ | $3442/3836$ | $781/790$ | $451/716$ |
| $(485,306)$ | $15381/15177$ | $3617/3915$ | $1028/946$ | $549/839$ |

As an audit-derived descriptive quantity, define the conditional hit
multiplicity

```math
M_{a,R}:=
\frac{C^{\rm root}_{a,R}}{C^{\rm any}_{a,R}}
\qquad(C^{\rm any}_{a,R}>0).
\tag{EIS-SB-C.4}
```

At $R_8$, $M_{0,R_8}$ divided by the control median of $M_{a_i,R_8}$ was

```math
(1.516,1.374,1.277,1.183,1.156,1.095),
\tag{EIS-SB-C.5}
```

and at $R_{12}$ it was

```math
(1.546,1.545,1.664,1.764,1.577,1.672).
\tag{EIS-SB-C.6}
```

Equations (EIS-SB-C.4)--(EIS-SB-C.6) were not preregistered inferential
statistics; they are exact ratios derived from the retained preregistered
counts.

## Row-Scaled Panel

For

```math
R_{50}=\left\lfloor D2^{-\lceil n/50\rceil}\right\rfloor,
\tag{EIS-SB-C.7}
```

the rooted-any panel was saturated through $(233,147)$. On the
last three discovery rows, label $0$ was the unique low-rank label with
$p_{\rm MC}=1/32$, but again without a factor-$2$ effect:

```math
\begin{array}{c|rrr}
(n,u)&(317,200)&(401,253)&(485,306)\\
\hline
C^{\rm any}_{0,R_{50}}/\operatorname{med}C^{\rm any}_{a_i,R_{50}}
&3816/3975&2509/3168&1726/2459\\
C^{\rm root}_{0,R_{50}}/\operatorname{med}C^{\rm root}_{a_i,R_{50}}
&19875/19795&6494/6262&4044/3805.
\end{array}
\tag{EIS-SB-C.8}
```

The other $p_{\rm MC}=1/32$ cells were: rooted total at scaled $q=200$ for
$(233,147)$; canonical $R_8$ for $(317,200)$; rooted total at $R_8$ and
canonical scaled $q=100$ for $(401,253)$; and rooted total at scaled $q=50$
for $(401,253)$ and $(485,306)$. None met the directed factor-$2$ gate. Every
canonical and rooted density panel at $t=1,4$ had zero hits for every label
and was formally unresolvable at this sample size.

## Totals, Audit, And Artifacts

- discovery rows completed: $6/6$; held-out rows completed: $0/2$;
- profiles accepted: $24000$; rooted residues evaluated: $6600000$;
- labels: $32$ per row, including zero;
- maximum resident memory: $25788416$ bytes;
- discovery trigger records: none;
- termination: `discovery_target_indistinguishable`.

The post-run audit reconstructed every streamed aggregate, including all
$6912$ canonical, rooted-total, rooted-any, and rooted-square cells. It also
verified every stored word digest and independently evaluated the direct
numerator and all explicit rotations for the first and last profile of every
row.

Principal SHA-256 identities:

- profiles: `c55b5005172fbdd4c5d62622af0e494971532f0deb59faae213ff0cfbc9b9395`;
- labels: `a17090e4893ab19c5765ca9accaf4eb6977511324b35244ac7ff03ee1db952f3`;
- row summaries: `17b77c8f581543c714142dae78dfcc75ad83b1cdfa48547c3a60de407484acdd`;
- witnesses: `b51edc7b9318816e28342d6fef58512963c26309f5f9479fb7181bbe18727d9e`;
- event stream: `360aa5ca73d90ef28b5cc8364c74fb0d3c5c3f106f54ddf8af55fa76d85b6120`;
- detached log: `36b9c2ca214de7b11cf44aeb97c2ee4e364b1cecf2f2efa8cd83f6caa4f2a29b`.

## Scope Boundary

This is a finite sampled comparison on six positive continued-fraction rows.
The $31$ translated labels are deterministic Monte Carlo controls, and roots
within one profile are dependent. The run neither estimates the full legal
population at density scale, proves a zero gap or eventual row transition,
nor licenses extrapolation to the unrun held-out rows. The observed rank and
conditional-multiplicity patterns remain supporting evidence, not a promoted
empirical or theoretical result.
