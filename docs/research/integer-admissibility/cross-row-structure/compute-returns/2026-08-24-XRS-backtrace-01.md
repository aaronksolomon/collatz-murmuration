# XRS Backward Trace 01 — Compute Return

Date: 2026-08-24

Status: completed exact finite probe outcome; supporting evidence only

Governing preregistration:
[`XRS Backward Trace 01`](../preregistrations/2026-08-24-XRS-backtrace-01.md)

## Computation

For every stored tuple $(n,u,c,h,x)$, compute

```math
\begin{aligned}
F_h(x)&:=\operatorname{FwdTrace}_h(x),\\
B_h(x)&:=\operatorname{BackTrace}_h(x),\\
g(B)&:=\gcd\{|b-b_0|:b\in B\},\\
r_{\mathrm{AP}}(B)&:=
\#\{\text{maximal consecutive }g(B)\text{-runs in }B\}.
\end{aligned}
```

The exact finite domain was

```math
(n,u,c)\in
\{(5,3,1),(5,3,2),(7,4,1),(7,4,2),(7,4,3),
(8,5,1),(8,5,2),(8,5,3),(8,5,4)\}.
```

## Exact Statistics

| Quantity | Value |
|---|---:|
| completed cuts | $9$ |
| height/target records | $73$ |
| empty backward traces | $56$ |
| singleton backward traces | $17$ |
| traces of cardinality $>1$ | $0$ |
| maximum $|B_h(x)|$ | $1$ |
| maximum $r_{\mathrm{AP}}(B_h(x))$ | $1$ |
| failed cardinality caps $K\in\{1,2,4,8\}$ | $0$ |
| failed run caps $K\in\{1,2,4\}$ | $0$ |
| exact trace intersections | $0$ |

Every record satisfied $|F_h(x)|\le1$ and

```math
0\in\operatorname{AttDef}_B(h_0,h_2;x)
\iff F_h(x)\cap B_h(x)\ne\varnothing.
```

## Selected Exact Cases

```math
\begin{array}{c|c|c|c|c}
(n,u)&c&h&x&B_h(x)\\\hline
(5,3)&2&0&4&\{1\}\\
(7,4)&3&1&2&\{3\}\\
(8,5)&3&0&20&\{15\}\\
(8,5)&3&1&23&\{58\}\\
(8,5)&4&2&22&\{95\}
\end{array}
```

In the $(8,5,3,1,23)$ record,
$F_h(23)=\{57\}$ and $B_h(23)=\{58\}$.

## Artifacts And Scope

Operational manifest:
`working_data/cross-row-structure/XRS-backtrace-01-summary.md`.
Exact traces, empty first-failure stream, cut totals, events, checkpoint, and
log use the prefix `working_data/cross-row-structure/XRS-backtrace-01`.

The outcome is exhaustive only for the displayed $73$ stored records. It is
not a theorem that backward traces are singleton on another row, cut, height,
or target, and it is not a cycle-exclusion result.
