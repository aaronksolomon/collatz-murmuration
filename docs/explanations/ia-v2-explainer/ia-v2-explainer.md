# Integer Admissibility: A Second Look

**Resonant Extension, Polynomial Obstructions, and Transverse Connections**

**Author:** Aaron Kyle Solomon

---

> **How to read this document.** This is a sequel to the V1 explainer
> *Collatz Cycle Obstructions via Integer Admissibility*. That document built up
> the AB mechanical framework and several serial obstructions; this one starts
> where V1 ends, unifies those obstructions into a single algebraic object,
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

The ABC → RE handoff (July 2026) identified that the serial structure is not
fragmentation. Every obstruction in V1 is a **coordinate realization** of a single
rank-one resonant extension class.

The precise statement is RE-R6: the cokernel class of $A_w$, the monodromy extension
class, the odd-phase class, the bridge gauge class, the Laurent section, and the carry
class are all coordinates of one object $\mathfrak{o}(w)$. They vanish simultaneously,
under exactly one condition:

$$\mathfrak{o}(w) = 0 \iff D \mid \rho(w).$$

Treating them as independent barriers was unnecessary — and misleading.

### Three-part roadmap

This document develops three bodies of machinery, each attacking the cycle problem
from the unified obstruction class.

**Part I — Resonant Extension (§§2–6).** Define the obstruction class precisely
via five equivalent realizations (cokernel, monodromy, Knight ring, bridge gauge,
Laurent). The workhorse example is row $(5,3)$ for the matrix picture and row $(8,5,3)$
for the Knight ring.

**Part II — Polynomial Realization (§§7–10).** Pick one realization — the bridge
gauge / Laurent section — and work out its polynomial form. The boundary polynomial
$Q_L^\partial$ and the repayment equation $\mathfrak{r}_{n,u} B = Q_L^\partial$ turn
the admissibility criterion into a concrete polynomial identity. This is the content
of the V2 manuscript. Worked example: the bridge $L=(0,0,1,0,1)$ on row $(8,5,3)$
(manuscript Example 3.6) threads through Part II.

**Part III — Resonant Transfer (§§11–13).** Extend the machinery to all rows by
replacing the single Knight ring $\mathscr{K}_{n,u}$ with a twisted-sheet ring
$\mathscr{K}_d$. Worked example: row $(6,2)$ with $d=2$, $D=55=5 \cdot 11$.

![Arc overview: V1 serial obstructions unify into RE obstruction class, which branches into polynomial realization and multi-sheet extension.](figures/fig01_arc_overview.png)

*Figure 1. Arc overview. Left: V1 serial barriers (each a separate-looking mechanism).
Center: Resonant Extension unification into the single class $\mathfrak{o}(w)$ and its
five coordinate realizations. Right: two paths forward — the polynomial boundary
realization (Part II) and the multi-sheet twisted ring (Part III).*

---

## Part I — Resonant Extension: The Unified Obstruction

<a id="section-2"></a>

## §2. The cyclic operator and obstruction class

> **Status: Proved.** RE-R1. The cokernel isomorphism is a consequence of ML-R4
> (cyclic Smith theorem). The carry class identity is an algebraic identity.

### Primer: Smith Normal Form and the cokernel

Every integer matrix $A$ can be put into **Smith Normal Form (SNF)**: a diagonal matrix $\mathrm{diag}(d_1,\ldots,d_n)$ reached by integer row and column operations (swapping, adding integer multiples). These operations preserve the structure of $\mathbb{Z}^n/\mathrm{im}(A)$.

The diagonal entries are called **invariant factors**. For $A_w$, Smith theory gives $\mathrm{diag}(1,1,\ldots,1,D)$ — the first $n-1$ entries are $1$ (trivially zero quotient) and the last entry is $D = 2^n-3^u$.

The **cokernel** is $\mathrm{coker}\,A = \mathbb{Z}^n/\mathrm{im}(A)$: the set of cosets $[\mathbf{v}] = \mathbf{v} + \mathrm{im}(A)$. Two vectors land in the same coset iff their difference $\mathbf{v}-\mathbf{v}' = A\mathbf{x}$ has an integer solution. Since the only nontrivial invariant factor is $D$, there are exactly $D$ cosets:

$$\mathrm{coker}\,A_w \cong \mathbb{Z}/D\mathbb{Z}.$$

The **zero class** is $\mathbf{v} \in \mathrm{im}(A)$, i.e., $A\mathbf{x}=\mathbf{v}$ is solvable over $\mathbb{Z}$. A vector $\mathbf{v}$ has class $[k] \in \mathbb{Z}/D\mathbb{Z}$ iff $k \equiv \rho(\mathbf{v}) \pmod D$ for a suitable representative $\rho$.

*Micro-example.* Take the $2\times2$ matrix $\left(\begin{smallmatrix}-3&2\\2&-1\end{smallmatrix}\right)$ with $\det=3-4=-1$. SNF is $\mathrm{diag}(1,1)$, cokernel trivial. Change one entry to $\left(\begin{smallmatrix}-3&2\\2&-3\end{smallmatrix}\right)$: $\det=9-4=5$, SNF is $\mathrm{diag}(1,5)$, cokernel $\cong\mathbb{Z}/5\mathbb{Z}$. The $5$ is the whole story.

![SNF reduction steps: A_w matrix for (5,3) on the left, SNF = diag(1,1,1,1,5) on the right.](figures/fig_snf_steps.png)

*Primer figure: SNF for $A_w$ on row $(5,3)$. The last diagonal entry $5 = D = 2^5-3^3$ is the only nontrivial invariant factor; the cokernel has exactly $5$ cosets.*

### The operator

The **cyclic branch operator** $A_w$ acts on $\mathbb{Z}^n$ by

$$(A_w v)_j = 2v_{j+1} - 3^{w_j}v_j, \quad j \bmod n.$$

Think of it as an $n \times n$ matrix: along the diagonal, $-3$ at odd positions
($w_j=1$) and $-1$ at even positions ($w_j=0$); above the diagonal, $+2$ at each step
(with wraparound). This operator encodes the Collatz step structure for the word $w$.

### The Smith normal form and cokernel

**Theorem (ML-R4).** For any parity word $w$ with $n$ steps and $u$ odd steps,

$$\mathrm{SNF}(A_w) = \mathrm{diag}(1,1,\ldots,1,D), \quad D = 2^n - 3^u.$$

The cokernel is therefore

$$\mathrm{coker}\, A_w = \mathbb{Z}^n / \mathrm{im}(A_w) \cong \mathbb{Z}/D\mathbb{Z}.$$

This is the same $D$ that appears in the cycle equation — not a coincidence. The
determinant of $A_w$ is $\pm D$, and the Smith form says the entire cokernel is
captured by this single invariant.

### The obstruction class

Define the **obstruction class**:

$$\mathfrak{o}(w) = [\mathbf{w}] \in \mathrm{coker}\, A_w,$$

where $\mathbf{w} = (w_0,\ldots,w_{n-1})^T$ is the word vector. This class vanishes
iff $\mathbf{w} \in \mathrm{im}(A_w)$, i.e., iff there exists $v \in \mathbb{Z}^n$
with $A_w v = \mathbf{w}$.

**Claim:** $\mathfrak{o}(w) = 0 \iff D \mid \rho(w)$, where $\rho(w)$ is the
translation numerator of the cycle equation. In other words, $w$ is **integer
admissible** exactly when $\mathfrak{o}(w)$ vanishes.

The carry class gives a companion picture. If $R = (R_j)_j$ is the vector of
canonical least parity-cylinder residues, define the carry representative $\kappa$
by the cylinder recurrence

$$R_{j+1} = T_{w_j}(R_j) + \kappa_j 2^{n-1}.$$

Then $A_w R = \mathbf{w} + 2^n \kappa$, and the **carry class**

$$\mathfrak{c}(w) = [\kappa] \in \mathrm{coker}\, A_w$$

satisfies $\mathfrak{o}(w) = -2^n \mathfrak{c}(w)$. Since $D$ is odd and $2^n$ is a
unit in $\mathbb{Z}/D\mathbb{Z}$, the two classes vanish simultaneously.

### Worked example: row $(5,3)$

For row $(n,u)=(5,3)$, $z=2$, $D=2^5-3^3=5$. The mechanical word (Beatty sequence)
is $w=(1,1,0,1,0)$. Writing $A_w$ explicitly:

$$A_w = \begin{pmatrix} -3&0&0&0&2\\ 2&-3&0&0&0\\ 0&2&-1&0&0\\ 0&0&2&-3&0\\ 0&0&0&2&-1 \end{pmatrix}.$$

Each row encodes one step: diagonal entry $-3$ (odd) or $-1$ (even), off-diagonal $+2$
pointing to the next position. The source vector is $\mathbf{w}=(1,1,0,1,0)^T$.

$\det A_w = -(2^5-3^3) = -5 = -D$. The Smith normal form is $\mathrm{diag}(1,1,1,1,5)$.

The translation numerator is $\rho(w) = 23$, and $23 \bmod 5 = 3 \neq 0$, confirming
that $\mathfrak{o}(w) = [3] \neq 0 \in \mathbb{Z}/5\mathbb{Z}$. The mechanical orbit
is not a cycle.

![The 5x5 matrix A_w for row (5,3) with colored entries and the cokernel conclusion.](figures/fig02_cokernel_matrix.png)

*Figure 2. The cyclic branch operator $A_w$ for row $(5,3)$, mechanical word $(1,1,0,1,0)$.
Diagonal entries: $-3$ (odd steps, red), $-1$ (even steps, teal). Off-diagonal $+2$
(green). Source vector $\mathbf{w}$ at right. Bottom annotation: $\mathrm{coker}\,A_w \cong \mathbb{Z}/5\mathbb{Z}$,
class $\mathfrak{o}(w) = [23 \bmod 5] = [3]$.*

---

<a id="section-3"></a>

## §3. Monodromy splitting

> **Status: Proved.** RE-R2. The monodromy matrix identity and the Ext class
> identification are algebraic. The equivalence with integer admissibility is proved.

### Primer: Short exact sequences and what splitting means

A **short exact sequence** of abelian groups $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ says: $f$ is injective, $g$ is surjective, and $\ker g = \mathrm{im}\,f$ — the image of the left map is exactly the kernel of the right. The middle group $B$ "extends" $A$ by $C$.

The simplest example: $0 \to \mathbb{Z} \xrightarrow{\times 2} \mathbb{Z} \to \mathbb{Z}/2\mathbb{Z} \to 0$. Here $B = \mathbb{Z}$, $A = 2\mathbb{Z}$, $C = \mathbb{Z}/2\mathbb{Z}$.

The sequence **splits** if $B \cong A \oplus C$ as groups — the middle object is a direct product with no twist. If it does not split, the twist is measured by an element of $\mathrm{Ext}^1(C,A)$. For our $B = \mathbb{Z}^2$ acted on by $M_w$, the two "factors" are a $\mathbb{Z}_{3^u}$-eigenspace and a $\mathbb{Z}_{2^n}$-eigenspace, and $\mathrm{Ext}^1(\mathbb{Z}_{2^n}, \mathbb{Z}_{3^u}) \cong \mathbb{Z}/D\mathbb{Z}$. The twist is a single number mod $D$: it is $\rho(w) \bmod D$.

**Key point:** "splitting" means finding an integer matrix $U_x$ that conjugates $M_w$ to diagonal form. If $x = \rho(w)/D$ is an integer, the sequence splits and the cycle exists. If $x$ is not an integer, there is no integer diagonalization and no cycle for that word.

![Non-split (sheared) vs split (orthogonal) lattice picture for the monodromy extension.](figures/fig_extension_twist.png)

*Primer figure: Monodromy extension as a lattice. Non-split (left): the combined $\mathbb{Z}_{3^u}$–$\mathbb{Z}_{2^n}$ lattice is sheared by $\rho(w)/D$. Split (right): $D \mid \rho(w)$, the lattice is orthogonal, the extension is a direct product.*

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

where $\mathbb{Z}_{3^u}$ is the top eigenspace and $\mathbb{Z}_{2^n}$ the bottom.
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

### Worked example: row $(8,5,3)$

Row $(n,u)=(8,5,3)$, $z=3$, $D=2^8-3^5=256-243=13$.
The mechanical word has translation numerator $\rho = M_{5,3}$ (the minimal positive
numerator for the Beatty word). Since $D=13$ and the mechanical orbit is not a cycle,
$M_{5,3} \bmod 13 \neq 0$: the monodromy extension for the mechanical word does not split
integrally. Any admissible word on this row must have $\rho(w) \equiv 0 \pmod{13}$.

![Two-panel monodromy splitting diagram: non-split (ρ ≢ 0) vs split (D | ρ).](figures/fig03_monodromy_splitting.png)

*Figure 3. Monodromy splitting. Left: non-split extension — $M_w$ is upper triangular
with $\rho(w) \not\equiv 0 \pmod D$; no integer change of basis can diagonalize it.
Right: split extension — $D \mid \rho(w)$, so $U_x^{-1}M_wU_x = \mathrm{diag}(3^u,2^n)$
with integer $x = \rho(w)/D$.*

---

<a id="section-4"></a>

## §4. The Knight toric ring

> **Status: Proved.** RE-R4. The ring isomorphism is proved via Bézout-based
> evaluation. The ideal membership criterion is a theorem.

### Primer: Polynomial quotient rings and two constraints pinning one element

The ring $\mathbb{Z}[Y]/(Y^u-2)$ consists of polynomials in $Y$ where we apply the rule $Y^u = 2$ to reduce any power $\geq u$. So $Y^{u+1} = Y \cdot Y^u = 2Y$, $Y^{2u} = 4$, etc. Every element reduces to a unique polynomial of degree $< u$ with integer coefficients — a $u$-dimensional free $\mathbb{Z}$-module with basis $\{1, Y, Y^2, \ldots, Y^{u-1}\}$.

*Micro-example in $\mathbb{Z}[Y]/(Y^3-2)$:* $Y^4 = Y \cdot Y^3 = 2Y$; $\; Y^7 = (Y^3)^2 \cdot Y = 4Y$; $\; Y^3+Y^2 = 2+Y^2$. Every power of $Y$ loops back into degree $\leq 2$.

Adding the second constraint $Y^n = 3$: since $Y^n$ can be reduced mod $Y^u-2$ to a polynomial of degree $< u$, the constraint $Y^n = 3$ pins the value of that reduced polynomial. For coprime $(n,u)$, the two constraints together force $Y$ to a unique element $\gamma \in \mathbb{Z}/D\mathbb{Z}$.

**Laurent polynomials** $\mathbb{Z}[Y, Y^{-1}]$ allow negative powers. Once $Y^u = 2$, the inverse is $Y^{-1} = Y^{u-1}/2$. We need them because the lifted heights $\mathfrak{h}_t$ can be large, making $Y^{-\mathfrak{h}_t}$ the natural notation for the Laurent section.

![5-position clock for Z[Y]/(Y^5-2); two constraints pin γ=6 mod 13.](figures/fig_quotient_ring_clock.png)

*Primer figure: The ring $\mathbb{Z}[Y]/(Y^5-2)$ as a 5-clock. $Y^5$ wraps back to $2$. Adding $Y^8=3$ forces $2Y^3\equiv3$, uniquely pinning $Y \equiv \gamma = 6 \pmod{13}$.*

### The ring

For a coprime row $\gcd(n,u)=1$, define the **Knight toric ring**:

$$\mathscr{K}_{n,u} = \mathbb{Z}[Y,Y^{-1}]\big/(Y^u-2,\, Y^n-3\big).$$

The name comes from the two toric constraints: $Y^u=2$ and $Y^n=3$. Together they
define a unique element $\gamma \in \mathbb{Z}/D\mathbb{Z}$ satisfying both — the
**Knight unit**.

### The Knight unit

Since $\gcd(n,u)=1$, the Bézout relation $su - kn = 1$ has integer solutions.
The Knight unit is

$$\gamma = 2^s \cdot 3^{-k} \bmod D,$$

where $3^{-k}$ denotes the modular inverse of $3^k$ in $\mathbb{Z}/D\mathbb{Z}$.

It satisfies $\gamma^u = 2$ and $\gamma^n = 3$ in $\mathbb{Z}/D\mathbb{Z}$. For the
first: $su-kn=1$ gives $su=1+kn$, so $su-1=kn$, hence $2^{su-1} = (2^n)^k \equiv (3^u)^k = 3^{ku}
\pmod{D}$ (using $2^n \equiv 3^u \pmod{D}$), and therefore $\gamma^u = 2^{su}3^{-ku} = 2 \cdot 2^{su-1}\cdot 3^{-ku} \equiv 2
\pmod{D}$ ✓. The second is symmetric.

**RE-R4:** Evaluation at $Y = \gamma$ gives $\mathscr{K}_{n,u} \cong \mathbb{Z}/D\mathbb{Z}$.
The two ideals agree: $(Y^u-2, Y^n-3) = (D,\, Y-\gamma)$ in $\mathbb{Z}[Y,Y^{-1}]$.

Consequently, for any Laurent polynomial $Q$:

$$Q(\gamma) \equiv 0 \pmod D \iff Q \in (Y^u-2,\, Y^n-3) \iff Q = (Y^u-2)A + (Y^n-3)B.$$

This is the **ideal membership test**: evaluating at the Knight unit $\gamma$ checks
divisibility in the toric ring.

### Worked example: row $(8,5,3)$

Solve $5s - 8k = 1$. Try $s=5, k=3$: $25-24=1$ ✓. So

$$\gamma = 2^5 \cdot 3^{-3} \bmod 13.$$

Compute: $3^3 = 27 \equiv 1 \pmod{13}$, so $3^{-3} \equiv 1 \pmod{13}$.
Thus $\gamma \equiv 2^5 = 32 \equiv 6 \pmod{13}$.

Verify the two conditions:
- $6^5 = 7776$. Divide: $7776 / 13 = 598.15\ldots$, $598 \times 13 = 7774$, remainder $2$. So $6^5 \equiv 2 \pmod{13}$ ✓
- $6^8 = 6^5 \cdot 6^3 = 2 \cdot 216 = 432$. $432 / 13 = 33.23\ldots$, $33 \times 13 = 429$, remainder $3$. So $6^8 \equiv 3 \pmod{13}$ ✓

The Knight unit is $\gamma = 6$. The ring $\mathscr{K}_{8,5} \cong \mathbb{Z}/13\mathbb{Z}$.

![Powers of γ=6 mod 13 on a circle; 6^5≡2 and 6^8≡3 highlighted.](figures/fig04_knight_orbit.png)

*Figure 4. Knight orbit for row $(8,5,3)$. The $12$ powers of $\gamma=6$ in
$\mathbb{Z}/13\mathbb{Z}$ arranged clockwise. The $5$-th power ($\equiv 2$, blue) and
the $8$-th power ($\equiv 3$, orange) are highlighted — these are exactly the two
toric constraints $\gamma^u=2$ and $\gamma^n=3$.*

---

<a id="section-5"></a>

## §5. Bridge gauge and lifted height

> **Status: Proved.** RE-R3 and RE-R5. The Laurent section identity and the bridge
> gauge cokernel isomorphism are proved. The mechanical source character identities
> connect the AB mechanical floor and the AB defect to the obstruction class.

### Primer: Weighted lattices and bridge cosets

The **weighted lattice** $\Lambda_L = D_L^{-1}\mathbb{Z}^u$ (where $D_L = \mathrm{diag}(2^{L_0},\ldots,2^{L_{u-1}})$) is the set of rational vectors $y \in \mathbb{Q}^u$ such that $2^{L_t} y_t \in \mathbb{Z}$ for every $t$. Where $L_t = 0$, $y_t$ must be an integer. Where $L_t = 1$, $y_t$ must be a half-integer. Where $L_t = 2$, $y_t$ must be a quarter-integer. A taller bridge makes the lattice *finer* — it admits more vectors.

*Micro-example:* $u=2$, $L=(0,1)$. Then $\Lambda_L = \{(a, b/2) : a,b \in \mathbb{Z}\}$. The basis vector in the $y_1$-direction is $\tfrac{1}{2}$ rather than $1$.

A **coset** $[v] = v + \mathcal{G}_a\Lambda_L$ is the translate of the sublattice by $v$. Two vectors are in the same coset iff their difference is in $\mathcal{G}_a\Lambda_L$. The obstruction class $[2^{-L}]$ is the coset of the diagonal rescaling vector $(2^{-L_0},\ldots,2^{-L_{u-1}})$. A linear functional $\lambda_a$ (the **mechanical source character**, defined in the next main subsection) evaluated on this coset gives $F(L)$ — the translation numerator — which is the number we want to divide by $D$.

![Weighted lattice for L=(0,0) vs L=(0,1): standard integer grid vs finer grid in y_1.](figures/fig_weighted_lattice.png)

*Primer figure: Weighted lattice $\Lambda_L$ for $u=2$. Left: $L=(0,0)$, both axes have integer steps. Right: $L=(0,1)$, the $y_1$-axis has half-integer steps. The coset representative $(1, \tfrac{1}{2})$ is the bridge gauge class $[2^{-L}]$.*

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
from the system $A_w v = b$. The result is the odd-phase operator $\mathcal{B}_\gamma$
on $\mathbb{Z}^u$, with $\mathrm{coker}\,\mathcal{B}_\gamma \cong \mathrm{coker}\,A_w$.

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

The first identity says the translation numerator $F(L)$ is the character of the bridge
coset. The second says the mechanical floor $M_{u,z}$ is the character of the unit
element. The third says the AB root defect from V1 §10 is the affine complement — not
an independent object, but the difference of two cosets.

### Worked example: row $(8,5,3)$, Example 3.6 bridge

Take $L=(0,0,1,0,1)$ (the five steps $t=0,1,2,3,4$; this is bridge $L$ of Example 3.6
in the manuscript). The residue permutation $r_t = 3t \bmod 5$:

| $t$ | $r_t = 3t\bmod5$ | $L_t$ | $\mathfrak{h}_t = r_t + 5L_t$ |
|-----|-------------------|--------|-------------------------------|
| 0   | 0                 | 0      | 0                             |
| 1   | 3                 | 0      | 3                             |
| 2   | 1                 | 1      | $1+5=6$                       |
| 3   | 4                 | 0      | 4                             |
| 4   | 2                 | 1      | $2+5=7$                       |

The mechanical case has heights $(0,3,1,4,2)$ — just the residue order. The bridge
lifts steps $t=2$ and $t=4$ by $5$, giving heights $(0,3,6,4,7)$.

![Two-panel bar chart: mechanical heights h_t = r_t vs bridge heights h_t = r_t + 5L_t for (8,5,3) Example 3.6.](figures/fig05_lifted_height.png)

*Figure 5. Lifted determinant heights for row $(8,5,3)$. Left: mechanical bridge
$L=\mathbf{0}$, heights $\mathfrak{h}_t = r_t \in \{0,1,2,3,4\}$. Right: Example 3.6
bridge $L=(0,0,1,0,1)$, heights $(0,3,6,4,7)$. Bridge-lifted steps ($L_t>0$) are
shown in a lighter color.*

---

<a id="section-6"></a>

## §6. The five equivalent faces

> **Status: Proved.** RE-R6. All six realizations are proved equivalent. The
> master class-level unification is the central theorem of the RE framework.

### Primer: What it means for different descriptions to be "the same object"

The number $6$ can be written as $110_2$ in binary, VI in Roman numerals, $2 \times 3$ as a product, and $2^{\log_2 6}$ as a power. All look different; all denote the same abstract integer. None of these representations is "more fundamental" than the others — each encodes the same value in a coordinate system that makes certain properties visible.

The obstruction class $\mathfrak{o}(w) \in \mathbb{Z}/D\mathbb{Z}$ is one element, described six different ways. The cokernel coordinate makes integrality visible; the monodromy coordinate makes the extension height $\rho(w)/D$ visible; the Laurent coordinate makes sparsity of the lifted support visible. Switching coordinates does not change the underlying object — it changes which constraints you can read off easily.

This is why RE-R6 is a unification rather than a new theorem. It does not prove something new about cycles; it shows the six existing descriptions are redundant, and replaces six separate checks with one.

### The table of realizations

At a canonical odd-step root, the following six objects are realizations of the
same element $\mathfrak{o}(w)$:

| Realization | Object | Extra information |
|---|---|---|
| Cokernel class | $\mathfrak{o}(w) = [\mathbf{w}] \in \mathrm{coker}\,A_w$ | exact class label |
| Carry class | $\mathfrak{c}(w) = [\kappa]$, with $\mathfrak{o}(w) = -2^n\mathfrak{c}(w)$ | bounded 2-adic carry |
| Odd-phase class | $[\mathbf{1}] \in \mathrm{coker}\,\mathcal{B}_\gamma$ | gap structure |
| Bridge gauge class | $[2^{-L}] \in \Lambda_L/\mathcal{G}_a\Lambda_L$ | bridge height, positivity |
| Laurent section | $\mathcal{P}_L(\gamma) \equiv F(L)\cdot 3^{1-u} \pmod D$ | sparse lifted support |
| Monodromy Ext class | $\rho(w) \bmod D$ in $\mathrm{Ext}^1 \cong \mathbb{Z}/D\mathbb{Z}$ | triangular extension |

**RE-R6:** All six vanish simultaneously, iff $D \mid \rho(w)$.

### What the unification says — and does not say

Collapsing six barriers to one is not the same as solving the cycle problem. The
unification says: these barriers all witness the same non-vanishing of $\mathfrak{o}(w)$.
They are all asking the same yes/no question.

But the representative-level geometry remains distinct and useful:
- The **carry realization** retains bounded 2-adic data — the carry entries are small.
- The **bridge gauge** retains positivity — the bridge heights are non-negative and law-bounded.
- The **Laurent section** retains sparsity — only $u$ terms appear in the sum.
- The **monodromy** retains the triangular structure — the extension height is $\rho(w)/D$.

Asking *which* coordinate system exposes the strongest constraints is not idle. Part II
is the answer for one specific application: the polynomial boundary $Q_L^\partial$ lives
in the bridge gauge / Laurent coordinate, and from there the packing and complexity
bounds flow naturally. Part III shows that the twisted-sheet ring extends the Knight
coordinate to non-coprime rows.

### The key conceptual shift

From V1's perspective, the triangular address, carry mismatch, and AB mechanical floor
were three separate barriers that all had to be overcome simultaneously. The RE
framework says: they were never separate. They are one obstruction, viewed from
three different coordinate windows. The question is not "can they be combined?"
but "which window gives the sharpest constraints on hypothetical admissible bridges?"

![Hub-and-spoke diagram: obstruction class at center, six realizations as spokes.](figures/fig06_five_faces.png)

*Figure 6. The five equivalent faces (plus monodromy = six total) of the obstruction
class $\mathfrak{o}(w)$. Hub at center; each spoke ends at one realization with a
one-line summary of its extra geometric content. None of the six implies the others —
they are coordinates, not implications.*

---

## Part II — The Polynomial Realization

*This part develops one specific coordinate of $\mathfrak{o}(w)$: the bridge gauge /
Laurent section. Starting from the lifted heights $\mathfrak{h}_t$, we build the
boundary polynomial $Q_L^\partial$ and use it to extract concrete cycle constraints.
The source is the V2 manuscript, §§2–6.*

<a id="section-7"></a>

## §7. Dyadic profile and boundary polynomial

> **Status: Proved.** Manuscript Theorem 3.1, Lemmas 3.2–3.5. The three key
> properties (primitive, support = $K$, admissibility criterion) are proved.

### Primer: Plateaux, discrete jumps, and what makes a polynomial primitive

A **plateau** in a step function is a maximal run of constant values. For the cyclic height profile $H_r = (0,1,1,0,0)$ (reading around the cycle): there are three plateaux — a run of $1$ at positions $\{1,2\}$ and two separate runs of $0$ at positions $\{3,4\}$ and $\{0\}$ (wrapping). The plateau count $K$ counts distinct constant pieces of the cycle.

The **twisted discrete derivative** records where the profile changes. For $r \geq 1$, the jump $d_r - d_{r-1}$ becomes the coefficient of $X^{u-r}$ in the boundary polynomial: a flat run ($d_r = d_{r-1}$) contributes zero; a transition contributes a nonzero value. The constant term is different: it is $2d_0 - d_{u-1}$, not the naive cyclic difference $d_0 - d_{u-1}$. The factor of $2$ comes from the relation $X^u = 2$ in the ambient ring, making the wrap boundary an **algebraic twist** rather than a simple cyclic jump. As a result, the constant term can be nonzero even when $d_0 = d_{u-1}$ (no height change at the wrap). The number of nonzero coefficients of $Q_L^\partial$ equals $K$, the plateau count — but $K$ includes this twisted wrap contribution and is typically one larger than the number of cyclic transitions in $H_r$.

The **content** of a polynomial is $\mathrm{cont}(Q) = \gcd$ of all coefficients. A polynomial is **primitive** if $\mathrm{cont} = 1$. For $Q_L^\partial$: since at least one $d_r = 1$ (the maximum of $H_r$ is achieved), the profile always contains a $1$, and the jumps from that $1$ ensure the gcd of all coefficients stays $1$. This matters because a common factor in the coefficients would fake a divisibility signal at $\gamma$.

![Pipeline figure: height profile → dyadic profile with jumps → boundary polynomial coefficients.](figures/fig_height_to_poly.png)

*Primer figure: The boundary polynomial pipeline on a small example ($u=4$, $H=(0,1,1,0)$). Left: step-function height profile with 3 plateaux. Middle: dyadic profile $d_r$ and jump annotations. Right: $Q_L^\partial = 2+X-X^3$ — nonzero only where jumps occur.*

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

**Three key properties (Theorem 3.1):**

1. **Primitive.** $\mathrm{cont}(Q_L^\partial) = 1$: the content is $1$ because
   $\min_r d_r = 1$ (at least one height achieves the maximum $M$).

2. **Support equals plateau count.** The number of nonzero coefficients of $Q_L^\partial$
   equals the number of plateaux $K(L)$ of the bridge — the number of distinct constant
   pieces of the height profile $H_r$ in residue order.

3. **Admissibility criterion.** In the ring $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$:
   $$D \mid F(L) \iff Q_L^\partial(\gamma) \equiv 0 \pmod D \iff
     Q_L^\partial = \mathfrak{r}_{n,u} B \text{ for some } B \in \mathcal{A},$$
   where $\mathfrak{r}_{n,u} = 2X^z - 3$ is the transfer polynomial.

Property 3 is the polynomial form of integer admissibility: a bridge is admissible
iff its boundary polynomial factors through the transfer polynomial in $\mathcal{A}$.

### Worked example: $(8,5,3)$, Example 3.6

Recall from §5: bridge $L=(0,0,1,0,1)$, residue permutation $r_t=(0,3,1,4,2)$,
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

Three nonzero coefficients, $K=3$ plateaux ✓. Checksum: $Q_L^\partial(1) = 2+1-1 = 2 = 2^M = 2^1$ ✓.

Evaluate at the Knight unit $\gamma=6$ (with $6^2 \equiv 10$, $6^4 \equiv 9 \pmod{13}$):

$$Q_L^\partial(6) \equiv 2 + 10 - 9 = 3 \pmod{13}.$$

Nonzero — Example 3.6 is **not admissible**. The bridge cannot support a Collatz cycle
on row $(8,5,3)$.

![Three-panel figure: H_r bar chart, dyadic profile d_r, boundary polynomial Q coefficients.](figures/fig07_boundary_polynomial.png)

*Figure 7. Boundary polynomial construction for Example 3.6 bridge on row $(8,5,3)$.
Left: height profile $H_r$ in residue order; shaded plateaux count $K=3$. Middle:
dyadic profile $d_r = 2^{1-H_r}$. Right: boundary coefficients $Q_L^\partial$ (green
for positive, red for negative, absent for zero); $Q_L^\partial = 2+X^2-X^4$.*

---

<a id="section-8"></a>

## §8. Integral factorization and orbit recovery

> **Status: Proved.** Manuscript Theorem 3.1 (parts 4–5) and Lemma 4.3.
> The repayment identity and orbit recovery recurrence are proved.

### Primer: The resultant and the 2-adic valuation

The **resultant** $\mathrm{Res}(f,g)$ of two polynomials is zero iff they share a common root (over $\mathbb{C}$). It is computed as the determinant of the Sylvester matrix — a square matrix built from the coefficients of $f$ and $g$. For our purposes: $\mathrm{Res}(X^u-2,\; 2X^z-3) = \pm D$. This says $2X^z-3$ has no common factor with $X^u-2$ over $\mathbb{Q}$ (since $D \neq 0$), and the size of that non-overlap is exactly $D$ — the same $D$ that controls admissibility.

The **2-adic valuation** $v_2(m)$ counts how many times $2$ divides $m$:
- $v_2(12) = 2$ because $12 = 4 \times 3 = 2^2 \times 3$
- $v_2(7) = 0$ (odd)
- $v_2(16) = 4$
- $v_2(0) = +\infty$ (convention)

In orbit recovery, the identity $v_2(\eta_t) = M - L_t$ reads: the coefficient $\eta_t$ of the quotient polynomial $B$ is divisible by exactly $2^{M-L_t}$. A taller bridge step ($L_t$ large) means less 2-adic depth in $\eta_t$ — the orbit member $x_t = \eta_t/2^{M-L_t}$ is odd regardless.

![Vertical depth tower for v_2(m), m=1..16; orbit recovery annotation.](figures/fig_2adic_depth.png)

*Primer figure: 2-adic depth diagram. Depth 0 = odd numbers; depth 1 = $2\times$odd; depth 2 = $4\times$odd, etc. Annotation: bridge step with $M=2$, $L_t=1$ forces $\eta_t$ to depth $\geq 1$, so $x_t = \eta_t/2$ is the odd orbit member.*

### The transfer polynomial and repayment

In the ring $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$, the **transfer polynomial** is

$$\mathfrak{r}_{n,u} = 2X^z - 3.$$

Its key property: $\mathcal{A}/\mathfrak{r}_{n,u}\mathcal{A} \cong \mathbb{Z}/D\mathbb{Z}$,
because $\mathrm{Res}(X^u-2,\, 2X^z-3) = \pm D$ (the resultant is the obstruction
determinant). Admissibility is exactly $Q_L^\partial \in (\mathfrak{r}_{n,u})$ in $\mathcal{A}$.

The **repayment polynomial** is the geometric sum

$$W = \sum_{k=0}^{u-1} 3^{u-1-k}(2X^z)^k.$$

It satisfies the exact identity $\mathfrak{r}_{n,u} \cdot W = D$ in $\mathcal{A}$ — think
of it as the cofactor of $\mathfrak{r}_{n,u}$ in the ring. This is the integral "Green
function" for division by $\mathfrak{r}_{n,u}$.

**The repayment formula.** If $Q_L^\partial$ is admissible ($D \mid Q_L^\partial(\gamma)$),
then the quotient polynomial $B$ — defined by $Q_L^\partial = \mathfrak{r}_{n,u} B$ in
$\mathcal{A}$ — is recovered by:

$$D \cdot B = \big[Q_L^\partial \cdot W\big]_{X^u = 2},$$

where $[\,\cdot\,]_{X^u=2}$ denotes reduction modulo $X^u-2$ in $\mathbb{Z}[X]$.
Integrality of $B$ is guaranteed because admissibility forces $D \mid Q_L^\partial(\gamma)$,
which in turn forces $D$ to divide the reduction.

### Orbit recovery

**Lemma 4.3 (orbit recovery).** On an admissible bridge, write $B = \sum_{r=0}^{u-1} \eta_r X^r$
in $\mathcal{A}$. The coefficients $\eta_r$ satisfy the recurrence

$$2^{1+a_t}\eta_{t+1} - 3\eta_t = 2^{M-L_t}, \quad t \bmod u,$$

where $a_t \in \{0,1\}$ is the number of zero steps between odd step $t$ and odd step $t+1$
(the mechanical increment word from V1) and the index is the temporal-to-residue
permutation applied to $\eta$. Moreover,

$$v_2(\eta_t) = M - L_t \geq 0,$$

so the values $x_t = \eta_t / 2^{M-L_t}$ are positive odd integers — the odd members
of the hypothetical Collatz orbit.

This is a full orbit recovery theorem: given the boundary polynomial $Q_L^\partial$ of
an admissible bridge, the repayment formula computes $B$, and $B$'s coefficients (after
rescaling by $2^{M-L_t}$) are the orbit members. The bridge $L$ determines the orbit
uniquely, not just its existence.

![Repayment circuit flow: Q_L → times W in A → divide D → B → orbit.](figures/fig08_repayment_circuit.png)

*Figure 8. Repayment circuit. Input: boundary polynomial $Q_L^\partial$. Step 1:
multiply by $W$ in $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$. Step 2: check $D \mid [QW]$
(integrality check = admissibility). Step 3: divide by $D$ to get $B$. Step 4: read
off orbit members $x_t = \eta_t/2^{M-L_t}$. The repayment identity $\mathfrak{r}\cdot W=D$
sits above the multiplication arrow.*

---

<a id="section-9"></a>

## §9. Gap packing and plateau complexity

> **Status: Proved.** Manuscript Theorem 5.1, Lemma 5.3, Corollary 5.7. The packing
> inequality and plateau complexity bound are proved. Corollary 5.7 uses Laurent's
> two-logarithm theorem for coprime rows.

### Primer: ℓ^p norms of polynomials and Laurent's bound

For a polynomial $B = \sum_{r=0}^{u-1} \eta_r X^r$, the **$\ell^p$ norm** is $\|B\|_p^p = \sum_r |\eta_r|^p$. The $\ell^1$ norm is the sum of absolute values of coefficients; the $\ell^2$ norm is the square root of the sum of squares. Example: $B = 2 + 3X - X^2$ gives $\|B\|_1 = 6$ and $\|B\|_2^2 = 14$.

These norms appear because the orbit recovery formula turns admissibility into a size constraint: if $B$ exists, its coefficients are the (rescaled) orbit members, and orbit members cannot be too large (Eliahou's bound $n \geq 17{,}087{,}915$ limits the orbit length, giving a ceiling on the total weight) nor too small (the gap divisibility forces large coefficients at occupied sources).

**Laurent's two-logarithm theorem** (a result in analytic number theory about linear forms $a\log 2 - b\log 3$) gives an upper bound on the translation numerator $F(L)$ for any admissible bridge. Corollary 5.7 converts this analytic bound into a floor on the plateau count $K$: if $F(L) \leq C(u)$ and the packing bound gives $\|B\|_1 \geq f(K,u)$, then combining the two forces $K \geq \sqrt{\log_2 3}\,\sqrt{u}$. No proof of Laurent's theorem is needed here — it enters as an imported estimate from the theory of linear forms in logarithms of algebraic numbers.

![Timeline for (8,5,3) Example 3.6: occupied sources, zero run of length 2, forcing arrows.](figures/fig_gap_recurrence_tree.png)

*Primer figure: Gap divisibility on $(8,5,3)$, $Q = 2+X^2-X^4$. Temporal positions $t=0,\ldots,4$; occupied sources (nonzero $q_t$) in color; zero run at $t=1,2$ of length $\ell=2$; arrow shows $3^2 \mid \eta_0$ forced by the recurrence.*

### Gap divisibility

Write the orbit recovery recurrence in temporal residue order. If a run of $\ell$
consecutive odd steps $t_0, t_0+1, \ldots, t_0+\ell-1$ all have zero $q$-coefficient
($q_{t_j} = [X^{r_{t_j}}]Q_L^\partial = 0$), the recurrence

$$2^{1+a_t}\eta_{t+1} = 3\eta_t$$

iterates with factors of $3$ on the right. After $\ell$ steps, this forces $3^\ell \mid \eta_{t_0}$.

**Lemma 5.3 (gap divisibility).** A run of $\ell$ consecutive zero $q$-coefficients
in temporal order forces $3^\ell \mid \eta$ at the leading coefficient.

Geometrically: zero plateau boundaries in $Q_L^\partial$ are zero-sources in the
repayment sequence. Each zero-source step multiplies by $3$, and $\ell$ consecutive
zero-source steps force a factor of $3^\ell$ in the adjacent $B$-coefficient.

### The packing inequality

Let $K = K(L)$ be the plateau count and $m_1, \ldots, m_K$ be the temporal gap
spacings between occupied sources of $Q_L^\partial$. The integrality of the $\eta_t$
values combined with Lemma 5.3 yields:

**Theorem 5.1 (packing inequality).** For any norm $p \geq 1$:

$$\|B\|_p^p \geq \sum_{i=1}^K \frac{3^{pm_i}-1}{3^p-1} \geq \frac{K}{3^p-1}(3^{pu/K}-1).$$

The right-hand side uses the AM-GM inequality on the $m_i$: since $\sum m_i = u$
and all $m_i \geq 1$, the product $\prod 3^{m_i}$ is minimized (and the sum
$\sum 3^{pm_i}$ is minimized) when the $m_i$ are equal, giving the uniform bound
$3^{pu/K}$.

### Asymptotic plateau complexity

The packing bound places a lower constraint on $\|B\|_p^p$. An upper bound comes from
the orbit recovery itself: if a Collatz orbit exists with $x_t = \eta_t / 2^{M-L_t}$,
then the orbit members $x_t$ are bounded by existing results (the Eliahou size bound
and the Barina computational verification). Combining upper and lower:

**Corollary 5.7 (plateau complexity).** For any family of hypothetical cycles satisfying
the analytic bound supplied by Laurent's two-logarithm theorem (a verified estimate for
coprime rows):

$$\liminf_{u \to \infty} \frac{K(L)}{\sqrt{u}} \geq \sqrt{\log_2 3} \approx 0.793.$$

**What this says:** Any hypothetical cycle family must have boundary polynomials with
at least $\sim 0.793\sqrt{u}$ nonzero coefficients. Bridges with fewer plateaux —
too "smooth" — cannot support cycles.

**What this does not say:** It does not show that high-$K$ bridges are ruled out. It
removes one end of the spectrum (low-complexity boundaries) but does not yet close the
high-complexity end. See §14 for the open problem.

![Gap spacings and 3^ℓ divisibility on (8,5,3); K/√u threshold plot.](figures/fig09_gap_complexity.png)

*Figure 9. Left: gap spacings for the Example 3.6 bridge on $(8,5,3)$. Occupied
sources (nonzero $q_t$) are shown in color; zero-source runs labeled with their length
$\ell$ and the forced $3^\ell$ divisibility. Right: schematic $K/\sqrt{u}$ vs $\sqrt{u}$
with the threshold $\sqrt{\log_2 3} \approx 0.793$ as a dashed line. Bridges below the
threshold cannot support cycles.*

---

<a id="section-10"></a>

## §10. Low-rank exclusions

> **Status: Proved.** Manuscript Theorem 6.6. The zero bridge exclusion is an
> immediate computation. The singleton exclusion combines Corollary 5.6 (finite
> packing), the Eliahou lower bound, and Laurent's two-logarithm theorem.

### Primer: The Eliahou bound and the singleton exclusion chain

**Eliahou's bound (1993):** Any nontrivial Collatz cycle with $u$ odd steps has $n \geq 17{,}087{,}915$. This is proved, unconditional, and gives a concrete lower bound on cycle length. It does not rule out cycles — it says any cycle must be very long.

In our setting, Eliahou implies $u \geq u_{\min}$ for a specific minimum computed from the row structure. For singleton bridges ($K=3$), the orbit recovery forces $\|B\|_1 \geq (3^{\lceil u/3 \rceil}-1)/2$, which grows roughly as $3^{u/3}$. Eliahou makes $u$ large, so this lower bound becomes enormous. But the analytic bound from Laurent (an upper bound on $F(L)$ in terms of $D$) simultaneously limits $\|B\|_1$ from above. For large enough $u$ (guaranteed by Eliahou), the two bounds contradict each other for singletons.

The **three-link exclusion chain** for singletons is:

1. Orbit recovery + packing bound → $\|B\|_1 \geq f(u, K=3)$ (grows with $u$).
2. Eliahou → $u \geq u_{\min}$ (so $f(u_{\min},3)$ is concretely large).
3. Laurent analytic bound → $\|B\|_1 \leq g(D)$ (bounded above).

For large enough $u$: $f > g$, contradiction. Singletons are excluded.

### The zero bridge

The zero bridge $L = \mathbf{0}$ (all heights zero) has $M=0$ and $d_r=1$ for all $r$.
The boundary polynomial:

$$Q_0^\partial = 2\cdot1 - 1 + \sum_{r=1}^{u-1}(1-1)X^{u-r} = 1.$$

(The telescoping sum is zero; the constant term $2d_0-d_{u-1}=2-1=1$.) So $Q_0^\partial(\gamma) = 1$.
Since $D > 1$ for any nontrivial row, $1 \not\equiv 0 \pmod D$, and the zero bridge
is never admissible.

**Proposition 6.2 (zero bridge exclusion).** No coprime row has $L=\mathbf{0}$ as
an admissible bridge.

### Singleton bridges

A **singleton bridge** has bridge height $1$ at exactly one temporal step $t_0$:
$L = e_{t_0}$ ($L_{t_0}=1$, all others $0$). The height profile in residue order
has $H_{r_{t_0}} = 1$ and $H_r = 0$ elsewhere. With $M=1$, the dyadic profile has
$d_{r_{t_0}} = 1$ and $d_r = 2$ elsewhere.

Working out the boundary polynomial, the singleton $e_p$ at residue position $p$
produces:

$$Q_{e_p}^\partial = 2 - X^{u-p+1} + X^{u-p}, \quad \|Q_{e_p}^\partial\|_1 = 4, \quad K=3.$$

(Three nonzero coefficients; $\ell_1$ norm $= 2+1+1=4$.)

The finite packing inequality (Corollary 5.6, a finite-$u$ form of Theorem 5.1 with
$K=3$) forces:

$$\|B\|_1 \geq \frac{3^{\lceil u/3 \rceil}-1}{2}.$$

The Eliahou lower bound says $n \geq 17{,}087{,}915$, hence $u \geq u_{\min}(n)$. For
large enough $u$, this forced norm exceeds any orbit size consistent with the analytic
bound from Laurent's theorem. Combining these:

**Theorem 6.6 (zero and singleton exclusion).** No coprime-row cycle has $Q_0^\partial$
(zero bridge) or any singleton $Q_{e_p}^\partial$ as its boundary polynomial. In other
words, no coprime-row Collatz cycle has a bridge of height $0$ or a bridge with only
a single odd step at nonzero height.

![Side-by-side: Q_0^∂, Q_{e_2}^∂, Example 3.6 Q_L^∂ for (8,5,3).](figures/fig10_exclusions.png)

*Figure 10. Three boundary polynomials for row $(8,5,3)$. Left: zero bridge
$Q_0^\partial = 1$ (constant; excluded immediately by $Q(\gamma)=1\neq0$). Middle:
singleton $Q_{e_2}^\partial = 2-X^4+X^3$ ($K=3$, excluded by packing + Eliahou).
Right: Example 3.6 $Q_L^\partial = 2+X^2-X^4$ ($K=3$, nonzero $Q(\gamma)=3$, not
admissible on this row).*

---

## Part III — Resonant Transfer: Transverse Connections

*The polynomial machinery in Part II required $\gcd(n,u)=1$ for the Knight ring to be
a domain and $\gamma$ to be well-defined. Part III extends the machinery to all rows
via a twisted-sheet ring.*

<a id="section-11"></a>

## §11. The multi-row problem and the twisted-sheet ring

> **Status: Proved.** RT-R2. The ring definition, unimodularity of $\Psi_d$,
> and the quotient isomorphism are proved.

### Primer: What d = gcd(n,u) changes, and why D factors

For a coprime row, one fundamental period of $u$ odd steps covers the full orbit. For $d = \gcd(n,u) > 1$: write $(n,u) = d(n_0,u_0)$ — the row repeats $d$ times. The orbit has $d$ "sheets," each a copy of the fundamental $(n_0,u_0)$ period with a sheet twist between them.

**Why $D$ factors.** The algebraic identity $a^d - b^d = (a-b)(a^{d-1}+a^{d-2}b+\cdots+b^{d-1})$ applies with $a = 2^{n_0}$, $b = 3^{u_0}$:

$$D = 2^n - 3^u = (2^{n_0})^d - (3^{u_0})^d = D_0 \cdot D_{\mathrm{cof}}.$$

For $(6,2)$: $D = 2^6-3^2 = (2^3-3)(2^3+3) = 5 \times 11 = 55$.

Each factor of $D$ corresponds to one "level" of the sheet structure. On sheet $\sigma$, the transfer element $h$ evaluates to something related to $D_0$ or $D_{\mathrm{cof}}$ — not the full $D$ — and the product over all sheets gives $D$.

**The $S$ coordinate** tracks which sheet you are on. $S^d = 1$ in $\mathscr{K}_d$, so $S$ is a primitive $d$-th root of unity. Multiplying by $S$ shifts the sheet index by $1$ cyclically. For $d=2$: $S=+1$ on sheet $0$ and $S=-1$ on sheet $1$ (the two square roots of $1$).

![Two-sheet diagram for (6,2): h=8S-3 gives D_0=5 on sheet 0 and -D_cof=-11 on sheet 1.](figures/fig_sheet_necklace.png)

*Primer figure: Sheet structure for $(6,2)$. Two sheets (blue and purple), transfer element $h=8S-3$, sheet evaluations $h|_{S=+1}=5=D_0$ and $h|_{S=-1}=-11=-D_{\mathrm{cof}}$. Product $5 \times 11 = D = 55$.*

### Why coprimality was needed — and what replaces it

In Parts I–II, $\gcd(n,u)=1$ ensured that the two toric constraints $Y^u=2$ and
$Y^n=3$ defined a unique simultaneous solution $\gamma$ in $\mathbb{Z}/D\mathbb{Z}$.
For $d = \gcd(n,u) > 1$, the denominator $D = 2^n - 3^u$ factors:

$$D = D_0 \cdot D_{\mathrm{cof}}, \quad D_0 = 2^{n_0}-3^{u_0}, \quad
  D_{\mathrm{cof}} = \frac{D}{D_0} = \sum_{\sigma=0}^{d-1} \mathsf{U}^\sigma \mathsf{V}^{d-1-\sigma},$$

where $(n,u) = d(n_0,u_0)$ and $\mathsf{U} = 2^{n_0}$, $\mathsf{V} = 3^{u_0}$.
The Knight ring $\mathscr{K}_{n,u}$ is no longer a domain: it has zero divisors
corresponding to each factor of $D$. A single unit $\gamma$ does not capture the
full factored structure.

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
This is the generalization of RE-R4: the toric ring controls admissibility for any row.

For $d=1$: $\mathscr{K}_1 = \mathbb{Z}[Y,Y^{-1}]/(Y^u-2)$ is the ambient
rank-$u$ coprime ring (not the same as $\mathscr{K}_{n,u}$, which is the finite
arithmetic quotient).

### Worked example: row $(6,2)$

Row $(n,u)=(6,2)$: $d=\gcd(6,2)=2$, $(n_0,u_0)=(3,1)$, $z_0=2$, $D_0=2^3-3^1=5$,
$D_{\mathrm{cof}}=\mathsf{U}+\mathsf{V}=8+3=11$, $D=55$.

Bézout for reduced row: $c\cdot1 + k\cdot2 = 1$ gives $c=1, k=0$.
The twisted-sheet ring:

$$\mathscr{K}_2 = \mathbb{Z}[S,S^{-1},Y]\big/(S^2-1,\; Y^1-2S^0\big) = \mathbb{Z}[S,S^{-1},Y]/(S^2-1,\; Y-2).$$

Since $Y=2$ in this ring, $\mathscr{K}_2 = \mathbb{Z}[S]/(S^2-1)$. The two sheets
are labeled by $S = +1$ and $S = -1$.

The element $h = 2S^1 Y^2 - 3 = 2S \cdot 4 - 3 = 8S - 3$.

Check the quotient: on sheet $S=+1$, $h=8-3=5=D_0$; on sheet $S=-1$, $h=-8-3=-11=-D_{\mathrm{cof}}$.
The product $5 \cdot 11 = 55 = D$ ✓. The norm of $h$ in $\mathscr{K}_2$ is $|{-55}|=55$,
consistent with $\mathscr{K}_2/h\mathscr{K}_2 \cong \mathbb{Z}/55\mathbb{Z}$.

![Schematic of two-sheet K_2 ring for (6,2).](figures/fig11_multisheet_ring.png)

*Figure 11. Twisted-sheet ring $\mathscr{K}_2$ for row $(6,2)$. Two sheets
($\sigma=0$: $S=+1$; $\sigma=1$: $S=-1$), each with basis $Y^r = 2^r$ (since $Y=2$).
The transfer element $h = 8S-3$ evaluates to $D_0=5$ on sheet $0$ and $-D_{\mathrm{cof}}=-11$
on sheet $1$, with product giving $D=55$.*

---

<a id="section-12"></a>

## §12. Inner-outer repayment

> **Status: Proved.** RT-R3. The inner-outer factorization and the repayment
> equation $hW = D$ in $\mathscr{K}_d$ are proved.

### Primer: Why the repayment factors into inner and outer parts

In the coprime case ($d=1$), the repayment polynomial $W = \sum_{k=0}^{u-1}3^{u-1-k}(2X^z)^k$ is a geometric sum of length $u$ satisfying $\mathfrak{r}_{n,u} \cdot W = D$ in $\mathcal{A}$. It "covers" one full orbit of $u$ odd steps.

For $d > 1$: one full orbit has $u = d \cdot u_0$ steps. The inner period of $u_0$ steps has its own geometric sum $W_{\mathrm{in}}$, satisfying $h \cdot W_{\mathrm{in}} = \mathsf{U}S - \mathsf{V}$ — it closes one fundamental period and lands on the outer sheet transfer element $\mathsf{U}S-\mathsf{V}$. Then the outer sum $W_{\mathrm{out}}$ covers the $d$ sheets and satisfies $(\mathsf{U}S-\mathsf{V}) \cdot W_{\mathrm{out}} = D$. Together: $h \cdot W_{\mathrm{in}} \cdot W_{\mathrm{out}} = D$.

Think of it as: the inner sum closes the period; the outer sum assembles the periods across sheets; their product gives the full repayment. For $d=1$: $W_{\mathrm{out}} = 1$ (no sheets to assemble), $\mathsf{U}S-\mathsf{V} = D$ (the full determinant), and everything collapses to the coprime case.

### The factored repayment

**RT-R3.** In $\mathscr{K}_d$, the total repayment $W$ factors as $W = W_{\mathrm{in}} \cdot W_{\mathrm{out}}$, where:

$$W_{\mathrm{in}} = \sum_{j=0}^{u_0-1} 3^{u_0-1-j}(2S^c Y^{z_0})^j,$$

$$W_{\mathrm{out}} = \sum_{\sigma=0}^{d-1} (\mathsf{U}S)^\sigma \mathsf{V}^{d-1-\sigma}.$$

These satisfy exact factored identities:

$$h \cdot W_{\mathrm{in}} = \mathsf{U}S - \mathsf{V}, \qquad
  (\mathsf{U}S - \mathsf{V}) \cdot W_{\mathrm{out}} = D, \qquad
  h \cdot W = D.$$

The **inner repayment** $W_{\mathrm{in}}$ is a geometric sum over one fundamental period
($u_0$ odd steps). It is the exact analogue of the coprime repayment polynomial $W$
from Part II — it closes one period and lands on the outer transfer element $\mathsf{U}S-\mathsf{V}$.

The **outer repayment** $W_{\mathrm{out}}$ runs around the $d$ sheets. It is the
Vandermonde-type sum for the outer sheet operator $\mathsf{A}_d^{\mathrm{out}}$, whose
Smith normal form is $\mathrm{diag}(1,\ldots,1,D)$ (RT-R1 functorial transfer circuit).

### Connecting to the coprime case

When $d=1$: $W_{\mathrm{out}} = \mathsf{V}^0 = 1$, and $W_{\mathrm{in}}$ reduces to
the coprime repayment polynomial $W = \sum_{k=0}^{u-1}3^{u-1-k}(2X^z)^k$ from Part II.
The outer circuit collapses to the trivial identity.

When $d>1$: the outer sheet circuit is the equation

$$\mathsf{U} U_{\sigma-1} - \mathsf{V} U_\sigma = Q_\sigma, \quad \sigma \pmod d.$$

Its Smith form $\mathrm{diag}(1,\ldots,1,D)$ is the bridge between RE-R1 (cokernel of
$A_w$) and RT-R1 (functorial cyclic transfer): the same $D$ controls both the full
cycle obstruction and the sheet-level factored repayment.

### Interpretation

The inner-outer split reflects the two-scale structure of non-coprime rows:

- **Inner:** one fundamental period $u_0$ odd steps — the same structure as a coprime row.
- **Outer:** periodicity across $d$ sheets — the new structure that $d>1$ introduces.

Each inner period contributes a reduced-row obstruction code; the outer circuit
assembles these $d$ codes into the full $D$-level obstruction. The repayment equation
$hW = D$ is the canonical certificate of this assembly.

---

<a id="section-13"></a>

## §13. The two-boundary complex

> **Status: Proved.** RT-R4. The split exact sequence and primewise completeness
> identity are proved. The transverse connection to Part II is proved.

### Primer: Split exact sequences and what (Y−1)V measures

A split exact sequence $0 \to A \to B \to C \to 0$ is one where $B \cong A \oplus C$, and there exist maps going *both ways* between $B$ and each factor — so any element of $B$ can be reconstructed from its two projections. "Split" means no hidden twist; the middle object is a direct product.

RT-R4's sequence $0 \to \mathscr{K}_d \xrightarrow{\partial_d} \mathscr{K}_d^2 \xrightarrow{\delta} \mathscr{K}_d \to 0$ splits because the reconstruction operators $J_Y, J_S$ are explicitly given: $V = J_Y Q_Y - 2 J_S Q_S$. In practice this means: if you know the two boundary components $(Q_Y, Q_S)$ of $V$, you can recover $V$ exactly.

**What $(Y-1)V$ measures.** Multiplying by $(Y-1)$ takes a discrete difference in the $Y$-direction:

$$(Y-1)\sum_{r} v_r Y^r = \sum_r v_r(Y^{r+1} - Y^r).$$

This records the transition profile — how $V$ changes as the Knight rank $r$ increments. In the coprime case $d=1$, $(Y-1)V$ reduces to the boundary polynomial $Q_L^\partial$ from Part II: the $Y$-boundary is exactly the polynomial realization we computed there. Similarly $(S-1)V$ records transitions as the sheet index increments — this is the new boundary direction that RT-R4 introduces for $d>1$.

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
$J_Y(Y-1) - 2J_S(S-1) = 1$ (primewise completeness certificate).

### Two coordinates of one boundary

The boundary pair $\partial_d V = (Q_Y, Q_S)$ provides two polynomial coordinates
for $V$:

- **The $Y$-boundary** $Q_Y = (Y-1)V$ extracts information in the position direction
  (indexed by $r$, the Knight rank).
- **The $S$-boundary** $Q_S = (S-1)V$ extracts information in the sheet direction
  (indexed by $\sigma$, the sheet index).

### Transverse connection to Part II

In the coprime case $d=1$: $S=1$ everywhere, so $Q_S = (1-1)V = 0$. The $Y$-boundary
$Q_Y = (Y-1)V$ is exactly the polynomial boundary from Part II — the boundary polynomial
$Q_L^\partial$ lives in the $Y$-direction.

For $d>1$: the $S$-boundary is non-trivial. It records how the height profile interacts
across the $d$ sheets — the "transverse" information that is new in the non-coprime case.
The two-boundary complex is the canonical framework that contains Part II's polynomial
realization as its $d=1$ specialization.

### What RT adds

RT-R1 through RT-R4 together establish that the bridge gauge, repayment, and factorization
machinery from Parts I–II works for **all rows** — not just coprime rows. The key steps:

1. **RT-R1** (functorial cyclic transfer): the outer sheet operator has the same Smith
   structure $\mathrm{diag}(1,\ldots,1,D)$ as $A_w$, making the transfer circuit canonical.

2. **RT-R2** (twisted-sheet ring): provides the right ambient ring for all $d$, with a
   unimodular intertwiner from $\mathbb{Z}^u$.

3. **RT-R3** (inner-outer repayment): the full repayment equation $hW=D$ is proved for
   all $d$, with the inner-outer factorization making the two-scale structure explicit.

4. **RT-R4** (two-boundary complex): provides the universal framework; Part II's
   polynomial realization is its $d=1$ specialization.

---

<a id="section-14"></a>

## §14. Scope and open questions

> **Status: Mixed.** The results in the status table below are all proved.
> The open problems identify exactly where the current approach stops.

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
| Thm 3.1 (1–3): boundary polynomial primitive, support $= K$, admissibility | manuscript | Proved |
| Thm 3.1 (4–5): orbit recovery, full support characterization | manuscript | Proved |
| Thm 5.1: gap packing inequality | manuscript | Proved |
| Cor 5.7: asymptotic $K \geq \sqrt{\log_2 3}\sqrt{u}$ (uses Laurent) | manuscript | Proved |
| Thm 6.6: zero and singleton boundary polynomials excluded | manuscript | Proved |
| RT-R1–RT-R4: functorial transfer, twisted-sheet ring, inner-outer repayment, two-boundary complex | RT results | Proved |

### Open problems

| Problem | Status |
|---------|--------|
| Uniform $\|B\|_p$ lower bound matching Eliahou across all admissible bridges | Open |
| Exclusion of all bridge families beyond singletons | Open |
| Lifted-cylinder cycle rigidity for the full non-coprime case | Open |
| Non-coprime analogue of the polynomial realization and plateau complexity | Open |

### What the plateau bound does not say

The Corollary 5.7 bound $K \geq \sqrt{\log_2 3}\sqrt{u}$ removes one end of the
spectrum: bridges with too few plateaux cannot support cycles. But it does not say:

- that bridges with many plateaux are rare;
- that any specific high-$K$ bridge is excluded;
- that the remaining high-$K$ bridges are contradicted by the Eliahou size bound.

The missing step is to show that the plateau constraint, combined with orbit recovery,
forces a contradiction with Eliahou across **all** admissible bridge families — not
just the zero and singleton extremes. This is the main open problem for the polynomial
realization program.

### The open problems in perspective

The proof strategy is not a single-step argument. Each result in the status table
reduces the problem:

1. RE-R6 reduces the six parallel barriers to one object.
2. The polynomial realization gives a concrete admissibility test.
3. Theorem 6.6 removes the simplest families.
4. Corollary 5.7 places a complexity lower bound on the rest.
5. The orbit recovery (Lemma 4.3) in principle gives an exact recipe for any
   admissible bridge — the challenge is showing no bridge simultaneously satisfies
   admissibility, orbit bounds, and size constraints.

The current open problems are precisely the gap between step 4 and a complete exclusion.

![Full dependency graph: V1 results → RE → polynomial → RT; dashed = open.](figures/fig12_proof_roadmap.png)

*Figure 12. Proof dependency roadmap. Grey: V1 results (AB minimax, carry mismatch,
triangular address). Blue: RE results (RE-R1 through RE-R6). Green: polynomial
realization (Thm 3.1, Thm 5.1, Cor 5.7, Thm 6.6). Orange: RT results (RT-R1 through
RT-R4). Dashed border: open problems. Arrows show proof dependencies.*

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
| $\gamma$ | Knight unit: unique element of $(\mathbb{Z}/D\mathbb{Z})^\times$ with $\gamma^u=2$, $\gamma^n=3$ |
| $\mathscr{K}_{n,u}$ | Knight toric ring $\mathbb{Z}[Y,Y^{-1}]/(Y^u-2,Y^n-3) \cong \mathbb{Z}/D\mathbb{Z}$ |
| $L = (L_t)$ | Bridge: non-negative height vector, length $u$ |
| $r_t = tz \bmod u$ | Residue permutation (temporal to Knight order) |
| $\mathfrak{h}_t = r_t + uL_t$ | Lifted determinant height |
| $H_r = L_{\pi(r)}$ | Residue-order height profile ($\pi$ inverts $t\mapsto r_t$) |
| $M = \max_r H_r$ | Bridge height |
| $K = K(L)$ | Plateau count (support of $Q_L^\partial$) |
| $d_r = 2^{M-H_r}$ | Dyadic profile coefficient |
| $Q_L^\partial$ | Boundary polynomial |
| $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$ | Repayment ring |
| $\mathfrak{r}_{n,u} = 2X^z-3$ | Transfer polynomial in $\mathcal{A}$ |
| $W$ | Repayment polynomial: $\mathfrak{r}_{n,u} W = D$ in $\mathcal{A}$ |
| $F(L)$ | Translation numerator of the bridge (admissibility: $D\mid F(L)$) |
| $\mathscr{K}_d$ | Twisted-sheet ring for row with sheet divisor $d$ |
| $h = 2S^c Y^{z_0} - 3$ | Transfer element in $\mathscr{K}_d$ |
| $W_{\mathrm{in}}, W_{\mathrm{out}}$ | Inner and outer repayment factors: $hW_{\mathrm{in}}W_{\mathrm{out}} = D$ |

---

## Related documents

- **V1 explainer:** `docs/explanations/integer-admissibility-explainer.md` — foundational
  parity-word formalism, AB mechanical construction, triangular address, shadow decomposition.
- **RE results:** `docs/research/integer-admissibility/resonant-extension/resonant-extension-results.md`
- **V2 manuscript:** `docs/research/integer-admissibility/manuscript-v2/manuscript-draft.md`
- **RT results:** `docs/research/integer-admissibility/resonant-transfer/resonant-transfer-results.md`
- **Canonical symbols:** `docs/research/integer-admissibility/canonical-results-consolidation/`
  (notation migration in progress, not yet authorized)
