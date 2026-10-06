# Mathematical Concept Map For Integer Admissibility

Status: working author-orientation draft

Date: 2026-07-20

This document is a study and defense map for the integer-admissibility program, organized around the proof spine selected for the private-circulation manuscript *Boundary And Repayment Structure In Integer Admissibility*. It is not manuscript theorem prose and does not enlarge either the manuscript's claim set or the broader IA theorem state. Its purpose is to show how the standard mathematical background, project-specific coordinates, and selected theorem chain fit together while identifying the wider program boundary.

## 1. The Core Proved Spine In One Sentence

The manuscript proves that, on a coprime positive-denominator row in the strip $0<z<u$, a legal bridge has a canonical lossless boundary polynomial, and that integer admissibility promotes this boundary congruence to an integral repayment witness whose full support forces quantitative plateau complexity.

The selected implication chain is

```math
\begin{aligned}
\text{parity word}
&\longrightarrow \text{legal bridge}\\
&\longrightarrow \text{resonant representatives}\\
&\longrightarrow \text{canonical boundary}\\
&\longrightarrow \text{integral repayment}\\
&\longrightarrow \text{plateau complexity}.
\end{aligned}
```

This chain does not exclude every admissible bridge and does not prove the Collatz conjecture.

## 2. One-Page Dependency Map

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#171717", "primaryColor": "#303030", "primaryTextColor": "#ffffff", "primaryBorderColor": "#f2f2f2", "secondaryColor": "#3a3a3a", "secondaryTextColor": "#ffffff", "secondaryBorderColor": "#f2f2f2", "tertiaryColor": "#454545", "tertiaryTextColor": "#ffffff", "tertiaryBorderColor": "#f2f2f2", "lineColor": "#f2f2f2", "arrowheadColor": "#f2f2f2", "textColor": "#ffffff", "edgeLabelBackground": "#171717", "clusterBkg": "#242424", "clusterBorder": "#e6e6e6", "titleColor": "#ffffff"}, "themeCSS": ".flowchart-link{stroke:#f2f2f2!important;stroke-width:2px!important}.marker{fill:#f2f2f2!important;stroke:#f2f2f2!important}", "flowchart": {"curve": "linear"}}}%%
flowchart TD
    A[Shortcut Collatz branches] --> B[Rooted parity word]
    B --> C[Affine numerator and rational cycle]
    B --> D[Physical cyclic operator]
    B --> E[Odd-step zero-gap word]

    C --> F[Integer admissibility: D divides rho]
    D --> G[Cyclic cokernel obstruction]
    G --> H[Carry class]
    G --> I[Integral triangular splitting]
    G --> J[Odd-phase operator]

    E --> K[Centered gap walk and mechanical baseline]
    K --> L[Legal bridge L]
    J --> M[Weighted bridge gauge]
    L --> M
    M --> N[Weighted source class]
    L --> O[Lifted-height Laurent character]

    F --> P[One resonant obstruction class]
    G --> P
    H --> P
    I --> P
    N --> P
    O --> P

    L --> Q[Knight ordering]
    Q --> R[Height profile and dyadic profile]
    R --> S[Canonical boundary polynomial]
    R --> T[Nested height layers]
    T --> U[Coarea and Green pairing]

    S --> V[Boundary congruence]
    S --> W[Positive dense representative]
    P --> V
    V --> X[Integral repayment quotient]
    W --> X

    X --> Y[Positive odd-orbit recovery]
    X --> Z[Full-support boundary repayment]
    Z --> AA[Zero-block divisibility]
    AA --> AB[All-gap packing]
    AB --> AC[Plateau-rank lower bounds]

    R --> AD[Low-height coefficient alphabet]
    Z --> AE[Sign-change localization]
    AD --> AF[Positive repayment for height at most two]
    AE --> AF
    AF --> AG[Strict octave ordering]

    classDef default fill:#303030,stroke:#f2f2f2,color:#ffffff,stroke-width:2px;
    classDef milestone fill:#505050,stroke:#ffffff,color:#ffffff,stroke-width:3px;
    class P,S,X,AC,AG milestone;
    linkStyle default stroke:#f2f2f2,stroke-width:2px;
```

The top half identifies one abstract integrality obstruction. The bottom half deliberately retains special representatives after that obstruction vanishes, because boundary support, positivity, sign, valuation, and least-period information are not visible in the abstract cyclic cokernel.

## 3. Global Scope And Hypothesis Ladder

The main manuscript domain is

```math
\gcd(n,u)=1,
\qquad
z=n-u,
\qquad
0<z<u,
\qquad
D=2^n-3^u>0.
```

Each assumption has a distinct role.

| Hypothesis | Main use |
|---|---|
| $D>0$ | Makes the rational cyclic coordinates positive and places the row on the contracting side $3^u/2^n<1$. |
| $0<z<u$ | Makes the mechanical increments binary, $a_t\in\{0,1\}$, and gives the legal-bridge rise rule used throughout the layer geometry. |
| $\gcd(n,u)=1$ | Equivalently $\gcd(u,z)=1$; makes $t\mapsto tz\bmod u$ a permutation and produces the Bézout/Knight unit. |
| Legal bridge | Supplies a valid nonnegative zero-gap word and therefore an actual rooted parity word. Legality alone does not imply integrality. |
| Integer admissibility | Makes the obstruction class vanish and produces the integral repayment quotient and positive integral orbit. |
| Least-period admissibility | Prevents repeated odd orbit coordinates; this is what forces the boundary repayment quotient to have full support. |
| Nonzero bridge | Excludes the mechanical equality case when counting positive layers and plateaux. |
| $M(L)\le2$ | Used only in the final low-height sign/positivity argument. |

A defense of any theorem should begin by stating which row hypotheses are active, then separately state whether the bridge is merely legal, integer admissible, or least-period admissible.

## 4. Foundational Mathematics To Refresh

### 4.1 Discrete Dynamics And Affine Composition

Core concepts:

- iteration of a piecewise-affine map;
- encoding an orbit segment by a binary branch word;
- composition of affine maps;
- fixed points of an affine map;
- cyclic rotation of a word and the distinction between period and least period.

The shortcut branches are

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2}.
```

For a rooted word $w$ of length $n$ and weight $u$,

```math
2^nT_w(x)=3^ux+\rho(w),
\qquad
x_0(w)=\frac{\rho(w)}{D}.
```

The manuscript rederives the affine numerator identity. Lagarias supplies the external theorem that the rational fixed point realizes the prescribed parity vector rather than being an extraneous algebraic solution.

### 4.2 Words, Necklaces, Gap Encodings, And Mechanical Words

Core concepts:

- rooted word versus cyclic necklace;
- physical phase index $j$ versus odd-step index $t$;
- zero-gap word $\boldsymbol\gamma$;
- prefix count $P(t)$ and odd position $j_t=t+P(t)$;
- centered cumulative walk;
- lower-mechanical or Christoffel staircase;
- cyclic rooting at a maximum of the centered walk.

The gap encoding is lossless because $\gamma_t$ counts the zeros following every individual one; a zero gap records consecutive ones. The mechanical prefix is $\lfloor tz/u\rfloor$, and the legal bridge is its deficit above the actual prefix:

```math
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P(t).
```

The separate explainer [`ia-gap-explainer.md`](./ia-gap-explainer.md) gives the full elementary construction.

### 4.3 Elementary Number Theory

Core concepts:

- greatest common divisors and Bézout identities;
- invertible residue classes modulo $D$;
- modular exponentiation;
- the equivalence $\gcd(n,u)=1\Longleftrightarrow\gcd(u,z)=1$;
- permutations induced by multiplication by a unit modulo $u$;
- $p$-adic valuation and lifting-the-exponent formulas;
- polynomial content, support, and primitive content.

The Bézout identity

```math
s_{\mathrm K}u-k_{\mathrm K}n=1
```

produces the Knight unit

```math
\gamma=2^{s_{\mathrm K}}3^{-k_{\mathrm K}}\pmod D,
\qquad
\gamma^u=2,
\qquad
\gamma^n=3
\pmod D.
```

This turns every mixed $2$--$3$ monomial into a power of one modular unit. The separate explainer [`ia-knight-unit-explainer.md`](./ia-knight-unit-explainer.md) develops this construction from first principles.

### 4.4 Integer Linear Algebra

Core concepts:

- free abelian groups as integer lattices;
- integer matrices as homomorphisms $\mathbb Z^m\to\mathbb Z^n$;
- image, kernel, quotient group, and cokernel;
- unimodular matrices and integral changes of basis;
- Smith normal form and invariant factors;
- determinant divisors and gcds of minors;
- the difference between an isomorphism of rational vector spaces and an isomorphism of integer lattices.

For the cyclic branch operator

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j,
```

the manuscript proves

```math
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,D),
\qquad
\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z.
```

This is the algebraic reason there is one complete cyclic integrality obstruction rather than several independent lattice obstructions.

### 4.5 Quotient Groups, Cokernel Characters, And Exact Sequences

Core concepts:

- an inhomogeneous equation $Ax=b$ has an integral solution exactly when $[b]=0$ in $\operatorname{coker}A$;
- a homomorphism that kills $\operatorname{im}A$ descends to the cokernel;
- a surjection between finite groups of the same order is an isomorphism;
- comparison of lattices through a short exact sequence;
- the snake lemma in the specific finite-kernel/cokernel comparison used by the weighted bridge lattice.

The physical character

```math
\lambda_w(b)
=
\sum_{j=0}^{n-1}2^j3^{\sum_{m=j+1}^{n-1}w_m}b_j
```

identifies $\operatorname{coker}A_w$ with $\mathbb Z/D\mathbb Z$ and sends the physical source $\mathbf w$ to $\rho(w)$.

### 4.6 Modules, Triangular Extensions, And Integral Splitting

Core concepts:

- a rank-one $\mathbb Z[T]$-module on which $T$ acts by a fixed integer;
- upper-triangular matrices as extensions of one module by another;
- splitting of a filtered extension;
- conjugation by an integral unipotent matrix;
- the group $\operatorname{Ext}^1_{\mathbb Z[T]}$ as a classifier of extension classes.

The monodromy matrix is

```math
M_w=
\begin{pmatrix}
3^u&\rho(w)\\
0&2^n
\end{pmatrix}.
```

Conjugation by $U_x=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$ removes the upper-right entry exactly when $Dx=\rho(w)$. The key point is integral splitting. Rational diagonalization is weaker and does not imply integer admissibility.

### 4.7 Quotient Rings And Multiplication Operators

Core concepts:

- polynomial quotient rings;
- unique degree-$<u$ representatives modulo a monic polynomial;
- multiplication by a fixed polynomial as an integer linear operator;
- cokernel and Smith form of that multiplication operator;
- units and inverses inside a quotient ring;
- Laurent-polynomial evaluation at an invertible residue.

The repayment ring is

```math
\mathcal A=\mathbb Z[X]/(X^u-2),
\qquad
h=2X^z-3.
```

The congruence $Q(\gamma)=0\pmod D$ is equivalent to $Q$ belonging to the image of multiplication by $h$, and the special Smith form makes the preimage a unique integral polynomial $B_Q$ of degree less than $u$.

### 4.8 Discrete Differential Operators And Inversion

Core concepts:

- finite differences;
- telescoping sums;
- partial-sum inversion;
- cyclic versus linear boundary terms;
- twisted closing coefficients caused by $X^u=2$ rather than $X^u=1$.

The boundary map is

```math
\partial_uv(X)
=(2v_0-v_{u-1})
+\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}.
```

Its inverse is given by evaluating $Q(1)$ and taking partial coefficient sums. This is the elementary algebra behind the claim that the boundary polynomial is lossless.

### 4.9 Positive Recurrences And Green Operators

Core concepts:

- cyclic first-order linear recurrences;
- monodromy less than one;
- existence and uniqueness of a cyclic solution;
- a positive inverse for a contracting recurrence;
- geometric-series Green kernels;
- source-response interpretation.

The mechanical operator is

```math
(\mathcal G_ay)_t=2^{a_t+1}y_{t+1}-3y_t.
```

Because its cyclic multiplier is $3^u/2^n<1$, it has a unique positive inverse on nonnegative sources. This makes the source $\mathbf1-2^{-L}$ into an exact positive Green response.

### 4.10 Coarea, Summation By Parts, Norms, And Convexity

Core concepts:

- decomposition of an integer height into superlevel indicators;
- discrete coarea: total variation equals the sum of layer perimeters;
- summation by parts;
- $\ell^p$ norms of coefficient vectors;
- convexity of $x\mapsto3^{px}$;
- Jensen's inequality;
- exact finite inequalities versus asymptotic consequences.

The same nested layers control both the sparse boundary and the Green loss. Later, convexity converts the individual source-free gap lengths into a lower bound depending only on their number $K$ and total length $u$.

## 5. Project-Specific Object Dictionary

### 5.1 Row Data

```math
(n,u),
\qquad
z=n-u,
\qquad
D=2^n-3^u.
```

The row fixes word length, one-count, zero-count, and the unique rational-cycle denominator.

### 5.2 Rooted Word, Necklace, And Translation Numerator

- $w$: a binary parity word with a chosen starting phase.
- $[w]$: its cyclic rotation class.
- $\rho(w)$: the additive numerator in the affine composition.
- $F(L)=\rho(w(L))$: the same numerator after the word is reconstructed from a bridge.

### 5.3 Physical Cyclic Operator And Source

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j,
\qquad
\mathbf w=(w_j)_j.
```

The equation $A_wX=\mathbf w$ is exactly the cyclic orbit recurrence. The class $[\mathbf w]$ in the cokernel is the physical obstruction.

### 5.4 Canonical Carry

The least parity-cylinder representatives $R_j$ obey

```math
R_{j+1}=T_{w_j}(R_j)+2^{n-1}\kappa_j.
```

The carry vector is a distinguished $2$-adic representative. Its cokernel class is equivalent to the physical obstruction, but its bounded local values contain information not visible in the abstract class.

### 5.5 Odd-Phase Zero-Gap Word

```math
\gamma_t=j_{t+1}-j_t-1.
```

This bold vector $\boldsymbol\gamma$ is distinct from the scalar Knight unit $\gamma$. Eliminating the physical zero phases gives the odd-phase operator

```math
(\mathcal B_{\boldsymbol\gamma}x)_t
=2^{\gamma_t+1}x_{t+1}-3x_t.
```

### 5.6 Mechanical Increments, Residues, And Legal Bridge

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
r_t=tz\bmod u.
```

The bridge $L$ is legal when

```math
L_0=L_u=0,
\qquad
L_t\ge0,
\qquad
L_{t+1}\le L_t+a_t.
```

It reconstructs the word through

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
j_t=\left\lfloor\frac{tn}{u}\right\rfloor-L_t.
```

### 5.7 Weighted Bridge Gauge

```math
D_L=\operatorname{diag}(2^{L_0},\ldots,2^{L_{u-1}}),
\qquad
\Lambda_L=D_L^{-1}\mathbb Z^u.
```

The exact conjugacy is

```math
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a.
```

The diagonal matrix is an isomorphism from the weighted lattice $\Lambda_L$ to $\mathbb Z^u$ but is generally not unimodular as an endomorphism of the standard lattice. This distinction is essential.

### 5.8 Lifted Height And Laurent Character

```math
\mathfrak h_t=nt-uj_t=r_t+uL_t,
\qquad
\mathcal P_L(Y)=\sum_tY^{-\mathfrak h_t}.
```

The lifted height combines physical position and bridge height. Evaluation at the Knight unit converts the rooted numerator into a one-variable Laurent character:

```math
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D.
```

### 5.9 Knight Order, Height, Rank, And Dyadic Profile

Let $\pi$ invert $t\mapsto r_t$. Then

```math
H_r^{\mathrm K}(L)=L_{\pi(r)},
\qquad
M(L)=\max_rH_r^{\mathrm K}(L),
```

and $K(L)$ is the number of maximal linear constant-height intervals of $H^{\mathrm K}$. The dyadic profile is

```math
d_r=2^{M-H_r^{\mathrm K}}.
```

Knight order is arithmetic order, not temporal order. Much of the proof works by comparing structures that are simple in one order but not the other.

### 5.10 Canonical Boundary Polynomial

```math
Q_L^\partial=\partial_u\mathbf d.
```

This polynomial records only the changes of the dyadic profile. It is sparse exactly when the Knight-ordered height has few plateaux. Its inverse recovers every $d_r$, hence every height and the full legal bridge.

### 5.11 Nested Height Layers

```math
E_t^{(h)}=\mathbf1_{\{L_t\ge h\}},
\qquad
J_h=\{r:H_r^{\mathrm K}\ge h\}.
```

The bridge decomposes into strictly nested binary layers. Each temporal layer remains legal; each Knight support decomposes into linear intervals whose endpoints generate the boundary polynomial.

### 5.12 Mechanical Weights And Rooted Green Loss

```math
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_t\omega_t(1-2^{-L_t}).
```

The same layers that form the boundary also form the Green source, giving an exact pairing between boundary coefficients and weighted loss.

### 5.13 Positive Dense Representative

```math
\mathcal V_L(X)
=\sum_{r=0}^{u-1}d_rX^{u-1-r}.
```

It satisfies

```math
Q_L^\partial
=(X-1)\mathcal V_L-2^M(X^u-2).
```

The boundary is sparse; $\mathcal V_L$ is dense and positive. They represent the same Knight vanishing condition because $X-1$ is a unit in the relevant quotient.

### 5.14 Integral Repayment Quotient

For a degree-$<u$ polynomial $Q$ satisfying the Knight congruence, $B_Q$ is the unique integral polynomial satisfying

```math
Q=(2X^z-3)B_Q
\quad\text{in }\mathbb Z[X]/(X^u-2).
```

The word “repayment” refers to the way the quotient propagates an impulse through the $2$--$3$ recurrence until the modular debt is balanced around the cycle.

### 5.15 Boundary And Repayment Coefficients

After reindexing by Knight order, write the boundary coefficients as $q_t$ and the repayment coefficients as $\beta_t$. They obey

```math
q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.
```

On a source-free block, $q=0$, so the recurrence becomes a pure divisibility transport. This is the entrance to gap packing.

### 5.16 Scaled Odd Orbit And Octave Order

For the recovered positive odd orbit $(x_t)$, define

```math
U_r=2^{M-H_r^{\mathrm K}}x_{\pi(r)}.
```

When $M\le2$, repayment positivity is equivalent to

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
```

This is a structural consequence for a least-period admissible low-height bridge, not a contradiction by itself.

## 6. The Proof Chain By Theorem

### 6.1 Entrance: Parity Words And Legal Bridges

Question answered: how is an arbitrary maximum-rooted parity word represented as a constrained nonnegative path?

Main reductions:

```math
P(t)=\sum_{i<t}\gamma_i,
\qquad
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P(t),
```

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
j_t=\left\lfloor\frac{tn}{u}\right\rfloor-L_t.
```

Information preserved: the complete rooted zero-gap word and therefore the complete rooted parity word.

### 6.2 Framework Theorem F0: Resonant Extension Realizations

Question answered: why do physical divisibility, carry, splitting, bridge/Green, and Knight evaluation all test the same integer-admissibility obstruction?

Core steps:

1. Compute the Smith form of $A_w$.
2. Identify $[\mathbf w]\in\operatorname{coker}A_w$ with $\rho(w)\bmod D$.
3. Express the canonical carry as the same cokernel class up to the unit $-2^n$.
4. Express the triangular monodromy extension class as $\rho(w)\bmod D$.
5. Eliminate physical zero phases by unimodular integer operations.
6. Gauge the odd-phase operator onto the weighted bridge lattice.
7. Evaluate the lifted-height character at the Knight unit.

Information preserved by the abstract class: only vanishing versus nonvanishing. Information preserved by the representatives: carry size, bridge height, positivity, support, order, and polynomial structure.

### 6.3 Theorem A: Canonical Boundary Encoding

Question answered: how can a possibly dense occupation character be compressed to the exact changes of the Knight-ordered height without losing the bridge?

Core steps:

1. Reorder bridge heights by $r_t=tz\bmod u$.
2. Convert height to the integral dyadic profile $d_r=2^{M-H_r}$.
3. Apply the twisted discrete derivative $\partial_u$.
4. Invert by $Q(1)$ and partial coefficient sums.
5. Decode powers of two, height, and temporal legality.
6. Derive support, mass, valuations, and content.
7. Show that boundary evaluation is equivalent to lifted-character evaluation.

Main result: $Q_L^\partial$ is sparse precisely according to plateau count and is a lossless fixed-row encoding.

### 6.4 Theorem B: Nested Layers And Green Pairing

Question answered: how do the combinatorial boundary and Archimedean Green loss see the same bridge atoms?

Core steps:

1. Decompose $L$ into superlevel layers.
2. Prove every temporal layer is legal.
3. Prove strict nesting and $M\le K-2$.
4. Express $Q_L^\partial$ as a dyadic sum of layer boundaries.
5. Prove there is no cancellation in the coefficient $\ell^1$ ledger.
6. Express rooted loss as the same dyadic sum of weighted layer masses.
7. Pair boundary coefficients and Green loss by summation by parts.

Main result: the boundary and Green response are two exact ledgers for the same nested layer family, not independent obstructions.

### 6.5 Theorem C: Integral Repayment And Positive Representative

Question answered: what extra integral structure appears after the Knight obstruction vanishes?

Core steps:

1. Prove multiplication by $h=2X^z-3$ has cokernel $\mathbb Z/D\mathbb Z$.
2. Convert Knight vanishing into a unique integral quotient $B_Q$.
3. Write an explicit Green inverse for multiplication by $h$.
4. Apply it to the positive dense representative $\mathcal V_L$.
5. Prove coefficientwise positivity and exact $2$-adic valuations.
6. Divide out the dyadic profile to recover the positive odd orbit.
7. Use least period to prove full support of the boundary repayment.

Main result: admissibility is represented not merely by a zero class but by a unique integral response carrying positivity and orbit data.

### 6.6 Theorem D: All-Gap Packing And Plateau Complexity

Question answered: why can an admissible boundary not have too few widely separated sources?

Core steps:

1. Derive the Knight-ordered repayment recurrence.
2. On a zero block of length $\ell$, force divisibility by $3^\ell$.
3. Use full support to ensure the relevant endpoint coefficients are nonzero.
4. Sum the forced geometric profiles over all source-free gaps.
5. Use Jensen's inequality to minimize the sum when gaps are equal.
6. Compare the repayment lower bound with the explicit Green-inverse upper bound.
7. Rearrange into exact finite inequalities and then an asymptotic lower bound for $K(L)$.

Main result: least-period admissibility forces distributed Knight-order boundary complexity.

### 6.7 Theorem E: Low-Height Octave Ordering

Question answered: what additional orbit rigidity follows when the bridge height is at most two?

Core steps:

1. Show a repayment sign change requires a boundary source of magnitude at least five.
2. Show a cyclic nonzero sequence has an even number of sign changes.
3. Classify the boundary coefficient alphabet when $M\le2$.
4. Observe that only the twisted closing coefficient can be large enough to host a sign change.
5. Conclude that the repayment has one sign, then use its positive evaluation to choose the positive sign.
6. Translate coefficientwise positivity through the boundary inverse into strict octave order.

Main result: every least-period admissible bridge of height at most two has an exceptionally rigid scaled odd orbit. The manuscript does not prove that such an orbit is impossible.

## 7. Information-Preservation Map

| Passage | Lossless? | What is retained | What may be forgotten |
|---|---:|---|---|
| Rooted word $w\mapsto\rho(w)/D$ | No, as a scalar presentation | One rooted rational coordinate | Visible word geometry unless the full orbit/parity realization is retained |
| $A_wX=\mathbf w\mapsto[\mathbf w]\in\operatorname{coker}A_w$ | No | Complete integrality obstruction | Support, sign, positivity, and local phase structure |
| Physical system $\mapsto$ odd-phase system | Yes, integrally | Cokernel and source class | Eliminated physical zero-phase presentation |
| Odd-phase system $\mapsto$ weighted bridge gauge | Yes on $\Lambda_L$ | Exact integral class and bridge source | Simplicity on the standard lattice |
| Legal bridge $L\mapsto\mathcal P_L$ | Yes in the fixed row | All lifted heights | Sparsity is not apparent before differentiation |
| $L\mapsto Q_L^\partial$ | Yes | Complete dyadic height profile, legality data, plateaux, valuations | Absolute occupation is encoded indirectly through the inverse |
| $Q_L^\partial\leftrightarrow\mathcal V_L$ modulo $X^u-2$ | Yes for the congruence | Sparse boundary versus positive dense profile | Each representative hides the other's preferred geometry |
| Knight vanishing $\mapsto B_Q$ | Yes in the degree-$<u$ quotient | Unique integral witness | Only available after admissibility/vanishing |
| Repayment $\mapsto$ gap-packing inequality | No | Quantitative consequence of support gaps | Detailed coefficient arrangement |

The manuscript's central methodological point is that equivalent obstruction classes are not interchangeable as proof objects once one needs representative-level geometry.

## 8. Common Defense Questions

### Why use a bridge rather than work directly with words?

The bridge separates a fixed mechanical baseline from the word-dependent defect, gives a local legality rule, and turns the word into nested nonnegative levels suitable for Green and boundary decompositions.

### Why is coprimality essential?

It makes the residue sequence $r_t=tz\bmod u$ a permutation and produces a single Bézout unit satisfying both $\gamma^u=2$ and $\gamma^n=3$. The initial manuscript does not treat the noncoprime cyclotomic cofactor.

### Why is the boundary polynomial lossless if it is a derivative?

The closing coefficient is twisted by $X^u=2$, so the boundary map is unimodular rather than having constants in its kernel. Its inverse begins with $v_0=Q(1)$ and reconstructs all later values by partial sums.

### Why does the abstract cokernel not finish the argument?

The cokernel detects only whether the source class vanishes. It does not remember bridge height, plateau support, coefficient valuations, positivity, or least-period orbit distinctions. The later theorems depend precisely on those representative constraints.

### Why is repayment stronger than a modular congruence?

The congruence says only that a class vanishes modulo $D$. Repayment gives the unique integral preimage under multiplication by $2X^z-3$, with a coefficient recurrence, positivity for the dense representative, and full support under least period.

### Where does least period enter?

It is not needed for legal reconstruction, resonant equivalence, boundary encoding, or repayment existence. It is used to prevent equal scaled odd coordinates, which forces every boundary-repayment coefficient to be nonzero. Gap packing then uses those nonzero endpoints.

### Why do zero gaps force powers of three?

On a source-free interval the recurrence is homogeneous:

```math
3\beta_{t+1}=2^{1+a_t}\beta_t.
```

Since powers of $2$ and $3$ are coprime, iterating through $\ell$ zero sources forces a nonzero endpoint coefficient to carry a factor $3^\ell$.

### Why is low height special?

When $M\le2$, differences of the dyadic values $1,2,4$ give a very small boundary alphabet. A sign change in repayment requires a source of magnitude at least five, leaving too few possible locations for the even number of cyclic sign changes. This forces one-sign repayment and hence strict octave order.

### What is actually new inside the manuscript?

The manuscript must avoid unsupported novelty language until the attribution review is complete. Internally, it proves the selected legal-bridge, resonant-extension, boundary, repayment, packing, and low-height statements in a self-contained chain. Lagarias's rational parity-cycle realization and the attributional origin of the Knight terminology are treated separately in the attribution ledger.

### What remains open after the paper?

The selected complexity bounds do not exclude every admissible bridge. The manuscript does not close the low-height octave-ordered population, the general sign-changing population, the high-rank two-order population, or the noncoprime rows.

## 9. Suggested Refresh Order

### Pass 1: The Combinatorial Entrance

1. Rooted words, rotations, and least period.
2. Zero gaps, prefix counts, and odd positions.
3. Centered gap walk and mechanical staircase.
4. Legal bridge and reconstruction.
5. Knight residue order.

Target: reconstruct $w$, $\boldsymbol\gamma$, $P$, $L$, $j_t$, and $H^{\mathrm K}$ from one another on a small row without consulting the proof.

### Pass 2: Integer Linear Algebra

1. Cokernel as obstruction to solving $Ax=b$ over $\mathbb Z$.
2. Unimodular equivalence.
3. Smith normal form and determinant divisors.
4. The cyclic matrix $A_w$.
5. Odd-phase elimination.
6. Weighted lattice comparison.

Target: explain why all but one Smith invariant equal $1$, why the final invariant is $D$, and why rational conjugacy would be insufficient.

### Pass 3: Abstract Algebra And The Resonant Class

1. Cokernel characters.
2. Carry class.
3. Triangular filtered extension and integral splitting.
4. $\mathbb Z[T]$-module interpretation and the displayed $\operatorname{Ext}^1$ group.
5. Knight unit and Laurent evaluation.

Target: explain the commutative chain showing that every representative vanishes exactly when $D\mid\rho(w)$.

### Pass 4: Boundary Geometry

1. Knight-ordered height.
2. Dyadic profile.
3. Twisted derivative and partial-sum inverse.
4. Plateau support.
5. Coefficient valuations and content.
6. Nested layer decomposition.
7. Coarea and Green pairing.

Target: derive $Q_L^\partial$ from a small height profile and invert it exactly.

### Pass 5: Repayment And Complexity

1. Quotient ring $\mathbb Z[X]/(X^u-2)$.
2. Multiplication by $h=2X^z-3$.
3. Unique integral repayment.
4. Explicit Green inverse.
5. Positive dense representative and odd-orbit recovery.
6. Full support from least period.
7. Zero-block divisibility.
8. Jensen packing and plateau-rank bounds.
9. Low-height sign analysis and octave ordering.

Target: explain why a sparse boundary forces large repayment coefficients and how the explicit inverse simultaneously limits them.

## 10. Concepts Outside The Initial Manuscript Nucleus

The following are part of the broader IA research program but are not prerequisites for defending the initial manuscript theorem chain:

- the later unit-free row-uniform complexity theorem;
- reciprocal sliding bands and boundary-work Fourier identities;
- two-Knight-cap resultant exclusion;
- prime-local switching and off-diagonal resultant factors;
- selector-phase, wall-unification, and ABC machinery;
- Barina's verified basin and the repository's finite cycle-length exclusion;
- noncoprime cyclotomic synthesis;
- the current IA-03 low-height, sign-changing, and high-rank closure program.

These should be discussed only as context or later directions unless a separately audited result is admitted to the manuscript.

## 11. Governing Sources

The reader-facing draft and proof-development sources are:

- [`manuscript-draft.md`](../research/integer-admissibility/archive/manuscripts/manuscript/manuscript-draft.md)
- [`manuscript-outline.md`](../research/integer-admissibility/archive/manuscripts/manuscript/manuscript-outline.md)
- [`formal-derivation-context.md`](../research/integer-admissibility/archive/manuscripts/manuscript/formal-derivation-context.md)
- [`formal-derivation-f0.md`](../research/integer-admissibility/archive/manuscripts/manuscript/formal-derivation-f0.md)
- [`formal-derivation-a.md`](../research/integer-admissibility/archive/manuscripts/manuscript/formal-derivation-a.md)
- [`formal-derivation-b.md`](../research/integer-admissibility/archive/manuscripts/manuscript/formal-derivation-b.md)
- [`formal-derivation-c.md`](../research/integer-admissibility/archive/manuscripts/manuscript/formal-derivation-c.md)
- [`formal-derivation-d.md`](../research/integer-admissibility/archive/manuscripts/manuscript/formal-derivation-d.md)
- [`formal-derivation-e.md`](../research/integer-admissibility/archive/manuscripts/manuscript/formal-derivation-e.md)

The canonical result sources are:

- [`resonant-extension-results.md`](../research/integer-admissibility/shared-research/resonant-extension/results/resonant-extension-results.md)
- [`constrained-rho-families-results.md`](../research/integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md)
- [`reciprocal-band-norm-results.md`](../research/integer-admissibility/direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md)
- [`central-bridge-results.md`](../research/integer-admissibility/direct-exclusion/central-bridge/results/central-bridge-results.md)

The manuscript proof and claim boundaries are governed by its [`README.md`](../research/integer-admissibility/archive/manuscripts/manuscript/README.md), [`result-nucleus.md`](../research/integer-admissibility/archive/manuscripts/manuscript/result-nucleus.md), [`style-guide.md`](../research/integer-admissibility/archive/manuscripts/manuscript/style-guide.md), and [`attribution-ledger.md`](../research/integer-admissibility/archive/manuscripts/manuscript/attribution-ledger.md). The broader IA strategy is governed separately by the stable [`integer-admissibility-directions.md`](../research/integer-admissibility/directions/integer-admissibility-directions.md) pointer.
