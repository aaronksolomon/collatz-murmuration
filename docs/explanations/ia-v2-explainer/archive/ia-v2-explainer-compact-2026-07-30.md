<!-- Archived on 2026-07-30 immediately before expanded assembly. Relative figure paths point to the accompanying dated snapshot. -->

# Integer Admissibility: A Second Look

**Resonant Extension, Polynomial Obstructions, and Transverse Connections**

**Author:** Aaron Kyle Solomon

---

> **How to read this document.** This is a sequel to the V1 explainer
> *Collatz Cycle Obstructions via Integer Admissibility*. That document built up
> the AB mechanical framework and several serial obstructions; this one starts
> where V1 ends, identifies a common algebraic core among several of those tests,
> and extracts concrete cycle constraints from it. Familiarity with parity words,
> the translation numerator $\rho(w)$, and the mechanical floor is assumed.
> Figures are generated from `generate_figures.py`.

---

<a id="section-1"></a>

## §1. Orientation

> **Status: Proved framework.** The unification claim in this section is
> RE-R6, fully proved. The three parts of this document develop proved machinery.
> Open problems are identified in §14.

### Where V1 ended

V1 built up a sequence of increasingly sharp obstructions to an integer Collatz
cycle with parity word $w$ of length $n$ and odd-step count $u$:

- The **AB mechanical necklace** established the minimax floor $m_{\mathrm{mech}}$ and the
  near-critical row strip that surviving cycles must inhabit.
- The **triangular address** and **shadow decomposition** translated cycle arithmetic
  into a shadow-transport picture, routing the word into specific parent-anchor cells.
- The **selector-phase program** (frozen) attempted to import any cycle word into an
  AB-stable branch and derive a contradiction from lift-zero / pullback-fence structure.
- The **AB mechanical proof** routes the specific AB necklace through Layers 0–2, with
  Layer 2 closure conditional on named debts.

Each barrier adds a restriction, but the barriers look like separate mechanisms: the
carry mismatch does one thing, the shadow-minimum position does another, the AB floor
does a third. The natural question — can they be combined to close the cycle problem —
ran into exactly this fragmentation.

### The unification insight

The ABC → RE handoff (July 2026) identified a common arithmetic core inside several
of those apparently separate tests: a single rank-one resonant extension class.

The precise statement is RE-R6: the cokernel class of $A_w$, the monodromy extension
class, the odd-phase class, the bridge gauge class, the Laurent section, and the carry
class are all coordinates of one object $\mathfrak{o}(w)$. They vanish simultaneously,
under exactly one condition:

$$\mathfrak{o}(w) = 0 \iff D \mid \rho(w).$$

These six class-level tests therefore cannot be counted as independent obstructions.
Their distinguished representatives are not interchangeable, however: carry bounds,
bridge positivity, sparse Laurent support, and the canonical-root refinement remain
different sources of information. The triangular-address, shadow, and selector
programs from V1 also retain claims and debts beyond RE-R6.

### Three-part roadmap

This document develops three bodies of machinery, each attacking the cycle problem
from the unified obstruction class.

**Part I — Resonant Extension (§§2–6).** Define the obstruction class precisely
through its six equivalent realizations. The workhorse examples are row $(5,3)$ for
the matrix picture and row $(8,5,3)$ for the Knight ring.

**Part II — Polynomial Realization (§§7–10).** Pick one realization — the bridge
gauge / Laurent section — and work out its polynomial form. The boundary polynomial
$Q_L^\partial$ and its integral quotient $B_{Q_L^\partial}$ turn admissibility into a
concrete polynomial identity; the separate positive-profile quotient
$B_{\mathcal V_L}$ recovers the orbit. This is the content of the V2 manuscript.
Worked example: the bridge $L=(0,0,1,0,1,0)$ on row $(8,5,3)$ (with the terminal
anchor shown) threads through Part II.

**Part III — Resonant Transfer (§§11–13).** Extend the machinery to all rows by
replacing the single Knight ring $\mathscr{K}_{n,u}$ with a twisted-sheet ring
$\mathscr{K}_d$. Worked example: row $(6,2)$ with $d=2$, $D=55=5 \cdot 11$.

![Framework overview: selected V1 class-level tests meet in the RE obstruction class, with V2 and RT developments alongside.](ia-v2-explainer-compact-2026-07-30/figures/fig01_arc_overview.png)

*Figure 1. Framework overview. RE identifies six exact realizations of
$\mathfrak{o}(w)$ without collapsing their representative-level geometry. Part II
develops the coprime polynomial boundary; Part III adds the transverse sheet
coordinate required on noncoprime rows.*

---

## Part I — Resonant Extension: The Unified Obstruction

<a id="section-2"></a>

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

![The toy image lattice and its five cosets, the complete Smith reduction, and a separate bridge to the physical row $(5,3)$ operator.](ia-v2-explainer-compact-2026-07-30/figures/fig_snf_steps.png)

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

---

<a id="section-3"></a>

## §3. Monodromy splitting

> **Status: Proved.** RE-R2. The monodromy matrix identity and the Ext class
> identification are algebraic. The equivalence with integer admissibility is proved.

### Integral splitting coordinate

The relevant object is a short exact sequence of $\mathbb Z[T]$-modules, not merely
of abelian groups. Its class records whether the filtered rank-two lattice admits a
$T$-equivariant integral section. Rational splitting is automatic; integral splitting
is the arithmetic condition.

### The triangular monodromy

Build $M_w$ by composing the two elementary Collatz matrices step by step:

$$B_0 = \begin{pmatrix}1&0\\0&2\end{pmatrix}, \quad
  B_1 = \begin{pmatrix}3&1\\0&2\end{pmatrix}, \quad
  M_w = B_{w_{n-1}} \cdots B_{w_0}.$$

The product is always upper triangular:

$$M_w = \begin{pmatrix} 3^u & \rho(w) \\ 0 & 2^n \end{pmatrix}.$$

The diagonal entries are the same $3^u$ and $2^n$ that appear in the cycle equation;
the upper-right entry is exactly the translation numerator $\rho(w)$.

### The extension and its Ext class

The pair $(\mathbb{Z}^2, M_w)$ is a $\mathbb{Z}[T]$-module where $T$ acts by $M_w$.
It sits in a short exact sequence of $\mathbb{Z}[T]$-modules:

$$0 \longrightarrow \mathbb{Z}_{3^u} \longrightarrow (\mathbb{Z}^2, M_w) \longrightarrow \mathbb{Z}_{2^n} \longrightarrow 0,$$

where $\mathbb Z_a$ denotes the rank-one module on which $T$ acts by $a$.
The Ext class of this extension lives in
$\mathrm{Ext}^1_{\mathbb{Z}[T]}(\mathbb{Z}_{2^n},\mathbb{Z}_{3^u}) \cong \mathbb{Z}/D\mathbb{Z}$,
and is represented by $\rho(w) \bmod D$.

### Splitting is integer admissibility

The extension splits (as $\mathbb{Z}[T]$-modules) iff there is an integral change
of basis conjugating $M_w$ to diagonal form:

$$U_x^{-1} M_w U_x = \mathrm{diag}(3^u,\, 2^n), \quad
  U_x = \begin{pmatrix}1&x\\0&1\end{pmatrix}, \quad x = \frac{\rho(w)}{D}.$$

The splitting parameter $x$ must be an integer. Computing the upper-right entry of
the conjugated matrix:

$$M_w U_x = \begin{pmatrix}3^u & 3^u x + \rho(w) \\ 0 & 2^n\end{pmatrix}, \qquad
  U_x^{-1} M_w U_x = \begin{pmatrix}3^u & \rho(w)+(3^u-2^n)x \\ 0 & 2^n\end{pmatrix}.$$

The off-diagonal entry is $\rho(w) - Dx$. This vanishes iff $x = \rho(w)/D \in \mathbb{Z}$, i.e., iff $D \mid \rho(w)$.

**RE-R2:** $w$ is integer admissible $\iff$ the monodromy extension splits by an
integral unipotent conjugacy, $\iff$ $D \mid \rho(w)$, $\iff$ $\mathfrak{o}(w) = 0$.

The word "integral" is essential: rational splitting ($x \in \mathbb{Q}$) is always
possible, but only integer splitting forces a genuine Collatz cycle.

### Worked example: row $(n,u,z)=(8,5,3)$

Row $(n,u)=(8,5,3)$, $z=3$, $D=2^8-3^5=256-243=13$.
The mechanical word has translation numerator $\rho=M_{5,3}$. Since $D=13$ and
the mechanical orbit is not an integer Collatz cycle,
$M_{5,3} \bmod 13 \neq 0$: the monodromy extension for the mechanical word does not split
integrally. Any admissible word on this row must have $\rho(w) \equiv 0 \pmod{13}$.

![Two-panel monodromy splitting diagram: non-split (ρ ≢ 0) vs split (D | ρ).](ia-v2-explainer-compact-2026-07-30/figures/fig03_monodromy_splitting.png)

*Figure 3. Integral monodromy splitting. The allowed unipotent conjugacies translate
the upper-right entry through the arithmetic progression $\rho(w)-Dx$. The progression
reaches zero exactly when $D\mid\rho(w)$; a rational zero outside the integral lattice
does not split the original extension.*

---

<a id="section-4"></a>

## §4. The Knight toric ring

> **Status: Proved.** RE-R4. The ring isomorphism is proved via Bézout-based
> evaluation. The ideal membership criterion is a theorem.

### Quotient-ring coordinate

In the polynomial quotient, $Y^u=2$ reduces nonnegative powers to a rank-$u$ integer
basis. RE works in the two-relation Laurent quotient because the lifted-height section
has negative exponents; there both $2=Y^u$ and $3=Y^n$ are units. Coprimality then
pins $Y$ to a single residue class modulo $D$.

### The ring

For a coprime row $\gcd(n,u)=1$, define the **Knight toric ring**:

$$\mathscr{K}_{n,u} = \mathbb{Z}[Y,Y^{-1}]\big/(Y^u-2,\, Y^n-3\big).$$

The name comes from the two toric constraints: $Y^u=2$ and $Y^n=3$. Together they
define a unique element $\gamma \in \mathbb{Z}/D\mathbb{Z}$ satisfying both — the
**Knight unit**.

The V2 manuscript calls this same distinguished unit $\xi$; Part II follows that name
to avoid a collision with the zero-gap vector $\boldsymbol\gamma$.

### The Knight unit

Since $\gcd(n,u)=1$, the Bézout relation $su - kn = 1$ has integer solutions.
The Knight unit is

$$\gamma = 2^s \cdot 3^{-k} \bmod D,$$

where $3^{-k}$ denotes the modular inverse of $3^k$ in $\mathbb{Z}/D\mathbb{Z}$.

It satisfies $\gamma^u = 2$ and $\gamma^n = 3$ in $\mathbb{Z}/D\mathbb{Z}$. For the
first: $su-kn=1$ gives $su=1+kn$, so $su-1=kn$, hence $2^{su-1} = (2^n)^k \equiv (3^u)^k = 3^{ku}
\pmod{D}$ (using $2^n \equiv 3^u \pmod{D}$), and therefore $\gamma^u = 2^{su}3^{-ku} = 2 \cdot 2^{su-1}\cdot 3^{-ku} \equiv 2
\pmod{D}$. The second identity is symmetric.

**RE-R4:** Evaluation at $Y=\gamma$ gives
$\mathscr{K}_{n,u}\cong\mathbb Z/D\mathbb Z$. For any integer lift
$\widetilde\gamma$ of $\gamma$, the ideals agree:
$(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma)$ in $\mathbb Z[Y,Y^{-1}]$.

Consequently, for any Laurent polynomial $Q$:

$$Q(\gamma) \equiv 0 \pmod D \iff Q \in (Y^u-2,\, Y^n-3) \iff Q = (Y^u-2)A + (Y^n-3)B.$$

This is the **ideal membership test**: evaluating at the Knight unit $\gamma$ checks
divisibility in the toric ring.

### Worked example: row $(8,5,3)$

Take the Bézout pair $(s,k)=(5,3)$, since $5s-8k=1$. Then

$$\gamma = 2^5 \cdot 3^{-3} \bmod 13.$$

Since $3^3\equiv1$ and $2^5\equiv6\pmod{13}$, one gets
$\gamma=6$. Directly,

$$6^5\equiv2,\qquad6^8\equiv3\pmod{13}.$$

The Knight unit is $\gamma = 6$. The ring $\mathscr{K}_{8,5} \cong \mathbb{Z}/13\mathbb{Z}$.

![Powers of γ=6 mod 13 on a circle; 6^5≡2 and 6^8≡3 highlighted.](ia-v2-explainer-compact-2026-07-30/figures/fig04_knight_orbit.png)

*Figure 4. Knight orbit for row $(8,5,3)$. The $12$ powers of $\gamma=6$ in
$\mathbb{Z}/13\mathbb{Z}$ arranged clockwise. The $5$-th power ($\equiv 2$, blue) and
the $8$-th power ($\equiv 3$, orange) are highlighted — these are exactly the two
toric constraints $\gamma^u=2$ and $\gamma^n=3$.*

---

<a id="section-5"></a>

## §5. Bridge gauge and lifted height

> **Status: Proved.** RE-R3 and RE-R5. The Laurent section identity and the bridge
> gauge cokernel isomorphism are proved. The mechanical source character identities
> connect the AB mechanical numerator and root defect to the obstruction class.

Let $L$ be the legal canonical bridge of its rooted word $w(L)$, and write
$F(L)=\rho(w(L))$. The lifted-height identity is all-row; the evaluation criterion
below uses a coprime positive-$D$ row.

### Weighted-lattice coordinate

The bridge rescales the odd-phase lattice to
$\Lambda_L=D_L^{-1}\mathbb Z^u$, where
$D_L=\operatorname{diag}(2^{L_0},\ldots,2^{L_{u-1}})$. The candidate source becomes
$2^{-L}=(2^{-L_t})_t$, and its coset modulo $\mathcal G_a\Lambda_L$ is the bridge
gauge realization of the obstruction. This coordinate retains the nonnegative bridge
heights that disappear from the abstract cyclic cokernel.

### Lifted determinant height

For a bridge $L=(L_0,\ldots,L_{u-1}) \in \mathbb{Z}_{\geq 0}^u$ and the residue permutation
$r_t = tz \bmod u$, define the **lifted determinant height** at odd step $t$:

$$\mathfrak{h}_t = r_t + u L_t.$$

When $L=\mathbf{0}$ (the zero bridge, i.e., the mechanical orbit), $\mathfrak{h}_t = r_t$
runs through $\{0,\ldots,u-1\}$ in residue order. A nonzero bridge lifts some of these
heights by multiples of $u$, spreading the exponents above the mechanical band.

### The Laurent section

Define the **Laurent section**:

$$\mathcal{P}_L(Y) = \sum_{t=0}^{u-1} Y^{-\mathfrak{h}_t} \in \mathbb{Z}[Y,Y^{-1}].$$

**RE-R3:** $D \mid F(L) \iff \mathcal{P}_L(\gamma) \equiv 0 \pmod D$.

The Laurent section encodes the same admissibility condition as $F(L)$, but in the
language of the Knight ring: admissibility is the vanishing of a specific Laurent sum
at $\gamma$.

### Bridge gauge

The bridge gauge view (RE-R5) comes from eliminating the $z$ zero-step equations
from the system $A_wv=b$. The result is the odd-phase operator
$\mathcal B_{\boldsymbol\gamma}$ on $\mathbb Z^u$, with
$\operatorname{coker}\mathcal B_{\boldsymbol\gamma}\cong\operatorname{coker}A_w$.

On the weighted lattice $\Lambda_L = D_L^{-1}\mathbb{Z}^u$, where
$D_L = \mathrm{diag}(2^{L_0},\ldots,2^{L_{u-1}})$, the reduced operator $\mathcal{G}_a$
(the mechanical bridge gauge) acts and satisfies:

$$\mathrm{coker}\big(\mathcal{G}_a : \Lambda_L \to \Lambda_L\big) \cong \mathrm{coker}\,A_w.$$

The obstruction class is the coset $[2^{-L}] \in \Lambda_L / \mathcal{G}_a \Lambda_L$.

### Mechanical source character

The **mechanical source character** $\lambda_a$ is a functional connecting
the gauge structure to the numerical quantities from V1:

$$\lambda_a(2^{-L}) = F(L), \qquad
  \lambda_a(\mathbf{1}) = M_{u,z}, \qquad
  \lambda_a(\mathbf{1} - 2^{-L}) = \Delta_{\mathrm{AB}}^{\mathrm{root}}(L).$$

These are exact identities on the distinguished representatives. Reduction modulo
$D$ descends to the cokernel coordinate. The third identity makes the AB root defect
an affine complement of the candidate source relative to the mechanical source, not
another independent class obstruction.

### Worked example: row $(8,5,3)$, Example 3.6 bridge

Take the legal bridge $L=(0,0,1,0,1,0)$, where the last entry is the terminal anchor
$L_5=0$. The five cyclic coordinates $L_0,\ldots,L_4$ are those of Example 3.6 in
the manuscript. The residue permutation $r_t=3t\bmod5$ is:

| $t$ | $r_t = 3t\bmod5$ | $L_t$ | $\mathfrak{h}_t = r_t + 5L_t$ |
|-----|-------------------|--------|-------------------------------|
| 0   | 0                 | 0      | 0                             |
| 1   | 3                 | 0      | 3                             |
| 2   | 1                 | 1      | $1+5=6$                       |
| 3   | 4                 | 0      | 4                             |
| 4   | 2                 | 1      | $2+5=7$                       |

The mechanical case has heights $(0,3,1,4,2)$ — just the residue order. The bridge
lifts steps $t=2$ and $t=4$ by $5$, giving heights $(0,3,6,4,7)$.

![Two-panel bar chart: mechanical heights h_t = r_t vs bridge heights h_t = r_t + 5L_t for (8,5,3) Example 3.6.](ia-v2-explainer-compact-2026-07-30/figures/fig05_lifted_height.png)

*Figure 5. Lifted determinant heights for row $(8,5,3)$. Left: mechanical bridge
$L=\mathbf{0}$, heights $\mathfrak{h}_t = r_t \in \{0,1,2,3,4\}$. Right: Example 3.6
bridge $L=(0,0,1,0,1)$, heights $(0,3,6,4,7)$. Bridge-lifted steps ($L_t>0$) are
hatched, diamond-marked, and labeled by their $+5$ lift.*

---

<a id="section-6"></a>

## §6. Six equivalent realizations

> **Status: Proved.** RE-R6. All six realizations are proved equivalent. The
> master class-level unification is the central theorem of the RE framework.

### Class and representatives

RE-R6 is a class-level identification. It replaces six duplicate vanishing tests by
one, while preserving the reason for working with different representatives: each
coordinate exposes structure that the residue class alone does not retain.

### The table of realizations

At a canonical odd-step root, the following six objects realize the same obstruction
after the displayed natural identifications and unit rescalings:

| Realization | Object | Extra information |
|---|---|---|
| Cokernel class | $\mathfrak{o}(w) = [\mathbf{w}] \in \mathrm{coker}\,A_w$ | exact class label |
| Carry class | $\mathfrak{c}(w) = [\kappa]$, with $\mathfrak{o}(w) = -2^n\mathfrak{c}(w)$ | bounded 2-adic carry |
| Odd-phase class | $[\mathbf{1}] \in \mathrm{coker}\,\mathcal{B}_{\boldsymbol\gamma}$ | zero-gap structure |
| Bridge gauge class | $[2^{-L}] \in \Lambda_L/\mathcal{G}_a\Lambda_L$ | bridge height, positivity |
| Laurent section | $\mathcal{P}_L(\gamma) \equiv F(L)\cdot 3^{1-u} \pmod D$ | sparse lifted support |
| Monodromy Ext class | $\rho(w)\bmod D$ in $\mathrm{Ext}^1_{\mathbb Z[T]}\cong\mathbb Z/D\mathbb Z$ | triangular extension |

**RE-R6:** All six vanish simultaneously, iff $D \mid \rho(w)$.

### What the unification says — and does not say

Collapsing six barriers to one is not the same as solving the cycle problem. The
unification says: these barriers all witness the same non-vanishing of $\mathfrak{o}(w)$.
They are all asking the same yes/no question.

But the representative-level geometry remains distinct and useful:

- The **carry realization** retains bounded 2-adic data — the carry entries are small.
- The **bridge gauge** retains positivity — the nonnegative heights are constrained by bridge legality.
- The **Laurent section** retains sparsity — only $u$ terms appear in the sum.
- The **monodromy** retains the triangular structure — the extension height is $\rho(w)/D$.

Asking *which* coordinate system exposes the strongest constraints is not idle. Part II
is the answer for one specific application: the polynomial boundary $Q_L^\partial$ lives
in the bridge gauge / Laurent coordinate, and from there the packing and complexity
bounds flow naturally. Part III shows that the twisted-sheet ring extends the Knight
coordinate to non-coprime rows.

### The key conceptual shift

The RE framework identifies the exact six realizations above. It does not absorb every
V1 construction: triangular addresses, shadow transport, and selector geometry have
additional representative-level content and conditional debts. Within the RE list,
the productive question is which representative exposes a constraint that survives
the class-level identification.

![Hub-and-spoke diagram: obstruction class at center, six realizations as spokes.](ia-v2-explainer-compact-2026-07-30/figures/fig06_five_faces.png)

*Figure 6. Six exact realizations of the obstruction class $\mathfrak{o}(w)$. The
undirected links indicate equivalence of the vanishing tests; the outer labels record
representative-level information that is not erased by that equivalence.*

---

## Part II — The Polynomial Realization

*This part develops one specific coordinate of $\mathfrak{o}(w)$: the bridge gauge /
Laurent section. Starting from the lifted heights $\mathfrak{h}_t$, we build the
boundary polynomial $Q_L^\partial$ and use it to extract concrete cycle constraints.
The source is the V2 manuscript, §§2–6.*

Unless §10 explicitly says otherwise, fix a coprime positive-denominator row

$$\gcd(n,u)=1,\qquad 0<z=n-u<u,\qquad D=2^n-3^u>0,$$

and a nonzero legal bridge $L=(L_t)_{t=0}^{u}$ satisfying, for $0\leq t<u$,

$$L_0=L_u=0,\qquad L_t\in\mathbb Z_{\geq0},\qquad
L_{t+1}\leq L_t+a_t.$$

Here
$a_t=\lfloor (t+1)z/u\rfloor-\lfloor tz/u\rfloor$ is the mechanical increment and
$\gamma_t=a_t+L_t-L_{t+1}$ is the actual zero gap after odd step $t$.

<a id="section-7"></a>

## §7. Dyadic profile and boundary polynomial

> **Status: Proved.** Manuscript Theorem 3.1, Lemmas 3.2–3.5. Lossless boundary
> reconstruction, primitivity, support, and the admissibility criterion are proved.

### Linear plateau coordinate

The plateau count $K(L)$ is the number of maximal constant intervals of
$H_0,\ldots,H_{u-1}$ in the **linear** residue order. The endpoints are not
identified. The boundary has $K(L)-1$ interior transition coefficients and one
always-nonzero twisted closing coefficient, so its support has size $K(L)$.

### From heights to profile

Given a bridge $L$ with residue-order height profile $H_r = L_{\pi(r)}$ (where $\pi$
inverts $t \mapsto r_t = tz \bmod u$), let $M = \max_r H_r$ be the bridge height.
Define the **dyadic profile**:

$$d_r = 2^{M - H_r}.$$

This is always a positive power of $2$ (or $1$ if $H_r = M$). The profile polynomial is

$$\mathcal{V}_L(X) = \sum_{r=0}^{u-1} d_r X^{u-1-r}.$$

### The boundary polynomial

Take the twisted discrete derivative of $\mathcal{V}_L$:

$$Q_L^\partial = (2d_0 - d_{u-1}) + \sum_{r=1}^{u-1}(d_r - d_{r-1})X^{u-r}.$$

The coefficient of $X^{u-r}$ (for $r \geq 1$) is the jump $d_r - d_{r-1}$, and the
constant term involves the boundary wrap $2d_0 - d_{u-1}$.

**Boundary representation (Theorem 3.1):**

1. **Primitive.** $\mathrm{cont}(Q_L^\partial) = 1$: the content is $1$ because
   $\min_r d_r=1$ and the twisted boundary operator is unimodular, so it preserves
   content.

2. **Lossless with support $K$.** The map $L\mapsto Q_L^\partial$ is injective on
   legal bridges of the fixed row, $Q_L^\partial(1)=2^M$, and
   $\#\operatorname{supp}Q_L^\partial=K(L)$.

3. **Admissibility criterion.** With $\xi$ the V2 name for the Knight unit, in
   $\mathcal A=\mathbb Z[X]/(X^u-2)$:
   $$D\mid F(L)\iff Q_L^\partial(\xi)\equiv0\pmod D
   \iff Q_L^\partial=\mathfrak r_{n,u}B_{Q_L^\partial},$$
   where $\mathfrak{r}_{n,u} = 2X^z - 3$ is the transfer polynomial.

4. **Two quotient conclusions.** Integer admissibility also gives a distinct positive
   quotient $\mathcal V_L=\mathfrak r_{n,u}B_{\mathcal V_L}$. Under least period,
   $$B_{Q_L^\partial}=(X-1)B_{\mathcal V_L}\quad\text{in }\mathcal A,
   \qquad\#\operatorname{supp}B_{Q_L^\partial}=u.$$

The distinction between $B_{Q_L^\partial}$ and $B_{\mathcal V_L}$ is essential:
the first supports gap packing; the second is positive and recovers the orbit.

### Worked example: $(8,5,3)$, Example 3.6

Recall from §5: the cyclic coordinates are $(L_0,\ldots,L_4)=(0,0,1,0,1)$,
with terminal anchor $L_5=0$. The residue permutation is $r_t=(0,3,1,4,2)$,
inverse $\pi$: $\pi(0)=0,\, \pi(1)=2,\, \pi(2)=4,\, \pi(3)=1,\, \pi(4)=3$.

The height profile in residue order:

$$H_r = L_{\pi(r)}: \quad H_0=L_0=0,\; H_1=L_2=1,\; H_2=L_4=1,\; H_3=L_1=0,\; H_4=L_3=0.$$

Bridge height $M=1$. Dyadic profile: $d_r = 2^{1-H_r}$:

$$d_0=2, \quad d_1=1, \quad d_2=1, \quad d_3=2, \quad d_4=2.$$

Now apply the boundary formula — coefficient of $X^{u-r}$ is $d_r-d_{r-1}$ for $r\geq1$,
constant term is $2d_0-d_{u-1}$:

| $r$ | exponent $u-r$ | coefficient |
|-----|----------------|-------------|
| const | — | $2d_0-d_4 = 4-2=2$ |
| 1 | $X^4$ | $d_1-d_0 = 1-2=-1$ |
| 2 | $X^3$ | $d_2-d_1 = 0$ |
| 3 | $X^2$ | $d_3-d_2 = 1$ |
| 4 | $X^1$ | $d_4-d_3 = 0$ |

So

$$Q_L^\partial = 2 + X^2 - X^4.$$

Thus $\#\operatorname{supp}Q_L^\partial=K=3$, and
$Q_L^\partial(1)=2=2^M$ as required.

Evaluate at the distinguished unit $\xi=6$ (with
$6^2\equiv10$ and $6^4\equiv9\pmod{13}$):

$$Q_L^\partial(6) \equiv 2 + 10 - 9 = 3 \pmod{13}.$$

Nonzero — Example 3.6 is **not admissible**. The bridge cannot support a Collatz cycle
on row $(8,5,3)$.

![Three-panel figure: H_r bar chart, dyadic profile d_r, boundary polynomial Q coefficients.](ia-v2-explainer-compact-2026-07-30/figures/fig07_boundary_polynomial.png)

*Figure 7. Boundary polynomial construction for Example 3.6 on row $(8,5,3)$.
The linear residue-order profile has $K=3$ plateaux. Its twisted derivative is
$Q_L^\partial=2+X^2-X^4$; signs and zero coefficients are shown by both marker shape
and color.*

---

<a id="section-8"></a>

## §8. Integral factorization and orbit recovery

> **Status: Proved.** Manuscript Theorem 3.1 (parts 3–5) and Lemmas 4.1–4.4.
> The explicit inverse and the two quotient conclusions are proved.

### Algebraic inverse

For the coprime row fixed above,

$$\operatorname{Res}(X^u-2,2X^z-3)=\pm D.$$

Equivalently, evaluation at $\xi$ identifies
$\mathcal A/\mathfrak r_{n,u}\mathcal A$ with $\mathbb Z/D\mathbb Z$. Every
degree-$<u$ polynomial $Q$ satisfying $Q(\xi)=0$ therefore has a unique integral
quotient $B_Q$ with $Q=\mathfrak r_{n,u}B_Q$ in $\mathcal A$.

### The transfer polynomial and explicit inverse

In the ring $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$, the **transfer polynomial** is

$$\mathfrak{r}_{n,u} = 2X^z - 3.$$

Its key property: $\mathcal{A}/\mathfrak{r}_{n,u}\mathcal{A} \cong \mathbb{Z}/D\mathbb{Z}$,
because $\mathrm{Res}(X^u-2,\, 2X^z-3) = \pm D$ (the resultant is the obstruction
determinant). Admissibility is exactly $Q_L^\partial \in (\mathfrak{r}_{n,u})$ in $\mathcal{A}$.

The explicit inverse cofactor (called the repayment polynomial in the earlier RE
vocabulary) is the geometric sum

$$W = \sum_{k=0}^{u-1} 3^{u-1-k}(2X^z)^k.$$

It satisfies the exact identity $\mathfrak r_{n,u}W=D$ in $\mathcal A$.

For every degree-$<u$ polynomial $Q$ satisfying $Q(\xi)=0$, its quotient is
recovered by

$$D B_Q=[QW]_{X^u=2}.$$

Thus the same multiplication–reduction–division mechanism computes both
$B_{Q_L^\partial}$ and $B_{\mathcal V_L}$, but their inputs and conclusions differ.

### Orbit recovery

**Lemma 4.3 (orbit recovery).** On an integer-admissible bridge, write

$$\mathcal V_L=\mathfrak r_{n,u}B_{\mathcal V_L},\qquad
\eta_t=[X^{u-1-r_t}]B_{\mathcal V_L}.$$

The quotient $B_{\mathcal V_L}$ is coefficientwise positive and primitive, and

$$v_2(\eta_t) = M - L_t \geq 0,$$

so $x_t=\eta_t/2^{M-L_t}$ is a positive odd integer. The actual bridge zero gap
$\gamma_t=a_t+L_t-L_{t+1}$ appears in the recovered orbit recurrence:

$$2^{\gamma_t+1}x_{t+1}-3x_t=1,\qquad t\bmod u.$$

The bridge therefore determines the unique positive integral orbit realizing its word.
The boundary quotient is related but different:

$$B_{Q_L^\partial}=(X-1)B_{\mathcal V_L}\quad\text{in }\mathcal A$$

under the least-period hypothesis. Its coefficients are signed boundary differences,
not the recovered orbit values.

![Two synchronized quotient paths from the positive profile and boundary polynomial through the same integral inverse.](ia-v2-explainer-compact-2026-07-30/figures/fig08_repayment_circuit.png)

*Figure 8. Two synchronized integral-quotient paths. The positive profile produces
$B_{\mathcal V_L}$, whose exact $2$-adic valuations recover the orbit. Its twisted
boundary produces $B_{Q_L^\partial}$, whose least-period full support drives gap
packing. The vertical identities commute with the common inverse
$DB_Q=[QW]_{X^u=2}$.*

---

<a id="section-9"></a>

## §9. Gap packing and plateau complexity

> **Status: Proved.** Manuscript Theorem 5.1, Lemma 5.3, Corollary 5.7. The packing
> inequality is finite. Corollary 5.7 is an asymptotic statement under an explicit
> small-$\delta$ hypothesis; Corollary 5.8 verifies that hypothesis for hypothetical
> coprime cycle sequences using Laurent's two-logarithm estimate.

Write

$$Q=Q_L^\partial,\qquad B=B_{Q_L^\partial},\qquad
q_t=[X^{r_t}]Q,\qquad\beta_t=[X^{r_t}]B.$$

From this point through the packing theorem, assume least-period admissibility. That
hypothesis supplies the full support $\beta_t\ne0$ needed to convert divisibility into
a coefficient-size lower bound.

### Gap divisibility

Multiplying the boundary factorization in temporal residue order gives

$$q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.$$

If $q_{t+1}=\cdots=q_{t+\ell}=0$, iterating this recurrence and using
$\gcd(2,3)=1$ gives

$$3^\ell\mid\beta_t,\qquad |\beta_t|\geq3^\ell.$$

The second conclusion uses full support. The nonadmissible Example 3.6 from §7 is not
an instance of this lemma; it only illustrates the boundary construction.

### The packing inequality

Let $K = K(L)$ be the plateau count and $m_1, \ldots, m_K$ be the temporal gap
spacings between occupied sources of $Q_L^\partial$. The integrality of the $\beta_t$
values combined with Lemma 5.3 yields:

**Theorem 5.1 (packing inequality).** For every real $p\geq1$:

$$\|B\|_p^p \geq \sum_{i=1}^K \frac{3^{pm_i}-1}{3^p-1} \geq \frac{K}{3^p-1}(3^{pu/K}-1).$$

The second inequality is the convexity bound for $x\mapsto3^{px}$ subject to
$\sum_i m_i=u$. The product $\prod_i3^{m_i}=3^u$ is fixed; it is the sum of the
exponentials that is minimized by equal spacing.

The dyadic threshold layers also give

$$M\leq K-2,\qquad
\|Q\|_1\leq(K+1)2^{K-2}-K.$$

With $\delta=D/2^n$, the resulting finite necessary inequality is

$$3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta}\|Q\|_1
\leq
\frac{2}{3\delta}\big((K+1)2^{K-2}-K\big).$$

### Asymptotic plateau complexity

**Corollary 5.7 (plateau complexity).** Let
$(n_j,u_j,L_j)$ be coprime positive-denominator rows with nonzero least-period
integer-admissible legal bridges. If

$$u_j\longrightarrow\infty,\qquad
\log(1/\delta_j)=o(\sqrt{u_j}),\qquad
\delta_j=\frac{2^{n_j}-3^{u_j}}{2^{n_j}},$$

then

$$\liminf_{j\to\infty}\frac{K(L_j)}{\sqrt{u_j}}
\geq\sqrt{\log_2 3}\approx1.259.$$

Laurent's specialized lower bound for
$n\log2-u\log3$ implies
$\log(1/\delta_j)=O((\log u_j)^2)=o(\sqrt{u_j})$ for a hypothetical coprime cycle
sequence. It verifies the analytic hypothesis; it is not an upper bound on $F(L)$ or
on an orbit member. Neither Eliahou's length bound nor finite computational
verification is used in Corollary 5.7.

This is a family-level necessary condition with a vanishing error term, not a finite
horizontal exclusion line. It rules out asymptotically low-plateau families; it does
not exclude an individual bridge merely because $K/\sqrt u<1.259$.

![Cyclic occupied-source gaps, forced powers of three, and the asymptotic pressure balance.](ia-v2-explainer-compact-2026-07-30/figures/fig09_gap_complexity.png)

*Figure 9. Gap packing mechanism. An occupied-to-occupied spacing $m_i$ contains a
zero run that forces a geometric $3$-adic cascade in the full-support boundary
quotient. Convexity favors equal spacings. In the asymptotic balance
$K=c\sqrt u$, gap pressure $\log3/c$ meets dyadic boundary capacity $c\log2$ at
$c=\sqrt{\log_2 3}\approx1.259$; the conclusion remains conditional on the stated
sequence hypotheses.*

---

<a id="section-10"></a>

## §10. Low-rank exclusions

> **Status: Proved.** Manuscript Theorem 6.6. The zero bridge exclusion is an
> all-row conclusion. Its coprime singleton branch uses the finite plateau inequality,
> singleton primitivity, Eliahou's length bound, and Laurent's lower bound for
> $n\log2-u\log3$; its noncoprime branch is a separate cofactor argument.

### The zero bridge

The zero bridge $L = \mathbf{0}$ (all heights zero) has $M=0$ and $d_r=1$ for all $r$.
The boundary polynomial:

$$Q_0^\partial = 2\cdot1 - 1 + \sum_{r=1}^{u-1}(1-1)X^{u-r} = 1.$$

(The telescoping sum is zero; the constant term $2d_0-d_{u-1}=2-1=1$.)
In the coprime branch, $Q_0^\partial(\xi)=1$, which cannot vanish modulo $D>1$.
The exceptional equation $D=1$ forces
$(n,u)=(2,1)$ and yields only the trivial cycle $(1,2)$. If $\gcd(n,u)>1$, the zero
word is a proper power of the reduced-row zero word, and the reduced coprime exclusion
applies.

**Proposition 6.2 (zero bridge exclusion).** On every positive-denominator row, the
zero bridge encodes no nontrivial positive integer cycle.

### Singleton bridges

A **singleton bridge** has bridge height $1$ at exactly one temporal step $t_0$:
$L = e_{t_0}$ ($L_{t_0}=1$, all others $0$). The height profile in residue order
has $H_{r_{t_0}} = 1$ and $H_r = 0$ elsewhere. With $M=1$, the dyadic profile has
$d_{r_{t_0}} = 1$ and $d_r = 2$ elsewhere.

Here $p$ is a temporal index and $r_p=pz\bmod u$ is its residue index. In a coprime
row, legality is equivalent to $1\leq r_p<z$, and

$$Q_{e_p}^\partial=2-X^{u-r_p}+X^{u-r_p-1},\qquad
\|Q_{e_p}^\partial\|_1=4,\qquad K=3.$$

(Three nonzero coefficients; $\ell_1$ norm $= 2+1+1=4$.)

Every legal singleton word is primitive, so a singleton cycle would have least period
$n$ and the full-support packing theorem applies. Corollary 5.6 then gives

$$3^{\lceil u/3\rceil-1}<\frac{8}{3\delta},
\qquad\delta=\frac{D}{2^n}.$$

For the coprime branch, Eliahou's bound
$n\geq17{,}087{,}915$ and the cycle strip imply $u\geq8{,}543{,}958$. The displayed
finite inequality would make the positive linear form
$n\log2-u\log3$ exponentially small, contradicting Laurent's lower bound (the
manuscript proves the transparent sufficient contradiction for $u\geq10^6$).
For the separate noncoprime branch, put

$$d=\gcd(n,u),\qquad(n,u,z)=d(n_0,u_0,z_0),\qquad
\mathsf U=2^{n_0},\qquad\mathsf V=3^{u_0}.$$

The geometric cofactor

$$S_d=\sum_{j=0}^{d-1}\mathsf U^j\mathsf V^{d-1-j}$$

would have to divide a positive $2$-$3$ monomial. Since $S_d>1$ is coprime to both
$2$ and $3$, that is impossible.

**Theorem 6.6 (complete zero and singleton exclusion).** On every row with
$1\leq u<n$ and $2^n-3^u>0$, neither the zero bridge nor any legal singleton bridge
encodes a nontrivial positive integer Collatz cycle.

![Branching proof architecture for the all-row zero- and legal-singleton exclusions.](ia-v2-explainer-compact-2026-07-30/figures/fig10_exclusions.png)

*Figure 10. Complete low-rank exclusion architecture. The zero bridge separates into
the coprime boundary argument and the reduced-word argument. Singleton primitivity
first supplies least period; the proof then separates into the coprime
packing–Eliahou–Laurent contradiction and the noncoprime geometric-cofactor
contradiction. The two branches do not share a one-component boundary theorem.*

---

## Part III — Resonant Transfer: Transverse Connections

*Part II used coprimality to obtain one residue permutation and one distinguished
finite evaluation. Part III keeps the full rank-$u$ integral representative by adding
a cyclic sheet coordinate. RT-R1–RT-R4 establish the all-row formal algebra; RT-R5 is
the proved connector back to legal bridge and carry representatives. Signed boundaries
do not separately preserve positivity, support, or locality.*

<a id="section-11"></a>

## §11. The multi-row problem and the twisted-sheet ring

> **Status: Proved.** RT-R2 on every positive-$D$ row. The ring definition,
> unimodularity of $\Psi_d$, and the quotient isomorphism are proved.

### Reduced row and sheet coordinate

Put

$$d=\gcd(n,u),\qquad(n,u,z)=d(n_0,u_0,z_0),\qquad
\mathsf U=2^{n_0},\qquad\mathsf V=3^{u_0}.$$

The mechanical skeleton has reduced period $u_0$. In the concatenated endpoint-zero
reduced-block domain used by RT-R8 onward, the $d$ legal blocks may differ; identical
blocks give the exceptional proper-power case. The determinant factors as

$$D=\mathsf U^d-\mathsf V^d
=D_0S_d,\qquad
D_0=\mathsf U-\mathsf V,\qquad
S_d=\sum_{\sigma=0}^{d-1}\mathsf U^\sigma\mathsf V^{d-1-\sigma}.$$

RT-R6 later makes this an exact augmentation–cofactor extension

$$0\longrightarrow\mathbb Z/S_d\mathbb Z
\longrightarrow\mathbb Z/D\mathbb Z
\longrightarrow\mathbb Z/D_0\mathbb Z
\longrightarrow0,$$

which splits exactly when
$\gcd(D_0,S_d)=\gcd(D_0,d)=1$. The two factors are therefore linked levels of one
cyclic obstruction, not independent coordinates.

The formal variable $S$ shifts the integral sheet basis:
$S^\sigma Y^r\mapsto S^{\sigma+1}Y^r$. The relation $S^d=1$ closes that basis; it
does not declare $S$ to be one particular primitive complex root of unity.
After complexification, the characters $S=\zeta$ diagonalize the outer action with
factors $\mathsf U\zeta-\mathsf V$. The trivial character gives $D_0$; the product
over all nontrivial characters gives $S_d$ up to sign. Only for $d=2$ is that cofactor
a single nontrivial-character value.

### Why coprimality was needed — and what replaces it

In Parts I–II, $\gcd(n,u)=1$ ensured that the two toric constraints $Y^u=2$ and
$Y^n=3$ defined a unique simultaneous solution $\gamma$ in $\mathbb{Z}/D\mathbb{Z}$.
For $d=\gcd(n,u)>1$, the denominator factors:

$$D=D_0S_d,\qquad D_0=2^{n_0}-3^{u_0},\qquad
S_d=\frac D{D_0}.$$

The coprime construction collapses directly to the distinguished finite quotient.
For $d>1$, that single coordinate does not retain the rank-$u$ sheet structure needed
to transport representatives. The twisted-sheet ring does.

### The twisted-sheet ring

**RT-R2.** Choose $c,k \in \mathbb{Z}$ with $cu_0 + kz_0 = 1$ (Bézout on the reduced
row $(n_0,u_0)$). Define the **twisted-sheet ring**:

$$\mathscr{K}_d = \mathbb{Z}[S,S^{-1},Y]\big/(S^d-1,\; Y^{u_0}-2S^k\big).$$

This is a free abelian group of rank $du_0 = u$, with basis $S^\sigma Y^r$ for
$0 \leq \sigma < d$, $0 \leq r < u_0$. The sheet index $\sigma$ runs over
$\mathbb{Z}/d\mathbb{Z}$ and the position index $r$ runs over one fundamental period.

The **Knight intertwiner** $\Psi_d : \mathbb{Z}^u \to \mathscr{K}_d$ is a unimodular
abelian-group isomorphism (it permutes the basis). The element

$$h = 2S^c Y^{z_0} - 3 \in \mathscr{K}_d$$

satisfies $h \cdot \Psi_d(v) = \Psi_d(\mathcal{G}_a v)$: multiplication by $h$
intertwines with the mechanical bridge gauge operator on $\mathbb{Z}^u$.

The quotient $\mathscr{K}_d/h\mathscr{K}_d \cong \mathbb{Z}/D\mathbb{Z}$ for all $d \geq 1$.
This generalizes the formal integral obstruction in RE-R4 to every positive-$D$ row.
RT-R5 supplies the later legal representative connector; RT-R2 alone does not preserve
positivity coordinatewise.

For $d=1$: $\mathscr{K}_1=\mathbb Z[Y]/(Y^u-2)$ is the ambient
rank-$u$ coprime ring (not the same as $\mathscr{K}_{n,u}$, which is the finite
arithmetic quotient).

### Worked example: row $(6,2)$

Row $(n,u)=(6,2)$ is a compact algebraic example (outside the cycle-relevant strip):
$d=2$, $(n_0,u_0,z_0)=(3,1,2)$, $D_0=5$, $S_2=8+3=11$, and $D=55$.

Bézout for reduced row: $c\cdot1 + k\cdot2 = 1$ gives $c=1, k=0$.
The twisted-sheet ring:

$$\mathscr{K}_2 = \mathbb{Z}[S,S^{-1},Y]\big/(S^2-1,\; Y^1-2S^0\big) = \mathbb{Z}[S,S^{-1},Y]/(S^2-1,\; Y-2).$$

Since $Y=2$ in this ring, $\mathscr K_2=\mathbb Z[S]/(S^2-1)$ with integral basis
$(1,S)$.

The element $h = 2S^1 Y^2 - 3 = 2S \cdot 4 - 3 = 8S - 3$.

On the integral basis,

$$h\cdot1=-3+8S,\qquad h\cdot S=8-3S,$$

so multiplication by $h$ has matrix

$$\begin{pmatrix}-3&8\\8&-3\end{pmatrix},\qquad
\det=-55,\qquad\operatorname{SNF}=\operatorname{diag}(1,55).$$

Only after extending scalars and evaluating the two characters $S=\pm1$ does this
matrix diagonalize with eigenvalues $h(1)=5$ and $h(-1)=-11$. Their product is the
determinant; the integral Smith form gives
$\mathscr K_2/h\mathscr K_2\cong\mathbb Z/55\mathbb Z$. In this example
$\gcd(D_0,S_2)=\gcd(5,11)=1$, so the augmentation–cofactor extension happens to split.

![Schematic of two-sheet K_2 ring for (6,2).](ia-v2-explainer-compact-2026-07-30/figures/fig11_multisheet_ring.png)

*Figure 11. Integral and character coordinates for $\mathscr K_2$. Multiplication by
$h=8S-3$ first acts on the integral basis $(1,S)$ through the displayed integer
matrix and Smith form. The dashed character specialization over $\mathbb C$ then
produces the eigenvalues $5$ and $-11$; those values are not integral-basis products.*

---

<a id="section-12"></a>

## §12. Inner–outer Green factorization

> **Status: Proved.** RT-R3. The inner–outer factorization, the equation
> $hW=D$, and its exact integral divisibility criterion are proved.

### Two scales

The inner factor closes one reduced block of $u_0$ odd steps and lands on the outer
transfer element $\mathsf US-\mathsf V$. The outer factor closes the $d$-sheet circuit
and lands on $D$. For $d=1$ the outer factor is $1$, so this is exactly the coprime
inverse from Part II.

### The factored Green inverse

**RT-R3.** In $\mathscr K_d$, the total Green inverse factors as
$W=W_{\mathrm{in}}W_{\mathrm{out}}$, where:

$$W_{\mathrm{in}} = \sum_{j=0}^{u_0-1} 3^{u_0-1-j}(2S^c Y^{z_0})^j,$$

$$W_{\mathrm{out}} = \sum_{\sigma=0}^{d-1} (\mathsf{U}S)^\sigma \mathsf{V}^{d-1-\sigma}.$$

These satisfy exact factored identities:

$$h \cdot W_{\mathrm{in}} = \mathsf{U}S - \mathsf{V}, \qquad
  (\mathsf{U}S - \mathsf{V}) \cdot W_{\mathrm{out}} = D, \qquad
  h \cdot W = D.$$

The operational form is

$$hU=V\text{ for some }U\in\mathscr K_d
\iff WV\in D\mathscr K_d,$$

and then $U=WV/D$. This is the all-row integral-quotient test.

The **inner factor** $W_{\mathrm{in}}$ is a geometric sum over one fundamental period
($u_0$ odd steps). It is the exact analogue of the coprime inverse cofactor $W$
from Part II — it closes one period and lands on the outer transfer element $\mathsf{U}S-\mathsf{V}$.

The **outer factor** $W_{\mathrm{out}}$ runs around the $d$ sheets. It is the
geometric cofactor sum for the outer sheet operator $\mathsf{A}_d^{\mathrm{out}}$, whose
Smith normal form is $\mathrm{diag}(1,\ldots,1,D)$ (RT-R1 functorial transfer circuit).

### Connecting to the coprime case

When $d=1$: $W_{\mathrm{out}} = \mathsf{V}^0 = 1$, and $W_{\mathrm{in}}$ reduces to
the coprime inverse cofactor $W=\sum_{k=0}^{u-1}3^{u-1-k}(2X^z)^k$ from Part II.
The outer circuit collapses to the trivial identity.

When $d>1$: the outer sheet circuit is the equation

$$\mathsf{U} U_{\sigma-1} - \mathsf{V} U_\sigma = Q_\sigma, \quad \sigma \pmod d.$$

Its Smith form $\mathrm{diag}(1,\ldots,1,D)$ is the bridge between RE-R1 (cokernel of
$A_w$) and RT-R1 (functorial cyclic transfer): the same $D$ controls both the full
cycle obstruction and the sheet-level factored inverse.

### Interpretation

The inner-outer split reflects the two-scale structure of non-coprime rows:

- **Inner:** one fundamental period $u_0$ odd steps — the same structure as a coprime row.
- **Outer:** periodicity across $d$ sheets — the new structure that $d>1$ introduces.

Each inner period contributes a reduced-row code; the outer circuit assembles the
$d$ codes into the full $D$-level obstruction. This is an exact extension through
the $D_0$ and $S_d$ factors, not a claim that they are independent obstructions.

![Inner residue circuit followed by the outer sheet circuit in the RT-R3 Green factorization.](ia-v2-explainer-compact-2026-07-30/figures/fig_inner_outer_repayment.png)

*Figure 12. Two-scale Green factorization. The inner circuit closes one reduced
residue block and changes $h$ into $\mathsf US-\mathsf V$; the outer circuit closes
the sheet coordinate and changes that factor into $D$. Their product gives the exact
criterion $hU=V\iff WV\in D\mathscr K_d$.*

---

<a id="section-13"></a>

## §13. The two-boundary complex

> **Status: Proved.** RT-R4. The split exact sequence and primewise completeness
> identity are proved. RT-R5 supplies the legal/carry representative connection.

### Twisted cylinder

The basis $S^\sigma Y^r$ forms a $d\times u_0$ cylinder. Multiplication by $Y$
moves in the reduced-position direction; the closing edge uses
$Y^{u_0}=2S^k$, so it doubles and shifts the sheet. Multiplication by $S$ moves in
the sheet direction. The two signed boundary components record differences along
these directions.

### The double boundary

For $V \in \mathscr{K}_d$, define the **double boundary**:

$$\partial_d V = \big((Y-1)V,\; (S-1)V\big) \in \mathscr{K}_d^2.$$

The compatibility map $\delta(P,Q) = (S-1)P - (Y-1)Q$ satisfies $\delta \circ \partial_d = 0$.

**RT-R4.** The sequence

$$0 \longrightarrow \mathscr{K}_d \xrightarrow{\partial_d} \mathscr{K}_d^2
  \xrightarrow{\delta} \mathscr{K}_d \longrightarrow 0$$

is split exact. Every compatible pair $(P,Q)$ (satisfying $(S-1)P = (Y-1)Q$) is a
boundary pair. The reconstruction is

$$V = J_Y Q_Y - 2 J_S Q_S,$$

where $J_Y$ and $J_S$ are explicit reconstruction operators satisfying
$J_Y(Y-1)-2J_S(S-1)=1$.

The same square commutes with integral quotienting:

$$hU=V
\iff
\begin{cases}
hB_Y=Q_Y,\\
hB_S=Q_S,
\end{cases}
\qquad
U=J_YB_Y-2J_SB_S.$$

The two quotient equations must be compatible; they are not independent tests.

### Two coordinates of one boundary

The boundary pair $\partial_d V = (Q_Y, Q_S)$ provides two polynomial coordinates
for $V$:

- **The $Y$-boundary** $Q_Y = (Y-1)V$ extracts information in the position direction
  (indexed by $r$, the Knight rank).
- **The $S$-boundary** $Q_S = (S-1)V$ extracts information in the sheet direction
  (indexed by $\sigma$, the sheet index).

They are jointly complete and primewise complementary. For each prime power
$p^e\mid D$, the $Y$-boundary is a complete obstruction coordinate when $p\mid D_0$;
the $S$-boundary is complete when $p\nmid D_0$.

### Transverse connection to Part II

In the coprime case $d=1$, $Q_S=0$. For the specific dense positive representative
$\mathcal V_L^{(1)}$ supplied by RT-R5, the remaining $Y$-boundary is the canonical
boundary from Part II. This is a representative-level statement, not an identity
between an arbitrary element of $\mathscr K_1$ and a legal bridge.

For $d>1$: the $S$-boundary is non-trivial. It records how the height profile interacts
across the $d$ sheets — the "transverse" information that is new in the non-coprime case.
Thus the $d=1$ specialization recovers the canonical-boundary/integral-quotient square
used in Part II. It does not, by itself, transfer Part II's primitivity, positivity,
orbit recovery, full support, or packing conclusions to $d>1$.

### Legal and carry representatives

RT-R5 applies the twisted-sheet intertwiner to the legal rational profile and to the
canonical parity-cylinder residue. With $\widehat\kappa_t$ the gap-compressed carry,
it gives

$$h\mathcal U_X^{(d)}=\mathcal V_L^{(d)},$$

$$h\mathcal U_R^{(d)}
=\mathcal V_L^{(d)}+2^n\mathcal C_L^{(d)},$$

and the same identities after applying $\partial_d$. This is the proved connection
between the formal all-row algebra and the legal/carry representatives. It does not
make $Q_Y$ and $Q_S$ separately positive, nor does it transfer support or locality
through scalar evaluation.

![Twisted sheet-residue cylinder, compatible boundaries, split reconstruction, and the commuting quotient square.](ia-v2-explainer-compact-2026-07-30/figures/fig_rt_two_boundary.png)

*Figure 13. The RT-R4 two-boundary mechanism. Horizontal $Y$-steps and vertical
$S$-steps live on one twisted cylinder; the wrap
$Y^{u_0}=2S^k$ couples them. Curl compatibility identifies genuine boundary pairs,
the Bézout reconstruction recovers $V$, and multiplication by $h$ commutes with the
two boundary components. RT-R5 supplies the legal/carry representatives used in that
formal square.*

### What RT adds

RT-R1 through RT-R5 establish the all-row formal framework and its exact representative
connector:

1. **RT-R1** (functorial cyclic transfer): the outer sheet operator has the same Smith
   structure $\mathrm{diag}(1,\ldots,1,D)$ as $A_w$, making the transfer circuit canonical.

2. **RT-R2** (twisted-sheet ring): provides the right ambient ring for all $d$, with a
   unimodular intertwiner from $\mathbb{Z}^u$.

3. **RT-R3** (inner–outer Green factorization): the equation $hW=D$ is proved for
   all $d$, with the inner-outer factorization making the two-scale structure explicit.

4. **RT-R4** (two-boundary complex): gives integral reconstruction, compatible
   boundary quotients, and primewise routing.

5. **RT-R5** (carry-completed representative transfer): places legal rational,
   residue, positive-source, and carry representatives in the same commuting square.

The later RT results push this framework further: RT-R6 separates augmentation and
cofactor closure; RT-R8 identifies the exact sheet derivative for concatenated
endpoint-zero reduced blocks; RT-R9 introduces integral sheet potential and work;
RT-R12 gives seam factorization; RT-R13 proves four-quantum legal closure;
RT-R14/RT-R14a reduce full gluing to finite fixed-lift maps; and RT-R16 adds reduced
mechanical ceilings and smoothing identities. Companion results provide bounded
nonnegative pin descent (RT-R7), interval-transfer exclusions (RT-R10), an exact
computer-assisted height-two certificate on its finite domain (RT-R11), and a positive
top-layer peel identity whose absorption step remains conjectural (RT-R15). These
results retain their source-specific domains; they do not yet supply the missing
universal legal-positive transverse exclusion.

---

<a id="section-14"></a>

## §14. Scope and open questions

> **Status: Mixed.** The positive claims below are proved or computer-assisted under
> their stated domains; named extensions such as RT-R15 peel absorption remain open.
> The open problems identify the principal boundaries where the current approach stops.

### What is proved

| Result | Location | Status |
|--------|----------|--------|
| ML-R4: $\mathrm{coker}\,A_w \cong \mathbb{Z}/D\mathbb{Z}$ | IA master module | Proved |
| RE-R1: obstruction class $\mathfrak{o}(w)$ and carry class | RE results | Proved |
| RE-R2: monodromy splitting $\iff$ integer admissibility | RE results | Proved |
| RE-R3: lifted height and Laurent section equivalence | RE results | Proved |
| RE-R4: Knight toric ring isomorphism $\mathscr{K}_{n,u} \cong \mathbb{Z}/D\mathbb{Z}$ | RE results | Proved |
| RE-R5: odd-phase elimination, bridge gauge cokernel | RE results | Proved |
| RE-R6: master class-level unification of all six realizations | RE results | Proved |
| Thm 3.1: lossless primitive boundary and unique boundary quotient | V2 manuscript | Proved, coprime scope |
| Thm 3.1: separate positive quotient, orbit recovery, least-period full support | V2 manuscript | Proved, coprime scope |
| Thm 5.1: gap packing inequality | V2 manuscript | Proved, coprime least-period scope |
| Cor 5.7: conditional asymptotic $K/\sqrt u\geq\sqrt{\log_2 3}$ | V2 manuscript | Proved under the $\delta$ hypothesis |
| Cor 5.8: Laurent verifies the hypothesis for hypothetical coprime cycle sequences | V2 manuscript | Proved |
| Thm 6.6: zero and legal singleton bridges excluded | V2 manuscript | Proved on every positive-$D$ row |
| RT-R1–RT-R5: transfer, twisted-sheet ring, Green factorization, double boundary, representative connector | RT results | Proved, formal positive-$D$ all-row scope |
| RT-R6–RT-R16: cofactor, legal derivative, potential/work, seam, finite-lift and smoothing results | RT results | Exact or computer-assisted under stated domains; RT-R15 absorption remains conjectural |

### Open problems

| Problem | Status |
|---------|--------|
| Exclusion of general coprime bridge families beyond the proved low-rank cases | Open |
| A noncoprime boundary theory retaining legality, positivity, reconstruction, and packing strength simultaneously | Open |
| Exclusion of nontrivial directed cycles in the remaining finite fixed-lift maps | Open |
| Universal legal-positive transverse closure across the RT framework | Open |

### What the plateau bound does not say

Corollary 5.7 is asymptotic and carries its sequence hypotheses. It says that a
qualifying family cannot have normalized plateau count below
$\sqrt{\log_2 3}$. It does not say:

- that bridges with many plateaux are rare;
- that any specific high-$K$ bridge is excluded;
- that every finite bridge below the limiting constant is excluded;
- that the remaining high-$K$ bridges contradict any known cycle-length bound.

The theorem is a necessary complexity condition, not a cycle-exclusion theorem.

### The open problems in perspective

The current stack has two distinct frontiers. In the coprime V2 branch, the boundary
quotient has full support and strong finite packing, but the permitted high-complexity
range remains broad. In the transverse RT branch, the algebra and several legal
finite-state reductions are exact, but the signed boundary coordinates do not by
themselves preserve the positive cone needed for a universal exclusion. Keeping those
frontiers separate prevents a formal all-row transfer result from being mistaken for
a completed legal-positive argument.

![Selected result-and-scope map connecting V1, RE, V2, and RT, with open interfaces marked.](ia-v2-explainer-compact-2026-07-30/figures/fig12_proof_roadmap.png)

*Figure 14. Result and scope map. RE identifies the shared class-level obstruction;
V2 develops the coprime legal boundary and its finite/asymptotic consequences; RT
develops the all-row formal transfer and its legal finite-state frontier. Connectors
denote proved interfaces, while dashed boundaries mark scope that remains open.*

---

## Notation summary

| Symbol | Meaning |
|--------|---------|
| $(n,u,z)$ | Row: length, odd steps, zero steps ($z=n-u$) |
| $D = 2^n - 3^u$ | Row determinant (always odd for nontrivial rows) |
| $d = \gcd(n,u)$, $(n_0,u_0) = (n,u)/d$ | Sheet divisor and reduced row |
| $\rho(w)$ | Translation numerator of parity word $w$ |
| $A_w$ | Cyclic branch operator on $\mathbb{Z}^n$ |
| $\mathfrak{o}(w)$, $\mathfrak{c}(w)$ | Obstruction class and carry class in $\mathrm{coker}\,A_w$ |
| $\gamma$ / $\xi$ | Coprime-only distinguished Knight unit in RE / V2 notation, with $\xi^u=2$ and $\xi^n=3$ |
| $\boldsymbol\gamma=(\gamma_t)$ | Actual zero-gap vector of a legal bridge |
| $\mathscr{K}_{n,u}$ | Coprime-only Knight toric ring $\mathbb{Z}[Y,Y^{-1}]/(Y^u-2,Y^n-3)\cong\mathbb Z/D\mathbb Z$ |
| $L=(L_t)_{t=0}^{u}$ | Legal bridge with terminal anchors $L_0=L_u=0$ |
| $r_t=tz\bmod u$ | Residue sequence; a permutation only when $\gcd(n,u)=1$ |
| $\mathfrak{h}_t = r_t + uL_t$ | Lifted determinant height |
| $H_r=L_{\pi(r)}$ | Coprime-only residue-order height profile ($\pi$ inverts $t\mapsto r_t$) |
| $M = \max_r H_r$ | Bridge height |
| $K=K(L)$ | Number of maximal constant intervals in linear residue order; support of $Q_L^\partial$ |
| $d_r = 2^{M-H_r}$ | Dyadic profile coefficient |
| $Q_L^\partial$ | Coprime V2 boundary polynomial |
| $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$ | Coprime integral-quotient ring |
| $\mathfrak{r}_{n,u} = 2X^z-3$ | Transfer polynomial in $\mathcal{A}$ |
| $B_{Q_L^\partial}$ | Boundary quotient; full support under least period; used in gap packing |
| $B_{\mathcal V_L}$ | Positive profile quotient; exact valuations recover the odd orbit |
| $W$ | Explicit inverse cofactor: $\mathfrak{r}_{n,u}W=D$ in $\mathcal A$ |
| $\delta=D/2^n$ | Normalized row denominator in the finite and asymptotic bounds |
| $F(L)$ | Translation numerator of the bridge (admissibility: $D\mid F(L)$) |
| $\mathscr{K}_d$ | Twisted-sheet ring for row with sheet divisor $d$ |
| $\mathsf U=2^{n_0}$, $\mathsf V=3^{u_0}$ | Reduced-row multipliers |
| $D_0=\mathsf U-\mathsf V$, $S_d=D/D_0$ | Augmentation and geometric cofactor |
| $c,k$ | Reduced-row Bézout pair satisfying $cu_0+kz_0=1$ |
| $S^\sigma Y^r$ | Integral sheet/residue basis of $\mathscr K_d$ |
| $h = 2S^c Y^{z_0} - 3$ | Transfer element in $\mathscr{K}_d$ |
| $W_{\mathrm{in}},W_{\mathrm{out}}$ | Inner and outer Green factors: $hW_{\mathrm{in}}W_{\mathrm{out}}=D$ |
| $Q_Y=(Y-1)V$, $Q_S=(S-1)V$ | Compatible position and sheet boundaries |

---

## Related documents

- **V1 explainer:** `docs/explanations/integer-admissibility-explainer.md` — foundational
  parity-word formalism, AB mechanical construction, triangular address, shadow decomposition.
- **RE results:** `docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md`
- **V2 manuscript:** `docs/research/integer-admissibility/manuscript-v2/manuscript-draft.md`
- **RT results:** `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- **Canonical IA results:** `docs/research/integer-admissibility/ia-canonical-results.md`
