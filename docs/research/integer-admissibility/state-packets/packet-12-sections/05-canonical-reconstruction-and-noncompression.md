## 5. Canonical Reconstruction And Fixed-Row Noncompression

Assume the positive coprime context of Section 4. The results below identify which tower, window, parent, and local-adic data are determined by the legal mask chain or by its single cyclic obstruction class.

### 5.1 Complete canonical reconstruction

$[\mathrm P]$ **Residual section and tower reconstruction (`SZA-R21`, `SSR-R2`).** Define

```math
\mathcal Q^{\mathrm{snap}}
:=
\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u.
```

Nearest-integer rounding induces a bijection

```math
\boxed{
\sigma:G\xrightarrow{\sim}\mathcal Q^{\mathrm{snap}},
\qquad
[\mathbf v]\longmapsto
\mathsf A\operatorname{nint}(\mathsf A^{-1}\mathbf v)-\mathbf v,}
\tag{IA-SP12R-5.1}
```

and therefore

```math
|\mathcal Q^{\mathrm{snap}}|=D.
\tag{IA-SP12R-5.2}
```

For every legal mask chain,

```math
\mathbf q^{[h]}=\sigma([\mathbf q^{[h]}]),
\tag{IA-SP12R-5.3}
```

```math
\mathbf m^{[h]}
=\mathsf A^{-1}(\mathbf v^{[h]}+\mathbf q^{[h]}),
\qquad
\boldsymbol\xi^{[h]}:=\mathsf A^{-1}\mathbf q^{[h]},
\tag{IA-SP12R-5.4}
```

```math
\mathbf s^{[h]}
=\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]})
\in\mathbb Z^u.
\tag{IA-SP12R-5.5}
```

Together with the class recurrence (IA-SP12R-4.3), this gives

```math
\boxed{
(\mathbf e^{[h]})_{h=1}^H
\Longrightarrow
(\mathbf v^{[h]},[\mathbf q^{[h]}],\mathbf q^{[h]},
\mathbf m^{[h]},\boldsymbol\xi^{[h]},\mathbf s^{[h]})_{h=0}^H
\text{ uniquely}.}
\tag{IA-SP12R-5.6}
```

Bounded canonical residuals are therefore not rare exceptional objects: they are exactly one coordinate representative of every class in $G$.

### 5.2 Tower cuts do not contract obstruction order

$[\mathrm P]$ **Target transport (`SSR-R4`).** If $0\le k<H$ and the terminal class vanishes, then

```math
\sum_{h=k+1}^H2^{H-h}[\mathbf e^{[h]}]
=-2^{H-k}[\mathbf q^{[k]}]
\quad\text{in }G.
\tag{IA-SP12R-5.7}
```

Since $D$ is odd, multiplication by $2^j$ is an automorphism of $G$, and

```math
\boxed{
\operatorname{ord}(2^jg)=\operatorname{ord}(g)
\qquad(g\in G,\ j\ge0).}
\tag{IA-SP12R-5.8}
```

A height cut transports the current target to one of the same additive order. Any valid induction must therefore control the legal tail geometry; it cannot descend merely by cokernel order.

### 5.3 Proper windows reduce to one global holonomy

$[\mathrm P]$ **Window residue collapse (`SZA-R15`).** Consider a cyclic contracted circuit of rank $r\ge3$,

```math
A_jx_{j+1}-B_jx_j=c_j,
\qquad
A_j=2^{p_j},
\qquad
B_j=3^{d_j},
```

with $\prod_jA_j=2^n$ and $\prod_jB_j=3^u$. Let $Q_i$ be the full source rooted at $i$ and put $\mathcal H_i(x):=Dx-Q_i$. A proper two-sided window with $a,b\ge1$ and $a+b\le r-1$ has modulus

```math
M_i(a,b)
:=
2^{\sum_{j=0}^{b-1}p_{i+j}}
3^{\sum_{j=1}^{a}d_{i-j}},
```

and its complete root condition is

```math
\boxed{
\mathcal H_i(x)\equiv0\pmod{M_i(a,b)}.}
\tag{IA-SP12R-5.9}
```

Thus all proper windows at one root are reductions of the same global class; two such windows cannot prescribe incompatible amplitude residues. Their least common multiple is

```math
\mathcal M_i
=2^{n-p_{i-2}-p_{i-1}}
3^{u-d_i-d_{i+1}},
\tag{IA-SP12R-5.10}
```

and every common-window amplitude has

```math
x_i=r_i+k\mathcal M_i,
\qquad
\mathcal H_i(x_i)
=\mathcal M_i(h_i^{(0)}+Dk).
\tag{IA-SP12R-5.11}
```

Consequently exact closure is still the single scalar condition $h_i^{(0)}+Dk=0$. Window reconstruction localizes that condition; it does not create a second residue obstruction.

### 5.4 The collision state is not a parent connector

$[\mathrm P]$ **Collision-carry mismatch (`SZA-R17`).** Let $L$ be a positive integer-admissible legal bridge of height $H\ge1$, let

```math
K_t:=\min\{L_t,H-1\},
\qquad
e_t:=\mathbf1_{\{L_t=H\}},
```

and let $\mathbf q=\mathbf q^{\mathrm{snap}}(K)$. Define

```math
\mathbf c^{\mathrm{col}}:=\mathbf e+2\mathbf q,
\qquad
\mathbf s^{\mathrm{col}}:=\mathsf A^{-1}\mathbf c^{\mathrm{col}}.
\tag{IA-SP12R-5.12}
```

If $t_i$ is a CTF top entrance for the clipped profile $K$, then the entrance precedes the top coordinate:

```math
K_{t_i}=H-2,
\qquad
K_{t_i+1}=H-1,
\qquad
g_{t_i}(K)=0,
\qquad
\mathbf1_{\{K_{t_i}=H-1\}}=0,
\qquad
e_{t_i}=0.
\tag{IA-SP12-C1}
```

At that entrance,

```math
s_{t_i}^{\mathrm{col}}\in2\mathbb Z_{\ge0},
\tag{IA-SP12R-5.13}
```

whereas an integral CTF entrance amplitude is positive odd. Hence the collision carry cannot be substituted for the canonical parent amplitude.

If the clipped-parent top rank is at least three, the collision states cannot satisfy every proper parent-window congruence. Moreover every maximal zero component of $\mathbf s^{\mathrm{col}}$ has nonzero contracted seam. These facts refute the proposed connector and neutral-component interpretations; they do not refute terminal closure, because the collision state is not the parent state those conditions require.

### 5.5 One-level parent gauge collapse

$[\mathrm P]$ **Parent equivalence (`APS-R18`, `SZA-R20`--`SZA-R21`).** For a legal depth path put

```math
r_t^{\mathrm{dep}}:=H-L_t,
\qquad
e_t:=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
\qquad
d_t:=(r_t^{\mathrm{dep}}-1)_+.
```

Define the parity projection and parity residual by

```math
\boldsymbol\alpha:=\mathsf A^{-1}\mathbf e,
\qquad
\mathbf s
:=2\operatorname{nint}
\left(\frac{\boldsymbol\alpha+\mathbf e}{2}\right)-\mathbf e,
```

```math
\mathbf q^{\mathrm{par}}(\mathbf e)
:=\frac{\mathsf A\mathbf s-\mathbf e}{2}
\in\mathbb Z^u.
\tag{IA-SP12R-5.14}
```

Put

```math
\mathbf b:=2^{\mathbf d}+\mathbf q^{\mathrm{par}}(\mathbf e),
\qquad
\widetilde{\mathbf m}:=\mathsf A^{-1}\mathbf b,
\qquad
\mathbf y:=\mathsf A^{-1}2^{\mathbf r^{\mathrm{dep}}}.
```

Then

```math
\boxed{
2\mathbf b=2^{\mathbf r^{\mathrm{dep}}}+\mathsf A\mathbf s,
\qquad
\widetilde{\mathbf m}=\frac{\mathbf y+\mathbf s}{2},
\qquad
\mathbf y=2\widetilde{\mathbf m}-\mathbf s.}
\tag{IA-SP12R-5.15}
```

Positive Green response gives $\mathbf y,\widetilde{\mathbf m}>0$ and $\mathbf s\ge0$, while

```math
\boxed{
\widetilde{\mathbf m}\in\mathbb Z^u
\iff
\mathbf y\in\mathbb Z^u.}
\tag{IA-SP12R-5.16}
```

When integral, $y_t\in2^{r_t^{\mathrm{dep}}}(2\mathbb Z+1)_{>0}$ at every coordinate. In the cokernel,

```math
2[\mathbf b]=[2^{\mathbf r^{\mathrm{dep}}}],
\qquad
\operatorname{ord}[\mathbf b]
=\operatorname{ord}[2^{\mathbf r^{\mathrm{dep}}}].
\tag{IA-SP12R-5.17}
```

Finally,

```math
\boxed{
\mathbf q^{\mathrm{snap}}(2^{\mathbf d})
=\mathbf q^{\mathrm{par}}(\mathbf e)
\iff
[2^{\mathbf r^{\mathrm{dep}}}]=0.}
\tag{IA-SP12R-5.18}
```

Thus one-level parent integrality, positivity, exact dyadic valuation, and residual collision are equivalent lifts of the original repayment condition, not independent gates.

### 5.6 Automatic local-adic compatibility

$[\mathrm P]$ **Local solutions and common denominator (`SZA-R22`).** Since $\det\mathsf A=\pm D$, for every prime $p\nmid D$,

```math
\mathsf A\in GL_u(\mathbb Z_p).
\tag{IA-SP12R-5.19}
```

Hence for every $B,C\ge1$ and every integer parent source $\mathbf b$, there is a unique compatible solution

```math
\mathsf A\mathbf m_{B,C}
\equiv\mathbf b
\pmod{2^B3^C}.
\tag{IA-SP12R-5.20}
```

For the legal parent source of Section 5.5, put

```math
M
:=\operatorname{ord}[\mathbf b]
=\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(\mathbf b))}
=\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(2^{\mathbf r^{\mathrm{dep}}}))}.
\tag{IA-SP12R-5.21}
```

Every coordinate of $\widetilde{\mathbf m}$ and $\mathbf y$ has exact reduced denominator $M$:

```math
\boxed{
\operatorname{den}(\widetilde m_t)
=\operatorname{den}(y_t)=M
\quad(t\bmod u).}
\tag{IA-SP12R-5.22}
```

Writing $\theta_t:=\widetilde m_t\pmod{\mathbb Z}$, the fractional orbit is source-free:

```math
2^{a_t+1}\theta_{t+1}=3\theta_t\pmod1,
\qquad
3^u2^{-n}\equiv1\pmod M.
\tag{IA-SP12R-5.23}
```

Thus every one-level parent system is compatible over $\mathbb Z_2$ and $\mathbb Z_3$ to arbitrary depth. There is no local first integrality hit or dyadic valuation reset; the remaining datum is one odd $D$-torsion phase.

### 5.7 Exact noncompression boundary

Combining Sections 5.1--5.6 gives the proved implication

```math
\boxed{
\text{legal mask chain}
\Longrightarrow
\begin{gathered}
\text{complete canonical tower and parent data},\\
\text{one global proper-window holonomy},\\
\text{compatible local binary and ternary solutions},\\
\text{one cyclic endpoint obstruction}.
\end{gathered}}
\tag{IA-SP12R-5.24}
```

It does not give the reverse implication “all displayed local and lifted data are compatible, therefore the terminal class is nonzero.” No theorem proves that every nonlinear or global fixed-row observable factors through $G$. The established conclusion is representation completeness without a known coercive separator, not impossibility of fixed-row analysis.
