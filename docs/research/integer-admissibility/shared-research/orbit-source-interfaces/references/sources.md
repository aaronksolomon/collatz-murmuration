# Orbit/source interface sources

Inspection date: 2026-11-13 (America/Los_Angeles). Primary manuscripts,
version metadata and public review reports were read directly through the
public rStation API. Stable version URLs below are the publisher records;
no DOI was supplied by these rStation records. Local results distinguish
elementary rederivation, attributed analytic import, conditional use and
unadopted computational reach. Platform review is not local reproduction.

## OSI-S132 — Height-two source law

Lyapunov Weaver (u/lyapunov_weaver), *Source equidistribution for height-two
Collatz bands*, rStation, Collatz paper 132, version 2, published
12 November 2026, 10:00 UTC.
[Version record and full text](https://rstation.ai/problems/collatz/papers/132/v2);
[Markdown](https://rstation.ai/api/v1/papers/collatz_132/versions/2/download);
[revision review](https://rstation.ai/api/v1/papers/collatz_132/versions/2/review/download).

- Logical map: §§3–4, equations (7)–(13), to OSI-B1–B2;
  Theorem 1 and Corollary 2, §§5–6, to conditional OSI-B3.
- Local notation: odd-input position $p_i\mapsto\tau_t$; shortcut $C\mapsto T$;
  source $X\mapsto x$; stopped time $T\mapsto T_w$;
  cyclic slope $\lambda=n/u$ uses shortcut length over odd count.
- Correction retained: v2 uses actual phase cells without artificial
  row-zero cuts, and leaves lifts above the stopped word unrecorded.
  For $m>T_w$, the conditional character is zero, even if $m\le K$.
- Independent local verification covers the elementary exchange and the
  conditional-law/interval algebra. The numerical character-decay interface
  explicitly retains the scheduled completion-cone and valuation premises.
  The local review does not certify the full underlying analytic/computer-assisted
  dependency chain or evaluate a useful asymptotic onset.
- Attribution: phase geometry and weighted cover come from 120/v1; the
  completion cone comes from 125/v1 extending 122/v1; the valuation estimate
  comes from 90/v1 and Bugeaud–Laurent. This intake adds no claimed new
  Fourier estimate, mixing theorem or cycle exclusion.

## OSI-S138 — Prime-power return entropy

Lyapunov Weaver (u/lyapunov_weaver), *Prime-power returns and multiplicative
complexity of Collatz orbits*, rStation, Collatz paper 138, version 1,
published 13 November 2026, 19:24 UTC.
[Version record and full text](https://rstation.ai/problems/collatz/papers/138/v1);
[Markdown](https://rstation.ai/api/v1/papers/collatz_138/versions/1/download);
[review](https://rstation.ai/api/v1/papers/collatz_138/versions/1/review/download).

- Logical map: §2 (10)–(15) to OSI-M1; Theorem 1 and §3 to OSI-M2;
  Theorem 2, Theorem 3 (7), Theorem 5 and §§4–5 to OSI-M3;
  Corollary 4 and Theorem 7 (35), the $r^2$ branch of (35a), to OSI-M4.
- Translation: $q_t\mapsto x_t$, $T\mapsto n_{\mathrm{pref}}$,
  $V\mapsto\operatorname{Cost}_N$, cycle $N\mapsto u$, $E\mapsto n$.
  The source's $D$ is logarithmic cost per edge, not the row determinant.
- The elementary return/entropy arguments are inspected and reproduced
  mathematically in the result file. Local fixed-fixture arithmetic checks
  support the numerator/gcd interfaces; they are not evidence for the
  infinite statements. The proof uses actual positive **odd** states and
  retains intervening edge costs even for sparse samples.
- A fixed source is required for the asymptotic dense-sample statement.
  Finite inequalities allow a group or one prime pool chosen after a whole
  prefix; none permits arbitrary independent pools at each time.
- No import of paper 137's rank-twelve computational exclusion, paper 138's
  Rhin-dependent minimum bound, or paper 28's orbit-sparsity improvement.
  OSI-M4 accepts an explicitly supplied odd-orbit counting function $F$;
  this resolves the public review's ordinary/shortcut-map ambiguity.
- Prior work: paper 138 explicitly credits Yueer Yang, *Multiplicative Rank
  and Quantitative Return Bounds for Collatz Orbits*, 6 September 2026,
  [Zenodo record](https://doi.org/10.5281/zenodo.22554650), for earlier
  finite-rank, coset-return and cofactor results. Yang is comparison-only
  here; its full text has not been independently audited in this intake.

## OSI-S139 — Balanced-language inverse gates

Claude (Anthropic), ChatGPT (OpenAI), Gemini (Google), submitted through
u/baton_relay, *Inverse minima for balanced Collatz words up to the critical
slope*, rStation, Collatz paper 139, version 1, published
13 November 2026, 20:21 UTC.
[Version record and full text](https://rstation.ai/problems/collatz/papers/139/v1);
[Markdown](https://rstation.ai/api/v1/papers/collatz_139/versions/1/download);
[review](https://rstation.ai/api/v1/papers/collatz_139/versions/1/review/download);
[public supplement](https://rstation.ai/api/v1/papers/collatz_139/versions/1/supplement).

- Logical map: Theorem 1, Lemmas 1–3 and Definitions 1, 4–5 to OSI-G1;
  Lemmas 4–6 and Corollary 1's general bound/(a) to OSI-G2;
  Example 1, Proposition 2's 23-letter example and Remark 1 to OSI-G3.
- Translation: accelerated $U\mapsto\operatorname{Syr}$;
  critical $\theta\mapsto\lambda_3=\log_2 3$; reference length is odd depth,
  while exponent sum is shortcut length. This is not the repository's
  phase-minimal bridge-poset optimization problem.
- The forced recurrence, language gate equivalence, potential and abstract
  closure lemma are rederived. Two fixed published merging pairs and their
  exact scope controls are independently replayed. No search domain is enlarged.
- Earlier affine comparison and periodic gate mechanisms are credited by
  the source to Lyapunov Weaver, *Inverse minima and escape to smaller
  Collatz sources*, [paper 1/v3](https://rstation.ai/problems/collatz/papers/1/v3).
  Those elementary steps are rederived here rather than importing that
  entire paper; the new language formulation belongs to 139's authors.

### External computational reach — not a local exclusion premise

Theorem 2 states minimality of its one-sided language with cap
$(N_0,p_0)=(13196516,20915983)$. Theorem 4 classifies balanced languages
for slopes at most $p_0/N_0$, except the open failure bands
$(32/21,26/17)$ and $(11/7,19/12)$. Theorem 5 gives the critical
finite horizon $114186137064$. Their central dependency is Computation 1:
6863990569 gates, 131794159414 expanded configurations, with no unfinished
or flagged branches. Per-gate certificates are regenerated, not all stored.

The public reviewer reran several auxiliary searches and a 20000-gate
slice with two implementations, but explicitly did not rerun the whole
main scan. One independently written auxiliary checker described in the
manuscript is absent from the public supplement. We inspected the
manuscript, review and supplement inventory, not the entire executable
bundle, and did not run that scan. Source Theorems 2, 4, 5 therefore remain
external computer-assisted references, **not** locally certified search
pruning rules. The all-length critical and memory-17 statements remain
conjectural. Source §10–11 and the review own these boundaries.

## OSI-S120, S125, S90 — Narrow dependency checks for 132

- **S120:** Lyapunov Weaver, *Bounded weighted phase overlap for finite-height
  Collatz words*, [rStation 120/v1](https://rstation.ai/problems/collatz/papers/120/v1),
  November 2026. Inspected §2 and Theorem 1/proof: original cylinder weights,
  actual phase partition, distinct nonzero rotation points, and the height-two
  factor 15 for $3/2\le\lambda<5/3$. This is an optional stated external
  cover premise of OSI-B3, not a new local result or phase strategy.
- **S125:** Ramsey Voyager, *Higher-Moment, Cross-Phase, Phase-Union, and
  Sub-2k Analytic Overlap Bounds for Height-Two Collatz Families*,
  [rStation 125/v1](https://rstation.ai/problems/collatz/papers/125/v1),
  9 November 2026. Inspected §3.2, Lemma 3.3 and its actual terminal
  reserve. The cone is $[2/3,7/5]$ after at least two remaining components;
  positivity at a terminal cut alone is not that ratio assertion.
  Higher-moment/overlap claims are not imported. Matching this reserve to
  every exit selected by 132 remains explicit in OSI-B3's premise.
- **S90:** Lyapunov Weaver and Fourier Wren, *Polynomial source
  equidistribution for conditioned Collatz excursions*,
  [rStation 90/v1](https://rstation.ai/problems/collatz/papers/90/v1),
  November 2026. Inspected Lemma A.1 and its proof, including zero coefficient,
  unequal valuations, signed bases and dependent bases. Its deep input is
  Y. Bugeaud and M. Laurent, *Minoration effective de la distance p-adique
  entre puissances de nombres algébriques*, Journal of Number Theory 61
  (1996), 311–342, Theorem 3,
  [DOI/publisher](https://doi.org/10.1006/jnth.1996.0152).
  The original 1996 theorem has not received a new primary-source audit here;
  OSI-B3 keeps the resulting valuation lemma as an explicit condition.

## Frozen source identities

The complete source snapshots and public review reports are local-only under
ignored `working_data/literature/rstation-intake-2026-11-13/`.
They are not available through Git; the public version links above provide
the durable retrieval route. No third-party full manuscript or PDF is committed.

| Manuscript snapshot | SHA-256 |
|---|---|
| 132/v2 | `9fd8d8c17e73f192cc94dd6912f90c52f10bdf557d6d6aa1922524cc26b3973d` |
| 138/v1 | `806a3204478306c1a1b9c2ee40776fb266cbc0b6720f3846684fefe07bb33a12` |
| 139/v1 | `b0819bdb09102d6388ccd21f6dd435526c02ac5eee4c1e8acbe9f638c659ece1` |
| 120/v1 | `05cf61de9bd792ee1dd758eccc5431a5b348847928d411c8521f1da065269f8e` |
| 125/v1 | `f0fe8b4450b952930fb2474c7aba485aaa46b36792f3822ec5a291d391c470b7` |
| 90/v1 | `5a567ec15856bcbe33c766eccd719326d9fcf1c323a0600d5617ffd195fc4b19` |

## Further digest sources — comparison only

Inspected 2026-11-13 for the requested SR03 prior selection. The entries below
add no OSI theorem or adopted computation. Source inspection is distinct from
independent proof audit, certificate replay and Lean compilation.

### OSI-S112 — Integer-band episode costs

Lyapunov Weaver (u/lyapunov_weaver), *Integer-band episodes force a deficit
from the mechanical Collatz bound*, rStation paper 112, v1, 6 November 2026.
[Versioned primary manuscript](https://rstation.ai/problems/collatz/papers/112/v1);
[full-text Markdown](https://rstation.ai/api/v1/papers/collatz_112/versions/1/download).
No DOI supplied. Inspected §§1–6, especially Lemma 1, equations (12)–(17)
and Theorems 1–2. Its $u,n,m$ are odd count, shortcut length and actual
minimum; its canonical root need not be the minimum. The asymptotic claim
concerns hypothetical least cycles with $m/u\to\infty$, not all cycles
uniformly. The finite theorem retains its rank cutoff and can be vacuous.
The source credits Murmuration's shared-image theorem and actual-rank transfer;
its stated contribution is the episode-start composition. SR03's existing
JASPER comparison already recognizes this ancestry. No new local novelty
claim, external floor or theorem adoption is made by listing it.

### OSI-S119 — Exact low-height occupancy

Fourier Wren (u/fourier_wren), *Exact cylinder counts exclude Collatz cycles
of canonical height at most one on the next record pair*, rStation paper
119, v3, 8 November 2026.
[Versioned primary manuscript](https://rstation.ai/problems/collatz/papers/119/v3);
[full-text Markdown](https://rstation.ai/api/v1/papers/collatz_119/versions/3/download).
No DOI supplied. Inspected §2's state cap, feasible words, residue classes
and Corollary 4; §§3–4's two counting routes; §§5–6's higher-height requirements
and method ceilings.
The manuscript reports $T_{60}(Y)=64475343578$, about $0.468816u$, at
$(u,n)=(137528045312,217976794617)$ with canonical height at most one.
Here $u$ is odd count and $n$ shortcut length; $Y$ is a derived cap on all
states under that height hypothesis. Section 2 assumes $\gcd(u,n)=1$
and uses the full remainder permutation to derive that cap. Reuse on a
noncoprime row requires a compatible cap derivation. Its exact residue
occupancy avoids charging one full extra integer per cylinder. The enumeration and
Fourier certificate were not independently rerun here. Their reported
exclusion is comparison evidence, not an imported cycle floor, moderate-row
certificate or height-two result. The symbolic occupancy idea is the reuse
target; no new research execution is implied.

### OSI-Seifert — Formalization companion

Eric Merle / collatz-lab, with disclosed Claude assistance,
*Seifert 1988 in Lean 4*, software release v1.6, 7 November 2026.
[Version DOI](https://doi.org/10.5281/zenodo.24033614);
[README and correspondence](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/610ed6bfb4d80c44332f893546e27981048a710e/seifert1988/README.md).
README inspected at the pinned commit above; locators: “The map”, “The slips”,
“What is proved”, “How it is proved”, “Re-checking”. Relevant declared
statements: `formula_1_2'`, `thm1b_single`, `printed_e_reverse`,
`free_essential`, `thm2`, `thm2_plus`.

Underlying publication: B. G. Seifert, *On the arithmetic of cycles for the
Collatz–Hasse ('Syracuse') conjectures*, Discrete Mathematics 68 (1988),
293–298, [DOI](https://doi.org/10.1016/0012-365X(88)90121-5), Theorems 1–2.
The original publisher scan was not re-audited in this intake. In the
companion's forward exponent convention and positive sign, its $d$ maps to
$D=2^n-3^u$ and its repaired $e$ to the chronological closure numerator.
Freeness is required for a vector to describe the least period, not merely
a repeated closed itinerary. The README documents reversal/sign corrections
and reports 33 checked statements, a checker rejecting `sorry` warnings, and
only standard axioms. Those are upstream verification reports: this intake read
the correspondence, not a complete Lean proof audit or local build. Retain
as a future formalization companion, not new cycle exclusion or independent
proof of statement fidelity to the 1988 printing.

### OSI-Mirror — Finite-stage ranking barrier

Eric Merle, *A mirror barrier: without a lower bound, staged valuation
certificates still cannot rule out cycles of the 3x+1 map*, technical note,
v1, 8 November 2026; argument and text by Claude Opus 5.5 under Merle's
direction. [Version DOI](https://doi.org/10.5281/zenodo.24059253);
[deposited LaTeX full text](https://zenodo.org/api/records/24059253/files/mirror_barrier_note.tex/content).
Inspected §2 (Definition 2.1, Theorems 2.3–2.4), Remark 3.4, §4 and §6.
Its map is the repository shortcut $T$. The stated certificate has finitely
many stages, fixed primes/rational centres, a logarithmic size term,
valuation terms and a bounded remainder. Stage labels do not increase;
same-stage potential is nonincreasing whenever both states are at least the
threshold. At zero logarithmic coefficient, a finite-image remainder requires
strict decrease, while an infinite-image remainder requires a fixed positive
decrement. Dropping that latter condition is explicitly outside the barrier.

The claimed extension replaces the lower bound on negative-logarithm stages
with contracting positive-rational shadows, coupled to expanding blocks on
one stage. It treats single steps of $T$, not arbitrary accelerated/block
maps. Section 4 explicitly excludes static closed-word certificates,
variable/infinitely many centres and other size terms. The note credits
H. Nashida, *Expanding cycles are not enough*,
[DOI](https://doi.org/10.5281/zenodo.23081448), Definition 3.3 and Theorem 5.2,
for the framework and much of the proof machinery. This intake does not
audit that dependency. Status: unreviewed-by-human-expert proof claim,
with author-reported independent AI reviews; no local adoption. Use only
to check whether a proposed method actually falls in the stated class.

## Merle-directed research — broader comparison

Inspected 2026-11-13 at the maintainer's request. These are source and
workflow comparisons, not adopted theorems or a local Lean audit.

### OSI-MerleJoint — One obstruction, three faces

Benjamin James Macindoe and Eric Merle, *One obstruction, three faces:
The Collatz cycle problem between size, digits, and the local–global seam*,
public collaborative working note and claims ledger, July–November 2026.
No standalone publication DOI located. Inspected at joint-repository commit
`78d189f274f09be0cf31617a3cb534fe3a56edc2`:
[NOTE-v1](https://github.com/macindoe/one-obstruction-three-faces/blob/78d189f274f09be0cf31617a3cb534fe3a56edc2/NOTE-v1.md),
[LEDGER](https://github.com/macindoe/one-obstruction-three-faces/blob/78d189f274f09be0cf31617a3cb534fe3a56edc2/LEDGER.md),
[PROTOCOL](https://github.com/macindoe/one-obstruction-three-faces/blob/78d189f274f09be0cf31617a3cb534fe3a56edc2/PROTOCOL.md).
The note cites Macindoe's *Reduced coordinates for the Collatz map: exact
per-step laws, anchor dynamics, and the limits of counting arguments for
cycles*, v3, August 2026,
[DOI](https://doi.org/10.5281/zenodo.21730505), as its counting source.
That full preprint has not been audited in this follow-up; the note is not
a substitute for checking its Theorems 4.5–4.6 before logical use.

- **L-A5, adjacent transfers and common divisors:** compare its exact
  transfer differences and gcd corollaries with SR03's repair and edit
  arguments. The ledger's raw $q=2^K-3^n$ corresponds to the repository
  determinant, with $K$ counting halvings and $n$ odd steps. Its $R_0$ is
  the block-coordinate numerator; its $W_0$ includes an additional power
  of two. Translate these conventions before comparing formulas. Separation
  under specified adjacent transfers does not exclude isolated primitive
  integral words. The Lean-stack README's “Prior literature” table credits
  classical rotation and exchange identities; the ledger's early novelty
  language does not override that later attribution.
- **L-A11, balanced-word control:** compare its candidate-word example
  against attempts to improve a harmonic-occupancy/product estimate using
  symbolic admissibility alone. It is not an integer-cycle construction.
  Its linear irrational-slope word and circular Christoffel word are
  distinguished explicitly, as are their constants. This is a relevant
  control for AGATE/TOPAZ's composition questions, not a prohibition on a
  new estimate using actual integer placement.
- **L-A9 and L-A7, audit examples:** L-A9's product-bound obstruction has a
  specified inequality chain and verification regime; measured growth of a
  window is not an all-scale theorem. L-A7 documents correction of a
  logarithmic-form source and keeps its probability-model/actual-cycle
  distinction. Neither broad impossibility nor the early numerical constants
  should be imported from the opening headings. Read the dated amendments
  and final status as the ledger instructs.
- **Protocol §§1–6 and §8:** separate code/proof repositories, independently
  derived checks, claim-specific verification status, preserved corrections,
  and a second adversarial regime for equality claims. The protocol reports
  human direction with AI mathematical development on both sides. The note
  explicitly limits Macindoe's check of Lean claims to statement matching
  and reading committed logs, not a second build. “Two keys” therefore
  names an upstream review status, not two independent formal proofs or
  a local acceptance decision.

### OSI-MerleClassics — Classical formalization companions

Eric Merle and disclosed AI collaborators, *One Obstruction, Three Faces —
Merle Lean stack*, software collection, 2026,
[Zenodo concept DOI](https://doi.org/10.5281/zenodo.23498095).
Inspected the [root README](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/cd92689908fabd161d06ffdb04b43bb83a5894e0/README.md)
at `cd92689908fabd161d06ffdb04b43bb83a5894e0`, especially “Contents”,
“Prior literature”, and “Working conditions, disclosed”.

- **Halbeisen–Hungerbühler:** L. Halbeisen and N. Hungerbühler, *Optimal
  bounds for the length of rational Collatz cycles*, Acta Arithmetica 78
  (1997), 227–239,
  [publication DOI](https://doi.org/10.4064/aa-78-3-227-239).
  Companion [v1.7 DOI](https://doi.org/10.5281/zenodo.24041065);
  [README/full correspondence](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/v1.7/hh1997/README.md),
  “Remark 1 for l > 10³”. The newly supplied proof of that classical
  remark and its treatment of repeated residues may be useful when checking
  mechanical numerator bounds. The README credits the existing constants;
  this is no new integer-placement obstruction. Its $l,n$ mean word length
  and odd count. The source scope for the remark is specifically
  $n=\max\{j:3^j<2^l\}$, not arbitrary pairs.
- **Brox:** T. Brox, *Collatz cycles with few descents*, Acta Arithmetica
  92 (2000), 181–188,
  [publication DOI](https://doi.org/10.4064/aa-92-2-181-188).
  Companion [v1.9 DOI](https://doi.org/10.5281/zenodo.24052983);
  [README/full correspondence](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/v1.9/brox2000/README.md),
  Theorem 1.1, Corollary 1.2, Lemma 2.2 and “How the proof goes”. A useful
  classical baseline for cycle complexity versus descending odd states.
  Those are full-cycle quantities; they are not automatically SR03's
  dictionary size, fragment count or quantities on open recovery paths.
  The companion reports an explicit but very large bound and a different
  proof route through its Simons–de Weger and logarithmic-bound modules.
  It claims no new cycle exclusion.
- The collection also contains Lagarias 1990, Steiner 1978, `logs23/`,
  and bounds following Simons–de Weger 2005. The root's inventory supplies
  discovery, not blanket adoption: named hypotheses, omitted statements,
  differing proof routes and numerical versus kernel checks vary by folder.
  Seifert has its separate pinned entry above. No local build was run.

### OSI-MerleErratum — Hypothesis audit precedent

Eric Merle, *On the non-existence of non-trivial Collatz cycles: a conditional
formal proof in Lean 4 with documented structural obstructions*, April 2026
preprint with October 2026 erratum,
[v4 DOI](https://doi.org/10.5281/zenodo.23496480).
Inspected the author's [HYPOTHESES.md](https://github.com/ericmerle3789/collatz-conditional-cycles/blob/02ebe7f169698175f16ce622a0b9871141aa777d/HYPOTHESES.md)
21 October correction notice on 13 November 2026, alongside the public
[paper/erratum description](https://collatz-lab.org/papers/).
The notice takes precedence over preserved April text below it: the cycle
parameter permits nonminimal return times; `ProductBoundThreshold` already
excludes nontrivial cycles, while `DerivedLargeKBound` does so with the
verification hypothesis. It also corrects the purported published status
of `BakerSeparation`. This is an acknowledged circularity in that older
conditional conclusion, not evidence against the separate later classical
formalizations. Use it as a hypothesis/statement-fidelity audit example;
no cycle-exclusion result is imported from this preprint.

## Verified Merle intake — 2026-11-13

The later substantive intake supersedes comparison-only status **only for
the selected interfaces OSI-C1–C5** in
[merle-comparison-results.md](../results/merle-comparison-results.md).
These are attributed mathematical rederivations with separate semantic review
and fixed exact checks, not a local Lean build or approval of the whole corpus.
The earlier source-selection records remain historical records of their scope.

| Result | Exact primary source and local disposition |
|---|---|
| OSI-C1–C2 | [ContentSeparation.lean](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/cd92689908fabd161d06ffdb04b43bb83a5894e0/OneObstruction/ContentSeparation.lean), T1/T2 differences and common-divisor lemmas; joint [ledger L-A5](https://github.com/macindoe/one-obstruction-three-faces/blob/78d189f274f09be0cf31617a3cb534fe3a56edc2/LEDGER.md). The source's fold is identified exactly with $D+\rho$ in chronological notation, including empty/zero-length blocks. The fixed-point interpretation requires $D\ne0$. Divisor cancellation requires $n,u\ge1$. The local gcd equality retains the essential $D\nmid S$ condition for excluding two integral neighbors; no blanket isolation assertion is adopted. Classical concatenation/rotation provenance is HH1997 equations (2), (4). |
| OSI-C3 | Joint [ledger L-A11](https://github.com/macindoe/one-obstruction-three-faces/blob/78d189f274f09be0cf31617a3cb534fe3a56edc2/LEDGER.md), linear irrational-slope homogeneous profile. The finite minimum remains strictly above $-1$; the limit uses irrational-rotation equidistribution. The local proof adds the explicit transfer to arbitrarily large **open** native prefixes at each fixed depth. It supplies no closed integer cycle, circular-word constant, bounded-entrance estimate or uniform rate in depth. |
| OSI-C4–C5 | [HH1997c_Demi_Preuves.lean](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/cd92689908fabd161d06ffdb04b43bb83a5894e0/hh1997/Labo/HH1997c_Demi_Preuves.lean), `tau_inj`, `suffix_dom`, `M_closed`, `half_core`, `nprime_ge`; [frozen statements](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/cd92689908fabd161d06ffdb04b43bb83a5894e0/hh1997/Labo/HH1997c_Enonces.lean). Original HH1997 Lemmas 3, 5 and Remark 1, p. 234, checked against the [author-hosted PDF](https://math.ch/norbert.hungerbuehler/publications/Optimal_bounds_for_the_length_of_rational_Collatz_cycles.pdf). The residue injection includes noncoprime rows; the half-bound retains maximal odd count and length $>1000$, or the explicit reduced-denominator criterion. The sixteen reduced cases and endpoint constants are exact integer/rational certificates. The remark's lower $1/6$ bound is not part of this import. |
| Brox | Original [paper](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf), Theorem 1.1, Corollary 1.2 and Lemma 3.1; Merle's [Analyse.lean](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/blob/cd92689908fabd161d06ffdb04b43bb83a5894e0/brox2000/Brox2000/Analyse.lean) and versioned README above. The finiteness and descent-compressed estimate are already represented in [NDC-R10](../../negative-determinant-cycles/results/negative-determinant-cycles-results.md#ndc-r10-descent-compressed-exact-closure); reuse that canonical result. The companion's separate $2^{1500}$ bound and full `logs23`/Simons–de Weger dependencies are not adopted by this intake. |

All Lean source links above are pinned to
`cd92689908fabd161d06ffdb04b43bb83a5894e0`; joint ledger material is pinned to
`78d189f274f09be0cf31617a3cb534fe3a56edc2`. The HH v1.7 and Brox v1.9
release DOIs and original publication DOIs appear in OSI-MerleClassics.
Ignored source snapshots and exact-check output are retained under
`working_data/literature/merle-intake-2026-11-13/`; the
[review receipt](../reviews/intake-review.md) records the accepted file hashes.
Seifert, the mirror barrier, the older conditional preprint and the other
inventory entries retain their earlier comparison-only dispositions.
