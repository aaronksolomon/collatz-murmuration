# IA V2 Explainer — Working Outline

> **Superseded drafting provenance.** The approved foundational expansion and
> current reader contract are recorded in
> [`primer-reintegration-plan.md`](primer-reintegration-plan.md). This outline
> is retained as the compact draft's historical design record.

Date: 2026-07-26 (reset)
Status: revised outline — previous version was scoped to v2 manuscript alone

Audience: undergraduate with basic abstract algebra (rings, polynomial quotients,
modular arithmetic, Smith normal form). Assumes V1 has been read or its parity-word
formalism is familiar. Professional, collegial tone.

---

## Scope of this document

This explainer begins where V1 ends: V1 built up serial obstructions (AB mechanical,
triangular address, shadow decomposition, centered defect, selector-phase) that
progressively restricted integer admissibility. The key insight opening V2 is that
these are not independent barriers — they are coordinate realizations of *one*
obstruction class. Once that is understood, new algebraic machinery (polynomial
boundary, repayment, multi-sheet rings) gives concrete cycle constraints.

**Content sources:**
- `resonant-extension/resonant-extension-results.md` — RE-R1 through RE-R6
- `manuscript-v2/manuscript-draft.md` — the polynomial realization (Thms 3.1–6.6)
- `resonant-transfer/resonant-transfer-results.md` — RT-R1 through RT-R15

**Worked examples (coprime primary):**
- Row $(8,5,3)$: $z=3$, $D=13$, Knight unit $\gamma=6$. Bridge $L=(0,0,1,0,1,0)$
  is manuscript Example 3.6; this threads through Part I and Part II.
- Row $(5,3)$: $z=2$, $D=5$, $u=3$. Used for the explicit cokernel matrix
  illustration in §2. Simple enough to write $A_w$ by hand.
- Row $(6,2)$: $z=4$, $d=2$, $D=55=5 \cdot 11$, $D_0=5$, $S_2=11$.
  Used in Part III to show the multi-sheet ring for a non-coprime row.

---

## §1. Orientation [intro]

One page. Where V1 ended: multiple serial obstructions (AB mechanical necklace,
triangular address, shadow decomposition, selector-phase), each restricting
admissibility but not conclusively excluding cycles. The ABC handoff (2026-07-18)
identified that this serial structure is a collection of realizations of a single
rank-one resonant extension class. V2 builds on that identification.

Three-part roadmap:
- **Part I (RE)**: the unified obstruction class and its five equivalent realizations
- **Part II (manuscript)**: one concrete realization — the polynomial boundary and its
  cycle constraints (packing, complexity, exclusions)
- **Part III (RT)**: the transverse connections — extending the machinery to
  all rows via a multi-sheet ring

**Figure fig01 (arc overview):** Hierarchical flow diagram. Left column: V1 serial
obstructions (AB mechanical, carry mismatch, shadow, triangular address, selector).
Center: RE unification (single class $\mathfrak{o}(w)$, five faces). Right fork:
polynomial realization (Part II) and multi-sheet extension (Part III).

---

## Part I — Resonant Extension: The Unified Obstruction

### §2. The cyclic operator and obstruction class [RE-R1, ML-R4]

The cyclic branch operator $A_w$ acting on $\mathbb{Z}^n$:
$$(A_w v)_j = 2v_{j+1} - 3^{w_j} v_j, \quad j \pmod n.$$

By the cyclic Smith theorem (ML-R4), $\operatorname{SNF}(A_w) = \operatorname{diag}(1,\ldots,1,D)$,
so $\operatorname{coker} A_w \cong \mathbb{Z}/D\mathbb{Z}$.

The **obstruction class**:
$$\mathfrak{o}(w) = [\mathbf{w}] \in \operatorname{coker} A_w.$$
It vanishes exactly when $D \mid \rho(w)$. The **carry class** $\mathfrak{c}(w) = [\kappa]$
(from the canonical cylinder recurrence $R_{j+1} = T_{w_j}(R_j) + \kappa_j 2^{n-1}$)
satisfies $\mathfrak{o}(w) = -2^n \mathfrak{c}(w)$; since $D$ is odd and $2^n$ is a unit
mod $D$, they vanish simultaneously.

**Worked example (5,3).** Write $A_w$ explicitly for the mechanical word
$w=(1,1,0,1,0)$. Show the $5\times5$ matrix; verify $\det = D = 5$.
The source vector $\mathbf{w}=(1,1,0,1,0)^T$ is not in $\mathrm{im}(A_w)$,
confirming the class is nonzero. Compute $\rho(w) = 23$, $23 \bmod 5 = 3 \neq 0$.

**Why this is a sharper viewpoint.** The residue $\rho(w) \bmod D$ tells you the class
is nonzero; the cokernel formulation pins *which* element of $\mathbb{Z}/D\mathbb{Z}$
it is and makes the carry/orbit structure canonical.

**Figure fig02 (cokernel matrix):** The $5 \times 5$ matrix $A_w$ for $(5,3)$,
displayed with colored diagonal entries ($-3$ for odd steps, $-1$ for even) and
off-diagonal $+2$s. Annotated with $\mathbf{w}$ as the source vector, and the
conclusion coker $\cong \mathbb{Z}/5\mathbb{Z}$.

---

### §3. Monodromy splitting [RE-R2]

The **triangular monodromy**:
$$M_w = B_{w_{n-1}} \cdots B_{w_0} = \begin{pmatrix} 3^u & \rho(w) \\ 0 & 2^n \end{pmatrix},
\quad B_0 = \begin{pmatrix}1&0\\0&2\end{pmatrix}, \quad
B_1 = \begin{pmatrix}3&1\\0&2\end{pmatrix}.$$

The upper-triangular extension of $\mathbb{Z}$-modules:
$$0 \longrightarrow \mathbb{Z}_{3^u} \longrightarrow (\mathbb{Z}^2, M_w)
  \longrightarrow \mathbb{Z}_{2^n} \longrightarrow 0$$
has Ext class $\rho(w) \bmod D$ in
$\operatorname{Ext}^1_{\mathbb{Z}[T]}(\mathbb{Z}_{2^n},\mathbb{Z}_{3^u}) \cong \mathbb{Z}/D\mathbb{Z}$.

**RE-R2:** Integer admissibility $\iff$ $M_w$ splits by an integral unipotent conjugacy
$U_x^{-1} M_w U_x = \operatorname{diag}(3^u, 2^n)$ with $x = \rho(w)/D \in \mathbb{Z}$.
The word "integral" is essential — rational splitting is weaker and does not imply $D \mid \rho(w)$.

**Worked example (8,5,3).** Compute $M_w$ for the mechanical word of $(8,5,3)$:
show $\rho = M_{u,z}$ (the mechanical numerator), $D=13$, and that $\rho \bmod 13 \neq 0$.

**Figure fig03 (monodromy splitting):** Two-panel schematic. Left panel: the short
exact sequence as a diagram with the non-split extension (off-diagonal $\rho$ block).
Right panel: the split case, $M_w$ conjugated to diagonal form. Label the splitting
parameter $x = \rho/D$ and mark when it must be integral.

---

### §4. The Knight toric ring [RE-R4]

For $\gcd(n,u)=1$, define the **Laurent quotient ring**:
$$\mathscr{K}_{n,u} = \mathbb{Z}[Y,Y^{-1}]/(Y^u-2,\, Y^n-3).$$
The Bézout relation $s_\gamma u - k_\gamma n = 1$ gives a unit $\gamma = 2^{s_\gamma} 3^{-k_\gamma} \bmod D$
satisfying $\gamma^u = 2$, $\gamma^n = 3$ in $\mathbb{Z}/D\mathbb{Z}$.

**RE-R4:** Evaluation at $\gamma$ gives $\mathscr{K}_{n,u} \cong \mathbb{Z}/D\mathbb{Z}$.
The two ideals agree: $(Y^u-2, Y^n-3) = (D, Y-\gamma)$ in $\mathbb{Z}[Y,Y^{-1}]$.
Consequently, for any Laurent polynomial $Q$:
$$Q(\gamma) \equiv 0 \pmod D \iff Q \in (Y^u-2,\, Y^n-3).$$

**Worked example (8,5,3).** Solve $5s - 8k = 1$: $(s,k)=(5,3)$.
$\gamma = 2^5 \cdot 3^{-3} = 32 \cdot 27^{-1} \pmod{13}$.
$27 \equiv 1 \pmod{13}$, so $\gamma = 32 \equiv 6 \pmod{13}$.
Verify: $6^5 = 7776 = 598 \cdot 13 + 2$, so $6^5 \equiv 2$ ✓;
$6^8 = 2 \cdot 6^3 = 2 \cdot 216 = 432 = 33 \cdot 13 + 3$, so $6^8 \equiv 3$ ✓.

**Figure fig04 (Knight orbit):** The powers $6^0, 6^1, \ldots$ in $\mathbb{Z}/13\mathbb{Z}$
arranged on a circle of order 12, with $6^5=2$ and $6^8=3$ highlighted. Connecting
the $u$-th and $n$-th positions to their values $(2,3)$ visually.

---

### §5. Bridge gauge and lifted height [RE-R3, RE-R5]

The **lifted determinant height** of bridge $L$ at step $t$:
$$\mathfrak{h}_t = r_t + u L_t, \quad r_t = tz \bmod u.$$
(This is the odd-step-$t$ analogue of the floor position, shifted by $u$ times the
bridge height.) The **Laurent section** associated to $L$:
$$\mathcal{P}_L(Y) = \sum_{t=0}^{u-1} Y^{-\mathfrak{h}_t}.$$

**RE-R3:** $D \mid F(L) \iff \mathcal{P}_L(\gamma) \equiv 0 \pmod D
\iff \mathcal{P}_L \in (Y^u-2, Y^n-3)$.

**RE-R5 (odd-phase elimination and bridge gauge).** Eliminating zero-phase variables
from $A_w v = b$ over the odd steps gives the odd-phase operator $\mathcal{B}_\gamma$
(unimodular Smith-equivalent to $A_w$ after eliminating the $z$ zero-step equations).
The bridge gauge: for weighted lattice $\Lambda_L = D_L^{-1} \mathbb{Z}^u$
with $D_L = \operatorname{diag}(2^{L_0},\ldots,2^{L_{u-1}})$, the reduced operator
$\mathcal{G}_a$ preserves $\Lambda_L$ and
$$\operatorname{coker}(\mathcal{G}_a : \Lambda_L \to \Lambda_L)
  \cong \operatorname{coker} A_w.$$
The obstruction class is represented by $[2^{-L}] \in \Lambda_L / \mathcal{G}_a \Lambda_L$.

The **mechanical source character** $\lambda_a$ connects everything:
$$\lambda_a(2^{-L}) = F(L), \quad \lambda_a(\mathbf{1}) = M_{u,z},
\quad \lambda_a(\mathbf{1}-2^{-L}) = \Delta^\mathrm{root}_\mathrm{AB}(L).$$
The third formula is the AB comparison defect from V1's §10: it is not an independent
obstruction, but the affine complement of the candidate source within the mechanical orbit.

**Worked example (8,5,3), Example 3.6 bridge $L=(0,0,1,0,1,0)$.**
Compute $r_t = 3t \bmod 5$ for $t=0,\ldots,4$: $(0,3,1,4,2)$.
Then $\mathfrak{h}_t = r_t + 5L_t$:
$t=0$: $\mathfrak{h}_0 = 0$; $t=1$: $3$; $t=2$: $1+5=6$; $t=3$: $4$; $t=4$: $2+5=7$.
The $\mathfrak{h}_t$ sequence is $(0,3,6,4,7)$ — the bridge lifts two of the five
residues by 5, spreading them above the mechanical band.

**Figure fig05 (lifted height):** Two-panel bar chart for $(8,5,3)$.
Left: mechanical case $L=0$, heights $\mathfrak{h}_t = r_t = (0,3,1,4,2)$.
Right: Example 3.6 bridge, heights $(0,3,6,4,7)$. Bars colored by $L_t$ value
(zero vs nonzero). The "lift" of odd steps $t=2,4$ visible as taller bars.

---

### §6. The five equivalent faces [RE-R6]

At a canonical odd-step root, the following are exact realizations of the same class:

| Realization | Formula | Information carried |
|-------------|---------|---------------------|
| Cokernel class | $\mathfrak{o}(w) = [\mathbf{w}] \in \operatorname{coker} A_w$ | Exact class label |
| Carry class | $-2^n[\kappa] \in \operatorname{coker} A_w$ | Bounded 2-adic carry, threshold |
| Odd-phase class | $[\mathbf{1}] \in \operatorname{coker} \mathcal{B}_\gamma$ | Gap structure |
| Bridge gauge class | $[2^{-L}] \in \Lambda_L/\mathcal{G}_a\Lambda_L$ | Bridge height, positivity |
| Laurent section | $\mathcal{P}_L(\gamma) \equiv F(L) \cdot 3^{1-u} \pmod D$ | Sparse lifted support |
| Monodromy Ext class | $\rho(w) \bmod D$ | Triangular extension |

**RE-R6:** All six vanish simultaneously, iff $D \mid \rho(w)$. They are *not*
independent obstructions — they are one class in six coordinate systems.

The representative-level geometry remains nontrivial: the carry retains bounded
2-adic information; the bridge gauge retains positivity; the Laurent section retains
sparse support. Collapsing all of them to $\mathbb{Z}/D\mathbb{Z}$ loses that structure.

**This is the key conceptual shift.** V1's triangular address, carry mismatch, and
AB mechanical floor are not separate barriers to find simultaneously. They are the
same barrier from six angles. The question becomes: which coordinate system exposes
the constraints most sharply?

**Figure fig06 (five faces):** Hub-and-spoke diagram. Central hub labeled
"obstruction class $\mathfrak{o}(w)$." Six spokes, each ending in a labeled box:
cokernel, carry, odd-phase, bridge gauge, Laurent, monodromy. Each box carries a
one-line description of the extra geometric content it exposes.

---

## Part II — The Polynomial Realization

*Source: `manuscript-v2/manuscript-draft.md`, §§2–6. This part shows what you can
extract from the bridge-gauge realization when you pass to the residue-order height
profile and its boundary polynomial.*

### §7. Dyadic profile and boundary polynomial [manuscript §3, Lemmas 3.2–3.5]

From the lifted heights $\mathfrak{h}_t = r_t + u L_t$, the **residue-order height
profile** $H_r = L_{\pi(r)}$ (where $\pi$ is the inverse permutation of $r_t$).
The **dyadic profile** $d_r = 2^{M-H_r}$, polynomial $\mathcal{V}_L = \sum d_r X^{u-1-r}$.
The **boundary polynomial** (twisted discrete derivative of $\mathcal{V}_L$):
$$Q_L^\partial = (2d_0 - d_{u-1}) + \sum_{r=1}^{u-1}(d_r - d_{r-1})X^{u-r}.$$

Three key properties (manuscript Thm 3.1 parts 1–3):
1. **Primitive**: $\operatorname{cont}(Q_L^\partial) = 1$ (since $\min_r d_r = 1$).
2. **Support = $K(L)$**: the number of nonzero coefficients equals the plateau count.
3. **Admissibility criterion**: $D \mid F(L) \iff Q_L^\partial(\gamma) \equiv 0 \pmod D
   \iff Q_L^\partial = \mathfrak{r}_{n,u} B$ in $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$.

**Worked example (8,5,3), Example 3.6.** Step by step:
- $r_t = 3t \bmod 5$: $(0,3,1,4,2)$; inverse $\pi$: $\pi(0)=0,\pi(1)=2,\pi(2)=4,\pi(3)=1,\pi(4)=3$
- $L = (0,0,1,0,1,0)$, so $H_r = L_{\pi(r)}$:
  $H_0=L_0=0$, $H_1=L_2=1$, $H_2=L_4=1$, $H_3=L_1=0$, $H_4=L_3=0$
- $M=1$; dyadic profile $d=(2,1,1,2,2)$
- Formula: coeff of $X^{u-r}$ is $d_r-d_{r-1}$ for $r\geq1$, constant term is $2d_0-d_{u-1}$
- $Q_L^\partial = (2\cdot2-2) + (1-2)X^4 + (1-1)X^3 + (2-1)X^2 + (2-2)X^1$
  $= 2 - X^4 + 0 + X^2 + 0 = 2 + X^2 - X^4$ (three nonzero terms, $K=3$)
- $Q_L^\partial(1) = 2+1-1 = 2 = 2^M = 2^1$ ✓
- Evaluate at $\gamma=6$: $6^2=36\equiv 10$, $6^4\equiv 9 \pmod{13}$.
  $Q(6)\equiv 2+10-9=3 \pmod{13}$. Nonzero — not admissible.

**Figure fig07 (boundary polynomial construction):** Three-panel figure for
Example 3.6. Left panel: bar chart of $H_r$ in residue order with plateaux shaded.
Middle panel: dyadic profile $d_r$. Right panel: $Q_L^\partial$ coefficients
(positive=green, negative=red, zero=absent). $K=3$ annotated by counting nonzero bars.

---

### §8. Integral factorization and orbit recovery [manuscript §4]

**Transfer polynomial** $\mathfrak{r}_{n,u} = 2X^z - 3$ in $\mathcal{A}$.
The resultant: $\operatorname{Res}(X^u-2,\, 2X^z-3) = \pm(3^u-2^n) = \mp D$.
So $\mathcal{A}/\mathfrak{r}_{n,u}\mathcal{A} \cong \mathbb{Z}/D\mathbb{Z}$,
and admissibility $\iff Q_L^\partial = \mathfrak{r}_{n,u} B$ for unique $B \in \mathcal{A}$.

**Repayment polynomial** $W = \sum_{k=0}^{u-1} 3^{u-1-k}(2X^z)^k$
satisfies $\mathfrak{r}_{n,u} W = D$ in $\mathcal{A}$ (geometric-series identity).
Hence $DB = [Q_L^\partial \cdot W]_{X^u = 2}$ gives $B$ by reduction.

**Orbit recovery (manuscript Lemma 4.3).** On an admissible bridge, the coefficients
$\eta_t$ of $B$ satisfy the recurrence $2^{1+a_t}\eta_{t+1} - 3\eta_t = 2^{M-L_t}$,
and $v_2(\eta_t) = M-L_t$. The values $x_t = \eta_t / 2^{M-L_t}$ are the positive
odd orbit members. This is a concrete orbit-recovery theorem: knowing $Q_L^\partial$
and $\mathfrak{r}$ fully determines the orbit.

**Figure fig08 (repayment circuit):** Flow diagram: input $Q_L^\partial$ →
multiply by $W$ in $\mathcal{A} = \mathbb{Z}[X]/(X^u-2)$ → divide by $D$ → output $B$.
Annotated with the repayment identity $\mathfrak{r} \cdot W = D$. Label the two checks:
integrality ($D \mid [QW]$) and orbit recovery ($\eta_t$ from $B$).

---

### §9. Gap packing and plateau complexity [manuscript §5]

**Gap divisibility (Lemma 5.3).** In temporal residue order, if $Q$ has a run of
$\ell$ consecutive zero coefficients, then $3^\ell \mid \beta_t$ at the adjacent
$B$-coefficient. Proof: iterate the coefficient recurrence. Geometrically: a run
of zero $q$'s in $Q$ forces the corresponding $B$-entry to be divisible by a high
power of 3.

**Packing inequality (Theorem 5.1).** The gap spacings $m_i$ between the $K$
plateau boundaries force:
$$\|B\|_p^p \geq \sum_{i=1}^K \frac{3^{pm_i}-1}{3^p-1} \geq \frac{K}{3^p-1}(3^{pu/K}-1).$$

**Asymptotic plateau complexity (Corollary 5.7).** For any family of hypothetical
cycles satisfying the required analytic bound (verified by Laurent's two-logarithm
estimate for coprime rows):
$$\liminf_{u \to \infty} \frac{K(L)}{\sqrt{u}} \geq \sqrt{\log_2 3} \approx 0.793.$$
This is a *necessary* condition on hypothetical cycle families — not a cycle-exclusion
theorem, but a complexity lower bound.

**Figure fig09 (gap and complexity):** Two-panel. Left panel: gap spacings diagram
on $(8,5,3)$ maximal bridge, showing $q_t$ zeros and the $3^{m_i}$ divisibility
constraints on adjacent $\beta_t$. Right panel: schematic $K/\sqrt{u}$ vs $\sqrt{u}$
with the $\sqrt{\log_2 3}$ threshold as a dashed white line; annotate the excluded
region below the line.

---

### §10. Low-rank exclusions [manuscript §6]

**Zero bridge (Proposition 6.2).** $Q_0^\partial = 1$ (constant polynomial), so
$Q_0^\partial(\gamma) = 1 \not\equiv 0 \pmod D$ for $D > 1$. Direct check: the
mechanical word has $M=0$, $d_r = 1$ for all $r$, giving $Q^\partial = 2d_0 - d_{u-1}
+ \sum_r(d_r-d_{r-1})X^{u-r} = 1$ after telescoping.

**Singleton bridges (Propositions 6.1 and 6.5).** A legal singleton $e_p$ (bridge
height 1 at position $p$ only) has $K=3$ and $Q_{e_p}^\partial = 2-X^{u-r_p}+X^{u-r_p-1}$
with $\|Q\|_1=4$. The finite packing inequality (Corollary 5.6 with $K=3$) forces
$3^{\lceil u/3 \rceil - 1} < (8/3\delta)$, where $\delta$ is controlled by Laurent's
estimate. With the Eliahou lower bound ($n \geq 17{,}087{,}915$), this closes the
singleton case entirely.

**Theorem 6.6.** No coprime-row cycle has a zero or singleton boundary polynomial.

**Figure fig10 (exclusions):** Side-by-side bar charts for $(8,5,3)$:
$Q_0^\partial$ (single bar at height 1), $Q_{e_2}^\partial$ (three bars at K=3),
and Example 3.6 $Q_L^\partial$ (three bars, K=3, but nonzero $Q(\gamma)$).
Annotate: why $K=1$ is immediately excluded; why $K=3$ is excluded by packing+Eliahou.

---

## Part III — Resonant Transfer: Transverse Connections

*Source: `resonant-transfer/resonant-transfer-results.md`, RT-R1 through RT-R15.*

### §11. The multi-row problem and the twisted-sheet ring [RT-R2]

Why the coprimality requirement? In Parts I–II, $\gcd(n,u)=1$ was used to ensure
$\mathscr{K}_{n,u}$ is a domain and $\gamma$ is a well-defined unit. For $d=\gcd(n,u)>1$,
the denominator factors: $D = D_0 \cdot S_d$ where $D_0 = 2^{n_0}-3^{u_0}$ and
$S_d = (D_0^d-\text{etc})/D_0$. A single Knight unit no longer captures the full structure.

**The twisted-sheet ring (RT-R2):**
$$\mathscr{K}_d = \mathbb{Z}[S,S^{-1},Y]\big/(S^d-1,\; Y^{u_0}-2S^k\big),$$
where $cu_0 + kz_0 = 1$ (Bézout). This is a free abelian group of rank $u = d u_0$
with basis $S^\sigma Y^r$, $0 \leq \sigma < d$, $0 \leq r < u_0$.

The **Knight intertwiner** $\Psi_d : \mathbb{Z}^u \to \mathscr{K}_d$ is unimodular,
and the element $h = 2S^c Y^{z_0} - 3$ satisfies $h \cdot \Psi_d(v) = \Psi_d(\mathcal{G}_a v)$.
The quotient: $\mathscr{K}_d/h\mathscr{K}_d \cong \mathbb{Z}/D\mathbb{Z}$ for all $d \geq 1$.

**Worked example (6,2).** $d=2$, $n_0=3$, $u_0=1$, $z_0=2$, $D_0=5$, $S_2=11$, $D=55$.
Bézout: $c \cdot 1 + k \cdot 2 = 1$ → $c=1, k=0$ (one solution). The ring becomes
$\mathscr{K}_2 = \mathbb{Z}[S,S^{-1},Y]/(S^2-1,\, Y-2) = \mathbb{Z}[S]/(S^2-1)$ since $Y=2$.
The two sheets are labeled by $S \in \{+1,-1\}$ (characters of $\mathbb{Z}/2\mathbb{Z}$).
The determinant: $|\det(m_h)| = D = 55$, confirming the quotient $\cong \mathbb{Z}/55\mathbb{Z}$.

**Figure fig11 (multi-sheet ring):** Schematic for $d=2$ ($(6,2)$ example).
Two horizontal layers (sheets $\sigma=0,1$) with basis elements $Y^r$ in each layer.
The element $h = 2S \cdot 4 - 3 = 8S - 3$ shown acting across sheets. The outer
sheet circuit (RT-R3.3) as a cyclic arrow between the two layers.

---

### §12. Inner-outer repayment [RT-R3]

**RT-R3:** In $\mathscr{K}_d$, the repayment equation $hW = D$ factors as:
$$W = W_\mathrm{in} \cdot W_\mathrm{out},$$
where $W_\mathrm{in} = \sum_{j=0}^{u_0-1} 3^{u_0-1-j} (2S^c Y^{z_0})^j$
(the inner geometric sum, closing one $u_0$-step period) and
$W_\mathrm{out} = \sum_{\ell=0}^{d-1} (\mathsf{U}S)^\ell \mathsf{V}^{d-1-\ell}$
(the outer sum, running around the $d$ sheets).

The coprime case ($d=1$) collapses to the single repayment polynomial from Part II.
For $d>1$: the repayment equation becomes the outer sheet circuit
$$\mathsf{U} U_{\sigma-1} - \mathsf{V} U_\sigma = Q_\sigma, \quad \sigma \pmod d,$$
whose Smith form is $\operatorname{diag}(1,\ldots,1,D)$ — precisely RT-R1's functorial
transfer circuit applied to the sheet index.

**Connecting back to RE.** The inner-outer factorization shows that the odd-phase
elimination (RE-R5) and the bridge gauge at the level of one fundamental period
($u_0$ odd steps) is the inner repayment, while the periodicity around $d$ copies
is the outer repayment. The two fit together to give the full copayment for any row.

---

### §13. The two-boundary complex [RT-R4]

**RT-R4:** Define the double boundary $\partial_d V = ((Y-1)V,\, (S-1)V)$ for $V \in \mathscr{K}_d$.
The sequence
$$0 \longrightarrow \mathscr{K}_d \xrightarrow{\partial_d} \mathscr{K}_d^2
  \xrightarrow{\delta} \mathscr{K}_d \longrightarrow 0,
\quad \delta(P,Q) = (S-1)P-(Y-1)Q,$$
is split exact. In particular, $V$ is reconstructed from its boundary pair $(Q_Y, Q_S)$:
$$V = J_Y Q_Y - 2 J_S Q_S, \quad J_Y Q_Y = (Y-1)V, \; J_S Q_S = (S-1)V.$$

**Primewise completeness.** A pair $(P,Q)$ is a boundary pair iff $(S-1)P = (Y-1)Q$.
The identity $J_Y(Y-1) - 2J_S(S-1) = 1$ is the primewise reconstruction certificate.

**Transverse connection.** In the coprime case, the $Y$-boundary component recovers
the polynomial boundary $Q_L^\partial$ from Part II (since $S=1$ on the single sheet).
The $S$-boundary component is new in the non-coprime case: it records how the profile
interacts across the $d$ sheets of the ring.

**What RT adds.** RT-R1 through RT-R4 establish that the machinery of bridge gauge,
repayment, and factorization works for all rows — not just coprime rows with a single
Knight unit. The transverse connection is the claim that the same obstruction class,
expressed via the full double boundary in $\mathscr{K}_d$, controls cycle admissibility
universally.

---

## §14. Scope and open questions

**Status table:**

| Result | Source | Status |
|--------|--------|--------|
| ML-R4: coker $A_w \cong \mathbb{Z}/D\mathbb{Z}$ | IA master module | Proved |
| RE-R1: obstruction class $\mathfrak{o}(w)$ | RE results | Proved |
| RE-R2: monodromy splitting | RE results | Proved |
| RE-R3: lifted height / Laurent section | RE results | Proved |
| RE-R4: Knight toric ring isomorphism | RE results | Proved |
| RE-R5: odd-phase elimination, bridge gauge | RE results | Proved |
| RE-R6: master class-level unification | RE results | Proved |
| Thm 3.1: boundary polynomial (primitive, injective, support=$K$, admissibility) | manuscript | Proved |
| Thm 3.1(4–5): orbit recovery, full support | manuscript | Proved |
| Thm 5.1: gap packing inequality | manuscript | Proved |
| Cor 5.7: asymptotic $K \geq \sqrt{\log_2 3}\sqrt{u}$ | manuscript | Proved (uses Laurent) |
| Thm 6.6: zero and singleton exclusions | manuscript | Proved (uses Eliahou+Laurent) |
| RT-R1–RT-R4: functorial transfer, twisted-sheet ring, inner-outer repayment, two-boundary complex | RT results | Proved |
| Lifted-cylinder cycle rigidity | RT open | Open |
| Uniform $\|B\|_p$ lower bound across all bridges | — | Open |
| Exclusion of all bridge families beyond singletons | — | Open |
| Non-coprime plateau analogue for the polynomial realization | — | Open |

**What the plateau bound does not say.** The $K \geq \sqrt{\log_2 3}\sqrt{u}$ bound
removes families with too few plateaux. It does not say that high-$K$ bridges are
abundant, or that any specific bridge is excluded. The missing step is to show
that the plateau constraint, combined with orbit recovery, forces a contradiction
with the Eliahou size bound across all remaining bridge families.

**Figure fig12 (proof roadmap):** Box dependency graph. Grey boxes: V1 results
(AB minimax, carry mismatch, triangular address). Blue boxes: RE results (RE-R1–R6).
Green boxes: polynomial realization results (Thm 3.1, Thm 5.1, Cor 5.7, Thm 6.6).
Orange boxes: RT results (RT-R2, RT-R3, RT-R4). Dashed-border boxes: open problems.
Arrows: dependencies.
