# IA V2 Explainer — Foundational Expansion Plan

Date: 2026-07-28; implementation checkpoint updated 2026-07-30
Status: expanded assembly complete; three foundational visual rebuilds pending

The accepted §2 pilot and the complete standalone replacements for §§1 and
3–14 were assembled into the canonical explainer on 2026-07-30. The source
set remains under [`primers/`](primers/README.md), and the compact
preassembly draft is preserved under [`archive/`](archive/README.md). The
expanded document is approximately 25,000 words, within the scale established
below. The quotient-ring, weighted-lattice, and $p$-adic foundational figure
rebuilds remain open final-refinement gates.

This plan responds to the loss of foundational exposition during the
mathematical correction pass. The corrected theorem statements, hypotheses,
scope boundaries, and figures remain the mathematical baseline. The next pass
must turn that accurate compact draft into a full explanation for a colleague
whose background is limited to the basic ideas of groups and rings and ordinary
linear algebra.

The presentation benchmark is
`docs/explanations/integer-admissibility-explainer.md` (the V1 explainer).
The target is not a collection of short primer boxes. Foundations must be
worked into the argument of every section, at the pace needed to make the
objects and deductions intelligible.

If approved, this file supersedes the primer-expansion phases in the folder’s
older `todo.md` and `outline.md`. Those files remain historical drafting
provenance; several of their proposed explanations and figures contain claims
corrected in the current draft.

## 1. Reader contract

The finished document may assume that the reader:

- understands matrices, matrix multiplication, determinants, bases, and
  systems of linear equations over $\mathbb R$ or $\mathbb Q$;
- has the basic idea of a group and a ring;
- is comfortable with integer divisibility and elementary modular arithmetic;
- can follow a displayed derivation when every symbol and operation has been
  introduced.

It must not assume prior knowledge of:

- integer lattices as modules, unimodular transformations, Smith normal form,
  cokernels, or invariant factors;
- modules over $\mathbb Z[T]$, exact sequences, splitting, or
  $\operatorname{Ext}^1$;
- ideals, quotient-ring normal forms, Laurent rings, resultants, or
  evaluation-kernel arguments;
- $p$-adic valuations, $p$-adic absolute values, or $p$-adic numbers;
- coefficient norms, support arguments, convex packing, little-$o$ notation,
  or limit inferiors;
- group rings, formal cyclic variables, character decompositions,
  complexification, or augmentation maps;
- chain complexes, boundary and compatibility maps, split exactness,
  commuting squares, or primewise routing.

The document remains a sequel to V1, but it should begin with a substantial
handoff that recalls the cycle equation, the roles of $D$ and $\rho(w)$,
rooting and rotation, integer admissibility, mechanical words, and legal
bridges. It may refer to V1 for full derivations, but it must not require the
reader to reconstruct V2 notation from memory.

## 2. Presentation standard taken from V1

The V1 explainer succeeds when it:

1. introduces an object before using its notation;
2. explains the problem the object is meant to solve;
3. derives the relevant formula in visible steps;
4. follows one exact example far enough to expose the mechanism;
5. states what the result proves and what it does not prove;
6. places advanced terminology after the elementary mechanism, often in a
   short note or footnote;
7. uses figures to show a transformation, recurrence, or geometric relation
   already established in the prose.

The V2 expansion should use the same cadence. “Clear and undecorated” means
direct sentences, exact examples, and restrained terminology. It does not mean
brief.

The following should be avoided:

- classroom exercises, checkmarks, quizzes, or conversational encouragement;
- analogies that replace the mathematical map they are supposed to explain;
- phrases such as “the whole story,” “just think of,” or “it is easy”;
- a glossary definition standing in for an explanation in the section where
  the concept is used;
- a theorem appearing immediately after a one-paragraph “primer” when the
  reader still lacks the intervening mechanism;
- word-box figures that merely repeat prose.

## 3. Standard architecture for a technical section

Each technical section should normally contain the following sequence, with
ordinary descriptive headings rather than a detachable primer sidebar:

1. **Handoff.** State what the previous section supplied and what remains
   inaccessible.
2. **Foundation.** Introduce the new algebraic or analytic object from the
   reader’s assumed background.
3. **Small exact model.** Work one low-dimensional example that isolates the
   new operation.
4. **IA construction.** Define the actual RE, V2, or RT object and translate
   the small model into the project notation.
5. **Derivation.** Show the identities needed for the result, rather than
   presenting only the final theorem.
6. **Running example.** Continue row $(5,3)$, $(8,5,3)$, or $(6,2)$ as
   appropriate.
7. **Interpretation and boundary.** Say what information this coordinate
   retains, what it discards, and the exact status of the conclusion.
8. **Figure.** Use a diagram only where the visual operation is clearer than
   prose, and state in the caption what the reader should inspect.

Not every section needs all eight as separately named subsections. The order is
the important part.

## 4. Scale and section budgets

The current draft is approximately 7,800 words. V1 is approximately 16,000
words. The requested V2 scale is three to four times the current draft, so the
working target is **24,000–30,000 words**. The ranges below are pacing guides,
not quotas.

| Section | Current words | Target words | Primary expansion |
|---|---:|---:|---|
| §1 Orientation | 544 | 1,250–1,500 | V1 handoff and reader map |
| §2 Cyclic operator | 526 | 1,700–2,100 | integer linear algebra, SNF, cokernel |
| §3 Monodromy | 458 | 1,600–2,000 | modules, exact sequences, integral splitting |
| §4 Knight ring | 383 | 1,700–2,100 | ideals, quotient/Laurent rings, evaluation |
| §5 Bridge gauge | 572 | 1,700–2,100 | lattices, cosets, rescaling, lifted height |
| §6 Six realizations | 547 | 1,000–1,300 | exact identifications and retained geometry |
| §7 Boundary polynomial | 539 | 1,700–2,100 | profiles, discrete boundary, content |
| §8 Integral quotient | 329 | 2,000–2,500 | resultant/index, two quotients, $p$-adics |
| §9 Gap packing | 404 | 2,200–2,700 | $3$-adic forcing, norms, convexity, asymptotics |
| §10 Low-rank exclusions | 493 | 1,600–2,000 | proof architecture and imported bounds |
| §11 Twisted sheets | 621 | 2,200–2,700 | formal sheets, characters, extensions |
| §12 Green factorization | 442 | 1,500–1,900 | geometric cofactors and two-scale inverse |
| §13 Two boundaries | 737 | 2,200–2,700 | gradient/curl, exactness, reconstruction |
| §14 Scope and notation | 1,008 | 1,600–2,000 | status literacy, glossary, reading paths |

This produces an overall range of approximately 24,000–30,000 words without
adding unrelated history or tutorial exercises.

## 5. Section-by-section foundation map

### §1. Orientation and V1 handoff

Add:

- a concise reconstruction of the composed branch map
  $T_w(x)=(3^u x+\rho(w))/2^n$ and the cycle coordinate
  $x=\rho(w)/D$;
- the difference between a branch-labeled rational cycle and an integer
  Collatz cycle;
- the roles of row, rooted word, necklace, canonical root, mechanical word,
  and legal bridge;
- a precise statement of which V1 constructions enter the RE unification and
  which remain separate;
- a reading map explaining why Parts I, II, and III change coordinates.

Do not repeat the full V1 parity-word derivation. Give enough of the derivation
that the notation in §2 has a live meaning, then link to V1.

### §2. Integer linear maps, Smith form, and the obstruction class

Build the section from ordinary linear algebra to integer linear algebra:

- explain why solving $Ax=b$ over $\mathbb Z$ is different from solving it over
  $\mathbb Q$;
- define integer lattices and the image lattice $A\mathbb Z^n$;
- define the allowed unimodular row and column operations, including why they
  preserve the integer problem;
- state Smith normal form with the divisibility chain
  $d_1\mid d_2\mid\cdots\mid d_n$;
- derive
  $\operatorname{coker}A\cong\bigoplus_i\mathbb Z/d_i\mathbb Z$ for a
  full-rank square matrix;
- explain determinant as the index of the image lattice and why determinant
  alone does not normally determine the cokernel;
- show why the special Smith form
  $\operatorname{diag}(1,\ldots,1,D)$ leaves one obstruction coordinate;
- define a cokernel class and prove that its vanishing is equivalent to an
  integral solution of $Ax=b$;
- only then introduce $A_w$, $\mathfrak o(w)$, the carry representative, and
  the row $(5,3)$ example.

The small model should use a $2\times2$ integer matrix whose row and column
operations can be displayed completely. The $(5,3)$ matrix should then show
how the same mechanism appears in the real object.

### §3. Modules, extensions, and integral splitting

Add:

- a module as an abelian group carrying a ring action;
- the concrete equivalence between a $\mathbb Z[T]$-module and an abelian
  group with one distinguished endomorphism;
- invariant submodule and quotient module in the triangular matrix;
- exactness as the three conditions injective, image equals kernel, and
  surjective;
- splitting as an invariant complement, not merely a vector-space
  diagonalization;
- why the matrix always splits over $\mathbb Q$ but may fail over
  $\mathbb Z$;
- the unipotent shear calculation
  $\rho\mapsto\rho-Dx$ before introducing extension-class language;
- $\operatorname{Ext}^1$ only after the reader has seen that it classifies
  the possible integral shears modulo $D$ in this case.

The section should not attempt a general construction of derived functors.
Its job is to make the specific extension class and its vanishing criterion
intelligible.

### §4. Quotient rings, Laurent units, and evaluation

Add:

- polynomial congruence modulo an ideal and the difference between quotienting
  by one relation and by two relations;
- normal forms in $\mathbb Z[Y]/(Y^u-2)$;
- the distinction between the polynomial quotient and the Laurent quotient;
- why $Y$ is a unit in the Laurent ring and what this implies for $2=Y^u$;
- ideals as the set of algebraic consequences of imposed relations;
- Bézout on the exponents and how it produces the distinguished unit;
- the evaluation homomorphism, its kernel, and the relevant use of the first
  isomorphism theorem;
- the exact scope of the isomorphism
  $\mathscr K_{n,u}\cong\mathbb Z/D\mathbb Z$.

Use a small reduction example first, then carry row $(8,5,3)$ through the two
relations and the evaluation $\gamma=6$. Do not describe division by $2$
inside the polynomial quotient as if it were already an integer operation.

### §5. Weighted lattices, bridge rescaling, and the Laurent section

Add:

- a lattice from a chosen basis and a sublattice/image lattice;
- diagonal rescaling by powers of $2$;
- why a taller bridge coordinate produces a finer rational lattice;
- cosets of $\mathcal G_a\Lambda_L$ and what information a coset retains;
- legal bridge conditions before any property that uses them;
- temporal order versus residue order and why coprimality gives a
  permutation;
- lifted determinant height as an exponent lift, followed by the Laurent
  section;
- the mechanical source character as a linear functional and the precise
  sense in which it descends to the obstruction coordinate.

If “$2$-adic” appears here, give a one-sentence forward reference to the full
valuation discussion in §8 rather than treating the term as self-explanatory.

### §6. Six class-level realizations

Replace the numeral/notation analogy with the actual mathematical structure:

- identify the maps or isomorphisms connecting each realization;
- state any unit rescaling explicitly;
- distinguish equality of classes from equality of representatives;
- explain why vanishing is shared while positivity, support, carry bounds, and
  rooted information are not;
- give one short passage on when a change of coordinate is useful in
  mathematics.

This section should synthesize Part I rather than introduce another large
technical primer.

### §7. Profiles, discrete boundaries, and primitive polynomials

Add:

- the conversion from temporal bridge coordinates to residue order;
- maximal constant intervals in a **linear** sequence and why the endpoints
  are not identified;
- the dyadic profile as a monotone recoding of height;
- ordinary discrete differences before the twisted closing coefficient;
- why $K-1$ interior transitions plus the closing coefficient give support
  size $K$;
- polynomial content as the gcd of coefficients;
- unimodular boundary transformation and why it preserves content;
- lossless reconstruction, including what data fix the additive/scale
  ambiguity.

Run Example 3.6 through each stage without restarting the example in separate
primer and theorem passages.

### §8. Resultants, integral quotients, and the $p$-adic viewpoint

This section needs the largest foundational expansion in Part II.

Add:

- multiplication by a polynomial as an integer matrix on the finite free
  module $\mathcal A=\mathbb Z[X]/(X^u-2)$;
- the resultant as the determinant of that multiplication map in this
  setting, with the root/common-factor interpretation as a secondary view;
- determinant/index and why resultant $\pm D$ produces a unique integral
  quotient for an input in the appropriate kernel;
- the geometric cofactor identity
  $\mathfrak r_{n,u}W=D$ derived term by term;
- the separate inputs and conclusions for
  $B_{Q_L^\partial}$ and $B_{\mathcal V_L}$.

The valuation foundation must include:

- unique prime factorization and
  $v_p(m)$ as the exponent of $p$ in a nonzero integer;
- extension to rational numbers and the convention $v_p(0)=+\infty$;
- the laws
  $v_p(xy)=v_p(x)+v_p(y)$ and
  $v_p(x+y)\geq\min(v_p(x),v_p(y))$;
- the $p$-adic absolute value $|x|_p=p^{-v_p(x)}$;
- $p$-adic closeness: two integers are close when their difference is
  divisible by a high power of $p$;
- a $p$-adic number as a limit in that metric, with one concrete compatible
  residue sequence;
- an explicit statement that the orbit-recovery coefficients are ordinary
  integers being examined through $v_2$; the theorem does not require the
  reader to manipulate general $2$-adic numbers;
- why the equality $v_2(\eta_t)=M-L_t$, rather than only a divisibility lower
  bound, makes the rescaled $x_t$ odd.

### §9. $3$-adic forcing, norms, convex packing, and asymptotics

Add:

- reuse of the valuation laws with $p=3$;
- coefficient extraction in temporal residue order;
- a line-by-line iteration of the zero-source recurrence;
- why full support is needed to turn divisibility into a size bound;
- support and $\ell^p$ norms as properties of the coefficient vector;
- the geometric-series contribution from one zero run;
- convexity/Jensen’s inequality for the fixed total spacing
  $\sum_i m_i=u$;
- the difference between the finite packing inequality and an asymptotic
  corollary;
- the meanings of $\delta$, $O(\cdot)$, $o(\cdot)$, and $\liminf$ in the
  exact statement used here;
- the role of Laurent’s two-logarithm estimate: it controls the small
  linear form and verifies the hypothesis on $\delta$; it does not upper-bound
  $F(L)$ or an orbit member.

The current symbolic gap figure should remain conditional on least-period
admissibility. Example 3.6 may illustrate construction but must not be used as
a gap-divisibility witness.

### §10. Zero and singleton proof architecture

Add:

- why zero and singleton bridges are the first support ranks;
- the direct zero-boundary calculation, including the trivial $(1,2)$
  exception;
- temporal versus residue indexing for a singleton;
- primitivity and least period as the gateway to full support;
- the finite inequality before introducing imported lower bounds;
- a careful explanation of what Eliahou’s cycle-length bound supplies;
- a careful explanation of what Laurent’s lower bound for
  $n\log2-u\log3$ supplies;
- the separate noncoprime geometric-cofactor argument.

The section should read as two proof architectures with a shared opening, not
as one chain that silently changes domain.

### §11. Formal sheets, integral bases, and character coordinates

Add:

- what $d=\gcd(n,u)$ does to the residue traversal;
- reduced rows and the fact that legal reduced blocks may differ;
- the formal cyclic group basis
  $1,S,\ldots,S^{d-1}$ with $S^d=1$;
- a group-ring interpretation sufficient to explain multiplication by $S$;
- the twisted relation $Y^{u_0}=2S^k$ and how the closing $Y$-step both
  doubles and changes sheet;
- the fact that $S$ is a unit but $Y$ is not generally a unit in
  $\mathscr K_d$;
- the integral basis $S^\sigma Y^r$ and the rank count $du_0=u$;
- multiplication by $h$ as an integer matrix;
- complexification as a change of scalars, followed by character
  diagonalization;
- why a character value $S=\zeta$ is not an integral sheet basis vector;
- the non-unimodular nature of the character change of basis;
- augmentation $S\mapsto1$, the cofactor, the exact extension, and the
  criterion for integral splitting.

At the Part III entrance, add a compact coefficient-regime table:

| Object | What changes | What it is used for |
|---|---|---|
| $\mathscr K_d$ | integral coefficients | representatives, Smith form, divisibility |
| $\mathscr K_d\otimes\mathbb Q$ | rational division allowed | the inverse $W/D$ |
| $\mathscr K_d\otimes\mathbb C$ | character coordinates allowed | block diagonalization and determinant |
| $\mathscr K_d/h\mathscr K_d$ | finite integral quotient | the obstruction class |

State that extending scalars helps analyze multiplication by $h$ but does not
preserve the finite torsion obstruction as an integral object. Also type the
maps explicitly: $\Psi_d$ is a unimodular $\mathbb Z$-module isomorphism and
basis permutation, not a ring homomorphism; $m_h$ is multiplication by $h$
viewed as a $\mathbb Z$-linear endomorphism.

For general $u_0$, a character $S=\zeta$ leaves a $u_0$-dimensional
$Y$-block, whose determinant is
$\pm(\mathsf U\zeta-\mathsf V)$. Only in the worked $(6,2)$ example,
where $u_0=1$, are $5$ and $-11$ scalar eigenvalues of the full character
blocks.

Give the concrete maps in the augmentation–cofactor sequence:
$[a]_{S_d}\mapsto[D_0a]_D$ and
$[x]_D\mapsto[x]_{D_0}$. Make clear that this is an exact sequence of
abelian groups, not the $\mathbb Z[T]$-module extension from §3, and that any
splitting comes from the coprime/CRT criterion rather than from the complex
character basis.

The row $(6,2)$ example should first be computed in the integral basis and only
then specialized to the two characters.

### §12. Geometric cofactors and inner–outer Green factorization

Add:

- the finite geometric-series identity in a ring;
- a cofactor as an exact numerator for an inverse after division by $D$;
- one reduced-block closure before the sheet closure;
- derivations of
  $hW_{\mathrm{in}}=\mathsf US-\mathsf V$ and
  $(\mathsf US-\mathsf V)W_{\mathrm{out}}=D$;
- the exact criterion
  $hU=V\iff WV\in D\mathscr K_d$;
- why “Green inverse” is appropriate without requiring a course in Green
  functions;
- the $d=1$ specialization and what genuinely collapses.

State explicitly that $W$ is not asserted to be a unit of $\mathscr K_d$:
$m_hm_W=D\,\operatorname{id}$, so $m_h^{-1}=m_W/D$ only after rational
scalar extension. Explain that $D\mathscr K_d$ consists of elements whose
coordinates in an integral basis are divisible by $D$, and that this
condition is unchanged by a unimodular change of integral basis.

### §13. Discrete gradient, curl, exactness, and reconstruction

Add:

- a coefficient array on the twisted sheet–residue cylinder;
- $(Y-1)$ and $(S-1)$ as signed differences along its two directions;
- the analogy with gradient and curl only after the two discrete formulas are
  written;
- a chain complex as two consecutive maps whose composition is zero;
- exactness at the middle as the converse statement that every
  compatible/curl-free pair comes from a potential, together with the end
  statements that $\partial_d$ is injective and $\delta$ is surjective;
- splitting as the existence of explicit reconstruction operators;
- the reconstruction identity before the abstract exact-sequence summary;
- the commuting quotient square and why compatible quotient equations are
  not independent;
- prime-power divisibility and the limited amount of localization/Chinese
  remainder theory needed for primewise routing;
- the representative-level role of RT-R5 and the limitations on positivity,
  support, and locality.

Explain both directions of the commuting-square result. Repayment of a source
immediately gives repayment of its boundaries because multiplication
commutes. The converse additionally uses boundary compatibility, split
reconstruction, and injectivity of multiplication by $h$; the diagram alone
does not prove it.

For primewise routing, use the primary congruence decomposition rather than
assuming a factorwise split. A prime may divide both $D_0$ and $S_d$.
“Complete at $p^e$” means that the selected boundary multiplier is a unit
modulo $p^e$, so vanishing of that routed boundary class is equivalent to
vanishing of the original class on that primary component. It makes no claim
about sign, support, locality, or positivity.

Before displaying the RT-R5 identities, give a compact object dictionary for
$\mathcal U_X^{(d)}$, $\mathcal U_R^{(d)}$,
$\mathcal V_L^{(d)}$, $\mathcal C_L^{(d)}$, and the gap-compressed carry.
The RT-R6–RT-R16 coda must likewise give one-clause meanings for pin descent,
sheet potential/work, seams, fixed-lift maps, smoothing, peel, and absorption
if those terms remain in the main document.

The existing twisted-cylinder figure is a strong mechanism figure; the
expanded prose must teach the reader how to read it before it appears.

### §14. Status, boundaries, and notation

Expand:

- the distinction between proved, computer-assisted proved, conditional,
  empirical, and open;
- a prose route through the result table instead of leaving the table to
  carry the synthesis;
- an expanded glossary with backward links to the first full explanation of
  each advanced object;
- separate summaries of the coprime V2 frontier and the all-row RT frontier;
- a short suggested reading path for readers who need to revisit V1.

## 6. Disposition of the removed primer material

The earlier primers are drafting evidence, not text to restore verbatim.

| Earlier material | Disposition |
|---|---|
| SNF and cokernel | Retain the topic and small-matrix idea; rewrite with actual unimodular operations, invariant factors, and integral solvability |
| Short exact sequence and splitting | Retain the entry point; rewrite as a $\mathbb Z[T]$-module explanation and separate rational from integral splitting |
| Quotient-ring clock | Retain power reduction; rebuild the polynomial/Laurent distinction and evaluation map |
| Weighted lattice | Retain the geometric model; make the coset and source-functional claims exact |
| “Same object” numeral analogy | Remove; replace with the actual identifications and unit rescalings |
| Plateau/content primer | Rewrite around linear plateaux, the twisted closing coefficient, and unimodular content preservation |
| Resultant and $2$-adic depth | Expand substantially; explain the multiplication determinant and both valuation and $p$-adic number |
| Norms and Laurent | Rewrite from source; the old text assigned incorrect roles to Laurent, Eliahou, and orbit size |
| Singleton chain | Rewrite as separate coprime and noncoprime proof branches |
| Sheet necklace | Do not restore; it conflated integral sheets with character evaluations |
| Inner/outer repayment | Retain the geometric-series idea; use “integral quotient” and “Green factorization” as the principal terms |
| Boundary exactness | Retain the reconstruction idea; expand gradient, curl, exactness, and representative scope |

## 7. Figure plan

The active 14 figures remain the accurate baseline. Foundational figures should
be added only where they demonstrate an operation that the current figures
begin after.

### Required foundational figures

1. **Rebuild `fig_snf_steps.png`.** Show a complete small-matrix Smith
   reduction for
   $A=\left(\begin{smallmatrix}-3&2\\2&-3\end{smallmatrix}\right)$ with legal
   integer row/column operations. Show its index-five image lattice,
   fundamental parallelogram, and five cosets, with the scalar coordinate
   $\lambda(x,y)=x-y\bmod5$. Then connect the toy model to the $(5,3)$
   Smith form without implying that determinant alone normally determines
   the invariant factors.
2. **Rebuild the quotient-ring visual.** Replace the simple clock metaphor
   with a basis-reduction diagram showing multiplication by $Y$, the twisted
   wrap $Y^u=2$, the second relation, and the evaluation quotient.
3. **Rebuild `fig_weighted_lattice.png`.** Show basis rescaling, image
   sublattice, and a coset representative without claiming that the picture
   itself proves the character identity.
4. **Create a $p$-adic valuation visual.** Show valuation strata, the
   reversed notion of distance, a compatible residue tower, and the exact
   orbit-recovery rescaling for $B_{\mathcal V_L}$. It must not assign orbit
   recovery to $B_{Q_L^\partial}$. This should replace the old integer-lane
   `fig_2adic_depth.png` as the explanatory figure.

### Additional high-value figure candidates

- **Coefficient regimes in RT.** Show integral $\mathscr K_d$ and $m_h$ at
  the center, rational inversion to one side, complex character blocks to the
  other, and the finite Smith/cokernel quotient below. The visual must show
  which changes of coefficients preserve integrality and which do not.
- **Path cancellation in RT-R4.** Refine the reconstruction panel so the
  horizontal and sheet traversals visibly cancel their shifted endpoints in
  $V=J_YQ_Y-2J_SQ_S$.
- **Prime-power routing.** If the prose remains dense after the pilot, show a
  single obstruction class decomposed into $p^e$ congruence components, each
  routed through the boundary multiplier that is a unit there, then
  recombined by CRT.

### Existing figures to extend through prose rather than duplicate

- `fig03_monodromy_splitting.png` already demonstrates the integral shear;
  the new prose should supply modules and exact sequences.
- `fig07_boundary_polynomial.png` already demonstrates the profile-to-boundary
  operation; a second bar-chart pipeline is unnecessary unless the pilot shows
  that the transition remains unclear.
- `fig09_gap_complexity.png` already shows the symbolic gap cascade and
  asymptotic balance.
- `fig11_multisheet_ring.png` correctly separates the integral basis from
  character specialization and replaces the old sheet-necklace figure.
- `fig_inner_outer_repayment.png` and `fig_rt_two_boundary.png` are the
  mechanism figures for §§12–13.

### Figures that must not return unchanged

- `fig_sheet_necklace.png`, because it identifies sheets with characters;
- `fig_gap_recurrence_tree.png`, because its earlier Example 3.6 use crossed
  the admissibility hypothesis;
- `fig_extension_twist.png`, if it depicts the extension as an ordinary
  orthogonal-versus-sheared abelian-group lattice without the
  $\mathbb Z[T]$-module qualification.

Every retained or new figure must:

- encode distinctions redundantly by label, shape, or line style;
- be readable at normal Markdown width;
- contain no theorem hypothesis only in raster text;
- agree with the generator and the surrounding notation;
- show a transformation, relation, or obstruction rather than a prose list.

The expected final figure count is approximately 18–20, not a fixed quota.

## 8. Recommended pilot

The pilot should test both kinds of explanation named in the review without
committing to the full expansion.

### Pilot A — complete §2 rewrite

Deliver:

- a 1,700–2,100-word rewrite of §2;
- a complete small-matrix Smith reduction;
- the transition from Smith form to cokernel and integral solvability;
- the actual $(5,3)$ operator and obstruction class;
- a rebuilt `fig_snf_steps.png`;
- only the cross-reference adjustments required by §2.

### Pilot B — isolated §8 valuation foundation

Deliver, as a review fragment before insertion:

- a 700–900-word explanation of $v_p$, the $p$-adic absolute value, and
  $p$-adic numbers;
- one compatible-residue example;
- the exact application
  $v_2(\eta_t)=M-L_t$ and why it produces an odd orbit member;
- a detailed visual specification, but no second generated figure unless
  requested after the prose review.

This two-part pilot is small relative to the final document but tests both
integer algebra and the number-theoretic exposition explicitly identified as
essential.

### Pilot acceptance criteria

The pilot passes only if:

- a reader at the stated level can explain why real or rational solvability
  does not imply integral solvability;
- the reader can state what Smith form preserves and how the cokernel records
  the obstruction;
- the reader can distinguish $v_p$, $|\cdot|_p$, and a $p$-adic number;
- the reader understands that the orbit coefficients remain ordinary
  integers viewed through a valuation;
- every example and figure is arithmetically exact;
- no corrected theorem hypothesis or status boundary is weakened;
- the prose resembles V1 in pace and continuity without copying its wording;
- the tone is professional and direct, with no classroom decoration.

This gate was satisfied before the remaining standalone sections were
drafted and assembled.

## 9. Implementation checklist

### Review gate

- [x] User reviews and approves the reader contract.
- [x] User reviews and approves the 24,000–30,000-word scale.
- [x] User reviews and approves the section foundation map.
- [x] User reviews and approves the figure policy.
- [x] User approves or revises the two-part pilot.

### Pilot

- [x] Re-read the §2 canonical source statements immediately before drafting.
- [x] Draft the complete §2 foundation and IA argument.
- [x] Rebuild and inspect `fig_snf_steps.png`.
- [x] Audit §2 mathematics against ML-R4 and RE-R1.
- [x] Draft the isolated §8 valuation foundation.
- [x] Audit the valuation laws and orbit-recovery application.
- [x] Compare both pilot pieces with representative V1 sections for pace and
  tone.
- [x] Present the pilot for user review before changing any other section.

### Part I expansion

- [x] Expand §1 with the V1 handoff and reader map.
- [x] Incorporate the approved §2 pilot.
- [x] Expand §3 through modules and integral splitting.
- [x] Expand §4 through quotient/Laurent rings and evaluation.
- [x] Expand §5 through weighted lattices and bridge gauge.
- [x] Expand §6 as the exact Part I synthesis.
- [ ] Generate and verify the approved Part I foundational figures.
- [x] Complete an independent Part I mathematical and reader-level audit.

### Part II expansion

- [x] Expand §7 through the discrete boundary construction.
- [x] Expand §8 through resultants, both quotients, valuations, and orbit
  recovery.
- [x] Expand §9 through $3$-adic forcing, norms, convexity, and asymptotics.
- [x] Expand §10 through the two low-rank proof branches.
- [ ] Generate and verify the approved Part II foundational figures.
- [x] Complete an independent Part II mathematical and reader-level audit.

### Part III expansion

- [x] Expand §11 through the integral sheet basis and character change of
  coordinates.
- [x] Expand §12 through the two-scale Green factorization.
- [x] Expand §13 through boundary complexes, exactness, and reconstruction.
- [x] Generate and verify the approved Part III foundational figures.
- [x] Complete an independent Part III mathematical and reader-level audit.

### Consolidation and validation

- [x] Expand §14, the glossary, and the reading paths.
- [x] Verify that every advanced term is explained before first substantive
  use.
- [x] Check the notation collisions
  $\gamma/\boldsymbol\gamma$, $d/d_r$, $S/S_d$, and
  $V/\mathsf V$, and add local reminders where needed.
- [x] Verify that each section has a clear handoff and closing interpretation.
- [x] Check all theorem hypotheses, status labels, examples, and equations
  against the canonical sources.
- [x] Confirm that no old primer error has been reintroduced.
- [ ] Regenerate and visually inspect every embedded figure.
- [x] Check links, anchors, figure numbering, notation, and math formatting.
- [x] Compare the complete document with V1 for pace, continuity, and tone.
- [x] Obtain a final independent reader-level and mathematical audit.

## 10. Mathematical corrections that the expansion must preserve

The foundational rewrite must not regress on the completed correction pass:

- RE-R6 identifies six class-level realizations, not every V1 program.
- The row $(5,3)$ operator uses the corrected orientation and
  $\det A_w=+5$.
- $B_{Q_L^\partial}$ and $B_{\mathcal V_L}$ are distinct quotients with
  distinct conclusions.
- Example 3.6 is nonadmissible and is not a gap-divisibility witness.
- The asymptotic constant is
  $\sqrt{\log_2 3}\approx1.259$, under the stated sequence hypotheses.
- The zero/singleton theorem has its proved all-row scope and separate
  coprime/noncoprime arguments.
- $S^\sigma Y^r$ is an integral basis; $S=\zeta$ is a later character
  specialization.
- $D=D_0S_d$ is an augmentation–cofactor extension and does not automatically
  split.
- RT-R1–RT-R5 give the formal all-row connector; later legal-positive closure
  remains open.

The expansion should make these distinctions easier to understand, not merely
repeat them more often.
