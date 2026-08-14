# AOP D04 Fail-First Audit Compute Return

Date: 2026-08-14

For the six declared root-window rows, exact directed arithmetic reproduced
the stored $u\varepsilon$, integral return ceilings, and literal-word-length
exclusion radii. The first radii beyond interval-length persistence were

```math
\begin{array}{c|c|c}
u& R_{\mathrm{bal}}&R_{\mathrm{unrestricted}}\\ \hline
72{,}057{,}431{,}991&25&34\\
137{,}528{,}045{,}312&27&36\\
890{,}638{,}885{,}193&28&38\\
1{,}643{,}749{,}725{,}074&29&38\\
2{,}396{,}860{,}564{,}955&29&39\\
3{,}149{,}971{,}404{,}836&29&39
\end{array}
```

against reported proper-ballot exclusions $34,36,38,38,38,38$. There is no
counting or radius-convention error: the unrestricted minimizer
$\mathsf B\mathsf A^{R-1}$ fails the coefficient-ballot predicate at radius
$2$ and was intentionally absent from the enumerated language.

Exact profile enumeration verified

```math
E_X(B^\star)-E_X(B)\ge S(B)\delta_X
```

for all $18$ profiles at $(u,z,X)=(8,5,174)$ and all $49$ profiles at
$(11,7,174)$, with equality for
$B^{(S)}=(z,b-S,S,0,\ldots)$ only in its valid band
$0\le S\le\lfloor b/2\rfloor$.

Artifacts: `working_data/actual-orbit-packing/d04-fail-verify-01/verification.json`,
append-only `verification.jsonl`, and `verification.log`. Scope: exact finite arithmetic audit only; no
extrapolation beyond the declared rows or small profile domains.
