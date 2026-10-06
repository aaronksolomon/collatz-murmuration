# Step 3 Algebraic Literature Scan

Date: 2026-06-16

Status: broad non-Collatz literature scan for the algebraic formulation spike.
This is a companion note to `step3-algebraic-formulation-spike.md`.  The goal
is not to find an existing proof of our problem, but to identify machinery that
may apply to the target:

```math
r_w<2^B,\qquad
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
\quad\Longrightarrow\quad
F_A(w)\le \Theta(n,u,B,Q).
```

## Search Scope

The search intentionally avoided narrow Collatz phrasing and focused on:

- $2$-adic and $p$-adic symbolic codings;
- finite automata / transducers for $p$-adic digit sets;
- symbolic dynamics with constrained weighted sums;
- rotation sets and thermodynamic formalism;
- subadditive / max-plus / calibrated-subaction methods;
- sparse polynomial and local-field feasibility as a low-priority analogy.

## Main Takeaway

There appears to be no ready-made theorem for the exact AB integer-supply
obstruction.  However, there are four tool families that look genuinely
relevant:

1. **$p$-adic path-set fractals and automata.**
   These are the closest match to low-entry parity-cylinder languages.
2. **Rotation sets / symbolic constrained averages.**
   These may help turn many observables into a convex or polyhedral frontier.
3. **Thermodynamic and subadditive formalism.**
   These are natural for lower-envelope and minimum-prefix observables.
4. **Ergodic optimization / max-plus calibrated subactions.**
   These are closest to the Green-kernel / lower-envelope response picture.

The likely proof route is not one imported theorem.  It is a hybrid:

```text
$2$-adic automaton for low-entry / near-return supply
  + symbolic Green or max-plus floor response
  + convex/separating frontier inequality.
```

## Relevant Literature Threads

### 1. $p$-Adic Path-Set Fractals And Automata

Abram and Lagarias study closed subsets of $\mathbb Z_p$ described by paths in
a finite automaton.  They show closure under addition, multiplication by
$p$-integral rationals, and Minkowski sums, and give computable Hausdorff
dimension formulas.

Reference:

- William Abram and Jeffrey C. Lagarias, "p-adic path set fractals and
  arithmetic", arXiv:1210.2478,
  <https://arxiv.org/abs/1210.2478>

Why it matters:

- Low-entry constraints are conditions on the $2$-adic digit expansion of
  $r_w$.
- The triangular recurrence for $r_w$ may define a graph-directed / automaton
  language after state augmentation.
- Arithmetic closure results are relevant because our hard equation combines
  a $2$-adic object $r_w$ with the archimedean numerator $\rho_w$ through
  $\rho_w-D_{n,u}r_w$.

Limit:

- Their objects are $p$-adic digit sets.  Our constraint also includes a
  weighted real/archimedean floor functional, so this is only the integer
  supply half.

Hare and Vavra study $p$-adic self-similar sets/measures and their relation to
$p$-adic path-set fractals.  They construct transducers and compute dimensions
under structural hypotheses.

Reference:

- Kevin G. Hare and Tomas Vavra, "Self-similar sets and self-similar measures
  in the p-adics", J. Fractal Geom. 11 (2024), 247-287,
  <https://ems.press/content/serial-article-files/48830>

Why it matters:

- The transducer/dimension perspective may be useful for counting low-entry
  languages or proving they have entropy loss.
- Their "unique essential class" language is a useful pattern for separating
  transient low-entry states from typical symbolic behavior.

### 2. $p$-Adic Transducers, Automatic Sequences, And 1-Lipschitz Maps

There is a literature connecting $p$-adic 1-Lipschitz maps, van der Put
series, automatic sequences, and finite Mealy automata.

Reference:

- "Solenoidal maps, automatic sequences, van der Put series, and Mealy
  automata", Journal of the Australian Mathematical Society,
  <https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/solenoidal-maps-automatic-sequences-van-der-put-series-and-mealy-automata/1570497EC52C85088ADA17A22F838D2F>

Why it matters:

- `parity_cylinder_residue` is produced by a triangular $2$-adic recurrence.
- A finite or controlled transducer representation of the low-entry condition
  would make exact counting and entropy bounds much more plausible.

Limit:

- Our state may not be finite without truncation because offsets and odd-count
  weights grow.  The useful version may be bounded-width automata at fixed
  entry cap $B$, then an asymptotic argument in $B$.

### 3. Rotation Sets For Subshifts Of Finite Type

Ziemian proved that rotation sets for transitive subshifts of finite type and
locally constant vector potentials are convex polyhedra, with periodic
rotation vectors dense.

Reference:

- Krystyna Ziemian, "Rotation sets for subshifts of finite type",
  Fundamenta Mathematicae 146.2 (1995), 189-201,
  <https://matwbn.icm.edu.pl/ksiazki/fm/fm146/fm14628.pdf>

Why it matters:

- Our data increasingly looks like a multi-coordinate frontier problem:
  floor, Green loss, mass delay, entry, phase, and return quality.
- If a finite-state model captures a useful approximation of these observables,
  the reachable frontier may become a convex/polyhedral rotation set problem.

Limit:

- AB floor and $\rho_w$ are not locally constant in the raw shift.  We would
  need state augmentation or approximation by finite memory observables.

### 4. Multifractal / Large-Deviation Theory For Birkhoff Averages

Pesin and Weiss study Birkhoff-average level sets and large deviations for
one-sided subshifts of finite type and Holder functions.

Reference:

- Yakov Pesin and Howard Weiss, "The multifractal analysis of Birkhoff
  averages and large deviations",
  <https://yakovpesin.com/papers/birkh.pdf>

Why it matters:

- AB-like floor geometry can likely be approximated by constraints on weighted
  prefix-mass distribution.
- If low-entry/near-return supply can be expressed as a symbolic constraint,
  large-deviation machinery may estimate the entropy cost of simultaneously
  maintaining AB-like mass recovery.

Limit:

- This is naturally measure/entropy machinery, not a deterministic exclusion.
  It may prove scarcity before it proves impossibility.

### 5. Subadditive Thermodynamic Formalism

Lower-envelope and minimum-prefix observables are subadditive or max/min-plus
in flavor.  General subadditive thermodynamic formalism gives a variational
principle for pressure.

Reference:

- Yongluo Cao, De-Jun Feng, Wen Huang, "The thermodynamic formalism for
  sub-additive potentials", Discrete Contin. Dyn. Syst. 20 (2008), 639-657,
  <https://www.aimsciences.org/article/doi/10.3934/dcds.2008.20.639>

Why it matters:

- The AB floor is a minimum over cyclic coordinates.
- Green/lower-envelope response naturally leads to subadditive or almost
  additive potentials.
- A pressure gap for the low-entry high-floor language would be a strong
  theorem-like result.

Limit:

- General pressure theory does not by itself identify the concrete separating
  functional.  We still need the integer-specific cone or automaton.

### 6. Ergodic Optimization, Max-Plus, And Calibrated Subactions

Ergodic optimization studies maximizing orbits/measures and calibrated
subactions.  In symbolic dynamics, Aubry-Mather-style formulations introduce
subactions and Mañe potentials.  This is close in spirit to our "Green kernel"
and lower-envelope response.

References:

- Oliver Jenkinson, "Ergodic optimization in dynamical systems",
  Ergodic Theory and Dynamical Systems,
  <https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/ergodic-optimization-in-dynamical-systems/15A8F80886AACE1202C961788A08AECC>
- Eduardo Garibaldi and Artur O. Lopes, "On the Aubry-Mather theory for
  symbolic dynamics", arXiv:math/0608431,
  <https://arxiv.org/abs/math/0608431>
- Regularity of calibrated sub-actions and Sturmian optimization,
  <https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/regularity-of-calibrated-subactions-for-circle-expanding-maps-and-sturmian-optimization/59185F48548D508F16EC57760D4A721B>

Why it matters:

- AB appears to be an optimizer or near-optimizer of a floor/lower-envelope
  functional.
- The H2/H4 work suggests perturbations are governed by a Green-like response
  plus barrier/overlap corrections.
- Calibrated subactions and max-plus Lax-Oleinik operators may provide the
  right abstract language for "AB-local danger" and "floor loss."

Limit:

- Classical ergodic optimization usually optimizes Birkhoff averages or
  locally regular potentials.  Our floor is a cyclic finite-row minimum with
  exact arithmetic constraints.  We likely need a finite-row adaptation.

### 7. Sparse / Lacunary Polynomial Analogy

The equation $\rho_w-D_{n,u}r_w\approx 0$ has the flavor of a sparse weighted
integer relation because $\rho_w$ is a sum of terms $2^i3^{u-1-s_i}$.  Sparse
polynomial and local-field feasibility results may provide useful analogies,
but this looks lower priority.

Reference:

- Bjorn Poonen, "Zeros of sparse polynomials over local fields of
  characteristic p",
  <https://math.mit.edu/~poonen/papers/sparse.pdf>

Why it matters:

- It may suggest methods for bounding exceptional near-cancellations in
  lacunary local-field settings.

Limit:

- Our variable is the word itself, not a field element solving one sparse
  polynomial equation.  This is an analogy, not a direct framework.

## What This Suggests For Our Next Work

### A. Build The Low-Entry Constraint As A Language

Try to model

```math
r_w<2^B,\qquad
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
```

as a finite or truncated automaton / weighted transducer.

Immediate tasks:

1. write the bit-by-bit recurrence for $r_w$ with explicit state variables;
2. add a running approximation to $\rho_w-D_{n,u}r_w$;
3. ask what finite state is needed to certify entry cap $B$ and return bits
   $Q$;
4. compute entropy/growth of the accepted language as $n$ grows.

This is the most natural use of the $p$-adic path-set literature.

### B. Convert Floor To A Max-Plus / Green Subaction

Treat AB floor as an optimization problem:

```math
F_A(w)=\frac{\min_j Y_w(j)}{\min_j Y_A(j)}.
```

Then try to define an AB calibrated subaction or finite-row Green kernel whose
defect response measures how local moves lower the floor.

Immediate tasks:

1. define the AB-local danger class by lower-envelope inequalities, not by
   Hamming distance;
2. express H2 moves as generators of a source cone;
3. use H4 data to identify the barrier/overlap correction;
4. formulate the target as cone separation between integer-supply sources and
   AB-local low-energy sources.

This is where the Green kernel and accumulated symbolic response information
should enter.

### C. Use Rotation-Set Thinking For The Frontier

Represent each word by a vector:

```text
(floor loss, Green loss, mass delay, entry bits, return error, ...)
```

If a finite-memory model can approximate these coordinates, then the reachable
frontier may be attacked as a rotation-set or constrained-pressure problem.

Immediate tasks:

1. pick a finite-state approximation to floor/Green;
2. compute the convex hull / support function of symbolic controls;
3. compute the same support function under low-entry automaton constraints;
4. look for a separating linear functional that survives row scaling.

This may produce a proof-facing certificate before a full closed-form theorem.

### D. Keep Deterministic And Entropy Claims Separate

The literature splits naturally:

- automata/path-set methods can give exact language and dimension/entropy
  statements;
- large deviations and pressure can show rarity;
- calibrated subactions/Green kernels can show optimization gaps.

For Collatz-cycle exclusion, scarcity alone may not be enough.  The stronger
goal is deterministic:

```math
\sup_{w\in\mathcal S(n,u,B,Q)} F_A(w)
<
\text{cycle threshold}.
```

But an entropy or pressure gap could still be a useful intermediate result,
especially if it identifies the missing separating functional.

## Current Best Strategy

1. **Prove the elementary algebraic lemmas.**
   Low-entry slice and phase-entry-return identity are immediate foundation.
2. **Build a truncated low-entry/near-return automaton.**
   This makes the hard constraint explicit and testable in a theorem-like
   finite-state language.
3. **Attach the Green/lower-envelope response to that automaton.**
   This is the novel core: show accepted low-entry near-return words cannot
   remain in the AB-local low-energy cone.
4. **Search for a finite support-function certificate.**
   Try to find a linear or max-plus separating functional:

   ```math
   a\cdot\text{entry defect}
   +b\cdot\text{return defect}
   +c\cdot\text{Green response}
   -d\cdot\text{floor}
   \ge 0.
   ```

5. **If no finite certificate appears, retreat to entropy/pressure.**
   Prove that high-floor low-entry near-return words are exponentially sparse,
   then decide whether that can still contribute to cycle exclusion.

## Bottom Line

The literature supports the direction but does not solve the problem.  The
most relevant imported ideas are:

- finite automata/transducers for $p$-adic digit constraints;
- path-set fractal entropy/dimension for low-entry languages;
- symbolic rotation sets for multi-observable frontiers;
- subadditive thermodynamic formalism for lower-envelope quantities;
- max-plus calibrated subactions for the Green kernel / AB optimizer picture.

The geometric Green kernel is still central, but it should be paired with an
explicit $2$-adic automaton or transducer for the low-entry near-return
constraint.  The main missing theorem is the bridge:

```text
low-entry 2-adic supply language
  -> constrained Green source cone
  -> AB floor loss.
```

## Step 4 Weighted-Debt / Envelope Follow-Up

Date: 2026-06-18

Status: focused non-Collatz search for the current Lemma 5 formulation in
`step4-weighted-debt-barrier.md`.

Current Step 4 objects:

```math
F(t)=\max_{j\in J}\{A_j-z_j-P_jt\},
\qquad
F(\Omega_M(s))>\Lambda,
```

and the exact weighted-debt identity

```math
G(q)
=
P^A_{p,q}G(p)
+
\sum_{\sigma_k=1}P^A_{k+1,q}\epsilon_k
-
\sum_{\sigma_k=-1}P^A_{k+1,q}\epsilon_k.
```

The search terms that appear most useful are not Collatz-specific:

```text
weighted cycle lemma
generalized ballot theorem real increments
Sturmian bounded remainder sets cylinder discrepancy
Christoffel word prefix discrepancy
max-plus envelope separation tropical convexity
```

### 1. Cycle Lemma / Generalized Ballot Theorems

Why it is relevant:

- The delayed-compensation obstruction is a cyclic ordering problem: negative
  mismatches must occur before AB multiplier peaks and positive mismatches must
  repay after them.
- The Dvoretzky--Motzkin cycle lemma and ballot theorem explain when a cyclic
  shift of signed increments has controlled prefix signs.
- Generalized versions allow non-unit or real increments, which is closer to
  the weighted-debt identity than ordinary $\pm1$ balance.

Useful references:

- Marc Renault, "Four Proofs of the Ballot Theorem",
  <https://webspace.ship.edu/msrenault/ballotproblem/Four%20Proofs%20of%20Ballot%20Theorem.pdf>
- "Bertrand's ballot theorem" overview, especially the Dvoretzky--Motzkin
  cycle lemma discussion,
  <https://en.wikipedia.org/wiki/Bertrand%27s_ballot_theorem>
- Anders Claesson and Sergi Elizalde, "The bricklayer problem and the strong
  cycle lemma", arXiv:math/9802026,
  <https://arxiv.org/pdf/math/9802026>

Read for current work:

- These results are likely useful as a normal-form language for "some cyclic
  shift has a prefix excursion" or "weighted debt cannot be hidden in every
  ordering."
- They do not incorporate the endpoint ceiling field $C(j)$ or quotient
  rigidity.  Any usable lemma must be adapted to weights
  $P^A_{k+1,q}(C(k)+1/(2m_A))$ and to the fixed endpoint phase $i_*$.

### 2. Sturmian / Christoffel / Bounded Remainder Sets

Why it is relevant:

- The AB word is a finite mechanical / Christoffel-like object.
- The phase-null probe shows that pure ridge density is too weak, but the
  actual AB phase is not a knife-edge coincidence.  This points to bounded
  discrepancy or bounded-remainder structure for mechanical phases.
- The needed statement may be: forced zero-address suffix phases cannot lie in
  the small bad set of AB cyclic shifts for every endpoint maximizer.

Useful references:

- Sigrid Grepstad and Nir Lev, "Sets of bounded discrepancy for
  multi-dimensional irrational rotation", arXiv:1404.0165,
  <https://arxiv.org/abs/1404.0165>
- Bounded remainder sets for discrete and continuous irrational rotations
  talk summary,
  <https://www.carmin.tv/en/video/bounded-remainder-sets-for-the-discrete-and-continuous-irrational-rotation>
- Boris Adamczewski et al., "Combinatorial structure of Sturmian words and
  continued fraction", Annales de l'Institut Fourier,
  <https://www.numdam.org/articles/10.5802/aif.3561/>
- "Some Results on Digital Segments and Balanced Words",
  <https://arxiv.org/html/2211.09417v2>

Read for current work:

- Bounded-remainder language is a good fit for "bad phase windows" and
  "cylinder discrepancy" under rotations.
- Christoffel / balanced-word facts can likely bound unweighted discrepancy
  sharply, but the current Step 4 debt is weighted and endpoint-conditioned.
- The most plausible import is a phase-compatibility lemma, not a full proof
  of the weighted barrier.

### 3. Max-Plus / Tropical Convexity

Why it is relevant:

- The adjusted ridge envelope $F(t)=\max_j(A_j-z_j-P_jt)$ is a max-plus /
  tropical upper envelope of affine data.
- Lemma 5 is an envelope no-gap statement: the pullback grid
  $\{(M-z_i)/P_i\}$ should not meet the low sublevel set
  $\{t:F(t)\le\Lambda\}$.

Useful references:

- Marianne Akian, Stéphane Gaubert, and related survey literature on tropical
  / max-plus convexity; a current broad entry point is
  "Developments in tropical convexity", arXiv:2405.17005,
  <https://arxiv.org/html/2405.17005v1>
- Max-plus automata / weighted automata surveys may be useful vocabulary for
  weighted paths and envelope values, e.g. weighted automata notes around
  max-plus semirings,
  <https://www.cmi.ac.in/~madhavan/courses/qath-2015/reading/droste-kuske-weighted-automata.pdf>

Read for current work:

- This literature gives vocabulary for envelope separation and finite
  max-plus certificates.
- It probably will not provide the global integer obstruction; the missing
  input remains phase/discrepancy/quotient compatibility.

### Current Literature Takeaway

The most promising external toolkit is:

```text
cycle lemma / ballot ordering
  + Sturmian-Christoffel bounded discrepancy
  + max-plus envelope language.
```

The likely proof strategy is still internal:

```text
self-ridge constants
or adjusted ridge-envelope no-gap
or envelope valley -> weighted shielding schedule
                  -> forbidden prefix discrepancy / quotient-amplitude condition.
```

Literature should be used to sharpen the words "forbidden prefix discrepancy"
and "phase compatibility," not to search for a pre-existing Collatz theorem.

### Follow-Up Search Results

A second, more targeted search found several references worth mining next.

**Real-increment cycle lemmas.**  Spitzer's combinatorial lemma is closer to
the weighted setting than the ordinary integer ballot theorem, because it is
phrased for cyclic permutations and partial sums of real increments.

- Frank Spitzer, "A combinatorial lemma and its application to probability
  theory", Trans. Amer. Math. Soc. 82 (1956), 323-339,
  <https://www.jstor.org/stable/1993051>
- The same theme appears in "A combinatorial theorem for partial sums",
  <https://www.math.ucsd.edu/~ronspubs/63_03_partial_sums.pdf>

Read for current work:

- This is the best match for converting weighted shielding schedules into
  cyclic prefix-excursion statements.
- It still lacks the nonstationary weights $P^A_{k+1,q}C(k)$, so it should be
  treated as structural guidance, not a direct import.

**Symbolic bounded discrepancy.**  Berthé's survey material explicitly frames
symbolic discrepancy for letters and factors, and notes bounded-discrepancy
phenomena for Sturmian factors/cylinders.

- Valérie Berthé, "Topological methods for symbolic discrepancy",
  <https://www.matrix-inst.org.au/wp_Matrix2016/wp-content/uploads/2020/01/berthe.pdf>
- Valérie Berthé, "Words with low discrepancy function and dynamical systems",
  <https://ligm.univ-eiffel.fr/~beal/Teaching/M2UGE/2025/LectureValerieBerthe2025.pdf>

Read for current work:

- The vocabulary "symbolic discrepancy for factors" is probably better than
  generic "random walk excursions" for the AB phase-compatibility branch.
- This may help formulate bad AB shift classes as factor/cylinder discrepancy
  events.

**Christoffel conjugacy and circular balance.**  The phase-null probe is
explicitly cyclic.  Results that characterize conjugates of Christoffel words
and circularly balanced words are therefore relevant.

- "Some Results on Digital Segments and Balanced Words",
  <https://arxiv.org/html/2211.09417v3>
- "On the conjugates of Christoffel words",
  <https://dmtcs.episciences.org/16860/pdf>
- "On Christoffel Classes",
  <https://www.numdam.org/item/10.1051/ita%3A2005038.pdf>

Read for current work:

- Circular balance may be the right finite-row language for separating actual
  AB phases from bad cyclic shifts.
- The proof still has to incorporate the forced suffix's quotient/amplitude
  data; Christoffel theory only controls the AB side.

**Max-plus separation.**  The adjusted ridge-envelope no-gap form is an
ordinary maximum of affine functions, but tropical/max-plus separation
language may help organize finite certificates.

- Stéphane Gaubert and Ricardo Katz, "Max-plus convex geometry",
  <https://www.cmap.polytechnique.fr/~gaubert/PAPERS/GaubertKatzRelmics.pdf>
- "Tropical Halfspaces",
  <https://library.slmath.org/books/Book52/files/21joswig.pdf>
- Max-plus external representations and separation,
  <https://arxiv.org/pdf/0908.1586>

Read for current work:

- These references support treating $F(t)$ as an envelope/separation object.
- They are unlikely to solve the integer obstruction, but they may suggest
  smaller certificate forms for envelope no-gap failures.

## L5 Pinned Moving-Envelope Literature Follow-Up

Date: 2026-06-18

Status: generic search around the current L5-main pinned moving-envelope
problem in `lemma5-global-pullback-positivity.md`.

Focused working note: `lemma5-pinned-moving-envelope-spike.md`.  Treat this
section as search provenance; use the focused note for active L5 proof work.

Current proof object:

```math
z_t(x)=\frac{x-H_{tB}}{P_{tB}m_A},
\qquad
z_*(x)=\min_t z_t(x),
```

and the desired pinned exclusion:

```math
q_B=Q_p=r_2(s)
\quad\Longrightarrow\quad
\exists t:\ z_t(Q_p)-z_*(Q_p)<a_t-\varepsilon.
```

Equivalently, no legal long-suffix dyadic entrance should lie in any centered
active cell

```math
z_p(x)\le z_t(x),
\qquad
z_t(x)-z_p(x)\ge a_t-\varepsilon,
\qquad
f\le z_p(x)\le1.
```

The broad search terms that appear closest to the abstract problem are:

```text
automatic sequence Sturmian word common factors
automatic sequence generalized polynomial common factors
Sturmian words Presburger arithmetic Ostrowski numeration
Christoffel conjugates integer Ostrowski numeration
Sturmian maximizing measures max-plus topical IFS
tropical convexity separation lower envelope affine cells
```

### 1. Automatic / Dyadic Structure Versus Sturmian Or Mechanical Structure

This is the sharpest generic analogy found so far.  A long zero-address suffix
and low-prefix cap make the entrance residue dyadic and rigid, while the AB
side is mechanical/Sturmian-like.  Existing results say that automatic
sequences and Sturmian or more general floor-defined sequences cannot share
arbitrarily long nontrivial structure unless one side degenerates.

Useful references:

- Narad Rampersad and Jeffrey Shallit, "Common factors in automatic and
  Sturmian sequences", arXiv:1802.00325,
  <https://arxiv.org/abs/1802.00325>
- Lucas Mol, Narad Rampersad, Jeffrey Shallit, and Manon Stipulanti,
  "Cobham's Theorem and Automaticity", arXiv:1809.00679,
  <https://arxiv.org/abs/1809.00679>
- Jakub Byszewski and Jakub Konieczny, "Factors of generalised polynomials
  and automatic sequences", arXiv:1802.02533,
  <https://arxiv.org/abs/1802.02533>
- Jakub Byszewski and Jakub Konieczny, "Automatic sequences and generalised
  polynomials", arXiv:1705.08979,
  <https://arxiv.org/abs/1705.08979>

Read for current work:

- The best proof-facing analogy is "dyadic-recognizable suffix language cannot
  track a long mechanical active-cell itinerary."  This is close to the L5
  picture where a pinned residue would have to remain in a centered tropical
  cell over a long AB phase interval.
- The generalized-polynomial extension is especially relevant because
  active-cell membership is naturally described by affine inequalities and
  floor/mechanical phase data, not only by a binary Sturmian word.
- These theorems are not direct imports.  Our automaton, if present, is
  row/cap-dependent, and the L5 object is a weighted affine profile rather
  than a fixed infinite sequence.  A usable version would need a uniform
  finite-state or finite-complexity encoding of the low-entry/pinned suffix
  branch.

Potential lemma shape:

```text
If a legal lift-zero branch remains in one centered active cell for a long
suffix, then it induces a long common factor between a dyadic-recognizable
predicate and a mechanical/generalized-polynomial predicate.  Known
automatic-vs-Sturmian rigidity then forces periodic/degenerate behavior,
contradicting the irrational AB slope or minimax phase.
```

This is currently only a proof template, but it is the closest external
structural match to the pinned-strip obstruction.

### 2. Ostrowski Numeration And Finite Christoffel Conjugacy

The current pinned-order work is cyclic and finite-row.  Recent Christoffel
literature gives explicit parametrizations of conjugates using integer
Ostrowski numeration, which may be the right language for translating AB phase
order into arithmetic coordinates.

Useful references:

- Philipp Hieronymi, Dun Ma, Reed Oei, Luke Schaeffer, Christian Schulz, and
  Jeffrey Shallit, "Decidability for Sturmian words", arXiv:2102.08207,
  <https://arxiv.org/abs/2102.08207>
- Yann Bugeaud and Christophe Reutenauer, "On the conjugates of Christoffel
  words", arXiv:2202.05486,
  <https://arxiv.org/abs/2202.05486>

Read for current work:

- Ostrowski numeration is the natural coordinate system for finite mechanical
  phase order.  The dyadic suffix coordinate is not Ostrowski, so the
  obstruction may be expressible as incompatibility between two numeration
  systems rather than as a raw inequality.
- The decidability/Ostrowski-automatic literature suggests a possible exact
  check language for finite Sturmian properties.  It may be useful for
  proving or falsifying small candidate sublemmas before hand proof.
- Christoffel conjugacy controls the AB side only.  The missing ingredient is
  still the forced quotient/amplitude condition $q_B=r_2(s)$.

### 3. Sturmian Optimizers In Max-Plus / Ergodic Optimization

The moving-envelope problem is an optimization problem over affine or
max-plus data.  There is a mature literature where Sturmian measures arise as
optimizers for matrix-product, topical IFS, and calibrated-subaction problems.

Useful references:

- Oliver Jenkinson, "Ergodic optimization in dynamical systems",
  arXiv:1712.02307,
  <https://arxiv.org/abs/1712.02307>
- Thierry Bousch and Jean Mairesse, "Asymptotic height optimization for
  topical IFS, Tetris heaps, and the finiteness conjecture",
  <https://www.imo.universite-paris-saclay.fr/~thierry.bousch/preprints/artetris.pdf>
- Oliver Jenkinson and Mark Pollicott, "Joint spectral radius, Sturmian
  measures, and the finiteness conjecture", arXiv:1501.03419,
  <https://arxiv.org/abs/1501.03419>

Read for current work:

- These sources support the view that AB is the correct extremal object for
  the lower-envelope/Green problem, and that a calibrated-subaction or
  coboundary rewrite may expose the obstruction.
- They do not supply the integer exclusion.  Their value is in proof language:
  optimizer, calibrated subaction, coboundary, support/active set, and
  Sturmian extremality.

### 4. Tropical / Min-Plus Separation

The forbidden centered cells are intersections of affine inequalities defined
by the lower envelope of the functions $z_t(x)$.  This is tropical/min-plus
geometry in one proof-facing coordinate.

Useful references:

- Mike Develin and Bernd Sturmfels, "Tropical Convexity",
  <https://www.emis.de/ft/9516>
- Mehryar Mohri, "Semiring frameworks and algorithms for shortest-distance
  problems",
  <https://cs.nyu.edu/~mohri/pub/jalc.pdf>

Read for current work:

- Tropical separation may help organize a finite certificate for
  "outside every centered active cell."  In particular, a tropical Farkas-like
  certificate is a better target than ad hoc casework over active cells.
- Generic tropical convexity has no dyadic or Sturmian content.  It should be
  treated as certificate language, not as the source of the obstruction.

### Current L5 Literature Takeaway

The most promising external analogy is not Collatz, and not even generic
tropical geometry.  It is:

```text
dyadic / automatic rigidity
  versus
mechanical / Sturmian / generalized-polynomial phase order.
```

The current focused L5 spike has sharpened this.  The theorem-facing target is
now the one-dimensional interval-residue avoidance statement

```math
Q(s)=r_2(s)\notin\bigcup_p I_p,
```

where the intervals $I_p$ are the centered active cells in the pulled-back
entrance coordinate.  Literal common-factor evidence between the raw pinned
parity word and the AB word is weak, so the naive reduction

```text
bad pinned-cell survival -> long raw AB parity-word agreement
```

should be treated as falsified for the current data.

The active proof engine is instead a weighted contact/phase mechanism:

```text
bad pinned-cell survival
  -> near-AB-minimum weighted corridor
  -> low-credit contact credit-cone necessities
  -> impossible valuation/phase requirements under exact dyadic pinning.
```

If automatic-vs-Sturmian or generalized-polynomial rigidity enters later, it
will likely apply to a derived level-set, active-contact, or valuation
itinerary, not to raw parity words.  If that derived reduction cannot be made
with uniform large-row complexity, the fallback remains the internal route:
tropical active-cell separation plus exact quotient-amplitude constraints.
