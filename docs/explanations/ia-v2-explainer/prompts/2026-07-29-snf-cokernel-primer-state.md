# State packet: IA V2 §2 primer pilot

Date: 2026-07-29

This packet is complete for the requested drafting task. No repository access,
prior conversation, or unstated notation may be assumed.

## 1. Document position and purpose

The document is a sequel explaining advanced integer-admissibility work on
the Collatz cycle problem. Its first part introduces a single integral
obstruction class and then develops several equivalent coordinates for it.
Section 2 is the first technical section. It must establish the integer-linear
algebra needed for the rest of Part I.

The section to draft is:

```markdown
## §2. The cyclic operator and obstruction class

> **Status: Proved.** RE-R1. The cokernel isomorphism is a consequence of
> ML-R4 (cyclic Smith theorem). The carry class identity is an algebraic
> identity.
```

The finished explainer is intended for a colleague who knows ordinary linear
algebra and only the basic ideas of groups and rings. It should resemble a
professional research explanation, not a textbook exercise set. The
foundational explanation is expected to occupy most of this section.

## 2. V1 handoff and common symbols

A rooted binary branch word is

```math
w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n.
```

Its length is $n$, it has $u$ one-bits, and

```math
1\leq u<n,\qquad z=n-u,\qquad D=2^n-3^u>0.
```

The shortcut branch maps are

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

The rooted translation numerator is

```math
\rho(w)
=
\sum_{j=0}^{n-1}
w_j2^j3^{\sum_{m=j+1}^{n-1}w_m},
```

and the composed branch map satisfies

```math
2^nT_w(x)=3^ux+\rho(w).
```

The candidate fixed coordinate is therefore $\rho(w)/D$. The divisibility
$D\mid\rho(w)$ is the familiar scalar integrality condition from V1.

## 3. Integer-linear-algebra model

Over $\mathbb Q$, an invertible integer matrix has a unique solution for every
rational right-hand side. Over $\mathbb Z$, the same matrix generally maps
$\mathbb Z^n$ to a proper sublattice, so an integer right-hand side need not
have an integer preimage.

Use the toy matrix

```math
A=
\begin{pmatrix}
-3&2\\
2&-3
\end{pmatrix},
\qquad
\det A=5.
```

This is only a low-dimensional integer-linear-algebra model. It is not the
physical Collatz matrix $A_w$ introduced later.

The following are legal elementary integer row or column operations:

- interchange two rows or two columns;
- multiply a row or column by $-1$;
- add an integer multiple of one row to another row, or of one column to
  another column.

Each operation is multiplication by a unimodular integer matrix, meaning an
integer matrix with determinant $\pm1$ and therefore an integer inverse.

Use this exact Smith reduction:

```math
\begin{pmatrix}-3&2\\2&-3\end{pmatrix}
\xrightarrow{R_1\leftarrow R_1+R_2}
\begin{pmatrix}-1&-1\\2&-3\end{pmatrix}
\xrightarrow{R_1\leftarrow-R_1}
\begin{pmatrix}1&1\\2&-3\end{pmatrix}
```

```math
\xrightarrow{R_2\leftarrow R_2-2R_1}
\begin{pmatrix}1&1\\0&-5\end{pmatrix}
\xrightarrow{C_2\leftarrow C_2-C_1}
\begin{pmatrix}1&0\\0&-5\end{pmatrix}
\xrightarrow{R_2\leftarrow-R_2}
\begin{pmatrix}1&0\\0&5\end{pmatrix}.
```

Thus $\operatorname{SNF}(A)=\operatorname{diag}(1,5)$.

For a full-rank square integer matrix, Smith normal form has diagonal entries

```math
d_1,\ldots,d_n>0,
\qquad
d_1\mid d_2\mid\cdots\mid d_n,
```

and

```math
\mathbb Z^n/A\mathbb Z^n
\cong
\bigoplus_{i=1}^n\mathbb Z/d_i\mathbb Z.
```

Factors with $d_i=1$ are trivial. The product of the invariant factors is
$|\det A|$, which is also the index of the image lattice $A\mathbb Z^n$ in
$\mathbb Z^n$.

Determinant alone does not normally determine the cokernel. For example,

```math
\operatorname{diag}(1,4)
\quad\hbox{and}\quad
\operatorname{diag}(2,2)
```

both have determinant $4$, but their cokernels are respectively
$\mathbb Z/4\mathbb Z$ and
$(\mathbb Z/2\mathbb Z)\oplus(\mathbb Z/2\mathbb Z)$.

For the toy matrix, define

```math
\lambda(x,y)=x-y\pmod5.
```

The two image generators, the columns $(-3,2)^{\mathsf T}$ and
$(2,-3)^{\mathsf T}$, both have $\lambda$-value $0$. The map $\lambda$ is
surjective, so it labels the five cosets of $A\mathbb Z^2$ in
$\mathbb Z^2$ and induces the isomorphism

```math
\mathbb Z^2/A\mathbb Z^2\cong\mathbb Z/5\mathbb Z.
```

For $b=(1,0)^{\mathsf T}$, the rational solution is
$A^{-1}b=(-3/5,-2/5)^{\mathsf T}$ and
$\lambda(b)=1$, so there is no integer solution. For
$b=(1,1)^{\mathsf T}$, $\lambda(b)=0$ and
$A(-1,-1)^{\mathsf T}=b$, so the class vanishes and an integer solution
exists.

## 4. Physical cyclic operator and exact imports

For the rooted word $w$, define the physical cyclic branch operator
$A_w:\mathbb Z^n\to\mathbb Z^n$ by

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j,
\qquad j\pmod n.
```

In the corresponding matrix, row $j$ has diagonal entry
$-3^{w_j}$, entry $2$ in the cyclic next-position column, and zeros
elsewhere.

### ML-R4 — cyclic Smith normal form

For every nonempty binary word,

```math
\operatorname{SNF}(A_w)
=
\operatorname{diag}(1,\ldots,1,|D|).
```

Consequently,

```math
\mathbb Z^n/A_w\mathbb Z^n
\cong
\mathbb Z/|D|\mathbb Z.
```

In the present positive-$D$ scope this is $\mathbb Z/D\mathbb Z$. ML-R4 is
proved by determinant divisors: all Smith factors except the last are $1$,
and the product of the factors is $|D|$.

### ML-R5 — complete lattice-membership obstruction

Let

```math
\mathbf w=(w_0,\ldots,w_{n-1})^{\mathsf T}.
```

Then

```math
A_wx=\mathbf w
```

has an integral solution if and only if

```math
D\mid\rho(w).
```

Solving the branch equations once around the cycle gives
$Dx_0=\rho(w)$. Conversely, an integral $x_0=\rho(w)/D$ propagates through
the adjacent branch recurrences to an integral cyclic solution.

### RE-R1 — obstruction and carry classes

Define

```math
\mathfrak o(w)
:=
[\mathbf w]
\in
\operatorname{coker}A_w.
```

Then

```math
\mathfrak o(w)=0
\Longleftrightarrow
D\mid\rho(w).
```

For any $b\in\mathbb Z^n$, define

```math
\lambda_w(b)
=
\sum_{j=0}^{n-1}
2^j3^{\sum_{m=j+1}^{n-1}w_m}b_j.
```

Reduction modulo $D$ induces an isomorphism

```math
\overline\lambda_w:
\operatorname{coker}A_w
\overset{\sim}{\longrightarrow}
\mathbb Z/D\mathbb Z.
```

It sends the obstruction class to the familiar numerator:

```math
\overline\lambda_w(\mathfrak o(w))
=
\rho(w)\pmod D.
```

Let $R=(R_0,\ldots,R_{n-1})^{\mathsf T}$ be the vector of canonical least
parity-cylinder residues, and define the canonical carry representative
$\kappa=(\kappa_j)_j$ by

```math
R_{j+1}
=
T_{w_j}(R_j)+\kappa_j2^{n-1}.
```

Then

```math
A_wR=\mathbf w+2^n\kappa.
```

Therefore the lift-independent carry class

```math
\mathfrak c(w)
:=
[\kappa]
\in
\operatorname{coker}A_w
```

satisfies

```math
\mathfrak o(w)=-2^n\mathfrak c(w).
```

Since $D$ is odd, multiplication by $2^n$ is a unit on
$\mathbb Z/D\mathbb Z$, so the obstruction and carry classes vanish
simultaneously. The bounded geometry of the distinguished carry vector
$\kappa$ is additional representative-level information, not information
contained in the abstract class alone.

## 5. Required worked example

Use row $(n,u)=(5,3)$, so $z=2$ and

```math
D=2^5-3^3=5.
```

For the mechanical word

```math
w=(1,1,0,1,0),
```

the cyclic operator is

```math
A_w=
\begin{pmatrix}
-3&2&0&0&0\\
0&-3&2&0&0\\
0&0&-1&2&0\\
0&0&0&-3&2\\
2&0&0&0&-1
\end{pmatrix}.
```

For this orientation,

```math
\det A_w=+5,
\qquad
\operatorname{SNF}(A_w)
=
\operatorname{diag}(1,1,1,1,5).
```

The translation numerator is

```math
\rho(w)=23,
\qquad
23\bmod5=3.
```

Thus

```math
\mathfrak o(w)
\longmapsto
[3]
\in
\mathbb Z/5\mathbb Z,
```

so the mechanical word on this row is not integer admissible and does not
give an integer Collatz cycle.

## 6. Figure and scope

The candidate section should include a callout for
`figures/fig_snf_steps.png`. The future figure will show:

1. the toy image lattice $A\mathbb Z^2\subset\mathbb Z^2$;
2. a fundamental parallelogram of index $5$;
3. the five cosets labeled by $x-y\bmod5$;
4. the complete Smith reduction of the toy matrix;
5. a final bridge to the Smith form of the physical $(5,3)$ operator.

The caption must distinguish the toy matrix from $A_w$ and must not suggest
that determinant alone determines Smith form.

The section’s closing scope statement must say:

- ML-R4 and RE-R1 organize the complete integral lattice obstruction into one
  cyclic class or one congruence;
- they do not produce an obstruction stronger than $D\mid\rho(w)$;
- the construction is algebraic infrastructure, not a new exclusion of a
  cycle family.

## 7. Source provenance

The exact mathematical imports above come from:

- ML-R4 through ML-R6 in the canonical cycle-bounds results;
- RE-R1 in the canonical Resonant-Extension results;
- the corrected current V2 explainer example for row $(5,3)$.

No empirical or computer-assisted claim is used in this section.
