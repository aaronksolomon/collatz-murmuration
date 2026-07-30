## §5. Bridge gauge and lifted height

> **Status: Proved.** RE-R3 and RE-R5. Odd-phase elimination, the weighted
> bridge-gauge cokernel isomorphism, the lifted-height identity, and the
> mechanical source-character identities are exact. The Knight evaluation
> criterion uses a coprime positive-$D$ row.

### From physical phases to odd phases

The operator $A_w$ in §2 has one equation for every physical step. A word
with $u$ odd steps and $z$ zero steps therefore gives an $n$-dimensional
system even though the nontrivial affine source occurs only at the odd
phases. RE-R5 first removes the zero-phase variables by integral elimination.

Let $j_i$ be the physical position of odd step $i$, and let

```math
\gamma_i=j_{i+1}-j_i-1
```

be the number of zero steps following it, with cyclic indices. The branch
equations for a general physical source $b$ begin with

```math
2v_{j_i+1}-3v_{j_i}=b_{j_i},
```

followed by $\gamma_i$ zero-step equations

```math
2v_{m+1}-v_m=b_m.
```

The components $\gamma_i$, and the vector
$\boldsymbol\gamma=(\gamma_i)$ formed from them, are gap data. They are
unrelated to the scalar Knight unit $\gamma$ of §4; the boldface will be
retained whenever the gap vector is meant.

Substituting successively across the gap gives

```math
2^{\gamma_i+1}v_{j_{i+1}}-3v_{j_i}
=
\sum_{s=0}^{\gamma_i}2^sb_{j_i+s}.
```

For a gap of two zero steps, the three physical equations are

```math
2v_1-3v_0=b_0,
\qquad
2v_2-v_1=b_1,
\qquad
2v_3-v_2=b_2.
```

Doubling the first equation through each zero equation produces

```math
8v_3-3v_0=b_0+2b_1+4b_2.
```

This small calculation explains both sides of the general formula: the next
odd coordinate acquires the factor $2^{\gamma_i+1}$, while sources deeper in
the gap acquire successive powers of $2$. No division has been used.

Define the odd-phase vector $x_i=v_{j_i}$, the gap-elimination map

```math
(E_{\boldsymbol\gamma}b)_i
=
\sum_{s=0}^{\gamma_i}2^sb_{j_i+s},
```

and the odd-phase operator

```math
(\mathcal B_{\boldsymbol\gamma}x)_i
=
2^{\gamma_i+1}x_{i+1}-3x_i.
```

Then the full system $A_wv=b$ reduces exactly to

```math
\mathcal B_{\boldsymbol\gamma}x
=
E_{\boldsymbol\gamma}b.
```

This is integral elimination. Each removed zero equation has a coefficient
$-1$ at the variable being eliminated, so the required row and column
operations are unimodular. More precisely, $A_w$ is integrally equivalent,
up to signs on a trivial block, to

```math
I_z\oplus\mathcal B_{\boldsymbol\gamma}.
```

The identity block has no cokernel. Hence

```math
\operatorname{coker}A_w
\cong
\operatorname{coker}\mathcal B_{\boldsymbol\gamma}.
```

For the physical Collatz source $b=\mathbf w$, each gap contains one initial
one-bit followed by zero-bits, so

```math
E_{\boldsymbol\gamma}\mathbf w=\mathbf1.
```

The obstruction is therefore represented in odd-phase coordinates by

```math
[\mathbf1]
\in
\operatorname{coker}\mathcal B_{\boldsymbol\gamma}.
```

### Legal bridges and the mechanical operator

Recall the mechanical increments

```math
a_i
=
\left\lfloor\frac{(i+1)z}{u}\right\rfloor
-
\left\lfloor\frac{iz}{u}\right\rfloor
\in\mathbb Z_{\geq0}.
```

In the cycle strip $0<z<u$, these increments specialize to $0$ or $1$.
The general RE-R5 gauge below needs only their nonnegativity.

A legal canonical bridge $L=(L_0,\ldots,L_u)$ satisfies

```math
L_0=L_u=0,
\qquad
L_i\geq0,
\qquad
L_{i+1}\leq L_i+a_i.
```

Its actual zero gaps are

```math
\gamma_i=a_i+L_i-L_{i+1}.
```

The one-sided bridge inequality is exactly what makes
$\gamma_i\geq0$. The endpoint equality supplies cyclic closure.

Define the diagonal rescaling

```math
D_L
=
\operatorname{diag}
\bigl(2^{L_0},\ldots,2^{L_{u-1}}\bigr)
```

and the fixed mechanical operator

```math
(\mathcal G_az)_i
=
2^{a_i+1}z_{i+1}-3z_i.
```

Using the bridge identity for $\gamma_i$ gives

```math
2^{\gamma_i+1}2^{L_{i+1}}
=
2^{L_i}2^{a_i+1}.
```

Coordinate by coordinate, this is the gauge identity

```math
\boxed{
\mathcal B_{\boldsymbol\gamma}D_L
=
D_L\mathcal G_a.}
```

The varying gaps have been moved out of the operator and into a diagonal
change of scale. The operator $\mathcal G_a$ depends only on the mechanical
row; the bridge now appears in the lattice on which it acts and in the
source vector.

### Why the lattice must change

Unless $L=\mathbf0$, the determinant of $D_L$ is a positive power of $2$,
not $\pm1$. Thus $D_L$ is not a unimodular change of basis on the standard
lattice $\mathbb Z^u$. Treating it as one would erase precisely the powers
of $2$ carried by the bridge.

Instead define the weighted lattice

```math
\Lambda_L
:=
D_L^{-1}\mathbb Z^u
=
\left\{
y\in\mathbb Q^u:
D_Ly\in\mathbb Z^u
\right\}.
```

In coordinate $i$, this lattice permits multiples of $2^{-L_i}$. A larger
bridge height therefore refines that coordinate by a finer dyadic spacing.
The map $D_L:\Lambda_L\to\mathbb Z^u$ is an isomorphism of free abelian
groups, even though the same diagonal matrix is not an automorphism of
$\mathbb Z^u$.

For example, if $L=(0,1)$, then

```math
D_L=
\begin{pmatrix}
1&0\\
0&2
\end{pmatrix},
\qquad
\Lambda_L
=
\mathbb Z\times\frac12\mathbb Z.
```

The vector $(m,n/2)$ belongs to $\Lambda_L$ exactly because
$D_L(m,n/2)=(m,n)$ is integral. The source
$2^{-L}=(1,1/2)$ is natural in this weighted basis. It is not an integer
vector in the standard basis, and multiplying the second coordinate by $2$
is not a unimodular automorphism of $\mathbb Z^2$. The change is exact only
when its domain is stated as $\Lambda_L$.

The gauge identity shows that $\mathcal G_a$ preserves $\Lambda_L$ and gives

```math
\operatorname{coker}
\bigl(\mathcal G_a:\Lambda_L\to\Lambda_L\bigr)
\cong
\operatorname{coker}\mathcal B_{\boldsymbol\gamma}
\cong
\operatorname{coker}A_w.
```

The equation

```math
\mathcal B_{\boldsymbol\gamma}x=\mathbf1
```

becomes, after writing $x=D_Ly$,

```math
D_L\mathcal G_ay=\mathbf1,
```

or

```math
\boxed{
\mathcal G_ay=2^{-L},}
\qquad
2^{-L}:=(2^{-L_i})_i.
```

The bridge-gauge representative of the obstruction is consequently

```math
[2^{-L}]
\in
\Lambda_L/\mathcal G_a\Lambda_L.
```

Its vanishing says that the source $2^{-L}$ has a preimage in the weighted
lattice. Through the displayed integral identifications, this is equivalent
to the original cyclic profile having an integer solution.

The standard lattice $\mathbb Z^u$ is contained in $\Lambda_L$. The quotient
$\Lambda_L/\mathbb Z^u$ is a finite group whose order is a power of $2$.
Both cokernels of $\mathcal G_a$ have the odd order $D$. It follows that the
inclusion induces an abstract isomorphism between the standard-lattice and
weighted-lattice cokernels: any possible difference would be both
$2$-primary and of odd order. This observation concerns the abstract finite
groups. It does not identify their simple representatives coordinate by
coordinate.

There are therefore two distinct statements that should not be compressed
into one. The gauge map $D_L$ gives an explicit isomorphism from the
odd-phase quotient to the weighted-lattice quotient and sends
$[\mathbf1]$ to $[2^{-L}]$. The inclusion
$\mathbb Z^u\subseteq\Lambda_L$ gives a further abstract isomorphism because
the obstruction order is odd. Neither statement says that coefficient
bounds, signs, or support are unchanged. A vector that is integral and sparse
in one chosen basis may have fractional dyadic coordinates in another while
representing the same finite class.

This basis sensitivity is why the later positivity, norm, and support
arguments are stated for distinguished representatives rather than for an
arbitrary element of an abstractly isomorphic cokernel.

### Lifted determinant height

The same bridge has a Laurent-polynomial coordinate. Let

```math
j_t
=
t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t
=
\left\lfloor\frac{tn}{u}\right\rfloor-L_t
```

be the physical position of odd step $t$. Define

```math
\mathfrak h_t:=nt-uj_t.
```

This quantity is the **lifted determinant height**. Substitution gives

```math
\mathfrak h_t
=
zt-u\left\lfloor\frac{zt}{u}\right\rfloor+uL_t.
```

With

```math
r_t=zt\bmod u
=
zt-u\left\lfloor\frac{zt}{u}\right\rfloor,
```

the identity becomes

```math
\boxed{
\mathfrak h_t=r_t+uL_t.}
```

On a coprime row, $t\mapsto r_t$ permutes
$0,\ldots,u-1$. The zero bridge occupies each base residue height once.
Raising $L_t$ by one lifts the corresponding height by a complete band of
$u$. The bridge is therefore visible as a set of integral height lifts above
the mechanical residue band.

Two index orders are present here. The index $t$ follows the odd steps in
temporal order around the word. The value $r_t$ gives the location of that
step in residue order. Coprimality makes the conversion a permutation, but
it does not make the two orders identical. The height
$\mathfrak h_t=r_t+uL_t$ carries both pieces: its residue modulo $u$ records
the residue slot, and its quotient by $u$ records the bridge lift.

The Laurent section is

```math
\mathcal P_L(Y)
=
\sum_{t=0}^{u-1}Y^{-\mathfrak h_t}.
```

Negative exponents are the reason §4 used a Laurent ring. At the Knight unit
$\gamma$,

```math
\gamma^{-\mathfrak h_t}
=
\gamma^{-nt+uj_t}
\equiv
3^{-t}2^{j_t}
\pmod D.
```

Multiplying by $3^{u-1}$ and summing yields

```math
\boxed{
F(L)
\equiv
3^{u-1}\mathcal P_L(\gamma)
\pmod D.}
```

The factor $3^{u-1}$ is a unit modulo $D$, so vanishing agrees:

```math
D\mid F(L)
\quad\Longleftrightarrow\quad
\mathcal P_L(\gamma)\equiv0\pmod D.
```

When actual residue values are compared, rather than only their vanishing,
the unit factor must be retained.

### Example 3.6 on row $(8,5)$

For $(n,u,z)=(8,5,3)$, take the legal bridge with terminal anchor

```math
L=(0,0,1,0,1,0).
```

The residue order and lifted heights are

| $t$ | $r_t=3t\bmod5$ | $L_t$ | $\mathfrak h_t=r_t+5L_t$ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 3 | 0 | 3 |
| 2 | 1 | 1 | 6 |
| 3 | 4 | 0 | 4 |
| 4 | 2 | 1 | 7 |

Thus

```math
\mathcal P_L(Y)
=
1+Y^{-3}+Y^{-6}+Y^{-4}+Y^{-7}.
```

The odd positions are $(0,1,2,4,5)$, and the rooted numerator is

```math
F(L)
=
3^4+2\cdot3^3+2^2\cdot3^2+2^4\cdot3+2^5
=
251.
```

Modulo $D=13$, one has $F(L)\equiv4$. With the Knight unit $\gamma=6$,

```math
\mathcal P_L(6)\equiv10\pmod{13},
\qquad
3^4\mathcal P_L(6)\equiv3\cdot10\equiv4\pmod{13}.
```

The bridge is legal but not integer admissible. The calculation is still a
valid illustration of the lifted-height construction, because RE-R3 defines
$\mathcal P_L$ for every legal bridge; admissibility is the additional
vanishing condition.

![Mechanical residue heights and the bridge-lifted heights for Example 3.6 on row $(8,5)$.](../figures/fig05_lifted_height.png)

*Figure 5. The mechanical heights occupy the base residue band. The nonzero
bridge raises two coordinates by one full band of $u=5$. The plot shows the
same data encoded by $2^{-L}$ in the weighted lattice and by
$Y^{-\mathfrak h_t}$ in the Laurent section.*

### Mechanical source and affine complement

Let $\alpha$ be the mechanical rational profile, so that

```math
\mathcal G_a\alpha=\mathbf1.
```

If $y$ is the candidate profile satisfying
$\mathcal G_ay=2^{-L}$, then $Z=\alpha-y$ satisfies

```math
\mathcal G_aZ=\mathbf1-2^{-L}.
```

The source $\mathbf1-2^{-L}$ is the candidate’s affine difference from the
mechanical source. It is not a second independent obstruction.

The mechanical source character is

```math
\lambda_a(b)
=
\sum_{t=0}^{u-1}
\omega_tb_t,
\qquad
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

Write

```math
M_{u,z}
:=
\lambda_a(\mathbf1)
=
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}
=
F(\mathbf0)
```

for the mechanical numerator.

Iteration around the mechanical operator gives $Dy_0=\lambda_a(b)$. On the
three distinguished sources,

```math
\lambda_a(2^{-L})=F(L),
```

```math
\lambda_a(\mathbf1)=M_{u,z},
```

and

```math
\lambda_a(\mathbf1-2^{-L})
=
M_{u,z}-F(L)
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L).
```

These identities explain what the gauge retains. The abstract cokernel class
still reduces to one residue modulo $D$, but $2^{-L}$ records dyadic height
and positivity, while its affine complement records rooted loss relative to
the mechanical source. Integral elimination and diagonal rescaling do not
preserve the small alphabet, sign pattern, or support of the physical carry
vector. Those are representative-level properties, not invariants of the
abstract cyclic group.

### Scope

RE-R5 identifies the full physical cokernel, the odd-phase cokernel, and the
weighted bridge-gauge cokernel. RE-R3 identifies the bridge numerator with
the Laurent evaluation, up to the explicit unit $3^{u-1}$. Together they
provide two structured representatives of the same obstruction:

```math
[2^{-L}]
\quad\text{and}\quad
\mathcal P_L(Y).
```

The constructions do not make an arbitrary ideal relation into a legal
bridge, and their abstract isomorphisms do not preserve positivity or sparse
support automatically. Those retained constraints are the reason not to
collapse immediately to $\mathbb Z/D\mathbb Z$.
