# Physical-factor connectors — proof derivation

Date: 2026-09-12. Status: reviewed derivation supporting DX-R1–DX-R2 in
[the results file](../results/DX-factor-results.md). Two independent reviews
checked cyclic edits, arbitrary hole subsets and the frontier import.
Numbered derivations below support the promoted statements; optional
consequences remain supplementary derivations, not separate results.
This note contains no computed outcomes.

## Common domain and imports

```math
\begin{gathered}
n=u+z,\quad u,z\in\mathbb Z_{>0},\quad0<z<u,\quad
\gcd(u,z)=1,\quad D=2^n-3^u>1,\\
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad
a_t=U_{t+1}-U_t\in\{0,1\},\\
\mathcal L_{u,z}=\{L\in\mathbb Z_{\ge0}^{u+1}:
L_0=L_u=0,\ L_{t+1}\le L_t+a_t\},\\
g_t(L)=a_t+L_t-L_{t+1},\quad j_t(L)=m_t-L_t,\quad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\\
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t},\quad
x_L=\rho(w(L))/D,\quad m_{\mathrm{mech}}=\rho(w(0))/D,\\
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:x_L\in\mathbb Z_{>0}\},\quad
H(L)=\max_tL_t,\\
p_w^{\mathrm{cyc}}(\ell)=
\#\{(w_j,\ldots,w_{j+\ell-1}):j\in\mathbb Z/n\mathbb Z\}.
\tag{DXF.C1}
\end{gathered}
```

Extend $L,a,g$ cyclically at odd indices. Physical words and factors are
cyclic at length $n$. These canonical roots are not assumed orbit minima.
No verified basin, prime determinant, exposure or phase-minimality premise
is used.

**Imported proved.**

- [RWZ-R31a](../../root-word-zero-exclusion/results/root-word-zero-exclusion-results.md#rwz-r31a-exact-mechanical-cyclic-factor-complexity):
  $p_{w(0)}^{\mathrm{cyc}}(\ell)=\ell+1$ for $1\le\ell<n$;
  a mechanical factor of length $s<n$ has at most $\lceil sz/n\rceil$
  zeros, by its mechanical floor representation.
- [TRA-S105](../../../shared-research/tractable-row-atlas/results/tra-phase-rejection-results.md#tra-s105--cofactorfactor-multiplicity):

```math
L\in\mathcal Z_{u,z},\quad
2^\ell\ge3\cdot2^{H(L)}m_{\mathrm{mech}}+\tfrac12
\Longrightarrow p_{w(L)}^{\mathrm{cyc}}(\ell)=n.
\tag{DXF.C2}
```

The import uses distinct positive integral physical states on a coprime
row. Its state ceiling and cleared-denominator formulation are also valid
for rational controls; the maximal-factor conclusion above is zero-only.

## 1. General-height boundary bound

Define the following operators locally:

```math
\begin{gathered}
\operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+,\qquad
\operatorname{fall}(L)=\#\{t:L_{t+1}<L_t\},\\
\operatorname{chg}(L)=\#\{t:L_{t+1}\ne L_t\},\qquad
c_h(L)=\#\text{ cyclic components of }\{t:L_t\ge h\}.
\tag{DXF.C3}
\end{gathered}
```

**Proved bound (DX-R1).** For every legal bridge and $1\le\ell<n$,

```math
\begin{gathered}
\operatorname{rise}(L)=\sum_{h=1}^{H(L)}c_h(L),\qquad
\operatorname{chg}(L)=\operatorname{rise}(L)+\operatorname{fall}(L),\\
p_{w(L)}^{\mathrm{cyc}}(\ell)
\le\ell+1+\operatorname{rise}(L)
 +(\ell-1)\operatorname{chg}(L)
\le\ell+1+(2\ell-1)\operatorname{rise}(L).
\tag{DXF.C4}
\end{gathered}
```

**Derivation.**

1. Every upward edge is exactly $+1$, and its mechanical gap is $a_t=1$.
   It enters exactly one superlevel component. Every superlevel has a
   nonempty complement because $L_0=0$. Counting entrances proves the
   first identity. Upward variation equals downward variation, so
   $\sum_{t:L_{t+1}<L_t}(L_t-L_{t+1})=\operatorname{rise}(L)$ and
   $\operatorname{fall}(L)\le\operatorname{rise}(L)$.
2. Keep the cyclic order of odd symbols in the mechanical word.
   An upward edge deletes its one mechanical zero. A downward edge of
   size $d=L_t-L_{t+1}>0$ inserts $d$ consecutive zeros into its mechanical
   gap. Flat edges retain their gap. This gives exactly
   $g_t=a_t+L_t-L_{t+1}$, and total length remains $n$.
3. Mark each deletion seam in the final cyclic word. At most $\ell-1$
   length-$\ell$ windows cross any particular seam. Mark each inserted
   block of $d$ zeros; at most $d+\ell-1$ windows meet that block.
   Overlaps only reduce these counts. A window avoiding all marked seams
   and inserted symbols is a contiguous factor of the mechanical word.
4. There are consequently at most

   ```math
   (\ell-1)\operatorname{rise}(L)
   +\sum_{t:L_{t+1}<L_t}(L_t-L_{t+1}+\ell-1)
   =\operatorname{rise}(L)+(\ell-1)\operatorname{chg}(L)
   ```

   exceptional starts. Add the $\ell+1$ mechanical factors. Using
   $\operatorname{chg}(L)\le2\operatorname{rise}(L)$ gives the last bound.

This argument includes seams and insertions crossing the canonical cut.
For $H=1$, $\operatorname{rise}=\operatorname{fall}=c_1$, recovering
TRA-S126.1. The coarea identity is already
[CTF-R15a](../../../descent-completion/cap-tower-first-return/results/cap-tower-first-return-results.md#ctf-r15a-coarea-slack-and-exceptional-skeleton-reduction).
[RWZ-R3](../../root-word-zero-exclusion/results/root-word-zero-exclusion-results.md#rwz-r3-low-height-run-complexity-and-coarea-floors)
has the related odd-gap bound $p_{\mathbf g}(s)\le s+1+s\operatorname{chg}(L)$;
the present candidate counts physical factors and pairs with the rational
height envelope, without RWZ-R3's additional state-root hypotheses.

**Proved zero consequence.** Combine C2 and C4:

```math
\begin{gathered}
L\in\mathcal Z_{u,z},\quad1\le\ell<n,\quad
2^\ell\ge3\cdot2^{H(L)}m_{\mathrm{mech}}+\tfrac12\\
\Longrightarrow
\operatorname{rise}(L)+(\ell-1)\operatorname{chg}(L)
\ge n-\ell-1,\\
\operatorname{rise}(L)\ge
\left\lceil\frac{n-\ell-1}{2\ell-1}\right\rceil.
\tag{DXF.C5}
\end{gathered}
```

### Optional elimination of height

Set

```math
\operatorname{BaseLen}(n,u)
=\min\{b\in\mathbb Z_{\ge1}:2^b\ge3m_{\mathrm{mech}}+\tfrac12\}.
```

**Candidate bound.** Abbreviating this length by $b$ only in this paragraph,

```math
L\in\mathcal Z_{u,z}\Longrightarrow
n\le2\operatorname{rise}(L)^2
 +2b\operatorname{rise}(L)+b+1.
\tag{DXF.C6}
```

Indeed $H\le\operatorname{rise}$. Choose $\ell=H+b$; its state threshold
is valid. If $\ell<n$, apply C4--C5 and increase $H$ to
$\operatorname{rise}$ on the right-hand side. If $\ell\ge n$, then
$n\le H+b\le\operatorname{rise}+b$, which implies C6 directly.
Under the effective polynomial mechanical-root bound of
[TRA-S100](../../../shared-research/tractable-row-atlas/results/tra-phase-minimal-results.md#tra-s100--uniform-logarithmic-trimming),
$b=O(\log n)$, and C6 gives

```math
\operatorname{rise}(L)\ge\sqrt{n/2}-O(\log n).
\tag{DXF.C7}
```

This is a candidate asymptotic consequence, not a practical uniform cutoff
or a novelty claim against external literature. The legal upper bound on
rise is linear, so no whole-row contradiction follows.

## 2. Orientation-reversed hole cube

Positive $D$ gives $z/u>1/2$, hence $a_0=0$, $a_1=1$ and $m_2=3$.
Define the height-one base and its allowed hole set:

```math
\begin{gathered}
L_t^{\mathrm{base}}=
\begin{cases}0,&t=0,1,u,\\1,&2\le t<u,\end{cases}\qquad
\mathcal A_{u,z}=\{r:2\le r<u,\ a_r=1\},\\
\mathcal B_{u,z}^{\mathrm{hole}}
=\{L^J:J\subseteq\mathcal A_{u,z}\},\qquad
L_t^J=L_t^{\mathrm{base}}-\mathbf1_{\{t\in J\}}.
\tag{DXF.C8}
\end{gathered}
```

Every member is legal and has height at most one. Adjacent holes are allowed;
neither parity selection nor the narrower $3\le r\le u-2$ restriction is
needed. Those restrictions serve only to prescribe an exact support-component
count in a smaller family. The map $J\mapsto L^J$ is injective, with
$|\mathcal A_{u,z}|=z-1$ and $|\mathcal B_{u,z}^{\mathrm{hole}}|=2^{z-1}$.

**Proved bound (DX-R2).** For $\ell\ge1$ and $\ell+2<n$,

```math
\begin{gathered}
L\in\mathcal B_{u,z}^{\mathrm{hole}}\Longrightarrow
p_{w(L)}^{\mathrm{cyc}}(\ell)
\le\operatorname{CubeFac}(\ell),\\
\operatorname{CubeFac}(\ell)
:=(\ell+3)2^{\lceil(\ell+2)z/n\rceil}+2\ell,\\
2^\ell\ge6m_{\mathrm{mech}}+\tfrac12,\quad
\operatorname{CubeFac}(\ell)<n
\Longrightarrow\mathcal B_{u,z}^{\mathrm{hole}}\cap\mathcal Z_{u,z}
=\varnothing.
\tag{DXF.C9}
\end{gathered}
```

**Derivation.**

1. A rise from zero to one in $L^J$ occurs either at $t=2$, where
   $a_1=1$, or just after a hole $r$, where $a_r=1$. All drops are legal.
   This proves legality for arbitrary subsets, including adjacent holes
   and either allowed endpoint.
2. The base word is obtained from the mechanical word by deleting its
   zero at physical position $2$ and appending a terminal zero:

   ```math
   w(L^{\mathrm{base}})=w(0)[0:2]\,w(0)[3:n]\,0.
   ```

   A hole at $r$ shifts the corresponding odd bit from $m_r-1$ to $m_r$.
   Since $a_r=1$, the bit immediately after this base odd bit is zero.
   Thus a hole performs $10\mapsto01$ in the shifted mechanical segment.
   Distinct eligible pairs are disjoint: for $r<s$ with $a_r=1$,
   $m_s-m_r\ge m_{r+1}-m_r=2$.
3. Exclude windows crossing the interior splice and windows containing
   the terminal inserted zero. There are at most $2\ell$ such starts.
   An unexcluded factor is a mechanical factor, possibly altered by the
   disjoint selected swaps. Extend its mechanical preimage one bit on
   either side; this captures every swap that can affect the factor.
4. There are at most $\ell+3$ extended mechanical factors. Each has at
   most $\lceil(\ell+2)z/n\rceil$ zeros and hence no more eligible
   $10$ pairs. Allowing every subset of those pairs is an upper bound,
   also covering unchanged prefix factors. This proves the first part
   of C9. Apply C2 with $H\le1$ for rejection.

This reuses the counting mechanism of
[TRA-S106](../../../shared-research/tractable-row-atlas/results/tra-phase-rejection-results.md#tra-s106--uniform-cube-rejection),
whose cube uses $01\mapsto10$ and has height at most two. It is an
orientation-reversed family extension, not a new factor-counting principle.
The two families must not be identified as sets of bridges.

### Named frontier consequence

Import exactly the displayed-row ceiling and slope bounds used in TRA-S106:

```math
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\\
m_{\mathrm{mech}}<2^{75},\qquad\lceil81z/n\rceil\le30.
\end{gathered}
```

At $\ell=78$,

```math
\begin{gathered}
6m_{\mathrm{mech}}+\tfrac12<6\cdot2^{75}+\tfrac12<2^{78},\\
\operatorname{CubeFac}(78)
\le81\cdot2^{30}+156
<82\cdot2^{30}+158<n,\\
\mathcal B_{u,z}^{\mathrm{hole}}\cap\mathcal Z_{u,z}=\varnothing.
\tag{DXF.C10}
\end{gathered}
```

The final upper comparison is already certified in TRA-S106.3. This is
conditional only on the displayed imported state ceiling, not on an
enumeration of the $2^{z-1}$ members. It is a family exclusion, not coverage
of every legal height-one bridge or of the row.

## 3. Approximation-scale translation

Let $\lambda_3=\log_2 3$ and consider nearest-upper rows in the common
domain:

```math
n=\lfloor u\lambda_3\rfloor+1,\quad
0<\varepsilon_{n,u}=n-u\lambda_3<1,\quad
\Lambda_{n,u}=2^n/3^u,\quad0<\Lambda_{n,u}-1<1.
```

**Checked elementary bounds.**

```math
\frac{u}{6(\Lambda_{n,u}-1)}
<m_{\mathrm{mech}}
<\frac{2u}{3(\Lambda_{n,u}-1)}.
\tag{DXF.C11}
```

Each mechanical summand is strictly between $3^u/6$ and $2^n/3$.
Sum and divide by $D=3^u(\Lambda-1)$; the upper bound also uses $\Lambda<2$.

Consequently, along such a sequence with
$\Lambda_{n,u}-1=n^{-\beta+o(1)}$, $\beta\ge0$,

```math
\begin{gathered}
m_{\mathrm{mech}}=n^{1+\beta+o(1)},\quad
\ell=\left\lceil\log_2(6m_{\mathrm{mech}}+\tfrac12)\right\rceil
=(1+\beta+o(1))\log_2 n,\\
\operatorname{CubeFac}(\ell)
=n^{\frac{\lambda_3-1}{\lambda_3}(1+\beta)+o(1)},\\
\beta<\frac1{\lambda_3-1}
\Longrightarrow\mathcal B_{u,z}^{\mathrm{hole}}\cap\mathcal Z_{u,z}
=\varnothing\quad\text{eventually}.
\tag{DXF.C12}
\end{gathered}
```

This is TRA-S106.4's strict exponent test translated from
$m_{\mathrm{mech}}\le n^A$ to the approximation scale, and applied to C9.
Excess bounded above and below by positive constants gives $\beta=0$;
$\Lambda-1=\Theta(1/u)$ gives $\beta=1$. An upper-record or convergent
designation alone does not give the latter two-sided estimate: unusually
good approximations can make the determinant gap smaller. The imported
effective polynomial bound does not furnish the small exponent needed by
C12. At or beyond the threshold, this estimate is non-firing; it does not
prove survival or a general method impossibility.

## Scope and remaining review

The general-height bound constrains boundary complexity, while
the hole-cube extension rejects a specified exponential family. Neither
supplies zero coverage. Scalar support/component survival may coexist with
failure of exact factor distinctness; conversely, maximal factor complexity
does not certify an integral root. General legal height-one bridges can have
holes at indices outside $\mathcal A_{u,z}$ when the next height also vanishes,
so C8 does not generally cover all height-at-most-one bridges; it is proper
on the named frontier. For $z=u-1$ it covers the full height-at-most-one
domain. Larger height and larger boundary complexity
remain outside C9's family claim and may satisfy C5 with large slack.

Review completed for the cyclic seam count, the complete allowed-hole
endpoints, the imported frontier ceiling and overlap with existing
physical-factor statements. C6--C7 are optional algebraic
consequences of C4, not prerequisites for the cube-family conclusion.
