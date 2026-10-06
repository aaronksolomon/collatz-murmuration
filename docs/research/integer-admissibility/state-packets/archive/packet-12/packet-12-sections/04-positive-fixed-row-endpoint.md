## 4. The Common Positive Fixed-Row Zero Fiber

Assume throughout this section

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^{u+z}-3^u>1,
```

and use the legal bridge, masks, flat core, transfer operator, residuals, and cokernel from Section 2.

### 4.1 Weighted masks and the obstruction walk

$[\mathrm P]$ **Weighted mask expansion (`SSR-R1`).** For $0\le k<h\le H$,

```math
\boxed{
\mathbf v^{[h]}
=2^{h-k}\mathbf v^{[k]}
-\sum_{j=k+1}^h2^{h-j}\mathbf e^{[j]}.}
\tag{IA-SP12R-4.1}
```

In particular,

```math
\mathbf v^{[H]}
=2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}.
\tag{IA-SP12R-4.2}
```

The residual classes obey the affine walk

```math
\boxed{
[\mathbf q^{[h]}]
=[\mathbf e^{[h]}]+2[\mathbf q^{[h-1]}]
=-[\mathbf v^{[h]}]
\quad\text{in }G.}
\tag{IA-SP12R-4.3}
```

Because the canonical residual section contains exactly one representative of each class and $\mathsf A^{-1}\mathbf q^{[H]}$ lies coordinatewise in the nearest-integer cell,

```math
[\mathbf q^{[H]}]=0
\iff
\mathbf q^{[H]}=\mathbf0.
\tag{IA-SP12R-4.4}
```

### 4.2 Equivalent terminal forms

$[\mathrm P]$ **Common zero-fiber theorem (`SDP-R18.9`, `SDP-R18.13`, `SSR-R3`).** Let $\mathscr E_{u,z}^{(H)}$ be the height-$H$ mask chains satisfying (IA-SP12R-2.4)--(IA-SP12R-2.6), with $\mathbf e^{[H]}\ne\mathbf0$, and put

```math
\mathscr E_{u,z}:=
\bigsqcup_{H=1}^{z}\mathscr E_{u,z}^{(H)}.
```

For $\mathbf e^\bullet\in\mathscr E_{u,z}^{(H)}$, define

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
:=
\left[
2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]
\in G.
\tag{IA-SP12R-4.5}
```

Then

```math
\boxed{
\begin{aligned}
L\text{ is positive integer-admissible}
&\iff D\mid\rho(w(L))\\
&\iff C_L(\gamma^{-1})\equiv0\pmod D\\
&\iff\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0\\
&\iff\mathbf q^{[H]}=\mathbf0.
\end{aligned}}
\tag{IA-SP12R-4.6}
```

The zero-fiber cardinality has the exact character expansion

```math
\boxed{
\#\operatorname{Obs}_{\mathrm{mask}}^{-1}(0)
=\frac1D
\sum_{\chi\in\widehat G}
\sum_{\mathbf e^\bullet\in\mathscr E_{u,z}}
\chi\!\left(
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
\right).}
\tag{IA-SP12R-4.7}
```

Thus pointwise tower exclusion and target-specific Fourier cancellation are primal and dual languages for the same finite map. Formula (IA-SP12R-4.7) is an identity, not an estimate.

### 4.3 Exact remaining positive statement

$[\mathrm O]$ Positive coprime cycle exclusion requires

```math
\boxed{
\forall\mathbf e^\bullet\in\mathscr E_{u,z},
\quad
w(L(\mathbf e^\bullet))\text{ primitive}
\Longrightarrow
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)\ne0.}
\tag{IA-SP12R-O1}
```

No retained local connector, parent equation, window condition, tower suffix, Fourier identity, or boundary count proves (IA-SP12R-O1). The following sections state exactly what those structures do prove and why their developed exclusion roles stop short.
