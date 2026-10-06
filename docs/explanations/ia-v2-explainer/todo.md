# IA V2 Explainer — Working Todo

> **Superseded drafting provenance.** The foundational expansion was governed
> by [`primer-reintegration-plan.md`](primer-reintegration-plan.md) and
> assembled into the canonical explainer on 2026-07-30. This older todo is
> retained to document the compact draft's development; its audience
> assumptions and open phases are not current.

Date opened: 2026-07-26 (reset 2026-07-26; expansion plan added 2026-07-26)

## Purpose

Build `ia-v2-explainer.md` that walks a reader from V1's serial-obstruction picture
through the Resonant Extension (RE) unification, the polynomial realization (V2
manuscript), and the Resonant Transfer (RT) multi-sheet framework.

Audience: undergraduate with basic abstract algebra. Assumes V1 parity-word formalism.
Collegial, not pedantic. Heavy visual emphasis.

---

## Status: Phases 0–6 Complete

The first full draft of `ia-v2-explainer.md` exists (14 sections, 12 figures).
Reviewer feedback: tone and diagrams are right; **level is too high** — new algebraic
objects (SNF, cokernel, Ext, quotient ring, p-adic valuation, toric ring, sheet
structure) are introduced cold. Each section needs a **primer subsection** that
defines the new concept before using it, with a micro-example or diagram.

The expansion plan below is the primary open work.

---

## Phase 7 — Concept Primers (one per section)

Each task below adds a "### New concept: [X]" subsection at the top of the section,
before the IA content, with a plain-language definition and a micro-example that
does NOT use the full IA machinery (keeps it small and clean).

### §2: Smith Normal Form and cokernel

- [ ] Primer: "What SNF does." An integer matrix $A$ can always be put into diagonal
  form $\mathrm{diag}(d_1,\ldots,d_n)$ by integer row/column operations. The last
  diagonal entry divides the determinant. The **cokernel** $\mathbb{Z}^n/\mathrm{im}(A)$
  is the quotient: how many distinct cosets? If SNF ends in $D$, there are $D$ of them.
  **Micro-example:** show a $3\times3$ matrix, its SNF with last entry $5$, and conclude
  coker $\cong \mathbb{Z}/5\mathbb{Z}$. Keep it $\leq 3\times3$.

- [ ] Primer: "What a class in the cokernel is." The class $[\mathbf{v}]$ of a vector
  $\mathbf{v}$ is the whole coset $\mathbf{v} + \mathrm{im}(A)$. It vanishes iff
  $\mathbf{v} \in \mathrm{im}(A)$, i.e., iff $A\mathbf{x} = \mathbf{v}$ has an
  integer solution. Show: for the $(5,3)$ matrix, $\mathbf{w}=(1,1,0,1,0)^T$ is not
  in $\mathrm{im}(A_w)$, confirming $[\mathbf{w}] \neq 0$.

- [ ] Figure `fig_snf_steps.png`: The $5\times5$ matrix $A_w$ for $(5,3)$ annotated
  with a sequence of elementary row/column operations that drive it toward diagonal form.
  Show at least two intermediate steps, ending at $\mathrm{diag}(1,1,1,1,5)$. Annotate:
  "the $5$ in the corner is exactly $D = 2^5-3^3$." Purpose: demystify SNF so the reader
  sees it as a finite algorithm, not magic.

### §3: Short exact sequences and module extensions

- [ ] Primer: "What a short exact sequence of groups is." Three groups $A \to B \to C$
  where the image of the left map = kernel of the right. Simplest example:
  $0 \to \mathbb{Z} \xrightarrow{\times 2} \mathbb{Z} \to \mathbb{Z}/2\mathbb{Z} \to 0$.
  The middle group $B$ "glues together" $A$ and $C$. Different glues give different $B$s.

- [ ] Primer: "Splitting and the extension class." The sequence splits if $B \cong A \oplus C$
  (no twist). If it doesn't split, the "twist" is measured by a number modulo $\gcd$
  of the group orders — in our case, modulo $D$. Keep abstract language minimal:
  "the extension class is a number mod $D$; it vanishes iff the middle object factors."

- [ ] Figure `fig_extension_twist.png`: 2D picture. Show $\mathbb{Z}_{3^u}$ as a vertical
  axis, $\mathbb{Z}_{2^n}$ as a horizontal axis. Non-split: the combined lattice is
  "sheared" — grid lines are tilted by $\rho(w)$. Split: the grid is orthogonal (direct sum).
  Show numerically for $(5,3)$: the shear is by $\rho=23$, and $23 \bmod 5 = 3 \neq 0$.

### §4: Polynomial quotient rings and the toric picture

- [ ] Primer: "What $\mathbb{Z}[Y]/(Y^u-2)$ is." A polynomial ring where we replace
  $Y^u$ with $2$ anywhere. So $Y^5 = 2$, $Y^6 = 2Y$, $Y^{10} = 4$, etc.
  Every element reduces to degree $\leq u-1$. Show 2–3 reductions in
  $\mathbb{Z}[Y]/(Y^3-2)$: e.g., $Y^4 = Y\cdot Y^3 = 2Y$, $Y^7 = 4Y$.

- [ ] Primer: "What adding the second constraint $Y^n=3$ does." In $\mathbb{Z}[Y]/(Y^u-2)$,
  also set $Y^n=3$. Since $Y^n$ reduces to a degree $< u$ element via the first constraint,
  the second constraint fixes the value of that element. For coprime $(n,u)$ this
  pins $Y$ to a unique class mod $D$.

- [ ] Primer: "Laurent polynomials in one sentence." $\mathbb{Z}[Y,Y^{-1}]$ allows
  negative powers. Once $Y^u=2$ is imposed, $Y^{-1}$ is just $Y^{u-1}/2$. We need
  negative exponents because the bridge heights $\mathfrak{h}_t$ in the Laurent section
  $\mathcal{P}_L = \sum Y^{-\mathfrak{h}_t}$ can be large.

- [ ] Figure `fig_quotient_ring_clock.png`: Draw a "5-position clock" for
  $\mathbb{Z}[Y]/(Y^5-2)$: positions $1, Y, Y^2, Y^3, Y^4$ going clockwise, with
  $Y^5 = 2$ wrapping back. Then show that $Y^8 = Y^3 \cdot Y^5 = 2Y^3$ lands at
  position $Y^3$ with a coefficient $2$. The second constraint $Y^8 \equiv 3$ then
  forces $2Y^3 \equiv 3$, i.e., $Y^3 \equiv 3/2 \pmod{13}$. The two constraints
  together pin the value of $Y$ to a unique element ($\gamma=6$) modulo $D=13$.

### §5: Lattices and cosets

- [ ] Primer: "What a weighted lattice is." $\Lambda_L = D_L^{-1}\mathbb{Z}^u$ is the
  set of vectors $y \in \mathbb{Q}^u$ with $2^{L_t}y_t \in \mathbb{Z}$ for each $t$.
  For bridge $L=(0,0,1,0,0)$: $y_2$ must be a half-integer, all others integers. The
  lattice is "finer" where the bridge is taller. Show a 2D picture ($u=2$, one lifted step).

- [ ] Primer: "What the coset $[2^{-L}]$ means." The vector $2^{-L} = (2^{-L_0},\ldots,2^{-L_{u-1}})$
  lives in $\Lambda_L$. Evaluating the character $\lambda_a$ on this coset gives $F(L)$.
  Analogy: "the character of a coset element is like the 'residue' of $F(L)$ mod $D$ —
  it reads off which class we are in without revealing the full representative."

### §6: Multiple coordinates of one object

- [ ] Primer: "What it means for different objects to be realizations of one thing."
  Analogy: the number $3$ can be written as `III`, `11_2`, `3_{10}`. All look different;
  all mean the same abstract thing. The obstruction class $\mathfrak{o}(w)$ is one element
  of $\mathbb{Z}/D\mathbb{Z}$, described six different ways. Keep short (one paragraph).

### §7: Discrete derivative and primitive polynomial

- [ ] Primer: "What the content of a polynomial is." The content $\mathrm{cont}(Q)$ is
  the GCD of all coefficients. $\mathrm{cont}(6X^2+4X-2)=2$. A polynomial is
  **primitive** if $\mathrm{cont}=1$. This matters because $D$ must divide $Q(\gamma)$;
  a common factor in the coefficients would create a false admissibility signal.

- [ ] Primer: "What a plateau is." A plateau in a step function is a maximal constant run.
  For cyclic height profile $H_r=(0,1,1,0,0)$: the runs are $\{0,0,0\}$ (wrapping) and
  $\{1,1\}$ — two plateaux, $K=2$. Count plateaux by counting "jumps" in the cyclic profile.

- [ ] Primer: "What the twisted discrete derivative does." The ordinary discrete derivative
  $\Delta f(r) = f(r)-f(r-1)$ marks the transitions. Here we apply this to the dyadic
  profile $d_r$ and encode the result as polynomial coefficients: jump at position $r$
  becomes the coefficient of $X^{u-r}$. A plateau (flat run, zero jump) contributes a
  zero coefficient.

- [ ] Figure `fig_height_to_poly.png`: Three-panel pipeline for a small example ($u=4$,
  bridge $L=(0,1,1,0)$). Panel 1: height profile $H_r=(0,1,1,0)$ as a step function.
  Panel 2: dyadic profile $d_r=2^{M-H_r}=(2,1,1,2)$ and the jumps $d_r-d_{r-1}$
  at each position. Panel 3: boundary polynomial $Q_L^\partial$ with nonzero bars at
  jump positions only. Annotate: "jump at $r$ → coeff of $X^{u-r}$; flat → zero coeff."
  Connect panels with arrows.

### §8: Resultant and 2-adic valuation

- [ ] Primer: "What the resultant of two polynomials is." $\mathrm{Res}(f,g)=0$ iff
  $f$ and $g$ share a common root. It is computed as a determinant (the Sylvester matrix).
  For our purposes: $\mathrm{Res}(X^u-2,\, 2X^z-3) = \pm D$. This means $2X^z-3$ has
  no root in common with $X^u-2$ over $\mathbb{Q}$ — their product relation "reaches $D$."
  Toy example: $\mathrm{Res}(X^2-2,\, 2X-3)$: Sylvester matrix is $3\times3$, determinant
  $= 4\cdot(-2)-(-3)^2\cdot1 = -8-9 \cdot\ldots$. Show a concrete $3\times3$ Sylvester
  calculation.

- [ ] Primer: "What the 2-adic valuation $v_2(m)$ is." $v_2(m)$ counts how many times
  $2$ divides $m$: $v_2(12)=2$ (since $12=4\cdot3$), $v_2(7)=0$, $v_2(0)=+\infty$.
  In orbit recovery: $v_2(\eta_t) = M-L_t$ says the coefficient $\eta_t$ is divisible
  by exactly $2^{M-L_t}$ — the bridge height at step $t$ controls how "even" the
  orbit entry is before dividing out.

- [ ] Figure `fig_2adic_depth.png`: A vertical "depth" diagram for integers 1–16:
  depth 0 = odd (1,3,5,7,9,11,13,15), depth 1 = $2\times$odd (2,6,10,14),
  depth 2 = $4\times$odd (4,12), depth 3 = $8\times$odd (8), depth 4 = 16.
  Annotate one example from orbit recovery: $M=2$, $L_t=1$, so $\eta_t$ sits at
  depth $\geq 1$ and $x_t = \eta_t/2$ is the odd orbit entry.

### §9: $\ell^p$ norms and gap packing

- [ ] Primer: "What $\|B\|_p^p$ means for a polynomial." If $B=\sum \eta_r X^r$,
  then $\|B\|_p^p = \sum_r |\eta_r|^p$. For $p=1$: sum of absolute values.
  Show: $B=2+3X+X^2$ has $\|B\|_1=6$, $\|B\|_2^2=14$.

- [ ] Primer: "Laurent's two-logarithm theorem in one sentence." Laurent's theorem gives
  an analytic upper bound on the translation numerator $F(L)$ for admissible bridges,
  using the theory of linear forms in two logarithms. For coprime rows this supplies the
  bound on $F(L)/D$ used in Cor 5.7. No proof needed; just: "Laurent bounds how large
  $F(L)$ can be relative to $D$, and Cor 5.7 converts this into a floor on $K$."

- [ ] Figure `fig_gap_recurrence_tree.png`: For Example 3.6 on $(8,5,3)$: horizontal
  timeline of 5 positions ($t=0,\ldots,4$). Mark occupied sources (nonzero $q_t$) with
  colored bullets at $t=0,2,3$ (the three nonzero positions of $Q_L^\partial=2+X^2-X^4$
  in temporal order). Label the zero-source run at $t=1$ with "length $\ell=1$: forces
  $3^1 \mid \eta$ at adjacent source." Draw the forcing arrows. Annotate $\eta_t$ values
  next to each position.

### §10: Eliahou bound and exclusion chain

- [ ] Primer: "What the Eliahou bound says." Any nontrivial Collatz cycle with $u$ odd
  steps has $n \geq 17{,}087{,}915$, hence $u \geq u_{\min}(n)$. (Eliahou 1993.) This
  is a hard lower bound on cycle length — not a proof of impossibility, but it means
  any hypothetical cycle is very long, with many odd steps.

- [ ] Primer: "The exclusion chain for singletons." The argument has three links:
  (1) packing bound → $\|B\|_1 \geq f(u)$ for $K=3$;
  (2) Eliahou → $u \geq u_{\min}$, so $f(u_{\min})$ is very large;
  (3) the analytic bound from Laurent → $\|B\|_1$ cannot exceed a certain function of $D$.
  For large enough $u$, (1)+(2) exceed (3): contradiction. Make the logical chain visible.

### §11: Sheet structure and non-coprime rows

- [ ] Primer: "What $d=\gcd(n,u)$ changes." For coprime rows, one fundamental period
  covers the full orbit. For $d>1$: the row $(n,u) = d\cdot(n_0,u_0)$; the orbit has
  $d$ equivalent "sheets," each a copy of the fundamental period. Show: $(6,2)$ is
  $2\times(3,1)$, so the orbit repeats the $(3,1)$ pattern twice with a sheet flip.

- [ ] Primer: "Why $D$ factors." $D=2^n-3^u=(2^{n_0})^d-(3^{u_0})^d$ factorizes as
  $a^d-b^d=(a-b)(a^{d-1}+a^{d-2}b+\cdots+b^{d-1})$. For $(6,2)$:
  $2^6-3^2=(2^3-3^1)(2^3+3^1)=5\cdot11=55$. Show the algebra explicitly.

- [ ] Primer: "What the $S$ coordinate does." In $\mathscr{K}_d$, $S$ is a formal variable
  with $S^d=1$ — it tracks which of the $d$ sheets you are on. Multiplication by $S$ shifts
  the sheet index by 1 (cyclic). For $d=2$: $S=+1$ on sheet 0, $S=-1$ on sheet 1.

- [ ] Figure `fig_sheet_necklace.png`: Two parallel horizontal tracks (Sheet 0: $S=+1$;
  Sheet 1: $S=-1$) for $(6,2)$. Each sheet has basis element $Y^0=1$ (since $Y=2$ in this
  ring, the basis collapses to scalars). Show $h=8S-3$ acting: on sheet 0,
  $h\cdot1=8(+1)-3=5=D_0$; on sheet 1, $h\cdot1=8(-1)-3=-11=-D_{\mathrm{cof}}$.
  Product $5\cdot11=55=D$. Annotate clearly: the two sheets capture the two factors of $D$.

### §12: Factored geometric series

- [ ] Primer: "The inner geometric sum as a cofactor." $W_{\mathrm{in}}$ is the cofactor
  that closes one fundamental period. The identity $h\cdot W_{\mathrm{in}} = \mathsf{U}S-\mathsf{V}$
  is the same as the coprime repayment identity $(2X^z-3)W=D$ from Part II, but one
  level up: it "closes" one $u_0$-step block instead of the full $u$-step orbit.
  Show the analogy: coprime case $d=1$ collapses $W_{\mathrm{out}}=1$ and
  $\mathsf{U}S-\mathsf{V} \to 2^{n_0}-3^{u_0} = D_0 = D$.

### §13: Exact sequences and boundary maps

- [ ] Primer: "What a split exact sequence is." An exact sequence $0\to A\to B\to C\to0$
  splits if $B \cong A\oplus C$ — the middle object has no "twist." The sequence in RT-R4
  splits because explicit reconstruction operators $J_Y,J_S$ are given. The key fact:
  "we can reconstruct $V$ from its boundary pair $(Q_Y,Q_S)$, which is exactly what
  splitting means in practice."

- [ ] Primer: "What $(Y-1)V$ measures." Multiplying by $(Y-1)$ takes a discrete
  difference in the $Y$-direction: $(Y-1)\sum v_r Y^r = \sum v_r(Y^{r+1}-Y^r)$ —
  the "transition profile" in the $r$-index. Similarly $(S-1)V$ is the transition in the
  sheet direction. Together they encode the full "boundary" of $V$ on the $Y$-$S$ grid.

---

## Phase 8 — New Primer Figures

Summary of all new figures needed for Phase 7:

| File | Section | Content | Status |
|------|---------|---------|--------|
| `fig_snf_steps.png` | §2 | $A_w$ for $(5,3)$ → SNF reduction steps → $\mathrm{diag}(1,1,1,1,5)$ | [ ] |
| `fig_extension_twist.png` | §3 | 2D lattice: non-split (sheared) vs split (direct sum) for monodromy | [ ] |
| `fig_quotient_ring_clock.png` | §4 | 5-clock for $\mathbb{Z}[Y]/(Y^5-2)$; overlay $Y^8=3$ → $\gamma=6$ | [ ] |
| `fig_weighted_lattice.png` | §5 | 2D lattice $\Lambda_L$ with bridge scaling; coset structure | [ ] |
| `fig_height_to_poly.png` | §7 | Step function → jumps → $Q_L^\partial$ coefficients pipeline | [ ] |
| `fig_2adic_depth.png` | §8 | Vertical depth diagram for $v_2(m)$; orbit entry depth | [ ] |
| `fig_gap_recurrence_tree.png` | §9 | Timeline + zero-run forcing for gap divisibility | [ ] |
| `fig_sheet_necklace.png` | §11 | Two-sheet diagram for $(6,2)$; $h=8S-3$ across sheets | [ ] |

**Priority for figure generation:**
1. `fig_height_to_poly.png` — §7 construction is the workhorse of Part II
2. `fig_snf_steps.png` — SNF is the gateway concept for all of Part I
3. `fig_2adic_depth.png` — $v_2$ appears immediately in orbit recovery
4. `fig_sheet_necklace.png` — sheet structure is the gateway for Part III
5. `fig_quotient_ring_clock.png` — toric ring intuition
6. `fig_extension_twist.png` — §3 monodromy is currently most abstract
7. `fig_gap_recurrence_tree.png` — gap packing already has fig09
8. `fig_weighted_lattice.png` — §5 is the most technical, least bottlenecking

---

## Phase 9 — Retrofit Existing Figures

Some existing figures can be enhanced with primer annotations:

- [ ] `fig02_cokernel_matrix.png`: Add an inset showing the 5 cosets as labeled groups —
  ground the cokernel picture so the reader sees "these 5 blocks are the 5 cosets."
- [ ] `fig07_boundary_polynomial.png`: Add an arrow between the middle panel ($d_r$)
  and the right panel ($Q_L^\partial$ coefficients) labeled "these are the jumps of $d_r$."

---

## Phase 10 — Draft Primer Subsections

After figures are generated, draft the actual prose subsections and insert them into
`ia-v2-explainer.md`. Order matches Phase 8 priority.

- [ ] §2 primer: SNF + cokernel (with `fig_snf_steps.png`)
- [ ] §7 primer: discrete derivative + plateaux (with `fig_height_to_poly.png`)
- [ ] §8 primer: resultant + $v_2$ (with `fig_2adic_depth.png`)
- [ ] §11 primer: sheet structure + $D$ factorization (with `fig_sheet_necklace.png`)
- [ ] §3 primer: short exact sequences + splitting (with `fig_extension_twist.png`)
- [ ] §4 primer: quotient rings + Laurent (with `fig_quotient_ring_clock.png`)
- [ ] §9 primer: norms + gap recurrence (with `fig_gap_recurrence_tree.png`)
- [ ] §5 primer: weighted lattice + coset character
- [ ] §6 primer: multiple coordinates (no figure needed, one paragraph)
- [ ] §10 primer: Eliahou bound + exclusion chain
- [ ] §12 primer: factored geometric series
- [ ] §13 primer: split exact sequences + boundary maps

---

## Phases 0–6 (Complete)

- [x] Create folder `docs/explanations/ia-v2-explainer/`
- [x] Seed and reset outline and todo (scoped to correct arc: ABC → RE → polynomial → RT)
- [x] Rewrite `generate_figures.py` with 12-figure set
- [x] Fix all matplotlib mathtext compatibility issues
- [x] Verify all 12 figures generate cleanly
- [x] Fix wrong formula in outline §7 ($Q_L^\partial=2-X+X^3$ → $2+X^2-X^4$)
- [x] Read canonical symbol document; confirm manuscript notation in use
- [x] Draft `ia-v2-explainer.md` — full 14-section draft (1059 lines, 12 figures)
- [x] Proof-read Knight unit verification in §4

---

## Original 12 Figures (All Done)

| File | Section | Content |
|------|---------|---------|
| `fig01_arc_overview.png` | §1 | V1 serial → RE unified → polynomial / multi-sheet |
| `fig02_cokernel_matrix.png` | §2 | $A_w$ for $(5,3)$; coker annotation |
| `fig03_monodromy_splitting.png` | §3 | Non-split vs split extension |
| `fig04_knight_orbit.png` | §4 | Powers of $\gamma=6$ mod 13 |
| `fig05_lifted_height.png` | §5 | Mechanical vs bridge lifted heights |
| `fig06_five_faces.png` | §6 | Hub-and-spoke: six realizations |
| `fig07_boundary_polynomial.png` | §7 | $H_r$, $d_r$, $Q_L^\partial$ for Example 3.6 |
| `fig08_repayment_circuit.png` | §8 | Repayment flow $Q\to W\to D^{-1}\to B$ |
| `fig09_gap_complexity.png` | §9 | Gap spacings + $K/\sqrt{u}$ threshold |
| `fig10_exclusions.png` | §10 | Zero, singleton, Example 3.6 comparison |
| `fig11_multisheet_ring.png` | §11 | Two-sheet $\mathscr{K}_2$ for $(6,2)$ |
| `fig12_proof_roadmap.png` | §14 | Dependency graph V1→RE→polynomial→RT |
