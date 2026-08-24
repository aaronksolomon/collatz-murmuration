# XRS Backward Trace 01

Date: 2026-08-24

Status: authorized `IA13-CDIR-04/BD-0` preregistration; exact stored-panel
reuse; not yet a probe outcome

Governing compute direction:
[`IA13-CDIR-04`](../../compute-directions/IA13-CDIR-04.md), BD-0

## Structural Question

On every completed exact temporal cut, is the normalized backward trace
losslessly described by a fixed small cardinality or by a fixed small union
of canonical affine-lattice runs? The first violating exact displacement or
internal lattice hole closes the declared class.

## Pinned Domain

Read only
`working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv` at
its established SHA-256 identity
`eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9`.
Reconstruct exactly the nine completed cuts from `XRS-aphull-02`:

```math
(n,u,c)\in
\{(5,3,1),(5,3,2),(7,4,1),(7,4,2),(7,4,3),
(8,5,1),(8,5,2),(8,5,3),(8,5,4)\}.
```

For every previously scanned positive target $x$ and every feasible absolute
height $h$, retain both exact traces of `XRS-R20b`:

```math
\begin{aligned}
\operatorname{FwdTrace}_h(x)
&=\{d/2^{n_{\mathrm L}}:d\in\mathcal D_{\mathrm L},\ 2^{n_{\mathrm L}}\mid d\},\\
\operatorname{BackTrace}_h(x)
&=\{-e/3^{u_{\mathrm R}}:e\in\mathcal D_{\mathrm R},\ 3^{u_{\mathrm R}}\mid e\}.
\end{aligned}
```

Verify $|\operatorname{FwdTrace}_h(x)|\le1$ and exact closure equivalence
against the full legal channel.

## Preregistered Lossless Classes

For $S=\operatorname{BackTrace}_h(x)$ test the cardinality caps

```math
|S|\le K,\qquad K\in\{1,2,4,8\}.
```

For $|S|\ge2$, put

```math
g(S):=\gcd\{|s-s_0|:s\in S\},
```

and partition $S$ into its maximal consecutive $g(S)$-runs. For $|S|\le1$,
use one run when nonempty and zero otherwise. Test the exact union caps

```math
r_{\mathrm{AP}}(S)\le K,\qquad K\in\{1,2,4\}.
```

Each run is exactly $(a+g\mathbb Z)\cap[p,q]$; no hull point is silently
accepted. Preserve the lexicographically first violation of each cap and the
first missing internal lattice point whenever $r_{\mathrm{AP}}(S)>1$.

## Outputs And Stops

Output prefix: `working_data/cross-row-structure/XRS-backtrace-01`.
Stream exact channel/target records, first-class failures, cut summaries,
events, and an atomic checkpoint. Refuse overwrites. Use detached session
`xrs_backtrace_01`, a ten-minute wall ceiling, and a heartbeat after every
cut or at least every three seconds.

Complete all nine stored cuts even after a class fails, but do not add a row,
revise a failed class, or infer an asymptotic bound. This is exact finite
supporting evidence, not an empirical/theoretical result or cycle exclusion.
