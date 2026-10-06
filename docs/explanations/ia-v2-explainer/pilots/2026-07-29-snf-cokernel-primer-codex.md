## §2. The cyclic operator and obstruction class

> **Status: Proved.** RE-R1. The cokernel isomorphism is a consequence of
> ML-R4 (cyclic Smith theorem). The carry class identity is an algebraic
> identity.

### From rational solutions to integer solutions

V1 associates to a rooted binary branch word
$w=(w_0,\ldots,w_{n-1})$ its length $n$, its number $u$ of one-bits, and

```math
z=n-u,
\qquad
D=2^n-3^u.
```

Throughout this section,

```math
1\leq u<n,
\qquad
D>0.
```

The composed branch map has the form

```math
2^nT_w(x)=3^ux+\rho(w),
```

where $\rho(w)$ is the V1 translation numerator. The two shortcut branches
and the explicit numerator are

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2},
\qquad
\rho(w)
=
\sum_{j=0}^{n-1}
w_j2^j3^{\sum_{m=j+1}^{n-1}w_m}.
```

The unique rational fixed coordinate is $x=\rho(w)/D$. The first integrality
question is therefore whether $D$ divides $\rho(w)$. The purpose of this
section is to place that scalar test inside the integer linear system for the
complete cyclic profile.

This requires a distinction that ordinary linear algebra can hide. If an
integer matrix $A$ has nonzero determinant, then $Ax=b$ has a unique solution
over $\mathbb Q$ for every $b\in\mathbb Z^n$. That solution need not belong to
$\mathbb Z^n$. The integer outputs of $A$ form

```math
A\mathbb Z^n
=
\{Ax:x\in\mathbb Z^n\}
\subseteq
\mathbb Z^n.
```

This subgroup is the **image lattice**. Here “lattice” means the set of all
integer combinations of a finite collection of vectors that are linearly
independent over $\mathbb Q$. When $A$ has full rank, $A\mathbb Z^n$ spans
$\mathbb Q^n$ but may omit integer points.

The columns of $A$ are its lattice generators: an integer vector
$x=(x_1,\ldots,x_n)^{\mathsf T}$ produces the integer combination
$x_1A_1+\cdots+x_nA_n$. Over $\mathbb Q$, rational coefficients allow these
columns to reach every rational point because $\det A\ne0$. Over $\mathbb Z$,
only integer coefficients are allowed. The difference is not rank or
dimension; both the image and the target have rank $n$. It is the arithmetic
spacing of one full-rank lattice inside the other.

The omitted points are organized into cosets. Two vectors
$b,b'\in\mathbb Z^n$ lie in the same coset when
$b-b'\in A\mathbb Z^n$. The quotient group

```math
\operatorname{coker}A
:=
\mathbb Z^n/A\mathbb Z^n
```

is the **cokernel** of $A$, and $[b]$ denotes the coset containing $b$. Its
basic interpretation is exact:

```math
[b]=0\text{ in }\operatorname{coker}A
\quad\Longleftrightarrow\quad
b\in A\mathbb Z^n
\quad\Longleftrightarrow\quad
Ax=b\text{ has an integer solution}.
```

Thus a cokernel class is not another approximation to a rational solution.
It records precisely the failure of the right-hand side to lie in the image
lattice.

### Integer changes of coordinates

To describe that quotient, one may change bases without changing the
underlying integer problem. An integer square matrix is **unimodular** when
its determinant is $1$ or $-1$. Its inverse is again an integer matrix, so it
maps $\mathbb Z^n$ bijectively to itself. The elementary unimodular operations
are:

- interchange two rows or two columns;
- multiply one row or column by $-1$;
- add an integer multiple of one row to another row, or of one column to
  another column.

Column operations change the basis in the domain. Row operations change the
basis in the target; when solving a displayed system, the same row operation
must also be applied to $b$. Consequently, replacing $A$ by $UAV$, with
$U,V$ unimodular, gives an isomorphic cokernel and an equivalent integer
solvability problem.

More explicitly,

```math
Ax=b
\quad\Longleftrightarrow\quad
UAVy=Ub,
\qquad
x=Vy.
```

The restriction to unimodular operations is essential. Dividing a row by
$2$, for example, is harmless over $\mathbb Q$ but is not an invertible
change of coordinates on $\mathbb Z^n$: it may introduce half-integers or
discard a divisibility condition. Smith reduction uses only operations that
can be reversed within the integer lattice.

The **Smith normal form** theorem says that every full-rank square integer
matrix can be reduced in this way to

```math
UAV
=
\operatorname{diag}(d_1,\ldots,d_n),
\qquad
d_i>0,
\qquad
d_1\mid d_2\mid\cdots\mid d_n.
```

The numbers $d_i$ are the invariant factors. In the diagonal coordinates,
the system consists of equations $d_ix_i=b_i'$. The corresponding quotient
therefore separates as

```math
\operatorname{coker}A
\cong
\bigoplus_{i=1}^n\mathbb Z/d_i\mathbb Z.
```

The direct-sum symbol means that one residue coordinate is retained for each
diagonal equation. The invariant factors are unique, although the sequence of
row and column operations used to reach them need not be.

A factor with $d_i=1$ contributes no obstruction. The product
$d_1\cdots d_n=|\det A|$ is the **index** of $A\mathbb Z^n$ in
$\mathbb Z^n$: the number of its cosets.

This diagonal description also explains why the cokernel is a complete
integral-solvability record. In Smith coordinates, $b'$ lies in the image
exactly when every $d_i$ divides the corresponding coordinate $b_i'$. Its
class retains precisely the remainders of those divisions. Transforming back
to the original coordinates may obscure the individual remainders, but it
does not lose them.

The determinant gives the number of cosets, but not normally their group
structure. For example,

```math
\operatorname{diag}(1,4)
\quad\text{and}\quad
\operatorname{diag}(2,2)
```

both have determinant $4$. Their cokernels are respectively
$\mathbb Z/4\mathbb Z$ and
$(\mathbb Z/2\mathbb Z)\oplus(\mathbb Z/2\mathbb Z)$. The first contains an
element of order $4$; the second does not. The special importance
of a Smith form $\operatorname{diag}(1,\ldots,1,D)$ is that it proves more
than a determinant calculation: it leaves exactly one cyclic obstruction
coordinate.

### A complete index-five model

Consider

```math
A=
\begin{pmatrix}
-3&2\\
2&-3
\end{pmatrix},
\qquad
\det A=5.
```

This is a two-dimensional model of the integer linear algebra. It is not the
Collatz operator introduced below. Its Smith reduction can be seen in full:

```math
\begin{pmatrix}-3&2\\2&-3\end{pmatrix}
\xrightarrow{R_1\leftarrow R_1+R_2}
\begin{pmatrix}-1&-1\\2&-3\end{pmatrix}
\xrightarrow{R_1\leftarrow-R_1}
\begin{pmatrix}1&1\\2&-3\end{pmatrix},
```

followed by

```math
\begin{pmatrix}1&1\\2&-3\end{pmatrix}
\xrightarrow{R_2\leftarrow R_2-2R_1}
\begin{pmatrix}1&1\\0&-5\end{pmatrix}
\xrightarrow{C_2\leftarrow C_2-C_1}
\begin{pmatrix}1&0\\0&-5\end{pmatrix}
\xrightarrow{R_2\leftarrow-R_2}
\begin{pmatrix}1&0\\0&5\end{pmatrix}.
```

Hence

```math
\operatorname{SNF}(A)=\operatorname{diag}(1,5),
\qquad
\operatorname{coker}A\cong\mathbb Z/5\mathbb Z.
```

There is also a direct coordinate on these five cosets. Define

```math
\lambda(x,y)=x-y\pmod5.
```

The columns $(-3,2)^{\mathsf T}$ and $(2,-3)^{\mathsf T}$ generate
$A\mathbb Z^2$, and both have $\lambda$-value zero. Thus $\lambda$ is constant
on every coset. It takes all five values, while the image lattice has index
five, so it labels the cosets exactly.

Geometrically, the two column vectors span a fundamental parallelogram of
area $|\det A|=5$. It contains one representative for each of the five
cosets, up to the usual choice of boundary. The residue $\lambda$ names those
cosets without requiring a particular parallelogram: moving by either lattice
generator leaves $x-y\bmod5$ unchanged.

For $b=(1,0)^{\mathsf T}$, the unique rational solution is

```math
A^{-1}b=
\begin{pmatrix}-3/5\\-2/5\end{pmatrix}.
```

The residue $\lambda(b)=1$ records why no integer solution exists. For
$b=(1,1)^{\mathsf T}$, by contrast, $\lambda(b)=0$ and
$A(-1,-1)^{\mathsf T}=b$. The residue vanishes exactly when this
right-hand side belongs to the image lattice.

![The toy image lattice and its five cosets, the complete Smith reduction, and a separate bridge to the physical row $(5,3)$ operator.](../figures/fig_snf_steps.png)

*Figure 2. Smith reduction and the index-five quotient. The lattice panel and
the residue $x-y\bmod5$ belong to the toy $2\times2$ matrix; they are not a
picture of the physical operator $A_w$. The lower panel displays every
unimodular step leading to $\operatorname{diag}(1,5)$. The physical panel
uses the separate theorem ML-R4. The determinant gives the index in each
example, while the Smith form determines the quotient structure.*

### The cyclic branch operator

For the rooted word $w$, write
$\mathbf w=(w_0,\ldots,w_{n-1})^{\mathsf T}$ and define
$A_w:\mathbb Z^n\to\mathbb Z^n$ by

```math
(A_wv)_j
=
2v_{j+1}-3^{w_j}v_j,
\qquad
j\pmod n.
```

The cyclic index means that the last equation contains $2v_0$. If
$w_j=0$, the diagonal coefficient in row $j$ is $-1$; if $w_j=1$, it is
$-3$. The equation

```math
A_wx=\mathbf w
```

is exactly the collection of shortcut branch relations

```math
2x_{j+1}=3^{w_j}x_j+w_j
```

around one complete cycle. Because $D\ne0$, it always has a unique rational
solution. Its integral solvability is the issue.

The vector $x=(x_0,\ldots,x_{n-1})^{\mathsf T}$ is the complete cyclic
profile, not only its initial coordinate. Eliminating
$x_1,\ldots,x_{n-1}$ from these equations recovers the V1 scalar relation
$Dx_0=\rho(w)$. The matrix formulation keeps all phase equations visible;
Smith form then determines whether their unique rational solution belongs to
the full integer lattice.

ML-R4 gives the special Smith form

```math
\operatorname{SNF}(A_w)
=
\operatorname{diag}(1,\ldots,1,|D|).
```

The Smith theorem itself holds for every nonempty binary word. In the
positive-$D$ scope used here it gives

```math
\operatorname{coker}A_w
\cong
\mathbb Z/D\mathbb Z.
```

All but one invariant factor are $1$. The full $n$-coordinate integer
solvability problem therefore has one remaining congruence coordinate.

That coordinate can be written explicitly. For $b\in\mathbb Z^n$, set

```math
\lambda_w(b)
=
\sum_{j=0}^{n-1}
2^j3^{\sum_{m=j+1}^{n-1}w_m}b_j.
```

The power $2^j$ records the phase position, while the power of $3$ counts the
one-bits still to come after that position. These are the same weights that
form $\rho(w)$.

If $b=A_wv$, the terms telescope around the cyclic index and give

```math
\lambda_w(A_wv)
=
(2^n-3^u)v_0
=
Dv_0.
```

It follows that $\lambda_w(b)\bmod D$ is unchanged when an element of
$A_w\mathbb Z^n$ is added to $b$. It therefore descends to a homomorphism

```math
\overline\lambda_w:
\operatorname{coker}A_w
\longrightarrow
\mathbb Z/D\mathbb Z.
```

Its coefficient of $b_{n-1}$ is $2^{n-1}$, which is invertible modulo the
odd number $D$. The map is therefore onto. ML-R4 shows that its source and
target both have $D$ elements, so it is an isomorphism.

The character $\overline\lambda_w$ plays the same role as $x-y\bmod5$ in the
toy model. It is not an additional obstruction placed on top of the
cokernel. It is a chosen scalar coordinate on that cokernel, adapted to the
ordered word $w$ and to the elimination that begins at phase zero.

### The obstruction and carry coordinates

RE-R1 defines the cyclic obstruction class by

```math
\mathfrak o(w)
:=
[\mathbf w]
\in
\operatorname{coker}A_w.
```

By the defining property of a cokernel,

```math
\mathfrak o(w)=0
\quad\Longleftrightarrow\quad
A_wx=\mathbf w\text{ has an integral solution}.
```

Iterating the branch equations once around the cycle gives
$Dx_0=\rho(w)$. Conversely, when $\rho(w)/D$ is integral, the branch
recurrences propagate it to an integral cyclic profile. This is ML-R5, and
it yields

```math
\mathfrak o(w)=0
\quad\Longleftrightarrow\quad
D\mid\rho(w).
```

The explicit character recovers the V1 numerator:

```math
\overline\lambda_w(\mathfrak o(w))
=
\rho(w)\pmod D.
```

RE-R1 also supplies a distinguished carry coordinate for the same vanishing
obstruction. A rooted length-$n$ parity pattern selects one residue class of
starting integers modulo $2^n$; this is its parity cylinder. For the rotation
rooted at phase $j$, let $R_j\in[0,2^n)$ be the least representative of that
class. One shortcut branch removes one factor of $2$ from the modulus, so
$T_{w_j}(R_j)$ and the next least representative may differ by a multiple of
$2^{n-1}$. The integer $\kappa_j$ recording that difference is defined by

```math
R_{j+1}
=
T_{w_j}(R_j)+\kappa_j2^{n-1}.
```

Multiplying by $2$ and collecting all phases gives

```math
A_wR=\mathbf w+2^n\kappa.
```

If the residue lifts are changed by $2^nz$, then $\kappa$ changes by
$A_wz$. Hence its cokernel class

```math
\mathfrak c(w)
:=
[\kappa]
\in
\operatorname{coker}A_w
```

does not depend on those lift choices. Taking classes in the displayed
identity gives

```math
\mathfrak o(w)=-2^n\mathfrak c(w).
```

Since $D$ is odd, multiplication by $2^n$ is invertible on
$\mathbb Z/D\mathbb Z$. The obstruction class and the carry class therefore
vanish simultaneously. They contain the same class-level information, while
the bounded entries and threshold pattern of the distinguished carry vector
$\kappa$ retain additional representative-level geometry.

### Row $(5,3)$

For $(n,u)=(5,3)$, one has $z=2$ and

```math
D=2^5-3^3=5.
```

The mechanical rooted word $w=(1,1,0,1,0)$ gives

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

The three one-bits contribute $9$, $6$, and $8$ to the translation
numerator, so

```math
\rho(w)=23,
\qquad
23\bmod5=3.
```

Under $\overline\lambda_w$, the obstruction class is therefore the nonzero
class $[3]\in\mathbb Z/5\mathbb Z$. This particular mechanical word is not
integer admissible and cannot be the parity word of an integer Collatz
cycle. ML-R4 gives the same cyclic order-five cokernel structure for every
word on this row, but the residue $[3]$ and this conclusion concern the
displayed word.

ML-R4 and RE-R1 have now organized the complete integral lattice obstruction
for $A_wx=\mathbf w$ as either one cyclic cokernel class or one scalar
congruence. They have not strengthened the condition $D\mid\rho(w)$, and
they do not by themselves exclude a new family of cycles. Their role is to
give a common exact coordinate against which the later, more structured
representatives can be compared.
