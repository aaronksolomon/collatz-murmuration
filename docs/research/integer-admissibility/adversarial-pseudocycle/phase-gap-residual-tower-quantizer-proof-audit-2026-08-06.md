# Phase-Gap, Residual-Tower, And Quantizer Proof Audit

Date: 2026-08-06

Status: claim-by-claim audit of three sequential theory returns; verified
claims are promoted as `APS-R15`--`APS-R19`

## Sources

1. [`phase-minimax-tube-theory-return-2026-08-06.txt`](./snapshots/phase-minimax-tube-theory-return-2026-08-06.txt),
   SHA-256
   `1c0a3604c818b6f4b282916aaf060e58c3b4d166fc227e49ac8331db5ff2f184`.
2. [`residual-tower-theory-return-2026-08-06.txt`](./snapshots/residual-tower-theory-return-2026-08-06.txt),
   SHA-256
   `03e96cba95c839a0e1a21375b68ab73b5c1eb4af776f26d8101bae50a1b794c7`.
3. [`quantizer-collision-theory-return-2026-08-06.txt`](./snapshots/quantizer-collision-theory-return-2026-08-06.txt),
   SHA-256
   `ee41f13d0740a2bcd7643930ecee54b324528a31194ec9f7ac975fad636a3415`.

## Claim Disposition

| Received claim | Verdict | Repository action |
|---|---|---|
| Centered torus recurrence and the $1/6$ thin-tube alphabet | Proved after identifying its residual with the parent snap residual | Included in `APS-R16` |
| Universal legal snap--lift gap $mu\ge1/6$ | Open; not proved by the first return | Not promoted |
| Transfer-only gap $mu\ge1/6$ | False, including on a cycle-facing row | Exact counterexample retained in `APS-R16` |
| Snap--lift minimax equals the parent nearest-lattice error | Proved | `APS-R15` |
| Cycle-facing lattice gap $9/59$ | Proved for every nonzero integer transfer class when $1/2<z/u<2/3$ | `APS-R16` |
| Upper-best-row $1/6$ gap | Proved under the stated strict upper-best hypothesis | Named subresult of `APS-R16` |
| Canonical all-height residual tower | Proved | `APS-R17` |
| Minimal exact bridge first hits zero only at its final height | Proved for the lower truncations, importing fixed-row height minimality | Named subresult of `APS-R17` |
| Top parity quantizer and quantizer-collision equivalence | Proved; the parity residual equals the existing `APS-R11` top residual | `APS-R18` |
| ORE below $9/59$ is exact neutral top extraction | Proved as an equivalence conditional on a proposed component union | Consequence recorded with `APS-R18`; ORE existence remains open |
| Binary neutral-mask syndeticity | Proved | `APS-R19` |
| Ordered residual extraction | Open | Work ledger only |
| Atomic quantizer-collision rigidity | Open | Work ledger only |
| Proposed quantizer-mismatch and proper-window probes | Probe designs only | Work ledger only |

## Verification Details

### 1. Snap--lift collapse

Use the `APS-R11` child notation. For a legal inverse top lift
$K^+=K+\mathbf e^J$, write

```math
\mathbf v^-:=\mathbf v(K),
\qquad
\mathbf v^+:=\mathbf v(K^+),
\qquad
\mathbf v^+=2\mathbf v^--\mathbf e^J.
```

Put

```math
\boldsymbol\eta^\pm:=\mathsf A^{-1}\mathbf v^\pm,
\qquad
\mathbf m^\pm:=\operatorname{nint}(\boldsymbol\eta^\pm),
\qquad
\mathbf q^\pm:=\mathsf A\mathbf m^\pm-\mathbf v^\pm.
```

For
$\mathbf c^{\mathrm{col}}=\mathbf e^J+2\mathbf q^-$,

```math
\mathsf A^{-1}\mathbf c^{\mathrm{col}}
=2\mathbf m^--\boldsymbol\eta^+.
```

Every coordinate of $\boldsymbol\eta^+$ has odd denominator dividing $D$;
there is no half-integer tie. Hence

```math
\widehat{\mathbf s}
:=\operatorname{nint}
(\mathsf A^{-1}\mathbf c^{\mathrm{col}})
=2\mathbf m^--\mathbf m^+,
```

```math
\widehat{\mathbf q}
:=\mathsf A\widehat{\mathbf s}-\mathbf c^{\mathrm{col}}
=-\mathbf q^+.
```

The character identity then gives

```math
\operatorname{cent}_D
\operatorname{Char}_{a,t}(\mathbf c^{\mathrm{col}})
=-\mathfrak r_t^{\mathrm{snap}}(K^+),
```

and therefore

```math
\mu(K,J)
=\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf v(K^+),\mathbb Z^u).
```

Thus the collision test in `APS-R11` is exactly parent integer
admissibility, while the compute's secondary residual is the negative parent
snap residual.

### 2. Thin-tube normal form and the $9/59$ gap

For any $\mathbf v\in\mathbb Z^u$, put

```math
\boldsymbol\eta:=\mathsf A^{-1}\mathbf v,
\qquad
\mathbf m:=\operatorname{nint}(\boldsymbol\eta),
\qquad
\boldsymbol\xi:=\mathbf m-\boldsymbol\eta,
\qquad
\mathbf q:=\mathsf A\boldsymbol\xi.
```

If $\lVert\boldsymbol\xi\rVert_\infty<1/6$, integrality gives

```math
a_t=0\Longrightarrow q_t=0,
\qquad
a_t=1\Longrightarrow q_t\in\{-1,0,1\}.
```

On $1/2<z/u<2/3$, the mechanical word has neither `00` nor `111`. If
$q_t=\sigma\ne0$, the tube inequalities force

```math
(a_t,a_{t+1},a_{t+2})=(1,1,0),
\qquad
(q_t,q_{t+1},q_{t+2})=(\sigma,0,0).
```

Writing $y:=|\xi_t|$, the orbit contains magnitudes

```math
y,
\qquad
\frac{9(1-3y)}{32}.
```

Their maximum is minimized at

```math
y=\frac{9(1-3y)}{32}=\frac9{59}.
```

Every nonzero class has some nonzero $q_t$, proving the promoted gap.

### 3. The transfer-only $1/6$ claim is false

For $(u,z,n)=(17,11,28)$, the received mechanical word agrees with
$a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$. Direct exact substitution
verified the displayed integer vectors satisfy

```math
2^{a_t+1}r_{t+1}-3r_t=Dq_t
```

at all `17` phases, where

```math
D=139295293,
\qquad
\frac{\lVert\mathbf r\rVert_\infty}{D}
=\frac{23002911}{139295293}
<\frac16.
```

The source is not claimed to arise from a legal dyadic bridge. It exactly
refutes a proof of $1/6$ from mechanical transfer dynamics alone.

### 4. Upper-best $1/6$ subresult

Inside the strict $1/6$ tube, consecutive nonzero residual phases determine
blocks $(N_i,\ell_i)$ satisfying

```math
1<\frac{2^{N_i}}{3^{\ell_i}}<2,
\qquad
N_i=\lceil\ell_i\log_2 3\rceil,
```

and their positive errors sum to
$\varepsilon_{n,u}=n-u\log_2 3$. A nonzero cyclic orbit has at least two
blocks, so every block error is strictly below $\varepsilon_{n,u}$. This
contradicts

```math
\varepsilon_{n,u}
<\lceil\ell\log_2 3\rceil-\ell\log_2 3
\qquad(1\le\ell<u).
```

The received upper-best conclusion is therefore correct under exactly this
hypothesis.

### 5. Residual tower

For a legal bridge $L$ of height $H$, define

```math
L_t^{[h]}:=\min\{L_t,h\},
\qquad
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
v_t^{[h]}:=2^{h-L_t^{[h]}}.
```

The source identity

```math
\mathbf v^{[h]}=2\mathbf v^{[h-1]}-\mathbf e^{[h]}
```

gives, by direct substitution,

```math
\mathbf q^{[h]}
=\mathbf e^{[h]}+2\mathbf q^{[h-1]}
-\mathsf A\mathbf s^{[h]},
\qquad
\mathbf s^{[h]}=2\mathbf m^{[h-1]}-\mathbf m^{[h]}.
```

At the error level this is the coordinatewise centered recursion

```math
\boldsymbol\xi^{[h]}
=\operatorname{cent}
(2\boldsymbol\xi^{[h-1]}+\mathsf A^{-1}\mathbf e^{[h]}).
```

Every truncation is legal. Fixed-row height minimality makes every proper
positive-height truncation nonintegral; `APS-R16` then supplies the first-hit
$9/59$ separation on the cycle-facing strip.

### 6. Parity quantizer and reconciliation with `APS-R11`

For $\mathbf e\in\{0,1\}^u$, put

```math
\boldsymbol\alpha:=\mathsf A^{-1}\mathbf e,
\qquad
\Pi_{\mathbf e}(\boldsymbol\alpha)
:=2\operatorname{nint}
\left(\frac{\boldsymbol\alpha+\mathbf e}{2}\right)-\mathbf e.
```

This is the coordinatewise nearest integer vector to
$\boldsymbol\alpha$ in the parity class $\mathbf e+2\mathbb Z^u$. A
putative tie would make one coordinate of $\boldsymbol\alpha$ integral;
the cyclic character criterion then makes the whole vector integral, and
$\mathsf A\boldsymbol\alpha=\mathbf e$ fixes the same parity, so no tie
occurs.

The residual

```math
\mathbf q^{\mathrm{par}}(\mathbf e)
:=
\frac{
\mathsf A\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e)-\mathbf e
}{2}
```

is integral and has Green response in $(-1/2,1/2)^u$. From

```math
\mathsf A\mathbf e=-\mathbf e-2\mathbf b^J
```

and tie-free rounding,

```math
\mathbf q^{\mathrm{par}}(\mathbf e^J)
=\mathbf q^{\mathrm{top}}(J).
```

Thus the received quantizer-collision theorem is a simplified exact form of
`APS-R11.5`, not a new independent obstruction.

### 7. ORE and neutral masks

For a proposed positive-component union $F$, the received construction gives

```math
2[\mathbf q_F]=-[\mathbf e_F]
\quad\text{in }\mathbb Z^u/\mathsf A\mathbb Z^u.
```

The cokernel has odd order, so

```math
\mathbf q_F\in\mathsf A\mathbb Z^u
\Longleftrightarrow
\mathbf e_F\in\mathsf A\mathbb Z^u.
```

On the cycle-facing strip, `APS-R16` makes

```math
\operatorname{dist}_\infty
(\mathsf A^{-1}\mathbf q_F,\mathbb Z^u)<\frac9{59}
```

equivalent to exact membership. This verifies the claimed meaning of an ORE
witness, but it does not prove that any proper component union has this
property.

For a nonzero binary neutral mask
$\mathbf f\in\{0,1\}^u$ with
$\mathbf x=\mathsf A^{-1}\mathbf f\in\mathbb Z_{>0}^u$, positivity gives
$1\le x_t\le\lVert\mathsf A^{-1}\mathbf1\rVert_\infty$. The first forward
supported character term is uniquely least $2$-adically, and the last is
uniquely least $3$-adically. These two exact valuations prove `APS-R19`.

## Scope Repairs

- The received phrase “every integer source class” is recorded as
  $\mathbf v\notin\mathsf A\mathbb Z^u$; a nonzero vector inside
  $\mathsf A\mathbb Z^u$ has distance zero.
- The symbol $\mathbf q$ is kept for canonical transfer residuals. Generic
  integer sources use $\mathbf v$ or $\mathbf f$; the top-only residual is
  $\mathbf q^{\mathrm{par}}$.
- The new $\mu$ is not an independent collision invariant: `APS-R15`
  identifies it with the parent snap distance.
- The reported global minimax leaders at $(13,10)$, $(20,19)$, $(30,23)$,
  $(40,31)$, and $(60,47)$ lie outside $1/2<z/u<2/3$. This is a domain
  qualification, not a defect in the exact computations.
- No puncture theorem, ordered residual extraction theorem, atomic
  quantizer-collision rigidity theorem, or collision exclusion is promoted.
- The proposed computation list is preserved in the work ledger. It does not
  update the accepted directions, debt matrix, TODOs, state packet, or
  navigation.
