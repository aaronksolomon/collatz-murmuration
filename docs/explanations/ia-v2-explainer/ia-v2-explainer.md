# Integer Admissibility: A Second Look

## Resonant Extension, Polynomial Obstructions, and Transverse Connections

**Author:** Aaron Kyle Solomon

---

> **How to read this document.** This is a sequel to the V1 explainer
> *Collatz Cycle Obstructions via Integer Admissibility*, but §1 reconstructs
> the definitions needed here. The assumed background is ordinary linear
> algebra, elementary divisibility and modular arithmetic, and the basic ideas
> of groups and rings. Later algebraic objects are introduced before they are
> used.
>
> The document explains proved identities, conditional consequences, and open
> boundaries in the RE, V2, and RT frameworks. It does not claim a proof of the
> Collatz conjecture. Figures are generated from `generate_figures.py` and the
> companion scripts under `tools/`.

---

<a id="section-1"></a>

## §1. Orientation

> **Status: Proved framework.** The class-level unification stated here is
> RE-R6. The cycle equation and legal-bridge reconstruction recalled below are
> exact. This document does not claim a proof of the Collatz conjecture.

### The point of departure

This document begins with the arithmetic object developed in V1 and then changes coordinates several times. The changes of coordinate are the subject of Part I; the polynomial consequences occupy Part II; Part III extends the same construction beyond coprime rows. A short reconstruction of the V1 starting point is therefore more useful than a list of imported symbols.

Labels such as ML-R4, RE-R1, and RT-R4 are stable identifiers for results in the source files linked at the end of the document. They provide cross-references and provenance; knowing the labels is not a prerequisite for following the explanation.

The shortcut Collatz branches are

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

A binary word

```math
w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n
```

specifies which branch to apply at each of $n$ successive steps. Let $u$ be the number of one-bits and let $z=n-u$ be the number of zero-bits. Composing the affine branches gives

```math
2^nT_w(x)=3^ux+\rho(w),
```

where the order-sensitive translation numerator is

```math
\rho(w)
=
\sum_{j=0}^{n-1}
w_j2^j3^{\sum_{m=j+1}^{n-1}w_m}.
```

The factors have a direct origin. A one-bit at position $j$ contributes the current denominator $2^j$ to the affine numerator; each later one-bit multiplies that contribution by another factor of $3$.

If the prescribed composition returns to its starting value, then $T_w(x)=x$, so

```math
Dx=\rho(w),
\qquad
D:=2^n-3^u.
```

When $D\ne0$, the word therefore has one rational fixed coordinate,

```math
x=\frac{\rho(w)}{D}.
```

This rational return exists for the branch composition before any integrality claim has been made. In the positive-denominator region $D>0$, the fixed coordinate is a positive integer exactly when $D\mid\rho(w)$. The prescribed-parity realization then propagates it through an actual integral shortcut orbit with the indicated parity word. V1 called this condition **integer admissibility**.

This distinction remains important throughout V2. A branch word always describes an affine calculation. An integer Collatz cycle requires the resulting periodic profile to lie in the integer lattice and, where least period is asserted, not to be a repetition of a shorter orbit.

### Rows, roots, and necklaces

The pair $(n,u)$ specifies a **row**: all ordered binary words of length $n$ with $u$ one-bits. A cyclic orbit has no preferred starting point, but its written word does. A word with a chosen starting position is **rooted**. Moving the root rotates the word and changes the displayed value of $\rho(w)$, because the powers of $2$ and $3$ are attached to positions.

The collection of all rotations is the word’s **necklace**, written $[w]$. Thus a row fixes only the two counts $(n,u)$; a necklace fixes a cyclic ordering; a root chooses one phase of that ordering. Results involving a particular numerator, a bridge, or a sparse polynomial must say which of these levels they use.

For a positive nontrivial cycle, the familiar cycle strip is

```math
u<n<2u,
\qquad
0<z<u,
\qquad
D>0.
```

The two sides have different sources. Positivity of $Dx=\rho(w)>0$ forces $D>0$, hence $2^n>3^u$ and $n>u\log_2 3>u$. For the upper side, write the orbit in terms of its odd members and the zero gaps between them. No odd member of a nontrivial cycle is $1$, so one complete odd-to-odd step satisfies a strict factor bound; multiplying those bounds around the orbit gives $2^n<4^u$, hence $n<2u$. V2 imports this strip as a domain restriction. It does not reprove the stronger cycle-length bounds used later in §10.

The domain narrows in stages. Sections 2–3 apply to every rooted positive-$D$ word. Section 4 assumes a coprime row, $\gcd(n,u)=1$, equivalently $\gcd(u,z)=1$. The full bridge/Knight comparison in §§5–6 is made where the legal, canonical, and coprime hypotheses overlap. Sections 7–9 retain the coprime legal-bridge setting; §10 resets to every positive-$D$ row for its separate zero- and singleton-bridge arguments. Part III then develops its transfer framework on every positive-$D$ row.

### The mechanical reference and legal bridges

On a coprime row in the cycle strip $0<z<u$, list the $u$ odd steps cyclically and record the number of intervening zero-steps. The balanced reference distribution is encoded by

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,1\},
\qquad
0\leq t<u.
```

These increments place the $z$ zero-steps as evenly as the integer row allows. They define the **mechanical word** used as the reference configuration.

A **legal bridge** records a controlled departure from that reference. It is a sequence

```math
L=(L_0,\ldots,L_u)
```

satisfying

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\geq0},
\qquad
L_{t+1}\leq L_t+a_t.
```

The actual zero gaps and odd-step positions are then

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
j_t=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t.
```

The bridge inequality is precisely what makes every $\gamma_t$ nonnegative. The endpoint condition makes the gaps telescope to $\sum_t\gamma_t=z$. Hence $L$ reconstructs an odd-rooted word $w(L)$ rather than merely describing a numerical profile. The mechanical word is $L=\mathbf0$.

Every cyclic zero-gap word on a coprime row has a unique odd-rooted rotation that produces a legal bridge. This is the **canonical root** used in the bridge and polynomial constructions. For that root, the numerator becomes

```math
F(L)
=
\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},
```

and integer admissibility is again the same divisibility condition:

```math
D\mid F(L).
```

The bridge does not replace the word. It is a canonical coordinate for the same rooted cyclic data, chosen so that nonnegativity, height, and support can be studied directly.

The relation is especially transparent in cumulative-zero coordinates. Put $c_t=\lfloor tz/u\rfloor$. The mechanical word follows $c_t$, while a legal bridge follows $c_t-L_t$. Its successive rises are exactly the actual gaps $\gamma_t$, so legality says that the lower path never steps downward; the endpoint anchors make it rejoin the mechanical path at $(u,z)$.

![The mechanical cumulative-zero path and two legal bridges on row $(8,5)$, together with their reconstructed rooted words.](figures/fig_mechanical_legal_bridges.png)

*Mechanical-reference diagram. The exact vertical separation from the mechanical reference is $L_t$; the three paths are nudged by at most $0.035$ horizontal and $0.06$ vertical display units so coincident segments remain visible, and white rings mark their true shared endpoints. The boxed gap labels are annotations, not path segments. Example 3.6 redistributes the three zero-steps, while the second legal bridge moves all three to the closing gap. Line style, marker shape, and color carry the same identities in the path and word views.*

The row $(n,u)=(5,3)$ gives a compact example that will continue in §2. Here $z=2$, $D=5$, and

```math
(a_0,a_1,a_2)=(0,1,1).
```

The mechanical bridge $L=(0,0,0,0)$ therefore has zero gaps $(0,1,1)$ and odd positions

```math
(j_0,j_1,j_2)=(0,1,3).
```

The resulting rooted word is

```math
w=(1,1,0,1,0),
```

with

```math
\rho(w)=3^2+2\cdot3+2^3=23.
```

Its branch composition has the rational fixed coordinate $23/5$, but $5\nmid23$, so this word does not give an integer cycle. The same object can now be described at four levels: it belongs to row $(5,3)$; its rotations form one necklace; the displayed orientation selects a root; and the mechanical bridge $L=\mathbf0$ supplies the canonical odd-step coordinate.

A nonzero bridge on the same row is

```math
L=(0,0,1,0).
```

It is legal because each rise is bounded by the corresponding mechanical increment. Its gaps are $(0,0,2)$, its odd positions are $(0,1,2)$, and its word is $(1,1,1,0,0)$. The numerator changes to

```math
F(L)=3^2+2\cdot3+2^2=19.
```

This second word is also nonadmissible because $5\nmid19$. The point of the example is not the exclusion—both failures are already visible from the scalar congruence—but the exact passage from a bridge to a rooted word and then to its numerator. Later sections retain the bridge long enough to use its height and support before reducing to the same congruence.

### What Resonant Extension unifies

V1 produced several tests that appeared to arise from different mechanisms. RE-R6 identifies a common class-level core among six of them. At a canonical odd-step root, the cyclic matrix class, the carry class, the odd-phase cokernel class, the weighted bridge class, the Laurent or Knight-ring coordinate, and the triangular monodromy extension class all vanish under the same condition:

```math
D\mid\rho(w).
```

This is an exact identification, but it is not a claim that the six representatives are interchangeable. A bounded carry vector retains threshold information. A legal bridge retains positivity and height. A Laurent polynomial retains support. The canonical root retains a refinement that disappears after immediate reduction to one residue modulo $D$.

The distinction explains the organization of the sequel. Part I proves that the six coordinates represent one obstruction and records what each representative still remembers. Part II chooses the bridge-polynomial coordinate because its support and coefficient size can be constrained. Part III restores the sheet coordinate lost when $\gcd(n,u)>1$.

![Framework overview: the shared RE obstruction class and the separate representative structures developed in V2 and RT.](figures/fig01_arc_overview.png)

*Figure 1. The class-level maps meet at one divisibility obstruction. The outgoing branches represent additional structure carried by distinguished representatives; they are not additional independent congruence tests.*

### Scope of the sequel

The results explained here reorganize and sharpen the integer-admissibility problem. They include exact algebraic identities, finite inequalities, and some asymptotic exclusions under stated hypotheses. They do not prove that every remaining parity word is impossible, and they do not turn several coordinates of the same class into several probabilistically independent obstructions. Each later section will state both the conclusion it obtains and the information lost in reaching it.

---

## Part I — Resonant Extension: the unified obstruction

Part I moves the integer-admissibility obstruction through physical, monodromy, quotient-ring, odd-phase, bridge, and Laurent coordinates. The maps are exact; the distinguished representatives retain different geometric information. Sections 2–3 apply to every rooted positive-$D$ word. Section 4 assumes coprimality; the full legal-bridge comparison in §§5–6 is made only on the common legal, canonical, coprime overlap.

---

<a id="section-2"></a>

## §2. The cyclic operator and obstruction class

> **Status: Proved.** RE-R1. The cokernel isomorphism is a consequence of
> ML-R4 (cyclic Smith theorem). The carry class identity is an algebraic
> identity.

### From rational solutions to integer solutions

V1 associates to a rooted binary branch word $w=(w_0,\ldots,w_{n-1})$ its length $n$, its number $u$ of one-bits, and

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

where $\rho(w)$ is the V1 translation numerator. The two shortcut branches and the explicit numerator are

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

The unique rational fixed coordinate is $x=\rho(w)/D$. The first integrality question is therefore whether $D$ divides $\rho(w)$. The purpose of this section is to place that scalar test inside the integer linear system for the complete cyclic profile.

This requires a distinction that ordinary linear algebra can hide. If an integer matrix $A$ has nonzero determinant, then $Ax=b$ has a unique solution over $\mathbb Q$ for every $b\in\mathbb Z^n$. That solution need not belong to $\mathbb Z^n$. The integer outputs of $A$ form

```math
A\mathbb Z^n
=
\{Ax:x\in\mathbb Z^n\}
\subseteq
\mathbb Z^n.
```

This subgroup is the **image lattice**. Here “lattice” means the set of all integer combinations of a finite collection of vectors that are linearly independent over $\mathbb Q$. When $A$ has full rank, $A\mathbb Z^n$ spans $\mathbb Q^n$ but may omit integer points.

The columns of $A$ are its lattice generators: an integer vector $x=(x_1,\ldots,x_n)^{\mathsf T}$ produces the integer combination $x_1A_1+\cdots+x_nA_n$. Over $\mathbb Q$, rational coefficients allow these columns to reach every rational point because $\det A\ne0$. Over $\mathbb Z$, only integer coefficients are allowed. The difference is not rank or dimension; both the image and the target have rank $n$. It is the arithmetic spacing of one full-rank lattice inside the other.

The omitted points are organized into cosets. Two vectors $b,b'\in\mathbb Z^n$ lie in the same coset when $b-b'\in A\mathbb Z^n$. The quotient group

```math
\operatorname{coker}A
:=
\mathbb Z^n/A\mathbb Z^n
```

is the **cokernel** of $A$, and $[b]$ denotes the coset containing $b$. Its basic interpretation is exact:

```math
[b]=0\text{ in }\operatorname{coker}A
\quad\Longleftrightarrow\quad
b\in A\mathbb Z^n
\quad\Longleftrightarrow\quad
Ax=b\text{ has an integer solution}.
```

Thus a cokernel class is not another approximation to a rational solution. It records precisely the failure of the right-hand side to lie in the image lattice.

### Integer changes of coordinates

To describe that quotient, one may change bases without changing the underlying integer problem. An integer square matrix is **unimodular** when its determinant is $1$ or $-1$. Its inverse is again an integer matrix, so it maps $\mathbb Z^n$ bijectively to itself. The elementary unimodular operations are:

- interchange two rows or two columns;
- multiply one row or column by $-1$;
- add an integer multiple of one row to another row, or of one column to another column.

Column operations change the basis in the domain. Row operations change the basis in the target; when solving a displayed system, the same row operation must also be applied to $b$. Consequently, replacing $A$ by $UAV$, with $U,V$ unimodular, gives an isomorphic cokernel and an equivalent integer solvability problem.

More explicitly,

```math
Ax=b
\quad\Longleftrightarrow\quad
UAVy=Ub,
\qquad
x=Vy.
```

The restriction to unimodular operations is essential. Dividing a row by $2$, for example, is harmless over $\mathbb Q$ but is not an invertible change of coordinates on $\mathbb Z^n$: it may introduce half-integers or discard a divisibility condition. Smith reduction uses only operations that can be reversed within the integer lattice.

The **Smith normal form** theorem says that every full-rank square integer matrix can be reduced in this way to

```math
UAV
=
\operatorname{diag}(d_1,\ldots,d_n),
\qquad
d_i>0,
\qquad
d_1\mid d_2\mid\cdots\mid d_n.
```

The numbers $d_i$ are the invariant factors. In the diagonal coordinates, the system consists of equations $d_ix_i=b_i'$. The corresponding quotient therefore separates as

```math
\operatorname{coker}A
\cong
\bigoplus_{i=1}^n\mathbb Z/d_i\mathbb Z.
```

The direct-sum symbol means that one residue coordinate is retained for each diagonal equation. The invariant factors are unique, although the sequence of row and column operations used to reach them need not be.

A factor with $d_i=1$ contributes no obstruction. The product $d_1\cdots d_n=|\det A|$ is the **index** of $A\mathbb Z^n$ in $\mathbb Z^n$: the number of its cosets.

This diagonal description also explains why the cokernel is a complete integral-solvability record. In Smith coordinates, $b'$ lies in the image exactly when every $d_i$ divides the corresponding coordinate $b_i'$. Its class retains precisely the remainders of those divisions. Transforming back to the original coordinates may obscure the individual remainders, but it does not lose them.

The determinant gives the number of cosets, but not normally their group structure. For example,

```math
\operatorname{diag}(1,4)
\quad\text{and}\quad
\operatorname{diag}(2,2)
```

both have determinant $4$. Their cokernels are respectively $\mathbb Z/4\mathbb Z$ and $(\mathbb Z/2\mathbb Z)\oplus(\mathbb Z/2\mathbb Z)$. The first contains an element of order $4$; the second does not. The special importance of a Smith form $\operatorname{diag}(1,\ldots,1,D)$ is that it proves more than a determinant calculation: it leaves exactly one cyclic obstruction coordinate.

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

This is a two-dimensional model of the integer linear algebra. It is not the Collatz operator introduced below. Its Smith reduction can be seen in full:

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

The columns $(-3,2)^{\mathsf T}$ and $(2,-3)^{\mathsf T}$ generate $A\mathbb Z^2$, and both have $\lambda$-value zero. Thus $\lambda$ is constant on every coset. It takes all five values, while the image lattice has index five, so it labels the cosets exactly.

Geometrically, the two column vectors span a fundamental parallelogram of area $|\det A|=5$. It contains one representative for each of the five cosets, up to the usual choice of boundary. The residue $\lambda$ names those cosets without requiring a particular parallelogram: moving by either lattice generator leaves $x-y\bmod5$ unchanged.

For $b=(1,0)^{\mathsf T}$, the unique rational solution is

```math
A^{-1}b=
\begin{pmatrix}-3/5\\-2/5\end{pmatrix}.
```

The residue $\lambda(b)=1$ records why no integer solution exists. For $b=(1,1)^{\mathsf T}$, by contrast, $\lambda(b)=0$ and $A(-1,-1)^{\mathsf T}=b$. The residue vanishes exactly when this right-hand side belongs to the image lattice.

![The toy image lattice and its five cosets, the complete Smith reduction, and a separate bridge to the physical row $(5,3)$ operator.](figures/fig_snf_steps.png)

*Figure 2. Smith reduction and the index-five quotient. The lattice panel and the residue $x-y\bmod5$ belong to the toy $2\times2$ matrix; they are not a picture of the physical operator $A_w$. The lower panel displays every unimodular step leading to $\operatorname{diag}(1,5)$. The physical panel uses the separate theorem ML-R4. The determinant gives the index in each example, while the Smith form determines the quotient structure.*

### The cyclic branch operator

For the rooted word $w$, write $\mathbf w=(w_0,\ldots,w_{n-1})^{\mathsf T}$ and define $A_w:\mathbb Z^n\to\mathbb Z^n$ by

```math
(A_wv)_j
=
2v_{j+1}-3^{w_j}v_j,
\qquad
j\pmod n.
```

The cyclic index means that the last equation contains $2v_0$. If $w_j=0$, the diagonal coefficient in row $j$ is $-1$; if $w_j=1$, it is $-3$. The equation

```math
A_wx=\mathbf w
```

is exactly the collection of shortcut branch relations

```math
2x_{j+1}=3^{w_j}x_j+w_j
```

around one complete cycle. Because $D\ne0$, it always has a unique rational solution. Its integral solvability is the issue.

The vector $x=(x_0,\ldots,x_{n-1})^{\mathsf T}$ is the complete cyclic profile, not only its initial coordinate. Eliminating $x_1,\ldots,x_{n-1}$ from these equations recovers the V1 scalar relation $Dx_0=\rho(w)$. The matrix formulation keeps all phase equations visible; Smith form then determines whether their unique rational solution belongs to the full integer lattice.

ML-R4 gives the special Smith form

```math
\operatorname{SNF}(A_w)
=
\operatorname{diag}(1,\ldots,1,|D|).
```

The Smith theorem itself holds for every nonempty binary word. In the positive-$D$ scope used here it gives

```math
\operatorname{coker}A_w
\cong
\mathbb Z/D\mathbb Z.
```

All but one invariant factor are $1$. The full $n$-coordinate integer solvability problem therefore has one remaining congruence coordinate.

That coordinate can be written explicitly. For $b\in\mathbb Z^n$, set

```math
\lambda_w(b)
=
\sum_{j=0}^{n-1}
2^j3^{\sum_{m=j+1}^{n-1}w_m}b_j.
```

The power $2^j$ records the phase position, while the power of $3$ counts the one-bits still to come after that position. These are the same weights that form $\rho(w)$.

If $b=A_wv$, the terms telescope around the cyclic index and give

```math
\lambda_w(A_wv)
=
(2^n-3^u)v_0
=
Dv_0.
```

It follows that $\lambda_w(b)\bmod D$ is unchanged when an element of $A_w\mathbb Z^n$ is added to $b$. It therefore descends to a homomorphism

```math
\overline\lambda_w:
\operatorname{coker}A_w
\longrightarrow
\mathbb Z/D\mathbb Z.
```

Its coefficient of $b_{n-1}$ is $2^{n-1}$, which is invertible modulo the odd number $D$. The map is therefore onto. ML-R4 shows that its source and target both have $D$ elements, so it is an isomorphism.

The character $\overline\lambda_w$ plays the same role as $x-y\bmod5$ in the toy model. It is not an additional obstruction placed on top of the cokernel. It is a chosen scalar coordinate on that cokernel, adapted to the ordered word $w$ and to the elimination that begins at phase zero.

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

Iterating the branch equations once around the cycle gives $Dx_0=\rho(w)$. Conversely, when $\rho(w)/D$ is integral, the branch recurrences propagate it to an integral cyclic profile. This is ML-R5, and it yields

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

RE-R1 also supplies a distinguished carry coordinate for the same vanishing obstruction. A rooted length-$n$ parity pattern selects one residue class of starting integers modulo $2^n$; this is its parity cylinder. For the rotation rooted at phase $j$, let $R_j\in[0,2^n)$ be the least representative of that class. One shortcut branch removes one factor of $2$ from the modulus, so $T_{w_j}(R_j)$ and the next least representative may differ by a multiple of $2^{n-1}$. The integer $\kappa_j$ recording that difference is defined by

```math
R_{j+1}
=
T_{w_j}(R_j)+\kappa_j2^{n-1}.
```

Multiplying by $2$ and collecting all phases gives

```math
A_wR=\mathbf w+2^n\kappa.
```

If the residue lifts are changed by $2^nz$, then $\kappa$ changes by $A_wz$. Hence its cokernel class

```math
\mathfrak c(w)
:=
[\kappa]
\in
\operatorname{coker}A_w
```

does not depend on those lift choices. Taking classes in the displayed identity gives

```math
\mathfrak o(w)=-2^n\mathfrak c(w).
```

Since $D$ is odd, multiplication by $2^n$ is invertible on $\mathbb Z/D\mathbb Z$. The obstruction class and the carry class therefore vanish simultaneously. They contain the same class-level information, while the bounded entries and threshold pattern of the distinguished carry vector $\kappa$ retain additional representative-level geometry.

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

The three one-bits contribute $9$, $6$, and $8$ to the translation numerator, so

```math
\rho(w)=23,
\qquad
23\bmod5=3.
```

Under $\overline\lambda_w$, the obstruction class is therefore the nonzero class $[3]\in\mathbb Z/5\mathbb Z$. This particular mechanical word is not integer admissible and cannot be the parity word of an integer Collatz cycle. ML-R4 gives the same cyclic order-five cokernel structure for every word on this row, but the residue $[3]$ and this conclusion concern the displayed word.

ML-R4 and RE-R1 have now organized the complete integral lattice obstruction for $A_wx=\mathbf w$ as either one cyclic cokernel class or one scalar congruence. They have not strengthened the condition $D\mid\rho(w)$, and they do not by themselves exclude a new family of cycles. Their role is to give a common exact coordinate against which the later, more structured representatives can be compared.

---

<a id="section-3"></a>

## §3. Monodromy splitting

> **Status: Proved.** RE-R2. The triangular monodromy identity, the integral
> splitting criterion, and the extension-class calculation are exact for
> every positive-$D$ rooted word with $1\leq u<n$.

### A second coordinate for the same obstruction

Section 2 encoded integer admissibility as membership in the image lattice of $A_w$. The same divisibility condition can be seen in a two-dimensional operator that remembers the linear multiplier and the accumulated translation separately. This coordinate is smaller than $A_w$, but it requires a modest extension of ordinary matrix language.

A **module** over a ring is an abelian group on which elements of the ring act compatibly with addition and multiplication. In the present section the ring is $\mathbb Z[T]$, the ring of polynomials in one formal symbol $T$ with integer coefficients. Giving an abelian group a $\mathbb Z[T]$-module structure amounts to choosing one endomorphism: $T$ acts by that map, and a polynomial in $T$ acts by the corresponding polynomial in the map.

For example, $\mathbb Z_a$ denotes the rank-one group $\mathbb Z$ on which $T$ acts as multiplication by the integer $a$. Nothing more general about modules will be needed below.

### A triangular extension

Consider an endomorphism of $\mathbb Z^2$ with matrix

```math
M=
\begin{pmatrix}
a&r\\
0&b
\end{pmatrix}
```

in the basis $e_1,e_2$. The subgroup $\mathbb Ze_1$ is invariant because $M e_1=ae_1$. On the quotient obtained by ignoring the $e_1$ coordinate, $M$ acts by multiplication by $b$. These facts are recorded by

```math
0
\longrightarrow
\mathbb Z_a
\overset{\iota}{\longrightarrow}
(\mathbb Z^2,M)
\overset{\pi_{\mathrm{mon}}}{\longrightarrow}
\mathbb Z_b
\longrightarrow
0.
```

This is a **short exact sequence**. Here exactness says three concrete things: $\iota$ is injective, $\pi_{\mathrm{mon}}$ is surjective, and the vectors killed by $\pi_{\mathrm{mon}}$ are exactly those supplied by $\iota$. It describes $(\mathbb Z^2,M)$ as an extension of the quotient action $b$ by the invariant action $a$.

As an ordinary abelian group, $\mathbb Z^2$ already has the complementary generator $e_2$. The issue is whether one can choose a complementary generator that is also respected by $T$. Any integral lift of the quotient generator has the form

```math
s(1)=xe_1+e_2,
\qquad
x\in\mathbb Z.
```

For this lift to define a $\mathbb Z[T]$-module section, applying $T$ before or after $s$ must agree:

```math
M(xe_1+e_2)
=
(ax+r)e_1+be_2,
```

while

```math
s(b)=bxe_1+be_2.
```

Thus an invariant integral complement exists exactly when

```math
(b-a)x=r.
```

This is what it means for the extension to **split integrally**. Splitting is stronger than choosing any second basis vector; it chooses one on which the distinguished endomorphism acts independently of the first coordinate.

The same calculation appears as a change of basis. Put

```math
U_x=
\begin{pmatrix}
1&x\\
0&1
\end{pmatrix}.
```

For integral $x$, this matrix is unimodular. Direct multiplication gives

```math
U_x^{-1}MU_x
=
\begin{pmatrix}
a&r-(b-a)x\\
0&b
\end{pmatrix}.
```

The allowed shears therefore change $r$ by multiples of $b-a$. They can remove the upper-right entry exactly when $(b-a)\mid r$.

For a small exact model, take

```math
M_{\mathrm{split}}
=
\begin{pmatrix}
2&3\\
0&5
\end{pmatrix}.
```

Here $b-a=3$ and $r=3$, so $x=1$. The vector $f_2=e_1+e_2$ satisfies

```math
M_{\mathrm{split}}f_2=5f_2.
```

The basis $e_1,f_2$ is an integral basis because its change-of-basis matrix has determinant $1$. In that basis the operator is $\operatorname{diag}(2,5)$, and the middle module is the direct sum $\mathbb Z_2\oplus\mathbb Z_5$.

By contrast,

```math
M_{\mathrm{nonsplit}}
=
\begin{pmatrix}
2&1\\
0&5
\end{pmatrix}
```

would require $x=1/3$. The rational vector $\frac13e_1+e_2$ is a $5$-eigenvector, but it is not a vector of the original integer lattice. Both matrices have the same two diagonal actions. The off-diagonal residue modulo $3$ distinguishes whether those actions separate integrally.

Over $\mathbb Q$, the situation is different. If $a\ne b$, the rational choice $x=r/(b-a)$ always diagonalizes the matrix. Its denominator may make $U_x$ fail to preserve $\mathbb Z^2$. Rational splitting says that the two eigendirections exist after rational division; integral splitting says that one of those directions is already generated by a primitive vector in the original lattice.

### The Collatz monodromy

The affine shortcut branches can be represented by

```math
B_0=
\begin{pmatrix}
1&0\\
0&2
\end{pmatrix},
\qquad
B_1=
\begin{pmatrix}
3&1\\
0&2
\end{pmatrix}.
```

Multiplication of these matrices follows the same composition order as the branch maps. For a rooted word $w$ define

```math
M_w
=
B_{w_{n-1}}\cdots B_{w_0}.
```

Induction through the word gives

```math
M_w
=
\begin{pmatrix}
3^u&\rho(w)\\
0&2^n
\end{pmatrix}.
```

The induction is the affine-composition recurrence written as matrix multiplication. If a length-$k$ prefix has matrix

```math
\begin{pmatrix}
3^v&r\\
0&2^k
\end{pmatrix},
```

then appending a zero-bit leaves the top row unchanged and replaces $2^k$ by $2^{k+1}$. Appending a one-bit replaces the top row by

```math
\bigl(3^{v+1},\,3r+2^k\bigr).
```

These are exactly the updates for the multiplier and translation numerator of the composed shortcut map. This is why no new Collatz quantity has been introduced by passing to $M_w$.

The diagonal entries record the accumulated multipliers. The upper-right entry records the same translation numerator that appears in $2^nT_w(x)=3^ux+\rho(w)$. The matrix is therefore the homogeneous two-coordinate form of that affine equation.

Set

```math
a=3^u,
\qquad
b=2^n,
\qquad
b-a=D.
```

The general shear calculation becomes

```math
U_x^{-1}M_wU_x
=
\begin{pmatrix}
3^u&\rho(w)-Dx\\
0&2^n
\end{pmatrix}.
```

Consequently,

```math
M_w\text{ splits over the original integer lattice}
\quad\Longleftrightarrow\quad
D\mid\rho(w).
```

When it exists, the splitting parameter is unique and equals

```math
x=\frac{\rho(w)}{D}.
```

This is not merely numerically equal to the initial cycle coordinate. The same equation defines both: the rational fixed point is the shear required to separate the two diagonal actions.

### The extension class

The Collatz matrix gives the exact sequence

```math
0
\longrightarrow
\mathbb Z_{3^u}
\longrightarrow
(\mathbb Z^2,M_w)
\longrightarrow
\mathbb Z_{2^n}
\longrightarrow
0.
```

Changing the integral lift of the quotient generator changes the upper-right entry from $\rho(w)$ to $\rho(w)-Dx$. Thus the residue

```math
\rho(w)\pmod D
```

classifies the possible triangular coupling left after integral shears. In the standard notation for extension classes, the concrete calculation is

```math
\operatorname{Ext}^1_{\mathbb Z[T]}
\bigl(\mathbb Z_{2^n},\mathbb Z_{3^u}\bigr)
\cong
\mathbb Z/D\mathbb Z.
```

The quotient on the right can be read directly from the shear calculation. Two triangular matrices with the same diagonal entries define equivalent extensions when their upper-right entries differ by $Dx$ for some $x\in\mathbb Z$. Adding extension parameters adds their upper-right entries, so the equivalence classes form the residue group $\mathbb Z/D\mathbb Z$. The zero residue is represented by the diagonal matrix and is therefore the split class.

For this section, $\operatorname{Ext}^1$ is simply the group that records these extensions up to an integral change of lift. Its zero element is the split extension. No general theory of resolutions or derived functors is being assumed.

RE-R2 therefore identifies the extension class with $\rho(w)\bmod D$. Under the scalar coordinate from §2, this is also the cyclic obstruction class $\mathfrak o(w)$. The two constructions are not new independent tests: one asks whether a right-hand side belongs to an image lattice, while the other asks whether an invariant complement belongs to the original lattice.

### Why the filtration matters

The extension includes more data than the abstract matrix $M_w$. It specifies the invariant copy of $\mathbb Z_{3^u}$ and the quotient $\mathbb Z_{2^n}$. An equivalence of such extensions must respect both ends. For that reason, the relevant integral changes of lift are the unipotent shears $U_x$, not arbitrary changes that exchange the two eigendirections or alter the identified submodule.

This is also why ordinary diagonalizability is not the conclusion. Since $3^u\ne2^n$, the matrix has two distinct eigenvalues and is diagonalizable over $\mathbb Q$. That fact sees the rational vector space but not the placement of $\mathbb Z^2$ inside it. The extension class measures the failure of the rational quotient eigenline to meet the original lattice in a generator that projects to $1$.

The relation to §2 can now be stated without identifying unlike objects. The cokernel class lives in a quotient of $\mathbb Z^n$ and tests whether the complete branch-source vector has an integral preimage. The extension class lives in a classification of filtered rank-two modules and tests whether a quotient generator has an equivariant integral lift. RE-R2 supplies the isomorphism of their scalar coordinates:

```math
\overline\lambda_w(\mathfrak o(w))
=
\rho(w)\pmod D
=
[M_w]_{\mathrm{ext}}.
```

Equality here is an equality after the stated identifications with $\mathbb Z/D\mathbb Z$, not an assertion that a cokernel vector and a module extension are literally the same kind of object.

### Row $(5,3)$

For the mechanical word $w=(1,1,0,1,0)$,

```math
M_w
=
\begin{pmatrix}
27&23\\
0&32
\end{pmatrix},
\qquad
D=32-27=5.
```

Integral shears move the upper-right entry through

```math
23-5x,
\qquad
x\in\mathbb Z.
```

This progression never reaches zero. The rational shear $x=23/5$ does diagonalize $M_w$ over $\mathbb Q$, but its matrix is not unimodular over $\mathbb Z$. The extension is therefore non-split on the original lattice, in agreement with the nonzero cokernel class $[3]\in\mathbb Z/5\mathbb Z$ from §2.

The residue can also be read directly along the shear orbit:

```math
\ldots,\,28,\,23,\,18,\,13,\,8,\,3,\,-2,\ldots
```

Every entry is congruent to $3$ modulo $5$. The rational zero lies between the integral choices $x=4$ and $x=5$, which leave upper-right entries $3$ and $-2$ respectively.

![Integral shears translate the off-diagonal monodromy entry by multiples of $D$; rational and integral splitting are shown separately.](figures/fig03_monodromy_splitting.png)

*Figure 3. The upper-right entry moves along $\rho(w)-D\mathbb Z$. It reaches zero exactly when the extension splits over the original lattice. A rational shear may reach zero between lattice points, which diagonalizes the operator over $\mathbb Q$ without proving integer admissibility.*

### Scope

RE-R2 gives a complete second coordinate for the same divisibility obstruction as RE-R1:

```math
\mathfrak o(w)=0
\quad\Longleftrightarrow\quad
D\mid\rho(w)
\quad\Longleftrightarrow\quad
\text{the monodromy extension splits integrally}.
```

Passing to $\mathbb Q$, or to a larger finite-index lattice that admits the rational eigenvector, erases the relevant arithmetic distinction. The result concerns splitting on the original integral lattice and does not strengthen the divisibility obstruction.

---

<a id="section-4"></a>

## §4. The Knight toric ring

> **Status: Proved.** RE-R4. For every coprime positive-$D$ row, evaluation at
> the Knight unit gives the stated quotient-ring isomorphism and exact ideal
> membership criterion.

### Why introduce a ring coordinate

The monodromy extension in §3 reduced the obstruction to one residue $\rho(w)\bmod D$, but it did not retain the positions from which the terms of $\rho(w)$ came. The bridge construction will encode those positions as monomials. Before introducing that encoding, it is useful to establish the ring in which the monomials satisfy the same two power relations as the Collatz row:

```math
Y^u=2,
\qquad
Y^n=3.
```

The ring is a finite arithmetic quotient, not a geometric space, and no background in toric geometry is needed. The word “toric” refers only to the two monomial relations.

### One polynomial relation

Begin with the ordinary quotient

```math
\mathbb Z[Y]/(Y^u-2).
```

The notation $(Y^u-2)$ means the ideal of all polynomial multiples of $Y^u-2$. Two polynomials define the same class when their difference is such a multiple. Since the relation is monic, every class has a unique representative of degree less than $u$:

```math
c_0+c_1Y+\cdots+c_{u-1}Y^{u-1}.
```

For $u=3$, multiplication by $Y$ illustrates the reduction:

```math
Y(c_0+c_1Y+c_2Y^2)
=
2c_2+c_0Y+c_1Y^2.
```

The last coefficient wraps to the constant position and is multiplied by $2$. This is not a cyclic permutation of coefficients. The relation changes the coefficient at the boundary.

In this ordinary polynomial quotient, $Y$ is not assumed to be invertible. The equation $Y^3=2$ does not authorize division by $2$ inside $\mathbb Z[Y]/(Y^3-2)$. Writing $Y^{-1}=Y^2/2$ there would introduce an operation that the integral coefficient ring does not contain.

### Laurent polynomials and ideals

A **Laurent polynomial** is a finite sum

```math
Q(Y)=\sum_{s=p}^q c_sY^s,
\qquad
c_s\in\mathbb Z,
\qquad
p,q\in\mathbb Z,
```

in which negative exponents are permitted. The ring $\mathbb Z[Y,Y^{-1}]$ includes $Y^{-1}$ by definition, so $Y$ is a unit. This is the correct ambient ring for the lifted-height section in §5, whose exponents need not all be nonnegative.

For two Laurent polynomials $f$ and $g$, the ideal $(f,g)$ consists of all combinations

```math
A(Y)f(Y)+B(Y)g(Y),
\qquad
A,B\in\mathbb Z[Y,Y^{-1}].
```

Quotienting by $(f,g)$ declares both $f$ and $g$ equal to zero, together with every algebraic consequence obtained by adding Laurent multiples of them. Accordingly,

```math
\mathscr K_{n,u}
:=
\mathbb Z[Y,Y^{-1}]
\big/
(Y^u-2,Y^n-3)
```

is the **Knight toric ring**.

An equation such as $Y^u=2$ in this section is an equality of classes in the quotient. It is not an identity between Laurent polynomials in the source ring. Equivalently, the difference $Y^u-2$ belongs to the defining ideal. This distinction is what later allows a quotient identity to be converted back into an explicit ideal representation.

Because $Y$ is a unit in the Laurent ring, the relations make both $2=Y^u$ and $3=Y^n$ units in the quotient. Their inverses are supplied by negative powers of $Y$; they are not introduced by informal division in the ordinary polynomial quotient.

The two relations play different roles. With only $Y^u=2$, the Laurent quotient contains inverses of all powers of $2$ and does not collapse to a finite set of integer residues. The second relation supplies another description of a power of the same unit. Comparing the two descriptions creates the integer relation $D=0$. Coprimality then expresses $Y$ itself in terms of the constant units $2$ and $3$. Finiteness comes from this complete sequence, not from the first normal-form reduction alone.

### The first collapse: integers modulo $D$

The two power relations already force an integer relation. In $\mathscr K_{n,u}$,

```math
(Y^u)^n=(Y^n)^u,
```

and hence

```math
2^n=3^u.
```

Thus

```math
D=2^n-3^u
```

is zero in the quotient. The map from the integers into $\mathscr K_{n,u}$ therefore factors through $\mathbb Z/D\mathbb Z$.

This observation determines the characteristic of the quotient, but it does not yet show that every Laurent polynomial reduces to a constant. That is where coprimality enters.

Assume

```math
\gcd(n,u)=1.
```

Bézout’s identity supplies integers $q_{\mathrm K},k_{\mathrm K}$ such that

```math
q_{\mathrm K}u-k_{\mathrm K}n=1.
```

Using the two relations and the fact that $2$ and $3$ are units,

```math
Y
=
Y^{q_{\mathrm K}u-k_{\mathrm K}n}
=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}.
```

The right-hand side is a constant unit. Every positive or negative power of $Y$ is therefore a constant as well. This proves that the natural map

```math
\mathbb Z/D\mathbb Z
\longrightarrow
\mathscr K_{n,u}
```

is surjective.

The Knight unit does not depend on the chosen Bézout pair. Every other solution has the form

```math
q_{\mathrm K}'=q_{\mathrm K}+tn,
\qquad
k_{\mathrm K}'=k_{\mathrm K}+tu.
```

The corresponding residue is multiplied by

```math
\left(2^n3^{-u}\right)^t\equiv1\pmod D,
```

so it gives the same $\gamma$. The construction is attached to the row, not to an arbitrary choice made while applying Bézout’s identity.

If $\gcd(n,u)>1$, Bézout cannot produce exponent $1$ from $u$ and $n$. Then a residual sheet coordinate survives. Part III is devoted to that case.

### Evaluation at the Knight unit

The same Bézout expression defines a distinguished residue modulo $D$:

```math
\gamma
:=
2^{q_{\mathrm K}}3^{-k_{\mathrm K}}
\pmod D.
```

The inverse powers are legitimate because $D$ is coprime to both $2$ and $3$. Indeed, $D$ is odd, and $D\not\equiv0\pmod3$.

The residue $\gamma$ satisfies

```math
\gamma^u\equiv2\pmod D,
\qquad
\gamma^n\equiv3\pmod D.
```

One way to verify the first identity is to use $q_{\mathrm K}u=1+k_{\mathrm K}n$:

```math
\gamma^u
=
2^{q_{\mathrm K}u}3^{-k_{\mathrm K}u}
=
2(2^n)^{k_{\mathrm K}}(3^u)^{-k_{\mathrm K}}
\equiv2\pmod D.
```

The second identity follows in the same way. Evaluation

```math
Q(Y)\longmapsto Q(\gamma)\pmod D
```

therefore sends both defining relations to zero and descends to a homomorphism

```math
\operatorname{ev}_\gamma:
\mathscr K_{n,u}
\longrightarrow
\mathbb Z/D\mathbb Z.
```

It is inverse to the natural map from $\mathbb Z/D\mathbb Z$ found above. Consequently,

```math
\boxed{
\mathscr K_{n,u}
\cong
\mathbb Z/D\mathbb Z.}
```

The target is a residue ring. It need not be a field because $D$ need not be prime. The argument uses only that $\gamma$, $2$, and $3$ are units in that ring.

Here a unit modulo $D$ means a residue with a multiplicative inverse. An integer $a$ is a unit in $\mathbb Z/D\mathbb Z$ exactly when $\gcd(a,D)=1$: Bézout gives integers $r,s$ with $ra+sD=1$, and hence $ra\equiv1\pmod D$. This elementary fact is what makes $3^{-k_{\mathrm K}}$ and all negative powers of $\gamma$ well-defined even when $D$ is composite.

It is also worth separating this quotient from a common-root calculation over $\mathbb C$. The equations $Y^u=2$ and $Y^n=3$ generally have no common complex solution when $D\ne0$. The quotient survives because it forces the integer $D$ to vanish. Its solutions are arithmetic residues modulo $D$, not complex intersection points.

### Kernels and the ideal membership test

Choose any integer representative $\widetilde\gamma$ of the residue $\gamma$. Evaluation of Laurent polynomials modulo $D$ has kernel

```math
(D,Y-\widetilde\gamma).
```

The two-relation quotient has just been shown to be the same ring with the same evaluation map. The first isomorphism theorem therefore identifies the kernels:

```math
\boxed{
(Y^u-2,Y^n-3)
=
(D,Y-\widetilde\gamma)
\quad\text{in }\mathbb Z[Y,Y^{-1}].}
```

Operationally, a Laurent polynomial $Q$ represents zero in the Knight ring exactly when any—and hence every—one of the following holds:

```math
Q(\gamma)\equiv0\pmod D,
```

```math
Q\in(Y^u-2,Y^n-3),
```

or

```math
Q
=
A(Y)(Y^u-2)+B(Y)(Y^n-3)
```

for Laurent polynomials $A$ and $B$. This is the exact ideal membership criterion used later. Evaluation is not a heuristic test at a convenient point; on a coprime row it is an isomorphism of the complete quotient.

The kernel statement can be unpacked without assuming a general theorem about ideals. Reduction modulo $(D,Y-\widetilde\gamma)$ first reduces every integer coefficient modulo $D$ and then replaces every occurrence of $Y$ by $\gamma$. Because $\gamma$ is a unit, the same substitution works for negative powers. The remainder is the single residue $Q(\gamma)$. It is zero exactly when $Q$ belongs to that kernel. The first isomorphism theorem says that a homomorphism identifies its source modulo this kernel with its image; here the image is all of $\mathbb Z/D\mathbb Z$.

### A complete five-element model

The row $(n,u)=(5,3)$ gives the smallest running instance in this explainer. It has

```math
D=2^5-3^3=5
```

and Bézout relation

```math
2\cdot3-1\cdot5=1.
```

The Knight unit is therefore

```math
\gamma
\equiv
2^2\,3^{-1}
\equiv
4\cdot2
\equiv
3
\pmod5.
```

It satisfies

```math
3^3\equiv2\pmod5,
\qquad
3^5\equiv3\pmod5.
```

Thus the exact ideal identity is

```math
(Y^3-2,Y^5-3)
=
(5,Y-3)
\quad\text{in }\mathbb Z[Y,Y^{-1}],
```

and the quotient has the five classes represented by $0,1,2,3,4$. Every Laurent expression in $Y$ reduces to one of these constants. For example,

```math
Q(Y)=Y^5-Y^3-1
```

evaluates to $3-2-1=0$ modulo $5$, and its ideal representation is visible:

```math
Q=(Y^5-3)-(Y^3-2).
```

The computation shows the mechanism on the same row used in §§2–3: the five cokernel classes, the five extension residues, and the five Knight-ring elements are three coordinates on groups of the same order. The natural identifications matter; the objects themselves still arise in different constructions.

### Row $(8,5)$

For $(n,u)=(8,5)$,

```math
D=2^8-3^5=13.
```

The Bézout relation

```math
5\cdot5-3\cdot8=1
```

gives $q_{\mathrm K}=5$ and $k_{\mathrm K}=3$. Since $3^3\equiv1\pmod{13}$,

```math
\gamma
\equiv
2^5\,3^{-3}
\equiv
6
\pmod{13}.
```

Directly,

```math
6^5\equiv2\pmod{13},
\qquad
6^8\equiv3\pmod{13}.
```

Thus

```math
\mathscr K_{8,5}
\cong
\mathbb Z/13\mathbb Z
```

by evaluation at $Y=6$. For example, the Laurent polynomial

```math
Q(Y)=Y^8-Y^5-1
```

has

```math
Q(6)\equiv3-2-1\equiv0\pmod{13},
```

so it belongs to $(Y^5-2,Y^8-3)$. In this case the relation is already visible without evaluation:

```math
Q=(Y^8-3)-(Y^5-2).
```

![The powers of the Knight unit $\gamma=6$ modulo $13$, with the relations $\gamma^5=2$ and $\gamma^8=3$ distinguished.](figures/fig04_knight_orbit.png)

*Figure 4. Evaluation at the Knight unit collapses the two Laurent relations to one residue coordinate. The marked powers verify the defining relations; the circular arrangement is a picture of powers in $(\mathbb Z/13\mathbb Z)^\times$, not an integral basis of the Laurent quotient.*

### What this coordinate retains

For the lifted-height polynomial $\mathcal P_L$ introduced in §5, RE-R3 and RE-R4 combine to give

```math
D\mid F(L)
\quad\Longleftrightarrow\quad
\mathcal P_L(\gamma)\equiv0\pmod D
\quad\Longleftrightarrow\quad
\mathcal P_L\in(Y^u-2,Y^n-3).
```

These are three exact forms of the same class-level obstruction. The Knight ring retains the Laurent expression long enough for support and ideal relations to be discussed, but evaluation at $\gamma$ ultimately collapses it to the same cyclic residue as §§2–3.

The theorem does not say that every relation in the Laurent ideal comes from a legal bridge. Ideal membership forgets endpoint order, nonnegativity, canonical rooting, and least period. Those conditions belong to the distinguished representatives developed in the next sections. Nor does the coprime isomorphism apply unchanged to noncoprime rows; there the unresolved power of $Y$ becomes the sheet variable of Part III.

---

<a id="section-5"></a>

## §5. Bridge gauge and lifted height

> **Status: Proved.** RE-R3 and RE-R5. Odd-phase elimination, the weighted
> bridge-gauge cokernel isomorphism, the lifted-height identity, and the
> mechanical source-character identities are exact. The Knight evaluation
> criterion uses a coprime positive-$D$ row.

### From physical phases to odd phases

The operator $A_w$ in §2 has one equation for every physical step. A word with $u$ odd steps and $z$ zero steps therefore gives an $n$-dimensional system even though the nontrivial affine source occurs only at the odd phases. RE-R5 first removes the zero-phase variables by integral elimination.

Let $j_i$ be the physical position of odd step $i$, and let

```math
\gamma_i=j_{i+1}-j_i-1
```

be the number of zero steps following it, with cyclic indices. The branch equations for a general physical source $b$ begin with

```math
2v_{j_i+1}-3v_{j_i}=b_{j_i},
```

followed by $\gamma_i$ zero-step equations

```math
2v_{m+1}-v_m=b_m.
```

The components $\gamma_i$, and the vector $\boldsymbol\gamma=(\gamma_i)$ formed from them, are gap data. They are unrelated to the scalar Knight unit $\gamma$ of §4; the boldface will be retained whenever the gap vector is meant.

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

This small calculation explains both sides of the general formula: the next odd coordinate acquires the factor $2^{\gamma_i+1}$, while sources deeper in the gap acquire successive powers of $2$. No division has been used.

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

This is integral elimination. Each removed zero equation has a coefficient $-1$ at the variable being eliminated, so the required row and column operations are unimodular. More precisely, $A_w$ is integrally equivalent, up to signs on a trivial block, to

```math
I_z\oplus\mathcal B_{\boldsymbol\gamma}.
```

The identity block has no cokernel. Hence

```math
\operatorname{coker}A_w
\cong
\operatorname{coker}\mathcal B_{\boldsymbol\gamma}.
```

For the physical Collatz source $b=\mathbf w$, each gap contains one initial one-bit followed by zero-bits, so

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

In the cycle strip $0<z<u$, these increments specialize to $0$ or $1$. The general RE-R5 gauge below needs only their nonnegativity.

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

The one-sided bridge inequality is exactly what makes $\gamma_i\geq0$. The endpoint equality supplies cyclic closure.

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

The varying gaps have been moved out of the operator and into a diagonal change of scale. The operator $\mathcal G_a$ depends only on the mechanical row; the bridge now appears in the lattice on which it acts and in the source vector.

### Why the lattice must change

Unless $L=\mathbf0$, the determinant of $D_L$ is a positive power of $2$, not $\pm1$. Thus $D_L$ is not a unimodular change of basis on the standard lattice $\mathbb Z^u$. Treating it as one would erase precisely the powers of $2$ carried by the bridge.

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

In coordinate $i$, this lattice permits multiples of $2^{-L_i}$. A larger bridge height therefore refines that coordinate by a finer dyadic spacing. The map $D_L:\Lambda_L\to\mathbb Z^u$ is an isomorphism of free abelian groups, even though the same diagonal matrix is not an automorphism of $\mathbb Z^u$.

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

The vector $(m,n/2)$ belongs to $\Lambda_L$ exactly because $D_L(m,n/2)=(m,n)$ is integral. The source $2^{-L}=(1,1/2)$ is natural in this weighted basis. It is not an integer vector in the standard basis, and multiplying the second coordinate by $2$ is not a unimodular automorphism of $\mathbb Z^2$. The change is exact only when its domain is stated as $\Lambda_L$.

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

Its vanishing says that the source $2^{-L}$ has a preimage in the weighted lattice. Through the displayed integral identifications, this is equivalent to the original cyclic profile having an integer solution.

The standard lattice $\mathbb Z^u$ is contained in $\Lambda_L$. The quotient $\Lambda_L/\mathbb Z^u$ is a finite group whose order is a power of $2$. Both cokernels of $\mathcal G_a$ have the odd order $D$. It follows that the inclusion induces an abstract isomorphism between the standard-lattice and weighted-lattice cokernels: any possible difference would be both $2$-primary and of odd order. This observation concerns the abstract finite groups. It does not identify their simple representatives coordinate by coordinate.

There are therefore two distinct statements that should not be compressed into one. The gauge map $D_L$ gives an explicit isomorphism from the odd-phase quotient to the weighted-lattice quotient and sends $[\mathbf1]$ to $[2^{-L}]$. The inclusion $\mathbb Z^u\subseteq\Lambda_L$ gives a further abstract isomorphism because the obstruction order is odd. Neither statement says that coefficient bounds, signs, or support are unchanged. A vector that is integral and sparse in one chosen basis may have fractional dyadic coordinates in another while representing the same finite class.

This basis sensitivity is why the later positivity, norm, and support arguments are stated for distinguished representatives rather than for an arbitrary element of an abstractly isomorphic cokernel.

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

On a coprime row, $t\mapsto r_t$ permutes $0,\ldots,u-1$. The zero bridge occupies each base residue height once. Raising $L_t$ by one lifts the corresponding height by a complete band of $u$. The bridge is therefore visible as a set of integral height lifts above the mechanical residue band.

Two index orders are present here. The index $t$ follows the odd steps in temporal order around the word. The value $r_t$ gives the location of that step in residue order. Coprimality makes the conversion a permutation, but it does not make the two orders identical. The height $\mathfrak h_t=r_t+uL_t$ carries both pieces: its residue modulo $u$ records the residue slot, and its quotient by $u$ records the bridge lift.

The Laurent section is

```math
\mathcal P_L(Y)
=
\sum_{t=0}^{u-1}Y^{-\mathfrak h_t}.
```

Negative exponents are the reason §4 used a Laurent ring. At the Knight unit $\gamma$,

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

When actual residue values are compared, rather than only their vanishing, the unit factor must be retained.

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

The bridge is legal but not integer admissible. The calculation is still a valid illustration of the lifted-height construction, because RE-R3 defines $\mathcal P_L$ for every legal bridge; admissibility is the additional vanishing condition.

![Mechanical residue heights and the bridge-lifted heights for Example 3.6 on row $(8,5)$.](figures/fig05_lifted_height.png)

*Figure 5. The mechanical heights occupy the base residue band. The nonzero bridge raises two coordinates by one full band of $u=5$. The plot shows the same data encoded by $2^{-L}$ in the weighted lattice and by $Y^{-\mathfrak h_t}$ in the Laurent section.*

### Mechanical source and affine complement

Let $\alpha$ be the mechanical rational profile, so that

```math
\mathcal G_a\alpha=\mathbf1.
```

If $y$ is the candidate profile satisfying $\mathcal G_ay=2^{-L}$, then $Z=\alpha-y$ satisfies

```math
\mathcal G_aZ=\mathbf1-2^{-L}.
```

The source $\mathbf1-2^{-L}$ is the candidate’s affine difference from the mechanical source. It is not a second independent obstruction.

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

Iteration around the mechanical operator gives $Dy_0=\lambda_a(b)$. On the three distinguished sources,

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

These identities explain what the gauge retains. The abstract cokernel class still reduces to one residue modulo $D$, but $2^{-L}$ records dyadic height and positivity, while its affine complement records rooted loss relative to the mechanical source. Integral elimination and diagonal rescaling do not preserve the small alphabet, sign pattern, or support of the physical carry vector. Those are representative-level properties, not invariants of the abstract cyclic group.

### Scope

RE-R5 identifies the full physical cokernel, the odd-phase cokernel, and the weighted bridge-gauge cokernel. RE-R3 identifies the bridge numerator with the Laurent evaluation, up to the explicit unit $3^{u-1}$. Together they provide two structured representatives of the same obstruction:

```math
[2^{-L}]
\quad\text{and}\quad
\mathcal P_L(Y).
```

The constructions do not make an arbitrary ideal relation into a legal bridge, and their abstract isomorphisms do not preserve positivity or sparse support automatically. Those retained constraints are the reason not to collapse immediately to $\mathbb Z/D\mathbb Z$.

---

<a id="section-6"></a>

## §6. Six equivalent realizations

> **Status: Proved.** This is RE-R6. It is a theorem about the six objects
> listed below where their legal, canonical, coprime positive-$D$ domains
> overlap, at a canonical odd-step root.

The preceding sections have described the same obstruction in several coordinate systems. RE-R6 identifies those descriptions exactly. This is not just a list of tests that happen to give the same answer: there are natural maps between the relevant quotient groups, and under those maps each object has the same coordinate in the cyclic group $\mathbb Z/D\mathbb Z$, up to a unit factor.

There are two qualifications in that statement. First, the objects are not literally equal before the coordinate systems are identified. A vector class in one cokernel is not the same kind of object as a polynomial value modulo $D$. Second, some formulas differ by a *unit*: a number invertible modulo $D$. Multiplying by a unit changes the label of a residue but cannot change whether that residue is zero. Since $D=2^n-3^u$ is odd and is coprime to $3$, the powers of $2$ and $3$ that occur below are units modulo $D$.

A natural identification here is an isomorphism determined by the construction, rather than an arbitrary relabeling of the $D$ classes. For example, eliminating the physical zero steps sends a physical vector to its odd-step coordinates, and the inverse map restores the eliminated entries by the same recurrence. This gives a specified isomorphism between the physical and odd-phase cokernels. The diagonal bridge gauge supplies the next specified isomorphism. Finally, evaluation at the Knight unit identifies the resulting cyclic quotient with $\mathbb Z/D\mathbb Z$. Each comparison can therefore be followed in both directions.

This also explains why classes and representatives must be kept distinct. A class is an equivalence class modulo the image of an operator; a representative is a particular vector or polynomial chosen from that class. The class determines the obstruction. The representative may additionally have small coefficients, nonnegative entries, sparse support, or a useful order. Those properties generally do not survive an arbitrary change of representative, so RE-R6 records them rather than treating the final residue as the whole structure.

### The six coordinates

At the chosen root, the six realizations are:

| Coordinate system | Obstruction representative | Information retained by the representative |
|---|---|---|
| Physical cyclic operator | $[\mathbf w]\in\operatorname{coker}A_w$ | the complete binary word and its physical cyclic order |
| Physical carry | $-2^n[\kappa]\in\operatorname{coker}A_w$ | the bounded local carry produced by a binary lift |
| Odd-phase operator | $[\mathbf1]\in\operatorname{coker}\mathcal B_{\boldsymbol\gamma}$ | the zero-gap word between successive odd steps |
| Weighted bridge gauge | $[2^{-L}]\in\Lambda_L/\mathcal G_a\Lambda_L$ | bridge heights and the positivity constraints imposed by legality |
| Laurent section | $3^{u-1}\mathcal P_L(\gamma)\pmod D$ | the sparse set of rooted lifted heights |
| Monodromy extension | $\rho(w)\pmod D$ | the off-diagonal term in the triangular monodromy |

Here $\operatorname{coker}A_w$ means $\mathbb Z^n/A_w\mathbb Z^n$, as in §2. The odd-phase cokernel and the weighted bridge quotient are analogous: in each case, vectors that differ by the image of the displayed operator are treated as equivalent. The Laurent section is

```math
\mathcal P_L(Y)=\sum_{t=0}^{u-1}Y^{-\mathfrak h_t},
\qquad
\mathfrak h_t=r_t+uL_t,
```

and $\gamma$ is the Knight unit, the common solution of $\gamma^u=2$ and $\gamma^n=3$ modulo $D$. Negative powers cause no difficulty here: $\gamma$ is a unit modulo $D$, so $\gamma^{-m}$ means the inverse of $\gamma^m$.

The exact scalar identity joining the last two scalar realizations is

```math
\rho(w)=F(L)
\equiv 3^{u-1}\mathcal P_L(\gamma)\pmod D.
```

The factor $3^{u-1}$ is part of the comparison. Omitting it would still give an equivalent *vanishing test*, because it is a unit, but not the correctly normalized residue.

The canonical odd-step root is part of the normalization as well. Rotating a cyclic word changes several displayed representatives and may multiply a scalar coordinate by a unit. Selecting one root fixes those choices so that the identities above compare exact coordinates, not merely unrooted vanishing statements.

### Why the carry entry includes $-2^n$

Choose an integral lift $R$ of a solution modulo $2^n$. The carry vector is defined by

```math
A_wR=\mathbf w+2^n\kappa.
```

Passing to the cokernel kills the left side, and therefore gives

```math
[\mathbf w]=-2^n[\kappa].
```

Thus the carry realization is $-2^n[\kappa]$, not $[\kappa]$ itself. The latter differs by a unit, so its vanishing is equivalent, but writing the factor preserves the exact class identity. The reduction to odd-phase coordinates is then obtained by unimodular elimination of the zero steps, and the bridge gauge is a diagonal rescaling of that reduced system. These operations change coordinates without changing the underlying integral quotient.

### One obstruction, not six independent chances

All six entries vanish simultaneously:

```math
\boxed{
[\mathbf w]=0
\quad\Longleftrightarrow\quad
-2^n[\kappa]=0
\quad\Longleftrightarrow\quad
[\mathbf1]=0
\quad\Longleftrightarrow\quad
[2^{-L}]=0
\quad\Longleftrightarrow\quad
\mathcal P_L(\gamma)=0
\quad\Longleftrightarrow\quad
\rho(w)\equiv0\pmod D.}
```

Equivalently, every entry vanishes exactly when $D\mid\rho(w)$. They must therefore not be counted as six statistically independent barriers to admissibility. They are six descriptions of one barrier.

The distinction among the descriptions remains useful. The residue $\rho(w)\bmod D$ forgets how it was produced. The carry vector retains small local entries; the bridge representative retains nonnegative heights; the Laurent section retains sparse support; and the monodromy matrix retains the triangular extension in which the residue appears. A proof may therefore be easy in one coordinate and opaque in another even though the final obstruction class is the same.

![The obstruction class linked to its six exact realizations.](figures/fig06_five_faces.png)

*Figure 6. The arrows denote the specified identifications and unit rescalings. The annotations outside the central class record representative-level information that is retained before scalar reduction.*

The comparison source $\mathbf1-2^{-L}$ is not a seventh obstruction. It is the affine difference between the mechanical representative $\mathbf1$ and the candidate representative $2^{-L}$. Its scalar coordinate is the rooted loss

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=M_{u,z}-F(L).
```

Likewise, the modulo-$2D$ rooted refinement and resultants at other roots contain additional information about particular representatives, but they are not additional entries in RE-R6.

For the row $(n,u)=(8,5)$ and bridge $L=(0,0,1,0,1,0)$, §5 found

```math
F(L)=251\equiv4\pmod{13},
\qquad
\mathcal P_L(6)\equiv10\pmod{13}.
```

Since $3^{u-1}=3^4\equiv3\pmod{13}$, the normalized Laurent coordinate is $3\cdot10\equiv4$, exactly the monodromy residue. The corresponding cokernel classes are nonzero. The six descriptions agree on non-admissibility while exposing different reasons one might use in a later argument.

RE-R6 organizes the framework; it does not by itself exclude cycles. The next part chooses the bridge and polynomial coordinates because they retain the ordered height data needed for the boundary and packing arguments.

---

## Part II — The polynomial realization

Part II selects the coprime bridge coordinate and develops its lossless boundary polynomial, two integral quotients, orbit recovery, packing bounds, and the proved low-rank exclusions. Sections 7–9 use one standing coprime, nonzero legal-bridge scope; §10 explicitly resets to every positive-$D$ row.

---

<a id="section-7"></a>

## §7. Dyadic profile and boundary polynomial

> **Status: Proved.** This section explains the boundary-encoding and
> boundary-character portions of Manuscript Theorem 3.1 and
> Lemmas 3.2–3.5. The boundary is a lossless encoding of a nonzero legal
> bridge on a fixed coprime positive-denominator row, and its evaluation
> gives an exact test for integer admissibility.

Part I identified several realizations of the same obstruction class. The boundary construction now chooses a more structured representative. It reorders the bridge by its residue rank, converts height into powers of two, and takes a discrete boundary. The resulting polynomial retains the entire bridge, but its nonzero coefficients occur only where the reordered height changes. This is the interface between the algebraic obstruction and the plateau geometry used later.

Throughout Part II, unless a later section states otherwise, fix

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0,
```

and a nonzero legal bridge

```math
L=(L_0,\ldots,L_u),
\qquad
L_0=L_u=0,
\qquad
L_t\ge0,
\qquad
L_{t+1}\le L_t+a_t,
```

where

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

The terminal value $L_u=0$ closes the bridge; it is not an additional cyclic coordinate.

### From temporal order to residue order

The entries $L_t$ are naturally listed in temporal order: $t$ counts successive odd phases. For the polynomial construction, the useful order is instead

```math
r_t=tz\bmod u.
```

Because $\gcd(u,z)=1$, multiplication by $z$ permutes the residue classes $0,\ldots,u-1$. Let $\pi$ denote the inverse permutation, so that $\pi(r_t)=t$, and define the residue-ordered height profile by

```math
H_r=L_{\pi(r)}.
```

No height has been added or removed; only its position has changed. This reordering matters because multiplication by $X^z$ in the quotient ring of §8 couples consecutive temporal slots. With the reverse-exponent convention used here, it carries slot $t+1$ into slot $t$, not $t$ into $t+1$.

The mechanical increment records the possible wrap in this permutation:

```math
r_{t+1}=r_t+z-ua_t.
```

If $r_t+z<u$, then $a_t=0$ and the next rank is obtained by ordinary addition. If $r_t+z\ge u$, then $a_t=1$ and one copy of $u$ is removed. Writing $e_t=u-1-r_t$, the exact monomial identity is

```math
X^zX^{e_{t+1}}
=
X^{e_t+ua_t}
=
2^{a_t}X^{e_t}
\qquad\text{in }\mathbb Z[X]/(X^u-2).
```

The temporal-to-residue permutation is therefore adapted to the algebra rather than chosen only to make the height plot look simpler.

Let

```math
M=\max_{0\le r<u}H_r.
```

The plateau count $K(L)$ is the number of maximal constant intervals in the linear list

```math
H_0,H_1,\ldots,H_{u-1}.
```

The word *linear* is important. The endpoints $r=0$ and $r=u-1$ are not identified when plateaux are counted. Thus equal values at the two ends belong to different plateaux if a different height occurs between them. This convention is forced by the twisted closing coefficient below. The interior sites are compared by an ordinary difference, whereas the two endpoint values enter as $2d_0-d_{u-1}$; they are not being compared as equal-status neighbors on a circle.

### Dyadic recoding

Replace height by the positive integer profile

```math
d_r=2^{M-H_r}.
```

This reverses the vertical order: a maximum-height site has value $1$, and a site at height zero has value $2^M$. It loses no information once $M$ is known, since

```math
H_r=M-\log_2d_r.
```

The normalization by $M$ is essential. It ensures

```math
d_0=2^M,
\qquad
\min_r d_r=1,
```

because $H_0=L_0=0$ and some site attains height $M$. Package the profile as

```math
\mathcal V_L(X)
=
\sum_{r=0}^{u-1}d_rX^{u-1-r}.
```

This introduces the Part II polynomial variable $X$. It is distinct from the Laurent variable $Y$ of Part I: $\mathcal V_L(X)$ is a positive dyadic profile, not the lifted-height Laurent section $\mathcal P_L(Y)$. Section 8 will place $X$ in the integral quotient $\mathbb Z[X]/(X^u-2)$.

At this stage $\mathcal V_L$ has $u$ positive coefficients. The boundary polynomial will retain the same data in a sparse difference form.

### The twisted discrete boundary

For an ordinary finite list, the interior discrete differences are $d_r-d_{r-1}$. They vanish exactly along a flat run. A cyclic closing difference would be $d_0-d_{u-1}$, but the ring used in this framework has the relation $X^u=2$, not $X^u=1$. The correct closing coefficient is therefore twisted by the factor $2$:

```math
Q_L^\partial(X)
=
(2d_0-d_{u-1})
+
\sum_{r=1}^{u-1}(d_r-d_{r-1})X^{u-r}.
```

The support of a polynomial is the set of exponents at which its coefficient is nonzero; $\#\operatorname{supp}Q$ denotes the size of that set.

For a general vector $v=(v_0,\ldots,v_{u-1})$, write this operation as $\partial_uv$. If

```math
\mathcal R_v(X)=\sum_{r=0}^{u-1}v_rX^{u-1-r},
```

direct expansion gives

```math
\partial_uv
=
(X-1)\mathcal R_v-v_0(X^u-2).
```

Consequently, in the quotient ring where $X^u=2$,

```math
Q_L^\partial=(X-1)\mathcal V_L.
```

This identity explains both the unusual closing term and the role of the boundary in §8.

It is useful to separate two kinds of sparsity. The profile polynomial $\mathcal V_L$ has a positive coefficient at every residue. The boundary polynomial is supported at changes of that profile, together with the twisted closing site. A zero boundary coefficient therefore means that two adjacent profile values agree; it does not mean that the bridge has vanished at either site.

### Why the boundary is lossless

Write an arbitrary degree-$<u$ polynomial in the boundary indexing as

```math
Q=c_0+\sum_{r=1}^{u-1}c_rX^{u-r}.
```

If $Q=\partial_uv$, then $c_r=v_r-v_{r-1}$ for $r\ge1$. Summing all coefficients telescopes:

```math
Q(1)=v_0.
```

The entire vector can therefore be reconstructed over the integers:

```math
v_0=Q(1),
\qquad
v_r=Q(1)+\sum_{i=1}^rc_i.
```

Thus $\partial_u:\mathbb Z^u\to\mathbb Z[X]_{<u}$ is an invertible integer linear transformation, where $\mathbb Z[X]_{<u}$ means the integer polynomials of degree less than $u$. In matrix language, it is unimodular: its inverse also has integer entries. Applied to an actual bridge boundary, the formulas give

```math
M=\log_2Q_L^\partial(1),
\qquad
d_0=Q_L^\partial(1),
\qquad
d_r=Q_L^\partial(1)+\sum_{i=1}^rc_i,
```

followed by

```math
H_r=M-\log_2d_r,
\qquad
L_t=H_{r_t}.
```

There is therefore no scale or additive-height ambiguity. A candidate polynomial comes from a nonzero legal bridge precisely when this inverse produces, for some integer $M\ge1$, powers of two $d_r\in[1,2^M]$ with minimum $1$, and the recovered values obey

```math
2^{a_t}d_{r_{t+1}}\ge d_{r_t}.
```

This is the exponentiated form of bridge legality.

These recognition conditions also clarify why an arbitrary sparse polynomial is not automatically a bridge boundary. Its coefficient sum must be a positive power of two; every reconstructed partial sum must be a power of two in the prescribed range; at least one must equal $1$; and the values must satisfy the temporal inequalities after applying the inverse residue permutation. Sparsity by itself supplies none of these constraints.

The same transformation explains primitivity. The content $\operatorname{cont}(Q)$ is the greatest common divisor of all coefficients of $Q$. Since $\min_r d_r=1$, the entries of the dyadic profile have gcd $1$. An invertible integer transformation preserves that gcd, so

```math
\operatorname{cont}(Q_L^\partial)=1.
```

More explicitly, a unimodular matrix and its integer inverse express the old coefficient vector as integer combinations of the new one and conversely. The common divisors of the two vectors are therefore the same. Primitivity is not an extra coprimality estimate imposed on the boundary; it is inherited exactly from the normalized dyadic profile.

Finally, each transition between two successive linear plateaux gives one nonzero interior difference. There are $K(L)-1$ such transitions. The closing coefficient is always positive:

```math
2d_0-d_{u-1}
=
2^{M+1}-d_{u-1}
\ge 2^M>0.
```

It contributes one further supported coefficient, and hence

```math
\#\operatorname{supp}Q_L^\partial=K(L),
\qquad
Q_L^\partial(1)=2^M.
```

The first identity says that support measures plateau complexity exactly. It does not say that a small value of $K$ is already incompatible with admissibility. The later packing argument needs the integral quotient and, for its coefficient-size conclusion, a least-period hypothesis.

### The boundary character

Part II writes the scalar Knight unit $\gamma$ of §4 as $\xi:=\gamma\in\mathbb Z/D\mathbb Z$. Thus

```math
\xi^u=2,
\qquad
\xi^n=3.
```

The rooted bridge numerator is

```math
F(L)=
\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},
```

where $j_t$ is the physical position of the $t$-th odd step. The odd-position identity

```math
nt-uj_t=r_t+uL_t
```

allows the profile evaluation to be reindexed in temporal order. Using $\xi^u=2$ and $\xi^n=3$ yields

```math
\mathcal V_L(\xi)
=
2^M\xi^{u-1}3^{1-u}F(L)
\quad\text{in }\mathbb Z/D\mathbb Z.
```

Evaluating the boundary identity gives

```math
Q_L^\partial(\xi)
=(\xi-1)\mathcal V_L(\xi).
```

Every displayed factor multiplying $F(L)$ is a unit modulo $D$. For $\xi-1$, if a prime divided both $D$ and $\xi-1$, then $\xi^u\equiv1$ and $\xi^u\equiv2$ modulo that prime, an impossibility. The vanishing criterion is therefore exact:

```math
D\mid F(L)
\quad\Longleftrightarrow\quad
Q_L^\partial(\xi)=0
\quad\text{in }\mathbb Z/D\mathbb Z.
```

This is an equivalence of vanishing conditions, not an equality of the two displayed residues.

At this point the construction has accomplished two different tasks. The inverse formulas show that $Q_L^\partial$ retains all bridge data. The evaluation at $\xi$ discards most of that representative geometry and keeps only its class in the one-dimensional obstruction group. Later arguments can move between these two levels: modular evaluation decides admissibility, while support and coefficient size use the unreduced polynomial.

### Example 3.6: a legal boundary that is not admissible

Take

```math
(n,u,z)=(8,5,3),
\qquad
D=13,
```

with

```math
a=(0,1,0,1,1),
\qquad
L=(0,0,1,0,1,0).
```

The successive bridge differences are

```math
(0,1,-1,1,-1)\le(0,1,0,1,1)=a,
```

so the bridge is legal. The resulting zero-gap sequence is

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
\gamma=(0,0,1,0,2).
```

It is nonnegative and sums to $z=3$. Starting at physical position zero, these gaps place the odd steps at $j=(0,1,2,4,5)$, including the closing gap from $j_4=5$ to $j_5=j_0+n=8$. Its residue permutation and inverse are

```math
r=(0,3,1,4,2),
\qquad
\pi=(0,2,4,1,3).
```

Reordering and recoding give

```math
H=(0,1,1,0,0),
\qquad
M=1,
\qquad
d=(2,1,1,2,2).
```

The linear profile has three plateaux: $\{0\}$, $\{1,2\}$, and $\{3,4\}$. Its boundary coefficients are

```math
2d_0-d_4=2,
\quad
d_1-d_0=-1,
\quad
d_2-d_1=0,
\quad
d_3-d_2=1,
\quad
d_4-d_3=0.
```

Thus

```math
Q_L^\partial(X)=2-X^4+X^2,
\qquad
Q_L^\partial(1)=2,
\qquad
\#\operatorname{supp}Q_L^\partial=3=K(L).
```

Running the inverse formulas confirms losslessness in the same example. Starting only with $Q=2-X^4+X^2$, one finds $Q(1)=2$, hence $M=1$. The successive partial sums recover

```math
d=(2,1,1,2,2),
```

then $H_r=1-\log_2d_r$ recovers $H=(0,1,1,0,0)$, and $L_t=H_{r_t}$ returns the original cyclic bridge coordinates $(0,0,1,0,1)$, with the terminal anchor $L_5=0$.

The odd positions are $j=(0,1,2,4,5)$, giving

```math
\begin{aligned}
F(L)
&=
2^0 3^4+2^1 3^3+2^2 3^2+2^4 3+2^5\\
&=
81+54+36+48+32\\
&=
251
\equiv4\pmod{13}.
\end{aligned}
```

Here $5u-3n=1$, so $\xi=2^5 3^{-3}\equiv6\pmod{13}$. Direct evaluation confirms the same nonvanishing conclusion:

```math
Q_L^\partial(6)
\equiv
2+6^2-6^4
\equiv3\not\equiv0
\pmod{13}.
```

The residues $4$ and $3$ differ because the boundary character includes an invertible normalization. Both are nonzero, so this legal bridge is not integer admissible and does not support a Collatz cycle. It is nevertheless a complete example of the boundary construction; the quotient and orbit-recovery results in §8 apply only after admissibility has been established. The standing nonzero condition is also visible here through $M=1$; the zero bridge, for which $M=0$, is a separate low-rank case rather than an exception hidden in the reconstruction theorem.

![Example 3.6 transformed from residue-ordered heights to its dyadic profile and signed boundary coefficients.](figures/fig07_boundary_polynomial.png)

*Figure 7. The three panels show the actual transformations, not three independent summaries. Flat runs of the dyadic profile give zero interior coefficients, while the twisted closing term remains nonzero. The final evaluation records that this particular legal bridge is nonadmissible.*

The boundary has compressed the bridge into its transitions without discarding its heights. What remains is to replace its modular vanishing by an exact integral factorization and to explain why a second, positive quotient recovers the orbit.

---

<a id="section-8"></a>

## §8. Integral factorization and orbit recovery

> **Status: Proved.** This section explains the factorization,
> orbit-recovery, and least-period clauses of Manuscript Theorem 3.1 and
> Lemmas 4.1–4.4. For a nonzero legal bridge on a coprime
> positive-denominator row, integer admissibility is equivalent to the unique
> integral factorization of its boundary by $\mathfrak r_{n,u}$. A distinct
> positive quotient then recovers the odd orbit entries. Full support of the
> boundary quotient additionally requires least period.

Section 7 reduced integer admissibility to the congruence

```math
Q_L^\partial(\xi)=0
\quad\text{in }\mathbb Z/D\mathbb Z.
```

A congruence gives a yes-or-no obstruction coordinate, but it does not yet exhibit the integer object behind that vanishing. The present section lifts the congruence to a factorization in a finite-rank quotient ring. Two inputs can be factored by the same transfer polynomial: the signed boundary $Q_L^\partial$, whose quotient is used for gap estimates, and the positive profile $\mathcal V_L$, whose quotient contains the orbit.

Retain the fixed coprime row

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0,
```

and write

```math
\mathcal A=\mathbb Z[X]/(X^u-2),
\qquad
\mathfrak r_{n,u}(X)=2X^z-3.
```

### Multiplication as an integer linear map

Every element of $\mathcal A$ has a unique representative of degree less than $u$:

```math
b_0+b_1X+\cdots+b_{u-1}X^{u-1}.
```

The relation $X^u=2$ reduces higher powers. For example, $X^{u+j}=2X^j$. As an additive group, $\mathcal A$ is therefore $\mathbb Z^u$ with basis $1,X,\ldots,X^{u-1}$.

Multiplication by $\mathfrak r_{n,u}$ is an integer linear map on this rank-$u$ group:

```math
\mu_{\mathfrak r}:\mathcal A\longrightarrow\mathcal A,
\qquad
B\longmapsto\mathfrak r_{n,u}B.
```

In the displayed basis, reduction by $X^u=2$ turns this operation into a $u\times u$ integer matrix. Solving

```math
Q=\mathfrak r_{n,u}B
\quad\text{in }\mathcal A
```

is thus an ordinary integer linear system. A nonzero determinant makes the solution unique over $\mathbb Q$, but integrality remains a separate condition: the vector $Q$ must lie in the image lattice of $\mu_{\mathfrak r}$.

The row $(n,u,z)=(5,3,2)$ gives a small exact model. In $\mathbb Z[X]/(X^3-2)$, let

```math
B=b_0+b_1X+b_2X^2,
\qquad
\mathfrak r_{5,3}=2X^2-3.
```

Reducing $X^3$ to $2$ and $X^4$ to $2X$ gives

```math
\mathfrak r_{5,3}B
=
(-3b_0+4b_1)
+
(-3b_1+4b_2)X
+
(2b_0-3b_2)X^2.
```

Thus multiplication is represented by

```math
\begin{pmatrix}
-3&4&0\\
0&-3&4\\
2&0&-3
\end{pmatrix},
```

whose determinant is $5=2^5-3^3$. The map is injective, but its image has index $5$ in $\mathbb Z^3$: precisely one residue-class obstruction remains. The general resultant calculation is the $u$-dimensional version of this concrete matrix.

The determinant of this particular multiplication map is the resultant

```math
\operatorname{Res}(X^u-2,2X^z-3).
```

In this setting, “resultant” is not an additional abstract object: it is the determinant of the integer matrix just described. Over a field it can also be computed by evaluating the second polynomial at all roots of the first. If $\alpha^u=2$, coprimality of $u$ and $z$ means that $\alpha\mapsto\alpha^z$ permutes the $u$ roots after their $u$-th powers are fixed. Hence

```math
\begin{aligned}
\det\mu_{\mathfrak r}
&=
\prod_{\eta^u=2^z}(2\eta-3)\\
&=
(-1)^u2^u
\left(\left(\frac32\right)^u-2^z\right)\\
&=
(-1)^u(3^u-2^{u+z})
=\pm D.
\end{aligned}
```

The nonzero determinant proves that multiplication by $\mathfrak r_{n,u}$ is injective. Its absolute value also gives the index of the image lattice, so

```math
\mathcal A/\mathfrak r_{n,u}\mathcal A
```

has exactly $D$ elements.

The root product is a convenient determinant calculation, not an assertion that the integral quotient ring has been replaced by complex roots. The matrix, its image lattice, and the quotient remain integral throughout. Likewise, knowing only that the index is $D$ would not identify the quotient with a particular cyclic group; that identification comes from evaluation.

### Evaluation identifies the missing congruence

The distinguished unit $\xi\in\mathbb Z/D\mathbb Z$ satisfies

```math
\xi^u=2,
\qquad
\xi^n=3.
```

Substitution $X\mapsto\xi$ respects the defining relation of $\mathcal A$. It also kills the transfer polynomial, because

```math
2\xi^z
=
\xi^u\xi^z
=
\xi^n
=3.
```

Evaluation therefore induces a ring homomorphism

```math
\mathcal A/\mathfrak r_{n,u}\mathcal A
\longrightarrow
\mathbb Z/D\mathbb Z.
```

It is onto because constant polynomials supply every residue class. Its source and target both have $D$ elements, so it is an isomorphism. This adds the fact that a determinant alone would not provide: it identifies the specific scalar coordinate on the finite quotient.

Consequently, for every $Q\in\mathbb Z[X]_{<u}$,

```math
Q(\xi)=0
\quad\Longleftrightarrow\quad
\exists!\,B_Q\in\mathbb Z[X]_{<u}:
\quad
Q=\mathfrak r_{n,u}B_Q
\text{ in }\mathcal A.
```

Existence is the kernel statement. Uniqueness follows from injectivity of $\mu_{\mathfrak r}$.

In the $u=3$ model above, the same statement says that the index-five image is exactly the kernel of evaluation at the distinguished residue $\xi\in\mathbb Z/5\mathbb Z$. The determinant measures how many cosets there are, while evaluation names those cosets. Here $2u-n=1$, so

```math
\xi=2^2 3^{-1}\equiv3\pmod5,
\qquad
\xi^3\equiv2,
\qquad
\xi^5\equiv3.
```

For the simplest input $B=1$, one has $Q=\mathfrak r_{5,3}=2X^2-3$, and indeed $Q(3)=15\equiv0\pmod5$. More generally, the three coefficient equations in the displayed matrix have an integral solution exactly when the corresponding polynomial vanishes at $3$ modulo $5$. This input isolates the factorization map; it is not being asserted to be a bridge boundary.

### The explicit cofactor

The quotient can be recovered without solving a new linear system for each input. Set

```math
W(X)=
\sum_{k=0}^{u-1}
3^{u-1-k}(2X^z)^k.
```

This is the finite geometric identity

```math
(A-B)
\sum_{k=0}^{u-1}B^{u-1-k}A^k
=A^u-B^u
```

with $A=2X^z$ and $B=3$. Thus

```math
\begin{aligned}
\mathfrak r_{n,u}W
&=(2X^z)^u-3^u\\
&=2^u(X^u)^z-3^u\\
&=2^{u+z}-3^u\\
&=D
\qquad\text{in }\mathcal A.
\end{aligned}
```

If $Q=\mathfrak r_{n,u}B_Q$, multiplication by $W$ gives the exact integer formula

```math
DB_Q=[QW]_{X^u=2}.
```

The brackets mean: multiply in $\mathbb Z[X]$, then reduce every power $X^u$ to $2$ until the degree is below $u$. Divisibility by $D$ is coefficientwise and exact when $Q(\xi)=0$. Formally, $W/D$ is the rational inverse of multiplication by $\mathfrak r_{n,u}$; admissibility is what makes that inverse integral on the chosen input.

### Two quotients with different jobs

For an integer-admissible bridge, the boundary character gives $Q_L^\partial(\xi)=0$. The preceding result supplies the unique boundary quotient

```math
Q_L^\partial
=
\mathfrak r_{n,u}B_{Q_L^\partial}
\quad\text{in }\mathcal A.
```

The coefficients of $Q_L^\partial$ are signed jumps, and no positivity is asserted for $B_{Q_L^\partial}$. Its later use depends instead on its coefficient recurrence and, under least period, its full support.

The second input is the positive dyadic profile

```math
\mathcal V_L(X)
=
\sum_{r=0}^{u-1}2^{M-H_r}X^{u-1-r}.
```

Section 7 proved, in $\mathcal A$,

```math
Q_L^\partial=(X-1)\mathcal V_L.
```

After evaluation at $\xi$, the factor $\xi-1$ is a unit modulo $D$. Boundary admissibility therefore also gives $\mathcal V_L(\xi)=0$, and hence a distinct quotient

```math
\mathcal V_L
=
\mathfrak r_{n,u}B_{\mathcal V_L}.
```

This quotient is coefficientwise positive. Indeed,

```math
DB_{\mathcal V_L}
=[\mathcal V_LW]_{X^u=2}.
```

The coefficients of $\mathcal V_L$ are positive. In $W$, the exponents $kz\bmod u$ visit every residue because $\gcd(u,z)=1$, and every reduction by $X^u=2$ introduces another positive factor of $2$. Every coefficient of the reduced product is therefore positive, and $D>0$. The quotient is also primitive: a common divisor of its coefficients would divide all coefficients of $\mathcal V_L$, whose minimum coefficient is $1$.

The notation must retain the inputs: $B_{Q_L^\partial}$ is the signed boundary quotient; $B_{\mathcal V_L}$ is the positive profile quotient. They are related but not interchangeable. Under the additional least-period hypothesis,

```math
B_{Q_L^\partial}
=(X-1)B_{\mathcal V_L}
\quad\text{in }\mathcal A,
\qquad
\#\operatorname{supp}B_{Q_L^\partial}=u.
```

Least period is needed for the full-support conclusion, not for the existence of either quotient.

The full-support assertion is stronger than positivity of $B_{\mathcal V_L}$. If its reverse residue coefficients are denoted $U_r$, multiplication by $X-1$ gives the interior coefficients of $B_{Q_L^\partial}$ as $U_r-U_{r-1}$, with the analogous twisted closing coefficient. An interior difference could vanish only if both its $2$-power factor and its normalized odd orbit value agreed at two distinct phases. Under least period, distinct phases cannot carry the same orbit value in that way. At the closing site, the two terms have unequal $2$-adic valuations and cannot cancel. This is why every coefficient of the boundary quotient is nonzero, even though its signs are unrestricted.

![The positive profile and its boundary pass through the same cofactor inverse but produce quotients with different conclusions.](figures/fig08_repayment_circuit.png)

*Figure 8. The upper lane produces the positive quotient used for orbit recovery. The lower lane produces the signed quotient used for gap packing. Multiplication by $W$, reduction by $X^u=2$, and exact division by $D$ are common to both lanes.*

### Valuation and the $p$-adic viewpoint

Orbit recovery uses the exponent of $2$ dividing an ordinary integer. For a prime $p$ and nonzero integer $m$, unique prime factorization gives

```math
m=p^{v_p(m)}a,
\qquad
p\nmid a.
```

The integer $v_p(m)$ is the $p$-adic valuation. For example, $v_2(12)=2$, while $v_2(7)=0$. Extend it to nonzero rationals by

```math
v_p(a/b)=v_p(a)-v_p(b),
```

and set $v_p(0)=+\infty$. Its two basic laws are

```math
v_p(xy)=v_p(x)+v_p(y),
\qquad
v_p(x+y)\ge\min\{v_p(x),v_p(y)\}.
```

When the two valuations on the right are unequal, equality holds in the second formula: the term with fewer factors of $p$ cannot be cancelled by one divisible by a strictly higher power.

For instance, $v_2(8)=3$, $v_2(12)=2$, and $v_2(8+12)=v_2(20)=2$, the smaller of the two input valuations. When the valuations are equal, cancellation can raise the result: $v_2(4+4)=v_2(8)=3>2$. The orbit-recovery proof is arranged so that the unequal case applies at every step.

The associated absolute value is

```math
|x|_p=p^{-v_p(x)},
\qquad
|0|_p=0.
```

It reverses the usual intuition about size. Two integers are $p$-adically close when their difference is divisible by a large power of $p$. For example, the compatible residues

```math
1,\ 3,\ 7,\ 15,\ldots,\ 2^k-1
```

approach $-1$ in the $2$-adic metric because their difference from $-1$ is $2^k$, whose $2$-adic absolute value is $2^{-k}$. A compatible system of residues modulo $p,p^2,p^3,\ldots$ defines a $p$-adic integer, an element of $\mathbb Z_p$. A general $p$-adic number may have a finite negative valuation; it can be written as $p^{-m}$ times a $p$-adic integer. This larger number system is useful background for the language of depth and carries. The theorem below does not require calculations in the $2$-adic numbers: all its coefficients are ordinary integers, and only the elementary valuation $v_2$ is used.

Compatibility means that the residue chosen modulo $p^{k+1}$ reduces to the earlier choice modulo $p^k$. In the example, $2^{k+1}-1\equiv2^k-1\pmod{2^k}$. Completing $\mathbb Q$ for this notion of distance produces $\mathbb Q_p$, just as completing $\mathbb Q$ for the usual absolute value produces $\mathbb R$, but with the non-Archimedean triangle inequality

```math
|x+y|_p\le\max\{|x|_p,|y|_p\}.
```

The sequence above happens to represent the ordinary rational number $-1$; a general compatible system need not represent any rational number, and convergence in the usual real metric is irrelevant.

The familiar notation can therefore be read conservatively in what follows. Saying that $\eta_t$ has $2$-adic depth $k$ means exactly that $2^k$ divides $\eta_t$ and $2^{k+1}$ does not. No infinite expansion or completion is invoked by the proof.

![Integers arranged by the exact power of two dividing them, with the orbit-recovery rescaling shown at one depth.](figures/fig_2adic_depth.png)

*Supplementary valuation diagram. Dividing by $2^{M-L_t}$ reaches the odd layer only when the valuation is exactly $M-L_t$. A lower bound would establish integrality but could leave an additional factor of $2$. The highlighted row is schematic, not data from Example 3.6.*

### Recovering the odd orbit

Write

```math
B_{\mathcal V_L}(X)
=
\sum_{e=0}^{u-1}b_eX^e,
\qquad
\eta_t=b_{u-1-r_t}.
```

The reverse exponent $u-1-r_t$ matches the indexing of $\mathcal V_L$. Comparing the coefficient of that exponent in

```math
\mathcal V_L=(2X^z-3)B_{\mathcal V_L}
```

gives

```math
2^{1+a_t}\eta_{t+1}-3\eta_t
=
2^{M-L_t}.
```

The factor $2^{a_t}$ records whether adding $z$ crosses the relation $X^u=2$ during that temporal step.

Choose $t_0$ with $L_{t_0}=M$. The right side is then $1$, while the first term on the left is even. Hence $\eta_{t_0}$ is odd:

```math
v_2(\eta_{t_0})=0=M-L_{t_0}.
```

Now move backward around the cycle. If $v_2(\eta_{t+1})=M-L_{t+1}$, legality gives

```math
v_2\!\left(2^{1+a_t}\eta_{t+1}\right)
=
1+a_t+M-L_{t+1}
\ge
M-L_t+1.
```

In the coefficient recurrence, this term is divisible by a strictly higher power of $2$ than $2^{M-L_t}$. The unequal-valuation rule therefore forces

```math
v_2(\eta_t)=M-L_t.
```

Backward induction reaches every temporal index. Since $B_{\mathcal V_L}$ is positive, the normalized values

```math
x_t=\frac{\eta_t}{2^{M-L_t}}
```

are positive integers. The valuation equality—not merely divisibility by $2^{M-L_t}$—makes each $x_t$ odd.

Substitution into the coefficient recurrence gives

```math
2^{1+a_t+L_t-L_{t+1}}x_{t+1}-3x_t=1.
```

The actual zero gap is

```math
\gamma_t=a_t+L_t-L_{t+1},
```

so the recovered entries satisfy

```math
2^{\gamma_t+1}x_{t+1}-3x_t=1
\qquad(t\bmod u).
```

These are precisely the odd-to-odd Collatz relations, with $\gamma_t$ intervening halving steps after odd phase $t$. The positive odd values $x_t$, together with those forced even steps, reconstruct the unique positive integral orbit realizing the rooted word.

This conclusion applies only to integer-admissible bridges. In particular, the nonadmissible bridge of Example 3.6 has no integral quotients or recovered orbit of the kind asserted here. The next section uses the other quotient, $B_{Q_L^\partial}$, under least period: its absence of zero coefficients turns gaps in the boundary into quantitative divisibility.

---

<a id="section-9"></a>

## §9. Gap packing and plateau complexity

> **Status: Proved.** Manuscript Theorem 5.1 and Corollaries 5.6–5.8.
> The packing theorem and the $\delta$-inequality are finite statements.
> The lower bound on $K/\sqrt u$ is an asymptotic statement for sequences
> satisfying its displayed hypotheses.

The boundary polynomial is useful because its support can be read in two orders. In residue order, its nonzero coefficients mark the plateaux of the bridge-height profile. In temporal order, the zero coefficients between those sites force powers of $3$ into the integral boundary quotient. The packing argument combines these two readings of the same polynomial.

Fix a coprime positive-denominator row and retain the notation of §§7–8:

```math
\gcd(n,u)=1,
\qquad
0<z=n-u<u,
\qquad
D=2^n-3^u>0.
```

Let $L$ be a nonzero legal bridge that is integer admissible, and assume that its orbit has least period $n$. Write

```math
Q=Q_L^\partial,
\qquad
B=B_{Q_L^\partial},
\qquad
K=K(L),
\qquad
M=\max_r H_r,
\qquad
\delta=\frac{D}{2^n}.
```

Here $Q$ is the boundary source and $B$ is its unique integral quotient:

```math
Q=(2X^z-3)B
\quad\text{in}\quad
\mathcal A=\mathbb Z[X]/(X^u-2).
```

The quotient in this section is $B_{Q_L^\partial}$, not the positive quotient $B_{\mathcal V_L}$ used to recover the orbit in §8. Under least-period admissibility the two are related by

```math
B_{Q_L^\partial}=(X-1)B_{\mathcal V_L}
\quad\text{in }\mathcal A,
```

but their coefficient properties are different. $B_{\mathcal V_L}$ is coefficientwise positive and its exact powers of $2$ recover the odd orbit. The coefficients of $B_{Q_L^\partial}$ are signed twisted differences. Their useful property is not positivity but full support. Assigning the positivity of the first quotient to the second would erase the actual mechanism of the packing theorem.

Each hypothesis has a specific role. Coprimality makes $r_t=tz\bmod u$ a permutation, so residue coefficients can be read in temporal order. Legality controls the height profile and its threshold layers. Integer admissibility makes $B$ integral. Least period makes every coefficient of $B$ nonzero. That last conclusion is what turns divisibility by a power of $3$ into a lower bound on the size of an integer coefficient.

### Temporal coefficients and occupied sites

Read both polynomials along the temporal residue traversal:

```math
q_t=[X^{r_t}]Q,
\qquad
\beta_t=[X^{r_t}]B,
\qquad
t\bmod u.
```

This merely permutes the usual coefficient vectors. In particular, it does not change their support or any coefficient norm. For a polynomial $C=\sum_tc_tX^{r_t}$, write

```math
\operatorname{supp}C=\{t:c_t\ne0\},
```

and, for $1\le p<\infty$,

```math
\|C\|_p
=
\left(\sum_t|c_t|^p\right)^{1/p},
\qquad
\|C\|_\infty=\max_t|c_t|.
```

The $\ell^1$ norm is therefore $\|C\|_1=\sum_t|c_t|$. These are ordinary norms of the finite coefficient vector; no analytic completion is involved.

The boundary theorem gives

```math
\#\operatorname{supp}Q=K,
\qquad
\#\operatorname{supp}B=u.
```

The first equality is geometric. The linear profile

```math
H_0,H_1,\ldots,H_{u-1}
```

has $K$ maximal constant intervals, with the two endpoints not identified. Every change between adjacent intervals contributes an interior boundary coefficient, and the final plateau contributes the always nonzero twisted closing coefficient $2d_0-d_{u-1}$. There are therefore $K-1$ interior transition sites and one closing site.

The second equality is dynamical. In the formula $B_{Q_L^\partial}=(X-1)B_{\mathcal V_L}$, an interior zero would identify two scaled odd-orbit entries. Equality of their $2$-adic valuations first forces equal bridge heights; after removing the common power of $2$, it would identify two distinct odd phases of the orbit. Least period rules that out. The closing coefficient cannot vanish because its two terms have different $2$-adic valuations. Thus every temporal $\beta_t$ is nonzero. This is stronger than integrality alone and is not available for a merely formal or nonadmissible boundary.

Choose increasing integer lifts

```math
s_1<\cdots<s_K<s_1+u
```

of the temporal indices where $q_t\ne0$, and set $s_{K+1}=s_1+u$. The occupied-to-occupied spacings are

```math
m_i=s_{i+1}-s_i
\qquad(1\le i\le K).
```

Thus $m_i\ge1$, the $i$th spacing contains $m_i-1$ zero coefficients of $Q$ strictly between its occupied endpoints, and

```math
\sum_{i=1}^K m_i=u.
```

The $m_i$ measure support gaps in temporal coefficient order. They are not the bridge zero-gap word $\boldsymbol\gamma$ and not the lengths of the linear plateaux themselves.

The distinction between the two orders is essential. Residue order exposes where $H_r$ changes and therefore determines $K$. Temporal order follows the recurrence from one odd phase to the next and therefore determines which powers of $3$ propagate. Coprimality lets the proof pass between them without losing or duplicating a coefficient.

### Divisibility propagated across a zero run

The coefficient recurrence comes directly from multiplying by the transfer factor. Since

```math
r_{t+1}=r_t+z-ua_t,
```

the relation $X^u=2$ gives

```math
X^{r_t+z}=2^{a_t}X^{r_{t+1}}
\quad\text{in }\mathcal A.
```

Comparing the coefficient of $X^{r_{t+1}}$ in $Q=(2X^z-3)B$ yields

```math
\boxed{
q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.}
```

Suppose now that

```math
q_{t+1}=q_{t+2}=\cdots=q_{t+\ell}=0.
```

The first zero gives

```math
3\beta_{t+1}=2^{1+a_t}\beta_t,
```

the second gives

```math
3\beta_{t+2}=2^{1+a_{t+1}}\beta_{t+1},
```

and continuing through the run gives

```math
3^\ell\beta_{t+\ell}
=
2^{\ell+\sum_{j=0}^{\ell-1}a_{t+j}}\beta_t.
```

The powers of $2$ and $3$ are coprime. Euclid’s lemma therefore implies

```math
3^\ell\mid\beta_t.
```

Equivalently, the ordinary $3$-adic valuation satisfies $v_3(\beta_t)\ge\ell$: at least $\ell$ factors of $3$ occur in $\beta_t$. No general manipulation of $3$-adic numbers is required here; the argument is finite divisibility in $\mathbb Z$.

Divisibility alone would say nothing about size if $\beta_t$ could be zero, because every power of $3$ divides zero. Least-period admissibility supplies the missing fact $\beta_t\ne0$. Consequently

```math
\boxed{
|\beta_t|\ge3^\ell.}
```

This is precisely where least period enters the packing theorem. A boundary constructed from a nonadmissible example may still have visible gaps, but those gaps are not entitled to this nonzero-coefficient conclusion.

### One gap forces a geometric cascade

Consider the block of quotient coefficients following the occupied site $s_i$:

```math
\beta_{s_i},\beta_{s_i+1},\ldots,\beta_{s_{i+1}-1}.
```

At its $j$th position, where $0\le j<m_i$, there remain $m_i-1-j$ consecutive zero source coefficients before the next occupied site. The preceding divisibility argument gives

```math
|\beta_{s_i+j}|
\ge
3^{m_i-1-j}.
```

Raising to the $p$th power and summing over this block produces a geometric series:

```math
\begin{aligned}
\sum_{j=0}^{m_i-1}|\beta_{s_i+j}|^p
&\ge
\sum_{j=0}^{m_i-1}3^{p(m_i-1-j)}\\
&=
\sum_{j=0}^{m_i-1}3^{pj}
=
\frac{3^{pm_i}-1}{3^p-1}.
\end{aligned}
```

The $K$ blocks partition the temporal coefficient cycle, so summing gives the first packing bound:

```math
\|B\|_p^p
\ge
\sum_{i=1}^K
\frac{3^{pm_i}-1}{3^p-1}.
```

The second bound removes the individual gap lengths. For $p\ge1$, the function $x\mapsto3^{px}$ is convex. Jensen’s inequality says that the average of a convex function is at least its value at the average. Applied to the spacing average $u/K$, it gives

```math
\frac1K\sum_{i=1}^K3^{pm_i}
\ge
3^{p(\sum_i m_i)/K}
=
3^{pu/K}.
```

Therefore

```math
\boxed{
\|B\|_p^p
\ge
\sum_{i=1}^K
\frac{3^{pm_i}-1}{3^p-1}
\ge
\frac{K}{3^p-1}
\left(3^{pu/K}-1\right).}
```

The parameter $p$ changes how strongly the estimate responds to uneven gaps. At $p=1$, the left side is the total absolute coefficient mass. Larger $p$ gives more weight to the largest forced coefficients. The theorem is simultaneous for every real $p\ge1$; it is not an assertion that the coefficients themselves are positive.

Equal spacing minimizes the convex sum at a fixed total spacing. The fixed identity $\prod_i3^{m_i}=3^u$ is not itself the inequality; the point is that the *sum* of the exponential gap costs cannot be smaller than the equal-spacing value.

### The dyadic capacity of a $K$-plateau boundary

The lower bound on $B$ is paired with an upper bound on the size of its source $Q$. For $1\le h\le M$, let

```math
J_h=\{r:H_r\ge h\}
```

be the $h$th superlevel set. The dyadic profile decomposes into threshold layers:

```math
2^{M-H_r}
=
2^M-\sum_{h=1}^M2^{M-h}\mathbf1_{J_h}(r).
```

Applying the twisted boundary operator gives

```math
Q
=
2^M-\sum_{h=1}^M2^{M-h}\partial_u\mathbf1_{J_h}.
```

Legality forces the bridge to attain each height $1,\ldots,M$, so the positive levels contribute at least $M$ distinct linear plateaux. It also forces at least two zero plateaux. Hence

```math
M\le K-2.
```

The second zero plateau is not obtained by treating the linear profile as a cycle. One zero plateau contains $H_0=0$. If all zero entries formed only that initial interval, there would be a nonwrapping residue transition from height $0$ to positive height: $0\mapsto z$ if the interval ended at or before $z$, and $b-z\mapsto b$ if it ended at $b>z$. Bridge legality permits an upward step only where the mechanical increment supplies it, so either transition is impossible. This endpoint argument is why the linear, rather than cyclic, plateau convention matters in the bound $K\ge M+2$.

If $p_h$ is the support size of $\partial_u\mathbf1_{J_h}$, then $2\le p_h\le K$. The threshold contributions have consistent signs at every coefficient, including the twisted closing coefficient, so there is no hidden cancellation in the $\ell^1$ count. It follows that

```math
\begin{aligned}
\|Q\|_1
&=
2^M+\sum_{h=1}^M2^{M-h}p_h\\
&\le
2^M+K\sum_{h=1}^M2^{M-h}\\
&=
(K+1)2^M-K\\
&\le
(K+1)2^{K-2}-K.
\end{aligned}
```

This is the dyadic capacity bound: a boundary with only $K$ linear plateaux cannot carry arbitrarily large height or coefficient mass.

### The finite $\delta$-inequality

The explicit cofactor from §8 turns the lower bound on $B$ into a condition on the row denominator. Recall

```math
W(X)
=
\sum_{t=0}^{u-1}
3^{u-1-t}(2X^z)^t,
\qquad
DB=[QW]_{X^u=2}.
```

After reducing $W$ to degree less than $u$, its coefficient at $X^{r_t}$ is

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
```

and the positive-denominator condition gives the uniform estimate

```math
0<\omega_t<\frac{2^n}{3}.
```

When two degree-$<u$ polynomials are multiplied, their product has degree less than $2u$, so each monomial crosses the relation $X^u=2$ at most once. This one-wrap reduction gives

```math
\left\|[AC]_{X^u=2}\right\|_\infty
\le
2\|A\|_1\|C\|_\infty.
```

Indeed, the coefficient of $X^k$ after reduction is the sum of the ordinary products with exponents adding to $k$, plus twice the products with exponents adding to $k+u$. For each coefficient of $A$, at most one of those two alternatives occurs. The factor $2$ is therefore the explicit cost visible in the bound for the twisted wrap, rather than an unspecified convolution constant.

Applying it to $Q$ and the reduced $W$ yields

```math
D\|B\|_\infty
<
\frac{2^{n+1}}3\|Q\|_1.
```

At least one of the $K$ spacings has $m_i\ge\lceil u/K\rceil$. Its intervening zero run has length at least $\lceil u/K\rceil-1$, so

```math
\|B\|_\infty
\ge
3^{\lceil u/K\rceil-1}.
```

Since $D=2^n\delta$, comparison gives the finite necessary condition

```math
\boxed{
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta}\|Q\|_1
\le
\frac{2}{3\delta}
\left((K+1)2^{K-2}-K\right).}
```

The normalized denominator

```math
\delta
=
\frac{2^n-3^u}{2^n}
=
1-\frac{3^u}{2^n}
```

measures the relative separation of the two full-cycle multipliers. A very small $\delta$ weakens the finite inequality by enlarging its right-hand side. The asymptotic result therefore needs quantitative control of how quickly $\delta$ may shrink.

For a fixed row, the inequality may be read as a necessary threshold test in the integer $K$. A small $K$ forces a long spacing of length at least $\lceil u/K\rceil$, so the ternary lower bound grows roughly as $3^{u/K}$. At the same time, the dyadic source capacity grows roughly as $K2^K$. If the displayed inequality fails at a proposed value of $K$, no bridge in the theorem’s admissible least-period scope can have that plateau count. If it holds, nothing has been proved about existence: the inequality is only a necessary comparison between forced quotient size and available source size. Since a nonzero legal bridge has $M\ge1$ and $M\le K-2$, its range begins at $K=3$.

### From the finite inequality to an asymptotic lower bound

Let $(n_j,u_j,L_j)$ be a sequence of coprime positive-denominator rows and nonzero least-period integer-admissible legal bridges. Put

```math
D_j=2^{n_j}-3^{u_j},
\qquad
\delta_j=\frac{D_j}{2^{n_j}},
\qquad
K_j=K(L_j).
```

Assume

```math
u_j\longrightarrow\infty,
\qquad
\log(1/\delta_j)=o(\sqrt{u_j}).
```

The notation $f_j=o(g_j)$ means $f_j/g_j\to0$; thus the second hypothesis says that the logarithmic cost of the small denominator is negligible relative to $\sqrt{u_j}$. By contrast, $f_j=O(g_j)$ means that $|f_j/g_j|$ remains bounded. The limit inferior, $\liminf$, is the limit of the infima of successive tails; it records the sequence’s eventual lower envelope rather than the behavior of finitely many initial terms.

Taking logarithms in the finite inequality and using the dyadic capacity bound gives an absolute constant $C$ such that

```math
u_j\log3
<
K_j^2\log2
+
K_j\log(1/\delta_j)
+
C\left(K_j\log(K_j+1)+K_j\right).
```

The two leading pressures are now visible. A typical source spacing has length about $u_j/K_j$, so the forced ternary growth contributes on the scale $(u_j/K_j)\log3$. The source capacity grows roughly like $K_j2^{K_j}$, whose logarithm is on the scale $K_j\log2+\log K_j$. Multiplication by $K_j$ places these terms on the common scales $u_j\log3$ and $K_j^2\log2$. The denominator contributes the separate term $K_j\log(1/\delta_j)$.

If $K_j$ is already a sufficiently large multiple of $\sqrt{u_j}$, the desired conclusion is immediate. On the complementary subsequence, $K_j=O(\sqrt{u_j})$. The displayed small-$\delta$ hypothesis then makes the second term $o(u_j)$, while $K_j\log(K_j+1)=o(u_j)$ as well. The leading terms must therefore satisfy

```math
K_j^2\log2
\ge
u_j\log3-o(u_j).
```

Consequently

```math
\boxed{
\liminf_{j\to\infty}
\frac{K_j}{\sqrt{u_j}}
\ge
\sqrt{\frac{\log3}{\log2}}
=
\sqrt{\log_2 3}
\approx1.259.}
```

Equivalently, there is a sequence $\varepsilon_j\to0$ such that

```math
K_j
\ge
\left(\sqrt{\log_2 3}-\varepsilon_j\right)\sqrt{u_j}.
```

### Why hypothetical coprime cycle sequences satisfy the $\delta$ hypothesis

For a positive-denominator row, put

```math
\mathcal L=n\log2-u\log3>0.
```

Then

```math
\delta=1-e^{-\mathcal L}.
```

Laurent’s specialized lower bound for the linear form gives

```math
\log\mathcal L
\ge
-25.2\log3\,\mathcal H^2,
\qquad
\mathcal H
=
\max\left\{
\log\left(\left(1+\frac2{\log3}\right)u\right)+0.38,
10
\right\}.
```

If $0<\mathcal L\le1$, then $\delta\ge\mathcal L/2$; if $\mathcal L>1$, then $\delta>1/2$. In either case Laurent’s estimate implies

```math
\log(1/\delta)
=
O((\log u)^2)
=
o(\sqrt u).
```

Thus a sequence of hypothetical nontrivial positive cycles with coprime rows and $u\to\infty$ satisfies the analytic hypothesis. Laurent controls the small linear form and hence $\delta$; it does not upper-bound the bridge numerator $F(L)$ or any orbit member. Eliahou’s cycle-length theorem is not an input to this asymptotic corollary.

For a hypothetical cycle sequence, “least period” here refers to the actual least cycle length, not an arbitrarily repeated parity presentation. Its canonical bridge is nonzero by the zero-bridge exclusion in §10. Those two facts put the sequence in the precise domain of the full-support and packing theorems; Laurent then supplies only the remaining analytic condition on $\delta$. This forward reference is non-circular: the zero-bridge proof uses the direct boundary value $Q_0^\partial=1$ and the reduced-word argument, not the gap-packing theorem.

The result is a necessary complexity condition, not a cycle-exclusion theorem. It excludes qualifying families whose normalized plateau count has limit inferior below $\sqrt{\log_2 3}$. It does not draw a finite horizontal line at $1.259$, declare high-$K$ bridges rare, or exclude an individual bridge solely from its value of $K/\sqrt u$.

![Cyclic occupied-source gaps, forced powers of three, and the asymptotic pressure balance.](figures/fig09_gap_complexity.png)

*Figure 9. Each occupied-to-occupied spacing contains a zero-source run that forces a geometric cascade in the full-support boundary quotient. The lower bound is conditional on integer admissibility and least period. The final pressure balance is asymptotic and retains the small-$\delta$ hypothesis.*

---

<a id="section-10"></a>

## §10. Low-rank exclusions

> **Status: Proved.** Manuscript Theorem 6.6. On every row with
> $1\le u<n$ and $2^n-3^u>0$, neither the zero bridge nor a legal singleton
> bridge encodes a nontrivial positive integer Collatz cycle. The coprime and
> noncoprime branches use different proof mechanisms.

The zero and singleton bridges are the first cases when bridges are ordered by the size of their temporal support:

```math
\operatorname{supp}L=\varnothing
\quad\text{or}\quad
\operatorname{supp}L=\{p\}.
```

This is support of the bridge $L$, not support of its boundary polynomial. In the coprime boundary coordinate, the zero bridge has boundary support one and a legal singleton in the cycle branch has boundary support three. The two cases are tractable for different reasons: the zero boundary is the constant $1$, while a singleton creates one two-site defect relative to the mechanical gap word.

Calling these cases “low rank” refers to this small bridge support and the resulting sparse boundary normal forms. It does not assert that the whole space of legal bridges is linearly generated by zero and singleton bridges, or that excluding them excludes every bridge of small height. Their value is that the two smallest support patterns admit complete all-row arguments and display, in compact form, the two proof architectures used in the manuscript.

Throughout this section, begin with the all-row setting

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

The coprime polynomial boundary is used only on the coprime branch. The noncoprime conclusions come from reduced-word repetition and the geometric cofactor of $D$.

### The zero bridge

On a coprime row, the zero bridge $L=\mathbf0$ has constant dyadic profile:

```math
M=0,
\qquad
d_r=1.
```

Applying the twisted boundary operator gives

```math
\begin{aligned}
Q_0^\partial
&=
(2d_0-d_{u-1})
+
\sum_{r=1}^{u-1}(d_r-d_{r-1})X^{u-r}\\
&=
(2-1)+0\\
&=1.
\end{aligned}
```

This calculation is the entire coprime obstruction when $D>1$. Integer admissibility would require

```math
Q_0^\partial(\xi)=0
\quad\text{in}\quad
\mathbb Z/D\mathbb Z,
```

but the left side is $1$.

The case $D=1$ must be separated because reduction modulo $D$ is then trivial. The equation $2^n=3^u+1$ implies that $n$ is even, and hence

```math
\left(2^{n/2}-1\right)
\left(2^{n/2}+1\right)
=
3^u.
```

The two factors are positive odd integers, differ by $2$, and are coprime. Each must therefore be a power of $3$. Two powers of $3$ greater than $1$ cannot differ by $2$, so the factors are $1$ and $3$. Thus

```math
(n,u)=(2,1),
```

which gives only the trivial cycle $(1,2)$.

This is an arithmetic exception to the modular argument, not an exception to the theorem: Theorem 6.6 excludes nontrivial positive cycles, and the one $D=1$ row supplies exactly the known trivial cycle.

It remains to justify the all-row statement when $d=\gcd(n,u)>1$. Assume for contradiction that the zero word represents a nontrivial positive cycle. The general cycle bounds first place its row in

```math
u<n<2u.
```

Write

```math
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0}.
```

The zero word is the $d$th power of the reduced-row zero word $v$. Its affine map has multiplier $\mathsf V/\mathsf U<1$. For any affine map $T_v$,

```math
T_v^d(x)-x
=
\left(
1+\frac{\mathsf V}{\mathsf U}
+\cdots+
\left(\frac{\mathsf V}{\mathsf U}\right)^{d-1}
\right)
\left(T_v(x)-x\right).
```

The parenthesized factor is nonzero, so $T_v^d(x)=x$ forces $T_v(x)=x$. A cycle point for the full zero word would therefore already be a cycle point for the reduced coprime zero word.

The reduced row still lies in the strict strip $u_0<n_0<2u_0$. Its denominator $D_0=\mathsf U-\mathsf V$ cannot be $1$, because the preceding factorization would force $(n_0,u_0)=(2,1)$ and hence $n_0=2u_0$. The coprime $Q_0^\partial=1$ argument now excludes the reduced word. This proves the zero-bridge result without applying a coprime residue permutation to the original noncoprime row.

### Singleton indexing and boundary normal form

A singleton bridge is

```math
L=e_p,
\qquad
1\le p<u,
```

where $p$ is a temporal odd-step index. The restriction excludes the anchored endpoint $L_0=L_u=0$. In a coprime row, the corresponding residue index is

```math
r_p=pz\bmod u.
```

Temporal index $p$ and residue index $r_p$ play different roles: legality is tested along temporal bridge steps, whereas the boundary polynomial is written in residue order.

Once a putative cycle is assumed, its row lies in $u<n<2u$, so $0<z<u$ and the mechanical increments $a_t$ belong to $\{0,1\}$. The singleton’s only upward bridge step is from $p-1$ to $p$. In a coprime row it is legal exactly when that mechanical step wraps, equivalently

```math
1\le r_p<z.
```

To see the index conversion, the wrap relation is

```math
r_p=r_{p-1}+z-u.
```

Thus the new residue lies in the first $z$ positions. Coprimality and $1\le p<u$ exclude $r_p=0$, leaving precisely $1\le r_p<z$. This conversion is valid in the cycle strip, where a mechanical step wraps at most once.

The residue height is $1$ at $r_p$ and $0$ elsewhere. Thus $M=1$, the dyadic profile is $1$ at $r_p$ and $2$ elsewhere, and direct application of the twisted boundary gives

```math
\boxed{
Q_{e_p}^\partial
=
2-X^{u-r_p}+X^{u-r_p-1}.}
```

In particular,

```math
K(e_p)=3,
\qquad
\|Q_{e_p}^\partial\|_1=4.
```

These are coprime residue-order statements. The all-row primitivity result below is temporal and does not require a residue permutation.

### Why a singleton has least period

Let $\boldsymbol\gamma=(\gamma_t)$ be the actual zero-gap word and $\mathbf a=(a_t)$ the mechanical increment word. For a singleton,

```math
\boldsymbol\gamma-\mathbf a
=
-e_{p-1}+e_p.
```

Suppose $\boldsymbol\gamma$ were a proper $k$th power. Then $k$ would divide both its length $u$ and its total sum $z$. If $d=\gcd(u,z)$ and $u=du_0$, the resulting period $u/k$ is a multiple of the mechanical period $u_0$. Both $\boldsymbol\gamma$ and $\mathbf a$ would therefore have that shorter period, forcing the two-site vector $-e_{p-1}+e_p$ to have it as well. Its unique coefficient $+1$ makes that impossible.

A proper-power cyclic parity word would repeat blocks with the same number of odd symbols and would therefore repeat the cyclic zero-gap vector. The failure of repetition above proves that every legal singleton parity word is primitive. If it encodes a positive cycle, the displayed length $n$ is the cycle’s least period and the orbit has exactly $u$ odd members. In the coprime branch, this is the gateway to the full-support boundary quotient and hence to the finite packing inequality of §9.

The implication is one-way: primitivity does not make the word admissible. It says that if the word did encode a cycle, the displayed word could not be an artificial repetition of a shorter cycle. This is exactly the information needed both by the least-period boundary theorem and by an external theorem stated in terms of least cycle length.

### The noncoprime singleton branch

Let $d=\gcd(n,u)>1$ and retain the reduced quantities above. The denominator factors as

```math
D=(\mathsf U-\mathsf V)S_d,
\qquad
S_d
=
\sum_{j=0}^{d-1}
\mathsf U^j\mathsf V^{d-1-j}.
```

Define the mechanical numerator weights

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

Writing $t=ju_0+s$ separates the reduced position from the sheet index and gives

```math
\sum_{t=0}^{u-1}\omega_t
=
S_d
\sum_{s=0}^{u_0-1}\omega_s^{(u_0,z_0)}.
```

Raising the singleton height at $p$ lowers its one numerator contribution by a factor of $2$, so

```math
F(e_p)
=
\sum_{t=0}^{u-1}\omega_t-\frac{\omega_p}{2}.
```

Because $1\le p<u$, the divided term is the positive integer monomial

```math
\frac{\omega_p}{2}
=
2^{p+\lfloor pz/u\rfloor-1}3^{u-1-p}.
```

If $D\mid F(e_p)$, then in particular $S_d\mid F(e_p)$. The complete mechanical sum is already divisible by $S_d$, so this would force

```math
S_d\mid\frac{\omega_p}{2}.
```

But $S_d>1$, and

```math
S_d\equiv1\pmod2,
\qquad
S_d\equiv\mathsf U^{d-1}\not\equiv0\pmod3.
```

Hence $\gcd(S_d,6)=1$, whereas $\omega_p/2$ is a positive monomial in $2$ and $3$. No integer greater than $1$ and coprime to $6$ can divide that monomial. This excludes every legal noncoprime singleton without importing the coprime boundary or packing theorem.

### The coprime packing–Eliahou–Laurent branch

Now assume $\gcd(n,u)=1$ and that a legal singleton encodes a nontrivial positive cycle. Primitivity supplies least period, and the boundary normal form supplies $K=3$ and $\|Q\|_1=4$. Corollary 5.6 therefore gives, with

```math
\ell
=
\left\lceil\frac u3\right\rceil-1
=
\left\lceil\frac{u-3}{3}\right\rceil,
```

the finite inequality

```math
3^\ell<\frac{8}{3\delta},
\qquad
\delta=\frac D{2^n}.
```

Equivalently,

```math
0<\delta
<
\frac83\,3^{-\ell}
<
4\cdot3^{-\ell}.
```

This finite estimate comes before either external lower bound. Put

```math
\mathcal L=n\log2-u\log3>0,
\qquad
\delta=1-e^{-\mathcal L}.
```

For the range used below, the displayed upper bound on $\delta$ is less than $1/2$, so

```math
\mathcal L<2\delta<8\cdot3^{-\ell}.
```

Thus

```math
\log\mathcal L
<
\log8-\frac{u-3}{3}\log3.
```

Laurent’s specialized two-logarithm theorem gives the opposing lower bound

```math
\log\mathcal L
\ge
-\frac{126}{5}\log3\,h(u)^2,
```

where

```math
h(u)
=
\max\left\{
\log\left(\left(1+\frac2{\log3}\right)u\right)
+\frac{19}{50},
10
\right\}.
```

Compatibility of the two estimates would require

```math
G(u)
:=
\frac{u-3}{3}\log3
-
\frac{126}{5}\log3\,h(u)^2
-
\log8
<0.
```

The manuscript uses the transparent sufficient threshold $u\ge10^6$. Elementary logarithm estimates show $G(10^6)>0$ and that $G$ is increasing thereafter, so a singleton cycle cannot occur in that range.

The roles of the imported results should remain distinct. The finite packing inequality makes $\mathcal L$ exponentially small as a function of $u$. Laurent says that a nonzero two-logarithm linear form cannot be that small. Neither statement supplies a lower bound on the cycle length. Eliahou supplies that lower bound and nothing about the coefficients of $Q$, the value of $F(e_p)$, or the size of an orbit member.

Eliahou’s theorem supplies the required range. It states that every nontrivial positive cycle for the shortcut map has least period

```math
n\ge17{,}087{,}915.
```

Primitivity is what identifies the singleton representation length with that least period. Together with the cycle strip $n<2u$, it gives

```math
u\ge8{,}543{,}958>10^6.
```

The contradiction is therefore complete.

The exact-rational repository certificate sharpens the present Laurent comparison to

```math
G(8238)<0<G(8239)
```

and proves monotonicity beyond the crossing. Thus $8239$ is the optimized integer cutoff for this comparison. It is preserved by `tools/certify_ia_v2_singleton_threshold.py`; the manuscript deliberately uses $10^6$ because its verification is shorter and Eliahou exceeds both thresholds by a wide margin. Neither number is Eliahou’s theorem.

The former Hercher–Bařina dependency is therefore not part of this proof. The current manuscript imports only Eliahou’s cycle-length theorem and Laurent’s lower bound in the coprime singleton branch; the noncoprime branch is entirely internal.

Combining the zero proof with the two singleton branches gives the exact all-row conclusion:

```math
\boxed{
\begin{gathered}
1\le u<n,
\qquad
2^n-3^u>0
\\
\Longrightarrow
\text{the zero bridge and every legal singleton bridge encode no
nontrivial positive integer cycle.}
\end{gathered}}
```

The conclusion is all-row, but its proof is not one all-row boundary argument. Coprime singletons use boundary support, least-period full support, gap packing, Eliahou, and Laurent. Noncoprime singletons use the geometric cofactor. Keeping those architectures separate is part of the theorem’s scope.

![The separate proof branches for the all-row zero and singleton exclusions.](figures/fig10_exclusions.png)

*Figure 10. The zero bridge separates into a direct coprime boundary obstruction and a reduced-word argument. Singleton primitivity supplies least period before the proof divides into the coprime packing–Eliahou–Laurent route and the noncoprime geometric-cofactor route.*

---

## Part III — Resonant Transfer: transverse connections

Part III removes the coprimality restriction by retaining a formal sheet coordinate. It develops the all-row integral transfer, Green factorization, and the coupled position and sheet boundaries, while keeping the legal-positive scope boundary explicit. Here $d=\gcd(n,u)$ is the scalar sheet count, distinct from the dyadic entries $d_r$, and $Y$ is a reduced-position variable that is not generally invertible.

---

<a id="section-11"></a>

## §11. The multi-row problem and the twisted-sheet ring

> **Status: Proved.** RT-R2 constructs the twisted-sheet ring, the unimodular
> temporal-to-sheet transform, and the cyclic quotient for every positive-$D$
> row. RT-R6 proves the augmentation–cofactor exact sequence and its integral
> splitting criterion. Statements about legal reduced blocks below are
> restricted to the endpoint-zero concatenated-block domain in which those
> blocks are defined.

### What the common divisor changes

Fix a row $(n,u)$ with

```math
1\leq u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

In the coprime construction of Part II, the residue step $z$ traverses every class modulo $u$. When $d=\gcd(n,u)>1$, one instead has

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\gcd(u_0,z_0)=1.
```

The scalar $d$ is the sheet count. It is distinct from the dyadic profile entries $d_r$ used in Part II.

The progression $tz\bmod u$ then visits only $u_0=u/d$ residue positions before repeating. There are $d$ occurrences of that reduced traversal in a full length-$u$ temporal circuit. Calling those occurrences *sheets* records information that the residue modulo $u_0$ alone would discard.

For $d=1$, multiplication by $z$ is a permutation of all residues modulo $u$, so temporal coefficients can be relabeled by a single residue coordinate. For $d>1$, no inverse of $z$ modulo $u$ exists. The temporal indices $t$ and $t+u_0$ have the same reduced residue but are different coordinates of the full integral circuit. Folding them together would add their coefficients and destroy the representative-level distinction needed for Smith form, divisibility, and the later boundary maps. The sheet label used by RT prevents that folding.

The mechanical increment sequence has reduced period $u_0$, but this does not mean that every legal object is one reduced block copied $d$ times. In the endpoint-zero concatenated reduced-block domain used later in RT, a full legal bridge consists of $d$ rooted blocks

```math
L^{[s]}=(L_t^{[s]})_{0\leq t\leq u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0,
```

and the blocks may differ with $s$. Identical blocks give the exceptional proper-power case. The sheet coordinate is therefore not decorative: it retains which reduced traversal supplied a coefficient.

Set

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_0=\mathsf U-\mathsf V.
```

The row determinant already displays the two scales:

```math
D
=
\mathsf U^d-\mathsf V^d
=
D_0S_d,
\qquad
S_d
:=
\sum_{\sigma=0}^{d-1}
\mathsf U^\sigma\mathsf V^{d-1-\sigma}.
```

Here $D_0$ is the reduced-row determinant and $S_d$ is its geometric cofactor. The factorization does not yet say that the integral obstruction is a direct sum of two independent pieces; the exact relationship is described below. The integer $S_d$ is not the formal sheet variable $S$ introduced next.

### The formal sheet and position variables

Since $\gcd(u_0,z_0)=1$, Bézout’s identity supplies $c,k\in\mathbb Z$ with

```math
cu_0+kz_0=1.
```

RT-R2 defines

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k).
```

This section resets the meaning of $Y$. In Part I, $Y$ belonged to a Laurent ring and was a unit by definition. Here $Y$ is the reduced-position variable of an integral polynomial quotient and is not generally invertible. Part II's polynomial variable was $X$; the coprime specialization later identifies that $X$ with the present reduced-position $Y$.

The variable $S$ is a formal cyclic shift. The relation $S^d=1$ makes $S$ a unit, with $S^{-1}=S^{d-1}$, and multiplication by $S$ sends the sheet basis vector $S^\sigma$ to $S^{\sigma+1}$. It does not identify $S$ with a particular complex root of unity.

Before adjoining the position variable, the sheet algebra is the group ring

```math
\mathbb Z[C_d]
\cong
\mathbb Z[S]/(S^d-1).
```

An element $\sum_\sigma b_\sigma S^\sigma$ is an integer coefficient vector on a cyclic group of order $d$. Multiplication is cyclic convolution: the product of the basis positions $\sigma$ and $\tau$ lies at $\sigma+\tau\bmod d$. This is the precise sense in which $S$ shifts sheets. It also shows why the vectors $1,S,\ldots,S^{d-1}$ remain distinct integral basis vectors even though complex evaluation will later assign scalar values to $S$.

The variable $Y$ moves through the reduced position coordinate. Away from the end of a reduced block, it sends $S^\sigma Y^r$ to $S^\sigma Y^{r+1}$. At the closing step,

```math
S^\sigma Y^{u_0-1}
\overset{\cdot Y}{\longmapsto}
2S^{\sigma+k}.
```

Thus the seam both doubles a coefficient and changes its sheet by $k$. This is the twist in the twisted-sheet ring.

The two monic relations reduce every element uniquely to

```math
\sum_{\sigma=0}^{d-1}
\sum_{r=0}^{u_0-1}
v_{\sigma,r}S^\sigma Y^r,
\qquad
v_{\sigma,r}\in\mathbb Z.
```

Consequently

```math
\left\{
S^\sigma Y^r:
0\leq\sigma<d,\ 0\leq r<u_0
\right\}
```

is an integral basis. There are $du_0=u$ basis elements, so $\mathscr K_d$ is free of rank $u$ as a $\mathbb Z$-module. The word “module” here means the underlying abelian group with integer scalar multiplication; no further module theory is required.

Unlike $S$, $Y$ is not a unit in this integral ring. The relation $Y^{u_0}=2S^k$ does not authorize division by $2$. If $Y$ were a unit, then $2=Y^{u_0}S^{-k}$ would also be a unit. But the displayed basis makes $\mathscr K_d$ a nonzero free abelian group, so multiplication by $2$ is not surjective. This distinction is important: $\mathscr K_d$ is an integral finite-rank ring, not the result of adjoining $1/2$.

At $d=1$, the sheet relation sets $S=1$, and this ambient integral ring reduces to the rank-$u$ polynomial quotient $\mathbb Z[Y]/(Y^u-2)$. It should not be confused with either the Laurent ring used to accommodate negative lifted-height exponents or the finite arithmetic quotient obtained after imposing the transfer relation $h=0$. In the ambient RT ring, the point remains that $Y$ has not been made invertible.

The Bézout pair only chooses coordinates. Every other solution has the form

```math
c'=c+\ell z_0,
\qquad
k'=k-\ell u_0.
```

The substitution $Y'=S^{-\ell}Y$ gives an integral ring isomorphism between the two presentations. It carries the new twisted relation to the old one and leaves the transfer element below unchanged. The construction is therefore independent of $(c,k)$ up to an explicit integral change of coordinates.

### The temporal basis and the transfer operator

The ring basis is arranged by sheet and reduced position, whereas the original transfer circuit is arranged by temporal odd-step index $0\leq t<u$. RT-R2 gives the exact basis permutation between them. Define

```math
\lambda_t
=
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
\qquad
\bar r_t
=
tz_0-u_0\lambda_t,
\qquad
s_t
\equiv
-ct-k\lambda_t
\pmod d,
```

and put

```math
e_t
=
S^{s_t}Y^{u_0-1-\bar r_t}.
```

The reduced residue $\bar r_t$ lies in $\{0,\ldots,u_0-1\}$. Moreover,

```math
\bar r_{t+u_0}=\bar r_t,
\qquad
s_{t+u_0}=s_t-1,
```

so each reduced position occurs once on every sheet. The elements $e_t$ are exactly the standard monomial basis in a different order. Hence

```math
\Psi_d:\mathbb Z^u\overset{\sim}{\longrightarrow}\mathscr K_d,
\qquad
\Psi_d(v)=\sum_{t=0}^{u-1}v_te_t,
```

is a unimodular $\mathbb Z$-module isomorphism.

An integer change of basis is **unimodular** when its determinant is $\pm1$. Its inverse then also has integer entries, so it changes coordinates without enlarging or shrinking the underlying lattice. Here the matrix of $\Psi_d$ is even simpler: it is a permutation matrix. In particular, integrality and divisibility by an integer are preserved in both directions.

This typing matters. The domain $\mathbb Z^u$ is being used as a free abelian group with its temporal basis, not as a ring whose multiplication has been specified. Accordingly, $\Psi_d$ is a basis permutation and a module map, not a ring homomorphism.

Define the periodic mechanical increments and their transfer operator by

```math
a_t
=
\left\lfloor\frac{(t+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

```math
(\mathcal G_a v)_t
=
2^{a_t+1}v_{t+1}-3v_t.
```

The transfer element is

```math
h:=2S^cY^{z_0}-3.
```

Multiplication by $h$ is a genuine ring operation, but when viewed on the underlying rank-$u$ abelian group it is the $\mathbb Z$-linear endomorphism

```math
m_h:\mathscr K_d\longrightarrow\mathscr K_d,
\qquad
m_h(V)=hV.
```

The exact intertwining identity is

```math
\boxed{
m_h\circ\Psi_d
=
\Psi_d\circ\mathcal G_a.
}
```

Thus the temporal transfer matrix and the multiplication matrix of $h$ are the same integral operator in two unimodular bases. RT-R2 proves

```math
\operatorname{SNF}(m_h)
=
\operatorname{diag}(1,\ldots,1,D),
\qquad
\mathscr K_d/h\mathscr K_d
\cong
\mathbb Z/D\mathbb Z.
```

The determinant calculation gives the order $D$; cyclicity is supplied by the RT-R2 quotient map to $\mathbb Z/D\mathbb Z$, not inferred from a determinant in isolation.

That second part can be made explicit. Since $\gcd(D,6)=1$, both $\mathsf U$ and the powers of $3$ are invertible modulo $D$. Put

```math
\sigma_D=\mathsf V\mathsf U^{-1}\pmod D,
\qquad
\gamma=2^{c-k}3^k\pmod D.
```

The Bézout relation gives

```math
\sigma_D^d=1,
\qquad
\gamma^{u_0}=2\sigma_D^k,
\qquad
2\sigma_D^c\gamma^{z_0}=3.
```

The subscript distinguishes the evaluation residue $\sigma_D$ from the dummy sheet index $\sigma$ in the basis element $S^\sigma Y^r$. Thus evaluation $S\mapsto\sigma_D$, $Y\mapsto\gamma$ respects both ring relations and sends $h$ to zero. It induces a surjection

```math
\mathscr K_d/h\mathscr K_d
\twoheadrightarrow
\mathbb Z/D\mathbb Z.
```

The determinant computation says that the source has exactly $D$ elements, so the surjection is an isomorphism. This order-plus-surjection argument is the integral step that the complex determinant factorization alone does not provide.

### Four coefficient regimes

Part III uses the same formulas over several coefficient rings, but their roles are not interchangeable. The notation $\mathscr K_d\otimes\mathbb Q$ or $\mathscr K_d\otimes\mathbb C$ means that the same finite basis is retained while its coefficients are allowed to be rational or complex, respectively.

| Object | What changes | What it is used for |
|---|---|---|
| $\mathscr K_d$ | Integral coefficients | representatives, Smith form, divisibility |
| $\mathscr K_d\otimes\mathbb Q$ | Rational division is allowed | the inverse $\frac1D m_W$ developed in §12 |
| $\mathscr K_d\otimes\mathbb C$ | Sheet characters are available | block diagonalization and determinant |
| $\mathscr K_d/h\mathscr K_d$ | Finite integral quotient | the obstruction class |

Passing to $\mathbb Q$ or $\mathbb C$ helps analyze $m_h$, but it does not retain the finite torsion quotient as an integral object. Indeed, tensoring the finite group $\mathscr K_d/h\mathscr K_d$ with either field gives zero. Integral divisibility and integral representatives must therefore be returned to the $\mathbb Z$-basis.

### Character coordinates are not sheet vectors

After extending scalars to $\mathbb C$, the regular cyclic $S$-action can be diagonalized by the $d$ characters $S=\zeta$, where $\zeta^d=1$. For each character, the remaining algebra is a $u_0$-dimensional $Y$-block:

```math
\mathbb C[Y]\big/(Y^{u_0}-2\zeta^k).
```

The determinant of multiplication by $h$ on this block is

```math
\det_\zeta(m_h)
=
\pm(\mathsf U\zeta-\mathsf V).
```

Multiplying these block determinants over all $\zeta^d=1$ gives $\det(m_h)=\pm D$. The trivial character $\zeta=1$ contributes $D_0=\mathsf U-\mathsf V$. Up to the overall sign, the product over the nontrivial characters contributes $S_d$. Only when $d=2$ is that cofactor represented by one nontrivial character value. For general $d$, it is a product of several character-block determinants.

This is a Fourier change of coordinates after scalar extension. A character is a linear functional on the sheet shift, not one of the integral vectors $1,S,\ldots,S^{d-1}$. The Fourier matrix has complex entries and is not a unimodular integer matrix. Consequently character diagonalization can factor a determinant, but it does not prove an integral direct-sum decomposition, preserve coefficientwise divisibility, or replace the Smith form. Also, unless $u_0=1$, the quantities $\pm(\mathsf U\zeta-\mathsf V)$ are determinants of $u_0$-dimensional blocks, not scalar eigenvalues of the whole operator.

### Augmentation and the cofactor extension

The relation between $D_0$ and $S_d$ becomes exact after the inner reduced-position circuit has been contracted. Put

```math
\Lambda_d=\mathbb Z[S]/(S^d-1),
\qquad
b=\mathsf US-\mathsf V.
```

The augmentation map evaluates the formal sheet shift at the trivial character:

```math
\epsilon:\Lambda_d\longrightarrow\mathbb Z,
\qquad
\epsilon(S)=1.
```

Its kernel is the augmentation ideal $I=(S-1)\Lambda_d$. RT-R6 proves the short exact sequence

```math
0
\longrightarrow
I/bI
\longrightarrow
\Lambda_d/b\Lambda_d
\overset{\epsilon}{\longrightarrow}
\mathbb Z/D_0\mathbb Z
\longrightarrow
0,
```

with

```math
I/bI\cong\mathbb Z/S_d\mathbb Z,
\qquad
\Lambda_d/b\Lambda_d\cong\mathbb Z/D\mathbb Z.
```

Under these cyclic identifications the maps can be written concretely as

```math
0
\longrightarrow
\mathbb Z/S_d\mathbb Z
\overset{\iota}{\longrightarrow}
\mathbb Z/D\mathbb Z
\overset{\pi_{\mathrm{aug}}}{\longrightarrow}
\mathbb Z/D_0\mathbb Z
\longrightarrow
0,
```

```math
\iota([a]_{S_d})=[D_0a]_D,
\qquad
\pi_{\mathrm{aug}}([x]_D)=[x]_{D_0}.
```

These formulas display exactness without abstraction. The injection is well-defined because replacing $a$ by $a+S_d$ changes $D_0a$ by $D_0S_d=D$. Its image consists exactly of the multiples of $D_0$ modulo $D$, which are precisely the classes killed by reduction modulo $D_0$. The reduction map is plainly onto. Thus the cofactor group is the kernel of augmentation inside one cyclic group of order $D$; it is not a second obstruction placed beside that group.

The sequence splits exactly when

```math
\gcd(D_0,S_d)=\gcd(D_0,d)=1.
```

In that case the Chinese remainder theorem supplies an integral section and $\mathbb Z/D\mathbb Z\cong \mathbb Z/D_0\mathbb Z\oplus\mathbb Z/S_d\mathbb Z$. When the gcd is larger than $1$, the extension does not split. This is a short exact sequence of abelian groups, not the $\mathbb Z[T]$-module extension of §3, and its splitting criterion comes from integral coprimality rather than from the complex character basis.

### Row $(6,2)$ in the integral basis

The row $(n,u)=(6,2)$ is a compact algebraic example, though it is outside the cycle-relevant strip. Here

```math
d=2,
\qquad
(n_0,u_0,z_0)=(3,1,2),
\qquad
\mathsf U=8,
\qquad
\mathsf V=3,
```

and therefore

```math
D_0=8-3=5,
\qquad
S_2=8+3=11,
\qquad
D=5\cdot11=55.
```

Choose $c=1$, $k=0$. Then

```math
\mathscr K_2
=
\mathbb Z[S,S^{-1},Y]/(S^2-1,Y-2)
\cong
\mathbb Z[S]/(S^2-1),
```

with integral basis $(1,S)$, and

```math
h=2SY^2-3=8S-3.
```

One must first compute in that integral basis:

```math
h\cdot1=-3+8S,
\qquad
h\cdot S=8-3S.
```

Thus

```math
[m_h]_{(1,S)}
=
\begin{pmatrix}
-3&8\\
8&-3
\end{pmatrix},
\qquad
\det(m_h)=-55,
\qquad
\operatorname{SNF}(m_h)=\operatorname{diag}(1,55).
```

It follows integrally that $\mathscr K_2/h\mathscr K_2\cong\mathbb Z/55\mathbb Z$.

Only after extending scalars may one use the two characters. Evaluation at $S=1$ gives the scalar block $h(1)=5$, while evaluation at $S=-1$ gives $h(-1)=-11$. Their product is the determinant $-55$. The change from $(1,S)$ to the character coordinates uses the matrix

```math
\begin{pmatrix}
1&1\\
1&-1
\end{pmatrix},
```

whose determinant is $-2$, not $\pm1$. It diagonalizes over $\mathbb C$ but does not split the integral basis. In this example $u_0=1$, so the character blocks happen to be one-dimensional; that feature does not persist in general.

The augmentation sequence is

```math
0
\longrightarrow
\mathbb Z/11\mathbb Z
\overset{[a]\mapsto[5a]}{\longrightarrow}
\mathbb Z/55\mathbb Z
\overset{[x]\mapsto[x]}{\longrightarrow}
\mathbb Z/5\mathbb Z
\longrightarrow0.
```

It splits because $\gcd(5,11)=1$; for example, $[x]_5\mapsto[11x]_{55}$ is a section. That integral splitting is a Chinese-remainder statement. It is not a consequence of the two complex character values.

![Integral multiplication by $h$ on the basis $(1,S)$, followed only then by character specialization for row $(6,2)$.](figures/fig11_multisheet_ring.png)

*Figure 11. The left panel is the integral object: multiplication by $h=8S-3$, its integer matrix, Smith form, and cyclic cokernel. The right panel is a secondary scalar extension in which the two character blocks have values $5$ and $-11$. Character factorization analyzes the determinant; it does not identify characters with sheets or supply the integral splitting.*

The twisted-sheet ring therefore restores the rank-$u$ representative that the noncoprime residue traversal would otherwise fold. It does not by itself preserve positivity, support, or legality under later boundary operations. The next section constructs the exact rational inverse and the corresponding integral divisibility test.

---

<a id="section-12"></a>

## §12. Inner–outer Green factorization

> **Status: Proved.** RT-R3 proves the inner and outer cofactor identities,
> the equation $hW=D$, the exact integral quotient criterion, and the outer
> sheet circuit for every positive-$D$ row.

### A geometric cofactor

Retain the notation

```math
d=\gcd(n,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
```

choose $c,k\in\mathbb Z$ with $cu_0+kz_0=1$, and work in

```math
\mathscr K_d
=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k).
```

Write

```math
h=2S^cY^{z_0}-3,
\qquad
D=\mathsf U^d-\mathsf V^d.
```

For commuting elements $A,B$ in any ring, the finite geometric-series identity is

```math
(A-B)
\sum_{j=0}^{m-1}
B^{m-1-j}A^j
=
A^m-B^m.
```

Every intermediate term cancels. The sum is therefore an exact cofactor of $A-B$: multiplying by the original difference produces a difference of powers. RT-R3 applies this identity twice, first around one reduced block and then around the sheet circuit.

The term *cofactor* is being used in the same operational sense as the adjugate of an integer matrix. If a matrix $M$ has nonzero determinant, its adjugate satisfies

```math
M\,\operatorname{adj}(M)
=
\det(M)\operatorname{id}.
```

The adjugate is integral even though the inverse $M^{-1}=\operatorname{adj}(M)/\det(M)$ is generally only rational. The element $W$ below plays this scaled-inverse role for multiplication by $h$. Its factorization records why the numerator itself separates into an inner and an outer cyclic contribution. This is a notation reset: the total RT Green cofactor $W=W_{\mathrm{in}}W_{\mathrm{out}}$ is not Part II's polynomial cofactor $W(X)$, although both satisfy a scaled-inverse identity.

### Closing one reduced block

Put

```math
A:=2S^cY^{z_0}
```

locally, so that $h=A-3$, and define

```math
W_{\mathrm{in}}
:=
\sum_{j=0}^{u_0-1}
3^{u_0-1-j}A^j.
```

The geometric identity gives

```math
hW_{\mathrm{in}}=A^{u_0}-3^{u_0}.
```

The twisted relation and the Bézout identity now determine the first term:

```math
\begin{aligned}
A^{u_0}
&=
2^{u_0}S^{cu_0}Y^{z_0u_0}\\
&=
2^{u_0}S^{cu_0}(Y^{u_0})^{z_0}\\
&=
2^{u_0+z_0}S^{cu_0+kz_0}\\
&=
2^{n_0}S
=
\mathsf US.
\end{aligned}
```

Since $3^{u_0}=\mathsf V$,

```math
\boxed{
hW_{\mathrm{in}}
=
\mathsf US-\mathsf V.
}
```

The inner cofactor has eliminated the $Y$-motion through one reduced block, but it has not yet closed the sheets. Its output is the outer transfer element $\mathsf US-\mathsf V$.

The exponent calculation is the algebraic content of “one reduced-block closure.” The $u_0$ factors of $2$ come from the leading coefficient in $A^{u_0}$, the further $z_0$ factors come from reducing $Y^{z_0u_0}$, and the accumulated sheet exponent is $cu_0+kz_0=1$. What remains is therefore one forward sheet shift weighted by the full reduced dyadic multiplier $\mathsf U$, opposed to the reduced ternary multiplier $\mathsf V$.

### Closing the sheet circuit

Apply the same identity with $A=\mathsf US$, $B=\mathsf V$, and $m=d$. Define

```math
W_{\mathrm{out}}
:=
\sum_{\ell=0}^{d-1}
(\mathsf US)^\ell
\mathsf V^{d-1-\ell}.
```

Then

```math
\begin{aligned}
(\mathsf US-\mathsf V)W_{\mathrm{out}}
&=
(\mathsf US)^d-\mathsf V^d\\
&=
\mathsf U^dS^d-\mathsf V^d\\
&=
\mathsf U^d-\mathsf V^d\\
&=
D.
\end{aligned}
```

With

```math
W:=W_{\mathrm{in}}W_{\mathrm{out}},
```

the two closures combine to give

```math
\boxed{hW=D.}
```

The order of the construction is structural. $W_{\mathrm{in}}$ closes the $u_0$ reduced positions and leaves a sheet-edge operator; $W_{\mathrm{out}}$ then closes the $d$ sheets and leaves the scalar row determinant.

![One reduced-position circuit followed by the outer sheet circuit in the RT-R3 factorization.](figures/fig_inner_outer_repayment.png)

*Figure 12. The inner geometric cofactor changes $h$ into $\mathsf US-\mathsf V$ after one reduced block. The outer cofactor changes that sheet transfer into $D$ after one circuit through the sheets. The product is the integral numerator $W$ in the identity $hW=D$.*

### What “Green inverse” means here

Multiplication by $h$ is the forward transfer operator

```math
m_h:\mathscr K_d\longrightarrow\mathscr K_d.
```

A Green operator is simply an operator that sends a source to the response solving this inhomogeneous transfer equation. No analytic theory of differential equations is being imported. Since the ring is commutative,

```math
m_hm_W=m_Wm_h=D\,\operatorname{id}.
```

After extending scalars to $\mathbb Q$, division by $D$ is allowed and

```math
\boxed{
(m_h\otimes\mathbb Q)^{-1}
=
\frac1D\,m_W.
}
```

The integral element $W$ is therefore a Green *numerator* or cofactor. It is not asserted to be a unit of $\mathscr K_d$, and $W/D$ is generally not an element of the integral ring. When $D>1$, $h$ has the nonzero finite cokernel $\mathscr K_d/h\mathscr K_d\cong\mathbb Z/D\mathbb Z$, so multiplication by $h$ cannot already be invertible over $\mathbb Z$. The edge case $D=1$ is consistent with the formula: then $hW=1$, so the cofactor is an integral inverse.

The adjective “Green” refers to the direction of use. Given a source $V$, the rational response is $(m_W/D)V$. The identity does not claim that the coordinates of this response are positive, local, or integral. Those are separate properties of a particular source and are exactly what the divisibility criterion must decide.

### Rational inversion and integral repayment

Let $U,V\in\mathscr K_d$; here these are ring elements, while $\mathsf U,\mathsf V$ remain the reduced dyadic and ternary scalars. If $hU=V$, then

```math
WV=WhU=DU.
```

Thus $WV$ must belong to $D\mathscr K_d$. Conversely, suppose $WV=DZ$ for some integral $Z$. Multiplying by $h$ gives

```math
DV=hWV=D\,hZ.
```

The abelian group underlying $\mathscr K_d$ is free and hence torsion-free, so multiplication by the nonzero integer $D$ can be cancelled. Therefore $V=hZ$. This proves the exact criterion

```math
\boxed{
hU=V
\text{ for some }U\in\mathscr K_d
\quad\Longleftrightarrow\quad
WV\in D\mathscr K_d,
}
```

and whenever it holds the unique quotient is

```math
U=\frac{WV}{D}.
```

Uniqueness follows from the same torsion-free argument: if $hU=hU'$, then $D(U-U')=W h(U-U')=0$, hence $U=U'$.

This last expression is not informal rational division. Membership $WV\in D\mathscr K_d$ is precisely what certifies that the displayed quotient has integral coefficients.

In the standard basis,

```math
WV
=
\sum_{\sigma=0}^{d-1}
\sum_{r=0}^{u_0-1}
c_{\sigma,r}S^\sigma Y^r.
```

Then

```math
WV\in D\mathscr K_d
\quad\Longleftrightarrow\quad
D\mid c_{\sigma,r}
\text{ for every }(\sigma,r).
```

The test is coefficientwise because the monomials $S^\sigma Y^r$ form an integral basis. It is unchanged by a unimodular change of integral basis: such a change carries $D\mathbb Z^u$ onto itself. It is not legitimate to replace this check by coordinatewise divisibility in a rational or complex character basis, whose change-of-basis matrix need not be unimodular.

Equivalently, $D\mathscr K_d$ is an index-$D^u$ sublattice of the underlying rank-$u$ coefficient lattice. The condition $WV\in D\mathscr K_d$ asks whether the Green numerator lands in that specific sublattice. It is stronger than saying that a scalar evaluation of $WV$ is divisible by $D$ unless a proved quotient isomorphism has already shown that the evaluation is a complete class coordinate.

### The outer circuit in coefficients

The two-stage factorization can also be read as a cyclic system. Write

```math
U=\sum_{\sigma=0}^{d-1}U_\sigma(Y)S^\sigma,
\qquad
W_{\mathrm{in}}V
=
\sum_{\sigma=0}^{d-1}Q_\sigma(Y)S^\sigma.
```

Multiplying $hU=V$ by $W_{\mathrm{in}}$ gives

```math
(\mathsf US-\mathsf V)U=W_{\mathrm{in}}V.
```

Comparison of the coefficient of $S^\sigma$ yields

```math
\boxed{
\mathsf U U_{\sigma-1}
-
\mathsf V U_\sigma
=
Q_\sigma,
\qquad
\sigma\pmod d.
}
```

This is the outer sheet transfer circuit. RT-R1 gives its determinant $D$ up to the orientation sign and its Smith form $\operatorname{diag}(1,\ldots,1,D)$. The same cyclic obstruction therefore appears in the factored inverse and in the integral transfer operator.

The coefficient equation also clarifies the two scales without using characters. Each $Q_\sigma(Y)$ is what remains of the source after the inner cofactor has traversed the reduced positions. The recurrence then transports those reduced-block outputs between adjacent sheets. Closing the last equation back to the first is what introduces $\mathsf U^d-\mathsf V^d=D$. No assumption that the $Q_\sigma$ are equal is made; heterogeneous sheet data are part of the circuit.

### The coprime specialization

When $d=1$, the relation $S=1$ removes the sheet coordinate, $u_0=u$, $z_0=z$, and

```math
W_{\mathrm{out}}=1.
```

The inner identity becomes the familiar one-scale formula

```math
(2Y^z-3)
\sum_{j=0}^{u-1}
3^{u-1-j}(2Y^z)^j
=
2^n-3^u
=
D.
```

What collapses is the outer sheet stage, not the need for the integral divisibility test. For $d>1$, that additional stage is exactly the information lost by folding directly to the reduced residue traversal.

In particular, the $d=1$ formula is not obtained by selecting the trivial complex character from a larger system. It is the integral specialization of the ring itself: there is only one sheet, $S=1$, and the outer geometric sum contains one term. This distinction keeps scalar extension separate from a change in the row’s gcd.

### Check on row $(6,2)$

For $(n,u)=(6,2)$, §11 found

```math
\mathscr K_2\cong\mathbb Z[S]/(S^2-1),
\qquad
h=8S-3,
\qquad
D=55.
```

Here $u_0=1$, so

```math
W_{\mathrm{in}}=1,
\qquad
W_{\mathrm{out}}=3+8S,
\qquad
W=3+8S.
```

The factorization is visible without any omitted terms:

```math
(8S-3)(8S+3)
=
64S^2-9
=
55.
```

For a general source $V=a+bS$,

```math
WV
=
(3a+8b)+(8a+3b)S.
```

Therefore $hU=V$ has an integral solution exactly when both displayed coefficients are divisible by $55$, and then

```math
U
=
\frac{3a+8b}{55}
+
\frac{8a+3b}{55}S.
```

Although the test is written in two coordinates, it represents the single cyclic obstruction found from the Smith form. Indeed, if $c_0=3a+8b$ and $c_1=8a+3b$, then

```math
3c_1-8c_0=-55b,
\qquad
3c_0-8c_1=-55a.
```

Since $3$ is invertible modulo $55$, divisibility of $c_0$ by $55$ forces divisibility of $c_1$, and conversely. The coefficientwise form is still the right integral statement; the relation between the two congruences reflects the cyclic cokernel rather than two independent tests.

For example,

```math
V=5(1+S)
\quad\Longrightarrow\quad
WV=55(1+S),
```

so $U=1+S$ and indeed $h(1+S)=5(1+S)$. By contrast, $V=1$ gives $WV=3+8S$, so no integral quotient exists.

The rational response to that last source still exists:

```math
(m_h\otimes\mathbb Q)^{-1}(1)
=
\frac{3+8S}{55}.
```

Its denominator is not a defect in the formula; it is the exact witness that $1$ does not lie in the integral image of $m_h$. The first source lands in $55\mathscr K_2$ after multiplication by $W$, whereas the second does not. This is the rational-versus-integral distinction in its smallest sheeted form.

RT-R3 is an exact statement about the full integral ring on every positive-$D$ row. It does not assert that an arbitrary source is a legal bridge representative, nor does rational inversion preserve positivity or support. Section 13 next applies the same transfer to the two coupled signed boundaries.

---

<a id="section-13"></a>

## §13. The two-boundary complex

> **Status: Proved.** RT-R4 proves the split two-boundary complex, integral
> reconstruction, repayment equivalence, and primewise completeness for every
> positive-$D$ row. RT-R5 supplies the corresponding legal profile, residue,
> source, and carry representatives.

The twisted-sheet ring has two cyclic directions. Multiplication by $Y$ moves through reduced odd-step positions, with the twisted closing rule $Y^{u_0}=2S^k$. Multiplication by $S$ moves between the $d$ sheets. A single boundary polynomial can record the first direction when $d=1$, but it cannot record genuine transverse motion when $d>1$. RT therefore assigns two boundaries to an element $V\in\mathscr K_d$:

```math
Q_Y=(Y-1)V,
\qquad
Q_S=(S-1)V.
```

The first compares $V$ with its $Y$-shift; the second compares it with its $S$-shift. Both are signed differences. Even when the coefficients of $V$ are positive, the coefficients of either boundary may have both signs.

### A finite-difference model

The meaning of multiplication by $Y-1$ is already visible in the coprime ring $\mathbb Z[Y]/(Y^3-2)$. If

```math
V=a+bY+cY^2,
```

then the closing relation gives

```math
YV=2c+aY+bY^2
```

and hence

```math
(Y-1)V
=(2c-a)+(a-b)Y+(b-c)Y^2.
```

These coefficients are successive differences, except that the closing difference is twisted by the factor $2$. In the sheet direction the relation $S^d=1$ gives an ordinary cyclic difference. Thus a coefficient array on the $d\times u_0$ sheet–residue cylinder has one signed difference along each direction. The geometry is cylindrical, but the $Y$ seam both doubles and shifts the sheet.

The small example can be reconstructed without guessing an integration constant. Put

```math
q_0=2c-a,\qquad q_1=a-b,\qquad q_2=b-c.
```

Multiplying $Q=q_0+q_1Y+q_2Y^2$ by $1+Y+Y^2$ and reducing $Y^3$ to $2$ gives

```math
\begin{aligned}
[Y^0]\,(1+Y+Y^2)Q
&=q_0+2q_1+2q_2=a,\\
[Y^1]\,(1+Y+Y^2)Q
&=q_0+q_1+2q_2=b,\\
[Y^2]\,(1+Y+Y^2)Q
&=q_0+q_1+q_2=c.
\end{aligned}
```

Thus $(1+Y+Y^2)Q=V$. On an ordinary cyclic graph, differences determine a potential only up to an added constant. The twisted closing rule removes that ambiguity: a constant coefficient array is not unchanged by the doubled $Y$-wrap. This is why $\partial_d$ can be injective rather than having a one-dimensional constant kernel.

In the basis $(1,Y,Y^2)$, the same operation is the integer matrix

```math
\begin{pmatrix}
-1&0&2\\
1&-1&0\\
0&1&-1
\end{pmatrix}.
```

Its determinant is $1$, so in this coprime toy ring the $Y$-difference is already an invertible integer operation. Its inverse is multiplication by $1+Y+Y^2$. This is a useful contrast with an ordinary cyclic difference matrix, whose determinant is zero because constants lie in its kernel. For $d>1$, the separate directions no longer play identical roles; RT-R4 keeps the pair and supplies one uniform reconstruction for all rows.

For two sheets, an element may be written $V=A+SB$, where $A$ and $B$ collect the reduced-position coefficients. Since $S^2=1$,

```math
(S-1)V=(B-A)+S(A-B).
```

The two sheet blocks are compared with opposite signs. The $Y$-boundary then compares adjacent reduced positions, but its closing term uses $Y^{u_0}=2S^k$ and can land on a shifted sheet. The two operations are therefore coupled at the seam even though they commute algebraically.

Write the two operations together as

```math
\partial_dV=((Y-1)V,(S-1)V).
```

The symbol $\partial_d$ is a boundary map. It sends one element, viewed as a potential on the cylinder, to its two directed differences.

### Compatibility of two differences

Not every pair $(P,Q)\in\mathscr K_d^2$ can be the boundary of one $V$. If $P=(Y-1)V$ and $Q=(S-1)V$, then

```math
(S-1)P
=(S-1)(Y-1)V
=(Y-1)(S-1)V
=(Y-1)Q,
```

because multiplication in $\mathscr K_d$ is commutative. Define the compatibility map

```math
\delta_{\mathrm{curl}}(P,Q)=(S-1)P-(Y-1)Q.
```

The subscript prevents collision with the scalar $\delta=D/2^n$ used in §9. Every genuine boundary pair therefore satisfies $\delta_{\mathrm{curl}}(P,Q)=0$. This is the discrete analogue of the statement that mixed differences commute. The language of “curl-free” pairs is useful after this formula is understood: the two paths around an elementary cell give the same net change.

The converse is more substantial. RT-R4 proves that compatibility is the only integral obstruction: every pair satisfying

```math
(S-1)P=(Y-1)Q
```

comes from a unique $V$.

### The reconstruction identity

For any integer $r$, put

```math
J_r(X)=\frac{X^r-1}{X-1}.
```

For $r>0$ this is the finite geometric sum $1+X+\cdots+X^{r-1}$. For $r=0$ it is $0$, and for negative $r$ the same identity defines a Laurent polynomial; for example, $J_{-1}(X)=-X^{-1}$. Set

```math
J_Y=1+Y+\cdots+Y^{u_0-1},
\qquad
J_S=J_k(S).
```

The defining ring relation yields

```math
J_Y(Y-1)
=Y^{u_0}-1
=2S^k-1,
```

while

```math
2J_S(S-1)=2(S^k-1).
```

Subtracting gives the Bézout identity

```math
\boxed{J_Y(Y-1)-2J_S(S-1)=1.}
```

It says that the two difference elements $Y-1$ and $S-1$, with the indicated coefficient $2$, generate the unit ideal. It also gives the reconstruction formula immediately. If $Q_Y=(Y-1)V$ and $Q_S=(S-1)V$, then

```math
\boxed{V=J_YQ_Y-2J_SQ_S.}
```

The two terms integrate the position and sheet differences, and the Bézout identity cancels the displaced endpoints.

The same formula proves the converse. Given a compatible pair $(P,Q)$, define

```math
V=J_YP-2J_SQ.
```

Using $(Y-1)Q=(S-1)P$,

```math
\begin{aligned}
(Y-1)V
&=J_Y(Y-1)P-2J_S(Y-1)Q\\
&=\bigl(J_Y(Y-1)-2J_S(S-1)\bigr)P\\
&=P.
\end{aligned}
```

The symmetric calculation gives $(S-1)V=Q$. This is an integral reconstruction: no division or passage to rational coefficients has been used.

### What “split exact” records

The preceding facts are summarized by the sequence

```math
0\longrightarrow\mathscr K_d
\xrightarrow{\partial_d}
\mathscr K_d^2
\xrightarrow{\delta_{\mathrm{curl}}}
\mathscr K_d
\longrightarrow0.
```

A sequence of two maps is a *complex* when their composition is zero; here $\delta_{\mathrm{curl}}\partial_d=0$. It is *exact* when this necessary compatibility is also complete:

- at the left, $\partial_d$ is injective, so both boundaries determine $V$;
- in the middle, $\ker\delta_{\mathrm{curl}}=\operatorname{im}\partial_d$, so precisely the compatible pairs are boundary pairs;
- at the right, $\delta_{\mathrm{curl}}$ is surjective, so every target curl occurs.

It is *split* because explicit maps reverse the two nontrivial arrows. Reconstruction splits $\partial_d$, while

```math
R\longmapsto(-2J_SR,-J_YR)
```

splits $\delta_{\mathrm{curl}}$, since applying $\delta_{\mathrm{curl}}$ returns $R$. The terminology is compact, but the operative content is the two displayed reconstruction calculations.

One can also read exactness as a bookkeeping guarantee. Passing from $V$ to two boundaries appears to double the amount of data, from one ring element to two. Compatibility removes exactly the redundant part. Conversely, beginning with a compatible pair does not require a path-dependent integration choice: the Bézout formula produces the same $V$ globally. This is the sense in which the boundary pair is jointly lossless.

This losslessness is integral. The operators $J_Y$ and $J_S$ have integer Laurent coefficients, and the reconstruction stays inside the free abelian group $\mathscr K_d$. A reconstruction available only after division in $\mathscr K_d\otimes\mathbb Q$ would not settle the integer-admissibility problem. The unit identity is precisely what prevents that loss of integrality.

Joint completeness also does not mean that the two components are separate coordinates that can be prescribed freely. Choosing an arbitrary $Y$-array and an arbitrary $S$-array usually produces nonzero curl. Compatibility is the gluing condition that says both arrays describe differences of the same source. The middle exactness statement preserves that coupling throughout the later repayment argument.

### Repayment commutes with the boundary

The integral quotient question in §12 is whether a source $V$ can be written as $hU$. If it can, multiplication commutes with both differences:

```math
(Y-1)V=h(Y-1)U,
\qquad
(S-1)V=h(S-1)U.
```

Thus an integral repayment $U$ immediately supplies boundary repayments

```math
B_Y=(Y-1)U,
\qquad
B_S=(S-1)U.
```

The converse is not obtained merely by drawing a commuting square. Suppose instead that integral $B_Y,B_S$ satisfy

```math
hB_Y=Q_Y,
\qquad
hB_S=Q_S.
```

The source boundaries are compatible, so

```math
h\bigl((S-1)B_Y-(Y-1)B_S\bigr)=0.
```

Multiplication by $h$ is injective: in an integral basis its matrix has nonzero determinant $\pm D$, and $\mathscr K_d$ has no abelian-group torsion. The expression in parentheses is therefore zero. The two repayment boundaries are compatible and reconstruct

```math
U=J_YB_Y-2J_SB_S.
```

Applying $h$ and the source reconstruction formula now gives $hU=V$. Hence

```math
\boxed{
hU=V
\quad\Longleftrightarrow\quad
\begin{cases}
hB_Y=Q_Y,\\
hB_S=Q_S,
\end{cases}
}
```

provided the two boundary equations are treated as a compatible pair. They are not independent obstruction tests.

### Routing one obstruction prime by prime

The quotient $\mathscr K_d/h\mathscr K_d$ is the cyclic group $\mathbb Z/D\mathbb Z$. Under its scalar coordinate, let $S$ evaluate to

```math
\sigma_D=\mathsf V\mathsf U^{-1}\pmod D
```

and $Y$ evaluate to

```math
\gamma=2^{c-k}3^k\pmod D.
```

The two boundary classes become

```math
[Q_Y]=(\gamma-1)[V],
\qquad
[Q_S]=(\sigma_D-1)[V].
```

To test a residue modulo $D$, one may test it modulo every prime power $p^e$ in the factorization of $D$ and then recombine the answers by the Chinese remainder theorem. RT-R4 shows that for each such $p^e$, one of the two displayed multipliers is invertible:

```math
[V]_{p^e}=0
\iff
\begin{cases}
[Q_Y]_{p^e}=0,&p\mid D_0,\\
[Q_S]_{p^e}=0,&p\nmid D_0.
\end{cases}
```

This is *primewise completeness*. “Complete at $p^e$” means only that multiplication by the selected factor is reversible modulo $p^e$, so that its boundary class vanishes exactly when the original class does. It is finite modular arithmetic, not a $p$-adic limiting or Hensel-lifting argument.

The routing rule is determined by whether $p$ divides $D_0$. It must not be described as a disjoint choice between primes of $D_0$ and primes of the cofactor $S_d$, because a prime can divide both. Nor does primewise completeness recover signs, support, locality, or a positive representative.

There are consequently two different completeness statements in this section. Before quotienting by $h$, the *pair* $(Q_Y,Q_S)$ reconstructs $V$ integrally. After quotienting, a selected *single class* detects the $p^e$-part of $[V]$ because its scalar multiplier is a unit there. The first is a statement about representatives in $\mathscr K_d$; the second is a statement about one finite cyclic quotient. Conflating them would make the primewise result appear to reconstruct an integral source, which it does not.

Prime powers, rather than primes alone, are required. If $p^e$ is the exact power occurring in $D$, vanishing modulo $p$ need not imply vanishing modulo $p^e$. The unit multiplier is invertible at the full modulus $p^e$, and the Chinese remainder theorem recombines those full primary components.

The row $(n,u)=(6,2)$ gives a small exact routing example. Here

```math
d=2,\quad
(n_0,u_0,z_0)=(3,1,2),\quad
\mathsf U=8,\quad
\mathsf V=3,\quad
D_0=5,\quad
S_d=11,\quad
D=55.
```

Choose $(c,k)=(1,0)$. Then $\gamma=2$ and $\sigma_D=3\cdot8^{-1}=21\bmod55$. Consequently

```math
[Q_Y]=[V],
\qquad
[Q_S]=20[V]\pmod{55}.
```

At the $5$-primary component, the sheet multiplier $20$ is not invertible, while $\gamma-1=1$ is; the $Y$-boundary is complete. At the $11$-primary component, $20\equiv9$ is invertible, so the $S$-boundary is complete. Vanishing in both routed components is equivalent, by the Chinese remainder theorem, to vanishing modulo $55$. The calculation illustrates the routing rule without suggesting that the two boundary residues are independent.

### The legal representative square

RT-R5 places the actual legal objects in this formal system. For a legal bridge $L$, with $M=\max L_t$, let $X_t$ be its rational profile, $R_t$ its parity-cylinder residue, and $\widehat\kappa_t$ its gap-compressed carry. After weighting by $2^{M-L_t}$ and applying the basis map $\Psi_d$, define:

- $\mathcal U_X^{(d)}$ from the rational profile $X_t$;
- $\mathcal U_R^{(d)}$ from the integral residue $R_t$;
- $\mathcal V_L^{(d)}$ from the positive weights alone;
- $\mathcal C_L^{(d)}$ from the compressed carry.

Their exact identities are

```math
h\mathcal U_X^{(d)}=\mathcal V_L^{(d)},
```

```math
h\mathcal U_R^{(d)}
=\mathcal V_L^{(d)}+2^n\mathcal C_L^{(d)},
```

and the same equations after applying $\partial_d$. These are representative-level identities, not only equalities of cokernel classes.

Signedness appears even in the earlier toy calculation. For the positive source

```math
V=1+2Y+4Y^2
```

the boundary is

```math
(Y-1)V=7-Y-2Y^2.
```

The source coefficients are all positive, but two boundary coefficients are negative. Reconstruction retains the source exactly; it does not preserve the positive cone component by component. In the genuine sheeted problem, the $S$-boundary adds a second set of signed differences. This elementary fact is the reason that exact formal transfer does not close the legal-positive argument.

The accompanying diagram should be read in three stages. The cylinder at the left shows the two shifts before any quotient is taken. The central path cancellation shows that a compatible pair reconstructs one source. The commuting square at the right shows that multiplication by $h$ may be applied before or after either boundary. None of those panels turns a signed boundary into a positive source; the positive object enters only through the RT-R5 representative dictionary.

![Twisted sheet–residue cylinder, compatible boundaries, split reconstruction, and the commuting repayment square.](figures/fig_rt_two_boundary.png)

*Figure 13. Horizontal $Y$-steps and vertical $S$-steps form the two boundaries. The twisted $Y$-wrap couples the directions, compatibility cancels the two routes around a cell, and the Bézout operators reconstruct the source before or after multiplication by $h$.*

When $d=1$, $S=1$ and the sheet boundary vanishes. The identification $X\leftrightarrow Y$ matches the Part II ring $\mathbb Z[X]/(X^u-2)$ with the present reduced-position ring $\mathscr K_1=\mathbb Z[Y]/(Y^u-2)$. For the specific dense positive representative $\mathcal V_L^{(1)}$ supplied by RT-R5, the remaining $Y$-boundary is the canonical boundary of Part II. This recovers the earlier square in the coprime case. It does not say that an arbitrary element of $\mathscr K_1$ comes from a legal bridge, and it does not transfer Part II's positivity, primitivity, full-support, orbit-recovery, or packing conclusions to $d>1$.

The two-boundary complex is therefore an exact all-row connector. The open difficulty lies beyond exactness: its boundary coordinates are signed, while the strongest exclusion arguments require the reconstructed source and its repayment to remain inside the legal positive geometry.

It is useful to keep the three levels of the conclusion separate. At the integral level, a compatible pair reconstructs its source without loss. At the finite-quotient level, one boundary class detects each primary part of the obstruction. At the legal level, RT-R5 identifies the particular source and carry representatives produced by a bridge. None of these levels asserts that the two signed repayments can be chosen independently positive. The later RT results constrain that remaining legal-positive problem through sheet potentials, work, seams, finite lifted maps, and smoothing, but they do not replace the missing general rigidity theorem. Section 14 now records the exact domains and proof status of both branches in one ledger.

---

<a id="section-14"></a>

## §14. Scope, status, and notation

> **Status: Mixed.** This section does not introduce a new theorem. It records
> which conclusions in the explainer are proved, which use finite
> computation, which are conditional, and where the two branches developed
> in this explainer stop.

The RE, V2, and RT frameworks now provide several exact descriptions of integer admissibility. Their scopes are different. An identity proved for an arbitrary element of a quotient ring is not automatically a statement about a legal bridge. A statement about a legal bridge is not automatically a positive repayment theorem. A necessary condition for a hypothetical cycle is not a cycle exclusion. These distinctions are part of the mathematical content, rather than editorial cautions added after it.

### How to read the status labels

The document uses five claim-level status types.

- **Proved** means that a derivation establishes the claim for every object satisfying the displayed hypotheses. Imported theorems remain limited by their own hypotheses.
- **Computer-assisted proved** means that an exhaustive, reproducible computation establishes a finite statement on an exact stated domain. It is a proof of that finite statement, not evidence for an unrestricted one.
- **Conditional** means that the displayed implication is proved after an additional hypothesis. The condition is not silently asserted.
- **Empirical** means that a finite or sampled computation reports an observation without proving the corresponding general statement. No empirical claim is used as a theorem in this explainer.
- **Open** or **conjectural** identifies a required statement for which the current repository has no proof. A proved identity followed by a conjectural preservation step remains an open route overall.

**Mixed** is a section-level summary used when one section records claims of several types. **Proved framework** means proved with a scope qualifier; it is not a sixth claim-level status.

“Formal” is a scope word, not a weaker proof status. The formal RT identities are fully proved over their rings and modules. The limitation is that their inputs may be arbitrary algebraic representatives, while the Collatz application requires representatives arising from legal bridges and often requires positivity as well.

Status attaches to a complete statement, including its quantifiers. For example, an exhaustive classification at one row can be computer-assisted proved while the same classification over all rows remains open. A conditional corollary can be proved as an implication while its extra premise is unknown for the intended family. Conversely, a theorem does not become empirical merely because finite computation was used to discover it, provided the displayed proof no longer depends on that computation. Throughout this section, the domain column is therefore part of the result, not supplementary commentary.

### The established spine

The results used in Parts I and II have the following scope.

| Result group | Exact conclusion | Domain |
|---|---|---|
| ML-R4 and RE-R1 | $\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z$ and the physical obstruction/carry classes | every rooted positive-$D$ word |
| RE-R2 | integral monodromy splitting is equivalent to integer admissibility | the same rooted word domain |
| RE-R3 | lifted determinant height and the Laurent-section character; the arithmetic evaluation criterion in the coprime case | every legal canonical bridge; the criterion requires a coprime row |
| RE-R4 | exact Knight quotient and Laurent-ideal membership test | every coprime positive-$D$ row |
| RE-R5 | odd-phase elimination and the bridge-gauge representative | legal canonical bridges in the canonical odd-step root |
| RE-R6 | six exact realizations of one obstruction class | the legal, canonical, coprime positive-$D$ overlap, at a canonical odd-step root |
| V2 boundary theorem | primitive lossless boundary and unique integral quotient when admissible | nonzero legal bridge on a coprime row with $0<z<u$ and $D>0$ |
| V2 orbit recovery | a separate positive quotient recovers the odd orbit by exact $2$-valuations | nonzero integer-admissible legal bridge on a coprime row with $0<z<u$ and $D>0$ |
| V2 packing theorem | gap divisibility and coefficient-norm lower bounds | nonzero least-period integer-admissible legal bridge on a coprime row with $0<z<u$ and $D>0$ |
| V2 Corollary 5.7 | $\liminf K/\sqrt u\ge\sqrt{\log_2 3}$, conditional on $\log(1/\delta)=o(\sqrt u)$ | a sequence of coprime rows with $0<z<u$ and $D>0$, carrying nonzero least-period integer-admissible legal bridges, with $u\to\infty$ |
| V2 Corollary 5.8 | the same asymptotic lower bound, with the $\delta$ hypothesis verified by Laurent's estimate | a hypothetical sequence of coprime nontrivial positive cycles of least period, with $u\to\infty$ |
| V2 low-rank theorem | zero and legal singleton bridges do not give nontrivial positive cycles | every positive-$D$ row, with separate coprime and noncoprime proofs |

Least period is material in the packing branch: it supplies full support of the boundary quotient and rules out a repeated shorter word. Section 9 gives the full asymptotic hypothesis and its caveats. Corollary 5.7 is a conditional necessary complexity statement for the specified bridge sequences; Corollary 5.8 specializes it to hypothetical coprime least-period cycle sequences by importing Laurent's two-logarithm estimate. The coprime singleton exclusion separately imports the published Laurent and Eliahou bounds. Those imports do not enlarge the domains stated in the table.

### The RT ladder

RT begins with an all-row formal connector and then adds legality or positivity in explicitly narrower domains. RT-R1–RT-R6 connect directly to the mechanisms explained in §§11–13. RT-R7–RT-R16 are included below as scope-only pointers to later results in the RT source; their specialized terminology is not needed for the preceding argument and is not developed into additional primer sections here. RT-R14 and RT-R14a are then singled out because they locate the finite fixed-lift frontier summarized below.

| Results | What is established | Scope boundary |
|---|---|---|
| RT-R1–RT-R4 | cyclic transfer, twisted-sheet ring, Green factorization, two-boundary reconstruction, and primewise routing | formal integral algebra for every positive-$D$ row |
| RT-R5 | rational profile, parity residue, positive source, and compressed carry in one commuting representative square | every legal bridge |
| RT-R6 | augmentation/cofactor cancellation and periodic carry structure | algebraically unrestricted; legal interpretation is an additional constraint |
| RT-R7 | finite pin–lift descent | bounded nonnegative cyclic circuits |
| RT-R8 | sheet boundary equals the cyclic derivative of the block-defect language | concatenated endpoint-zero legal reduced blocks |
| RT-R9 | integral sheet potential, quantized work, and a short decoder | cofactor-admissible defect vectors; boundary clauses use the RT-R8 domain |
| RT-R10 | interval-transfer hull and positive-cost exclusions | nonnegative circuits with an exact positive-weight budget |
| RT-R11 | first exact height-two wall crossing | computer-assisted proved on every reduced closest positive row with $2\le u_0\le306$ (187 rows), with exhaustive $(23,14)$ classification |
| RT-R12 | lifted-cylinder seam factorization | legal reduced-block tuples; full modulus uses the positive fixed-point interpretation |
| RT-R13 | four-quantum legal carry closure and envelope | maximum-walk legal blocks; basin corollary imports verification below $2^{71}$ |
| RT-R14 | early divergence; under full gluing, a deterministic finite constant-seam map | bounded-height legal reduced blocks satisfying the constant-seam equations; the finite-map clause additionally uses the bounded fully glued positive lift state |
| RT-R14a | cyclewise lift constancy and reduction to finitely many fixed-lift maps | the narrower RT-R14 fully glued positive state space |
| RT-R15 | exact positive top-layer peel identity | positive dense repayment; positivity-preserving absorption remains conjectural |
| RT-R16 | reduced mechanical ceiling and fixed-lift smoothing consequences | fully glued positive states; one exclusion clause imports IA-R7.3 and the verified basin |

The RT-R14a reduction locates a particularly concrete residual problem. On a directed cycle the lift is constant, so each surviving state lies in one of finitely many fixed-lift maps. A fixed point represents a constant-block proper power. The unresolved part is the exclusion of directed cycles of length at least two in those maps. This reduction is exact, but it does not itself show that such cycles cannot occur.

### The V2 and RT frontiers described here

The coprime V2 branch and the all-row RT branch stop for different reasons.

In the coprime branch, the legal boundary polynomial has an integral quotient with full support, and gap packing imposes strong finite and asymptotic conditions. The remaining high-complexity bridge range is nevertheless broad. The existing inequalities do not exclude every legal bridge in that range.

In the RT branch, the all-row algebra is exact, the two signed boundaries are jointly complete, and later results impose legal finite-state, seam, work, and smoothing constraints. What is missing is a universal rigidity theorem that couples those signed boundaries to the reconstructed legal positive source. Split exactness and primewise completeness cannot supply positivity: both boundary operators take differences and therefore create signs.

The principal open tasks within these two branches are consequently:

- exclude the remaining general coprime bridge families, or find a stronger invariant that controls the permitted high-$K$ range;
- retain legality, positivity, reconstruction, and packing strength simultaneously in the noncoprime boundary theory;
- exclude nontrivial directed cycles in the finite fixed-lift maps;
- prove a positivity-preserving absorption step for the RT-R15 peel, or replace that induction route.

None of the results in this explainer proves Collatz cycle nonexistence.

![Result-and-scope map grouping the established RE, V2, and RT results and the remaining open boundaries.](figures/fig12_proof_roadmap.png)

*Figure 14. Current result-and-scope map. The boxes group results by proved scope; their adjacency records the organization of the program, not an implication graph. Dashed boxes mark boundaries that remain open.*

### Notation by layer

The following groups are more useful than one alphabetical list. Each layer links back to the section where its objects are first explained in full.

| Layer | Symbols |
|---|---|
| [Row and word](#section-1) | $(n,u)$: row length and odd-step count; $z=n-u$: zero-step count; $D=2^n-3^u$; $w$: rooted binary word; $\rho(w)$: translation numerator |
| [Physical obstruction](#section-2) | $A_w$: cyclic branch operator; $\mathfrak o(w)=[\mathbf w]$; $\kappa$: physical carry; $\operatorname{coker}A_w$ |
| [Monodromy](#section-3) | $M_w$: triangular affine monodromy with off-diagonal entry $\rho(w)$; an integral invariant complement exists exactly when $D\mid\rho(w)$ |
| [Coprime Knight coordinate](#section-4) | $\gamma$ in RE and $\xi$ in V2: the scalar Knight unit; $\mathscr K_{n,u}=\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)\cong\mathbb Z/D\mathbb Z$; $\mathcal P_L$: Laurent section |
| [Bridge gauge](#section-5) | $L=(L_t)_{t=0}^{u}$ with terminal anchors $L_0=L_u=0$; $a_t$: mechanical increments; $\boldsymbol\gamma=(\gamma_t)$: actual zero-gap vector; $\mathfrak h_t=r_t+uL_t$: lifted determinant height; $F(L)$: bridge numerator; $M_{u,z}=F(\mathbf0)$: mechanical numerator |
| [Coprime profile and boundary](#section-7) | $r_t=tz\bmod u$; $\pi$: inverse residue permutation; $H_r=L_{\pi(r)}$; $M=\max H_r$; $d_r=2^{M-H_r}$; $K$: number of linear plateaux; $\mathcal V_L(X)$: positive profile; $Q_L^\partial(X)$: signed boundary |
| [Integral factorization](#section-8) | $\mathcal A=\mathbb Z[X]/(X^u-2)$; $\mathfrak r_{n,u}=2X^z-3$; $W(X)$: explicit cofactor with $\mathfrak r_{n,u}W=D$; $B_{Q_L^\partial}$: signed boundary quotient used in packing; $B_{\mathcal V_L}$: positive profile quotient used in orbit recovery |
| [Scalar row size and packing](#section-9) | $\delta=D/2^n$; $m_i$: occupied-to-occupied spacings; $\lVert B\rVert_p$: coefficient norms |
| [Reduced row and sheets](#section-11) | $d=\gcd(n,u)$; $(n_0,u_0,z_0)=(n,u,z)/d$; $\mathsf U=2^{n_0}$; $\mathsf V=3^{u_0}$; $D_0=\mathsf U-\mathsf V$; $S_d=D/D_0$ |
| [Twisted-sheet ring](#section-11) | $\mathscr K_d$; $S$: formal sheet variable; $Y$: reduced-position variable; $c u_0+k z_0=1$; $S^\sigma Y^r$: integral sheet/residue basis; $h=2S^cY^{z_0}-3$; evaluation sends $S\mapsto\sigma_D=\mathsf V\mathsf U^{-1}$ and $Y\mapsto\gamma=2^{c-k}3^k\pmod D$ |
| [Green factorization](#section-12) | $W_{\mathrm{in}},W_{\mathrm{out}}$; $W=W_{\mathrm{in}}W_{\mathrm{out}}$; $hW=D$ |
| [Two-boundary complex](#section-13) | $Q_Y=(Y-1)V$; $Q_S=(S-1)V$; $\delta_{\mathrm{curl}}(P,Q)=(S-1)P-(Y-1)Q$ |

Several collisions deserve explicit attention. The scalar Knight unit $\gamma$ is not the zero-gap vector $\boldsymbol\gamma$. The formal sheet variable $S$ is not the integer cofactor $S_d$. The ring element $V$ in $hU=V$ is not the reduced-row scalar $\mathsf V=3^{u_0}$. Part I's Laurent $Y$, Part II's polynomial $X$, and Part III's reduced-position $Y$ belong to different ambient rings; §13 identifies $X$ with the Part III $Y$ only after the coprime specialization $d=1$. Part II's cofactor $W(X)$ is likewise distinct from the total RT Green cofactor $W=W_{\mathrm{in}}W_{\mathrm{out}}$.

Rooting conventions also carry mathematical information. A rooted word fixes a starting position; its cyclic rotations form a necklace. Scalar coordinates may change by a unit under rotation even though vanishing does not. The canonical odd-step root is used when an exact representative, rather than only its unrooted obstruction, is compared across RE coordinates.

### Reading paths

For the class-level obstruction, read §§1–2 and §6, using §§3–5 for the individual coordinates. For the coprime exclusion mechanism, read §§1, 5, and 7–10. For the noncoprime transfer framework, read §§2 and 11–13 before this status section. Section 1 supplies the compact handoff needed here; V1 contains the full original derivations and historical constructions.

---

## Related documents

- [V1 explainer](../integer-admissibility-explainer.md) — parity-word formalism, the AB mechanical construction, triangular address, and shadow decomposition.
- [Resonant Extension results](../../research/integer-admissibility/shared-research/resonant-extension/results/resonant-extension-results.md)
- [V2 manuscript](../../research/integer-admissibility/archive/manuscripts/manuscript-v2/manuscript-draft.md)
- [Resonant Transfer results](../../research/integer-admissibility/shared-research/resonant-transfer/results/resonant-transfer-results.md)
- [Canonical IA results](../../research/integer-admissibility/results/ia-canonical-results.md) — the frozen nine-family consolidation; it predates RE-R4a and RT-R14a, so the named source files and theorem index remain authoritative for later results.
- [Theory result index](../../research/theory-result-index.md) — stable labels, proof status, and source locations.
- [Canonical symbol registry](../../research/integer-admissibility/reference/ia-canonical-symbol-glossary.md)
- [Current integer-admissibility directions](../../research/integer-admissibility/directions/ia-directions-05.md) — current strategy, not a theorem source.
- [Archived compact draft](archive/ia-v2-explainer-compact-2026-07-30.md)
