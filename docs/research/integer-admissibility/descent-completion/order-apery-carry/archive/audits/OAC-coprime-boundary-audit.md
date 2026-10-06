# OAC Coprime-Boundary Return Audit

Date: 2026-08-15

Status: Group A verification complete; `CP-1`--`CP-5` proved after scope and
symbol reconciliation; promoted as `OAC-R17`, `OAC-R18`, and `GES-R6a`

## Source And Boundary

The audited source is the byte-exact snapshot
[coprime-row-position-20260815.txt](./snapshots/coprime-row-position-20260815.txt),
SHA-256
`dc72a850e4a10e660b6b84fbc88e110013aeca660e58682ecaeab8c4202671b3`.
The temporary claim keys come from the
[2026-08-15 intake map](../theory-return-intake-2026-08-15.md).

This audit verifies only `CP-1`--`CP-5`. The survivor synthesis `CP-6` and
strategic/probe proposals `CP-7` remain work-ledger material. No computation
was launched and no strategy document was changed.

## Claim Disposition

| Claim | Disposition | Promotion |
|---|---|---|
| `CP-1` | Proved. The normalized column expansion gives the strict $3^u/48$ contribution for every occupied temporal phase on every positive coprime row. | `OAC-R17.1`--`OAC-R17.2` |
| `CP-2` | Proved. The support floor removes no-wrap rungs on every closest positive coprime cycle-facing row. The displayed record-row integer was reproduced with a wide nonintegral margin. | `OAC-R17.3`--`OAC-R17.5` |
| `CP-3` | Proved as an equivalence for a supplied comparable decoded rung pair. It does not prove MCC or existence of a lower comparable rung. | `OAC-R18.1`--`OAC-R18.4` |
| `CP-4` | Proved. Distinct length-$n$ parity words for roots separated by $4m$ have exact common-prefix length $2+\nu_2(m)$; ballot order fixes the first differing bits. | `OAC-R18.5`--`OAC-R18.6` |
| `CP-5` | Proved as a modular corollary of `GES-R6.1`. Multiplication by $4\cdot2^{-n}$ permutes $\mathbb Z/D\mathbb Z$. | `GES-R6a` |

## Symbol And Coordinate Reconciliation

| Received notation | Canonical disposition |
|---|---|
| $\Lambda=2^n/3^u$ | $\Lambda_{n,u}$ |
| $\Delta=\Lambda-1$ | No persistent glyph; write $\Lambda_{n,u}-1$ as required by the canonical glossary. |
| $\sigma(L)$ | Retained canonical temporal support size. |
| $S_+(I(L))$ | Retained canonical normalized OAC mass. |
| $p_t(L)=t+U_t-L_t$ for one positions | Use canonical physical odd position $j_t(L)$. |
| $K_w(N)$ for prefix one count | Use theorem-local descriptive operator $\operatorname{ones}_{<N}(w)$. |
| $\operatorname{lcp}$ | Theorem-local operator, explicitly defined as common physical parity-prefix length. |
| $\operatorname{Lift}_u(w)$ | Not retained. `GES-R6a` displays the least-residue expression directly, avoiding collision with AOP first-hit lift notation. |
| $e$ | Retained theorem-local first-crossing defect inside the established OAC/GES scope; it is not prime-power depth in this block. |

No new persistent symbol is introduced, so the canonical glossary requires no
change. The audit uses temporal phase $t$, physical position $j_t$, decoded
rung $j$, and theorem-local rung drop $m$ with their canonical types.

## Verification Of `CP-1` And `CP-2`

For a positive coprime row, `OAC-R3.3` gives

```math
S_+(I(L))
=
\frac14\sum_{t:L_t>0}
2^{t+U_t}3^{u-1-t}(1-2^{-L_t}).
```

If $L_t>0$, then $1-2^{-L_t}\ge1/2$. Since
$n/u>\lambda_3$,

```math
t+U_t
=\left\lfloor\frac{tn}{u}\right\rfloor
>t\lambda_3-1,
```

so $2^{t+U_t}>3^t/2$. Each occupied phase therefore contributes strictly
more than

```math
\frac14\cdot\frac{3^t}{2}\cdot3^{u-1-t}\cdot\frac12
=\frac{3^u}{48}.
```

Summation proves `OAC-R17.1`. On decoded rung $j$, `OAC-R2.1` gives

```math
S_+(I_j)=G+jD<(j+1)D
=(j+1)3^u(\Lambda_{n,u}-1),
```

which proves `OAC-R17.2`. The imported cycle-facing support floor
$\sigma(L)\ge1867$ gives `OAC-R17.3`.

On a closest positive row, $n=\lceil u\lambda_3\rceil$ and irrationality of
$\lambda_3$ gives $0<\varepsilon_{n,u}<1$, hence
$0<\Lambda_{n,u}-1<1$. Therefore the rung is at least $38$. Since
`OAC-R4.3` restricts every cycle-facing decoded no-wrap coprime profile to
rung zero or one, the profile is exposed. This proves `OAC-R17.4`.

For the `CCA-R11.1` row, 120-digit evaluation gives

```text
Lambda - 1 = 8.98654870862196260689775595428415891910343313326...e-13
1867 / (48(Lambda - 1))
           = 43282281768545.3725281344837321920735983211338739...
```

so `OAC-R17.5` follows. The distance from the next integer exceeds $0.37$;
the displayed floor is insensitive to the omitted digits.

## Verification Of `CP-3` And `CP-4`

Let decoded coprime rungs $j-m<j$ exist. The coprime loss ladder
`SDP-R18g.10` gives

```math
x_j=X_\star(n,u)-4j,
\qquad
x_{j-m}=x_j+4m.
```

The order-ideal column encoding gives

```math
I(L_{j-m})\subsetneq I(L_j)
\iff
L_{j-m,t}\le L_{j,t}\quad(0\le t<u).
```

Using $j_t(L)=t+U_t-L_t$, this is equivalent to
$j_t(L_{j-m})\ge j_t(L_j)$ for every temporal odd phase. For two words of
equal length and weight, coordinatewise delay of every one position is
equivalent to

```math
\operatorname{ones}_{<N}(w_{j-m})
\le
\operatorname{ones}_{<N}(w_j)
\quad(0\le N\le n).
```

Together with `OAC-R2.3`, this proves the neutral-filter/ballot equivalence in
`OAC-R18.1`--`OAC-R18.4`. It classifies a supplied descent pair and does not
prove that any such pair exists.

Put $r:=\nu_2(4m)=2+\nu_2(m)$. While two roots follow the same first $k$
physical branches, their state difference is

```math
T^k(x_j+4m)-T^k(x_j)
=\frac{3^{s_k}}{2^k}\,4m,
```

where $s_k$ is their common number of odd branches. Its dyadic valuation is
$r-k$. Hence the states have the same parity for $k<r$ and opposite parity
at $k=r$. The
[finite parity-cylinder theorem](../wall-unification/closure-gap-results.md)
shows that distinct length-$n$ words force $r<n$. Thus their exact
common-prefix length is $r$. At the first
difference, the ballot inequality and equality of all earlier prefix counts
force parent bit $1$ and child bit $0$. This proves `OAC-R18.5`--`OAC-R18.6`.

## Verification Of `CP-5`

In the `GES-R6` scope,

```math
\rho(M)=Dx^\dagger+4e,
\qquad
0\le e<D.
```

Since $\gcd(D,6)=1$ and $3^u\equiv2^n\pmod D$,

```math
\left[3^{-u}\rho(M)\right]_D
=\left[4e3^{-u}\right]_D
=\left[4e2^{-n}\right]_D.
```

The multiplier $4\cdot2^{-n}$ is a unit modulo $D$, so this map permutes the
complete residue group. An Archimedean upper bound on $e$ alone therefore
does not imply a least-residue upper bound after this conversion; additional
legal-subset structure would be required. This proves `GES-R6a` with no new
persistent lift notation.

## Promotion Boundary

- `OAC-R17` is a quantitative all-rung theorem and its closest-row exposed
  corollary.
- `OAC-R18` is an exact equivalence and two-adic signature for comparable
  decoded rungs; MCC remains open.
- `GES-R6a` is an exact modular image theorem; it does not assert that legal
  defects realize every residue.
- `CP-6` and `CP-7` remain unpromoted synthesis and proposals.
