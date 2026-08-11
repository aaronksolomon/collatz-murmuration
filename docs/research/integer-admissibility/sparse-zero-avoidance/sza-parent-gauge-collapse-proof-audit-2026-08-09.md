# SZA Parent Gauge Collapse — Proof Audit

Date: 2026-08-09

Status: complete; corrected exact claims promoted as `SZA-R20`--`SZA-R22`

Source snapshot:
[`parent-gauge-collapse-theory-return-2026-08-09.txt`](./snapshots/parent-gauge-collapse-theory-return-2026-08-09.txt)

## 1. Audit Boundary

The return tests whether the exact one-level terminal system in `SZA-R18`
contains an obstruction beyond the original integral-repayment condition.
The audit uses `IA-R1`, `IA-R2`, `APS-R1`, `APS-R2`, `APS-R18`, `APS-R23`,
and the cyclic transfer character.

Let $\mathbf r$ be a nonzero legal parent-depth path, and define

```math
e_t:=\mathbf1_{\{r_t=0\}},
\qquad
d_t:=(r_t-1)_+,
\qquad
\mathbf s:=\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e),
```

```math
\mathbf q:=\mathbf q^{\mathrm{par}}(\mathbf e),
\qquad
\mathbf b:=2^{\mathbf d}+\mathbf q,
\qquad
\widetilde{\mathbf m}:=\mathsf A^{-1}\mathbf b,
\qquad
\mathbf y:=\mathsf A^{-1}2^{\mathbf r}.
```

## 2. Claim Audit

| Received claim | Status | Audit disposition |
|---|---|---|
| $2\mathbf b=2^{\mathbf r}+\mathsf A\mathbf s$ and $\widetilde{\mathbf m}=(\mathbf y+\mathbf s)/2$ | **Proved** | Directly from $2^{r_t}=2^{d_t+1}-e_t$ and `APS-R18.2`; promoted in `SZA-R20`. |
| Parent positivity supplies no new gate | **Proved** | Positive Green response gives $\mathbf y>0$; parity-nearest rounding of $\mathsf A^{-1}\mathbf e>0$ gives $\mathbf s\ge0$, hence $\widetilde{\mathbf m}>0$. |
| The `SZA-R18.2` valuation line is redundant | **Proved** | $\widetilde{\mathbf m}\in\mathbb Z^u$ iff $\mathbf y\in\mathbb Z^u$; on that branch `APS-R2` and odd $D$ force the exact valuations. |
| Parent source has the original cokernel class up to multiplication by $2^{-1}$ | **Proved** | $2[\mathbf b]=[2^{\mathbf r}]$ in the odd cyclic cokernel; promoted in `SZA-R20`. |
| Nearest residuals form a bijective bounded coordinate system for the entire cokernel | **Proved with range made explicit** | The exact range is $\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u$; promoted in `SZA-R21`. |
| Parent collision is equivalent to the original terminal obstruction | **Proved** | Canonical residual uniqueness and odd-order inversion give $\mathbf q^{\mathrm{snap}}(2^{\mathbf d})=\mathbf q^{\mathrm{par}}(\mathbf e)$ iff $[2^{\mathbf r}]=0$. |
| Every parent equation is compatible over $\mathbb Z_2$ and $\mathbb Z_3$ to arbitrary depth | **Proved, with legality unnecessary for invertibility** | Since $\det\mathsf A=\pm D$ and $\gcd(D,6)=1$, $\mathsf A$ is invertible over both local rings. The legal path is needed for the exact valuation interpretation. |
| Every coordinate has one synchronized exact reduced denominator $M$ | **Proved** | Primewise recurrence transport preserves each negative denominator valuation; promoted in `SZA-R22`. |
| Fractional transport is homogeneous and one-dimensional | **Proved** | Reducing the affine recurrence modulo $\mathbb Z$ removes the integral source. One phase determines all others, and $M\mid D$ closes the orbit. |
| Primitive order $M=D$ is the hardest band | **Exact conditional characterization** | Promoted only as the equivalence $M=D\iff\gcd(D,\operatorname{Char}_{a,0}(2^{\mathbf r}))=1$. Claims of typicality are not promoted. |
| One-level valuation-reset route is viable | **Refuted exactly** | The full compatible $2$-adic valuation pattern exists for every legal path. No finite or infinite dyadic-reset contradiction can distinguish terminal from nonterminal paths at one parent level. |
| Full nested nearest-rounding tower is the next viable route | **Strategic proposal only** | Recorded in Directions 04 as the remaining SZA-adjacent boundary, not as a theorem or automatically accepted proof program. |

## 3. Parent Gauge And Integrality Collapse

Coordinatewise,

```math
2^{r_t}=2^{d_t+1}-e_t.
```

Since $2\mathbf q=\mathsf A\mathbf s-\mathbf e$,

```math
2\mathbf b
=2^{\mathbf d+1}+2\mathbf q
=2^{\mathbf r}+\mathsf A\mathbf s.
```

Applying $\mathsf A^{-1}$ proves

```math
\widetilde{\mathbf m}=\frac{\mathbf y+\mathbf s}{2},
\qquad
\mathbf y=2\widetilde{\mathbf m}-\mathbf s.
```

Positive Green response gives $\mathbf y>0$ and
$\mathsf A^{-1}\mathbf e>0$. The nearest point to a positive coordinate in
$2\mathbb Z$ is nonnegative, while the nearest point in $1+2\mathbb Z$ is
positive. Hence $\mathbf s\ge0$ and $\widetilde{\mathbf m}>0$.

If $\widetilde{\mathbf m}$ is integral, then $\mathbf y$ is integral.
Conversely, if $\mathbf y$ is integral, `APS-R2` gives
$\nu_2(y_t)=r_t$ because $D$ is odd. Thus
$\mathbf y\equiv\mathbf e\equiv\mathbf s\pmod2$, so
$(\mathbf y+\mathbf s)/2$ is integral. Exact positivity and valuation in
`SZA-R18.2` then follow automatically.

## 4. Cokernel And Residual Collapse

Passing the gauge identity to
$\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z$ gives

```math
2[\mathbf b]=[2^{\mathbf r}],
```

and multiplication by two is invertible because $D$ is odd. Applying the
rooted character before quotienting gives

```math
2\operatorname{Char}_{a,t}(\mathbf b)
=\operatorname{Char}_{a,t}(2^{\mathbf r})+Ds_t.
```

Therefore the parent source has exactly the original obstruction order.

For an arbitrary integer source $\mathbf v$, translation by
$\mathsf A\mathbf z$ translates both its rational state and nearest shadow
by $\mathbf z$ and leaves $\mathbf q^{\mathrm{snap}}$ unchanged. Equal
residuals conversely imply equal cokernel classes. Every integer point of
$\mathsf A((-1/2,1/2)^u)$ occurs by taking source $-\mathbf q$ and nearest
shadow zero. This proves the residual-section bijection.

The parity section satisfies $2[\mathbf q^{\mathrm{par}}(\mathbf e)]=-[\mathbf e]$,
while the snap section of $2^{\mathbf d}$ represents $-[2^{\mathbf d}]$.
Because multiplication by two is an automorphism and both are canonical
sections,

```math
\mathbf q^{\mathrm{snap}}(2^{\mathbf d})
=\mathbf q^{\mathrm{par}}(\mathbf e)
\iff
[2^{\mathbf d+1}-\mathbf e]=[2^{\mathbf r}]=0.
```

## 5. Local-Adic Compatibility And Denominator Synchronization

For every prime $p\nmid D$, $\mathsf A\in GL_u(\mathbb Z_p)$. Hence every
integer parent source has a unique solution over $\mathbb Z_2$ and
$\mathbb Z_3$, and unique compatible solutions modulo $2^B3^C$ for all
$B,C\ge1$. On a legal depth source, `APS-R2` additionally gives
$\nu_2(y_t)=r_t$ in $\mathbb Q_2$, regardless of rational integrality.
Thus every `SZA-R18.3` congruence is automatic in the unique $2$-adic
solution.

Let

```math
M:=\operatorname{ord}[\mathbf b]
=\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(\mathbf b))}.
```

This is the least positive integer with
$M\widetilde{\mathbf m}\in\mathbb Z^u$. For $p\mid D$, the recurrence

```math
2^{a_t+1}\widetilde m_{t+1}=3\widetilde m_t+b_t
```

has $p$-unit coefficients. If $v_p(\widetilde m_t)<0$, adding the
$p$-integral $b_t$ cannot change that valuation, so it propagates unchanged.
If one coordinate is $p$-integral, integrality propagates cyclically. Hence
every coordinate has exact reduced denominator $M$. Since $M$ is odd and
$\mathbf y=2\widetilde{\mathbf m}-\mathbf s$, the same is true for every
$y_t$.

Modulo $\mathbb Z$, the integral source disappears:

```math
2^{a_t+1}\theta_{t+1}=3\theta_t\pmod1,
\qquad
\theta_t:=\widetilde m_t\pmod{\mathbb Z}.
```

One initial phase determines the whole fractional orbit. Since $M\mid D$,
$3^u2^{-n}\equiv1\pmod M$, so cyclic closure is automatic. The only
remaining one-level obstruction is whether this odd $D$-torsion phase is
zero.

## 6. Promotion And Strategy Decision

The verified parent-gauge collapse, residual-section theorem, automatic
local-adic compatibility, synchronized denominator theorem, and homogeneous
fractional transport are promoted as `SZA-R20`--`SZA-R22`.

This refutes the active `SZA-D12` valuation-reset program: its complete
infinite dyadic pattern is already compatible for every legal path. Directions
03 is therefore frozen and Directions 04 records the closure of the
one-level SZA parent route. The full nested nearest-rounding tower and global
target-specific cancellation remain open research boundaries, not new local
commitments. No broader IA reconciliation is performed.
