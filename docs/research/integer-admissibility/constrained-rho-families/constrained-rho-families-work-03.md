# Constrained Word–$\rho$ Families — Work Ledger 03

Date started: 2026-07-15
Status: active append-only continuation ledger

This ledger continues
[`constrained-rho-families-work-02.md`](./constrained-rho-families-work-02.md)
after Entry 29. Stable theorems belong in
[`constrained-rho-families-results.md`](./constrained-rho-families-results.md);
current strategy belongs in
[`constrained-rho-families-directions.md`](./constrained-rho-families-directions.md)
and the IA directions/debt matrix.

## Seed Context

The canonical AB root gives every hypothetical integer-cycle necklace a
lossless legal bridge $L$. Integer admissibility is carried by the rooted loss
congruence, while minimum-coordinate exclusion depends on the full cyclic
profile and root competition. The live program has two active fronts on the
same declared bridge family:

```math
\text{cyclic response and clearance}
\quad+\quad
\text{integer/cylinder supply}
\quad\Longrightarrow\quad
\text{empty intersection}.
```

The first family is the legal singleton $L=e_p$. Its gap perturbation is an
adjacent dipole, not a monopole:

```math
g-a=-e_{p-1}+e_p.
```

The propagation order is by boundary-source rank:

```math
\text{adjacent dipole}
\longrightarrow
\text{separated dipole}
\longrightarrow
\text{two disjoint dipoles}
\longrightarrow
\text{nested dipoles}.
```

A separated dipole $L=\mathbf1_{[p,q)}$ may have macroscopic bridge support
but still changes only two gap boundaries. This makes it the principal
middle-spectrum class for Green response, recursive Christoffel evaluation,
RLL return rigidity, and exact modular supply.

The basin cutoff is a symbolic finite parameter in theorem design. R32 remains
a correct finite-front interface, but for fixed $X$ its asymptotic support
budget is generally of order $u$ and does not itself reduce hot rows to bounded
rank.

## Entry 1: Theory Update — Exact Singleton Dipole And Two-Front Interface

Source: user-supplied GPT theory update on 2026-07-15, beginning “Overall
evaluation: The singleton-first, two-front program is a substantial
improvement.”

### 1. Program corrections

The update makes four useful corrections.

1. The primary object is the joint image of rooted arithmetic loss and the
   full cyclic numerator profile, not the rooted-loss spectrum alone.
2. The singleton has two opposite boundary sources. Cyclic conservation rules
   out a genuine one-source perturbation.
3. R32 should be retained as a finite-front corollary, not the asymptotic
   mechanism forcing bounded rank.
4. The Green and quarter fronts should meet first on the actual singleton
   coordinate $X_i^{(p)}$, with $K_B$ and $\Xi(U,V)$ treated as cleared
   numerators attached to that coordinate.

### 2. Exact singleton profile

Let $a$ be the mechanical gap word and let $g$ be the legal singleton at phase
$p$. Index odd-step rotations by $i$ and put

```math
A_i=F_i(a),
\qquad
G_i=F_i(g),
\qquad
r_i=(p-i)\bmod u.
```

For $1\le r_i<u$, let $P_i^a(r_i)$ be the mechanical zero count over the first
$r_i$ odd gaps from root $i$, and define

```math
Q_i
=2^{r_i+P_i^a(r_i)-1}3^{u-1-r_i}.
```

Exactly one prefix exponent is lowered by the dipole, so

```math
\boxed{G_i=A_i-Q_i\qquad(i\ne p).}
```

At the seam root $i=p$, every noninitial term doubles:

```math
\boxed{G_p=2A_p-3^{u-1}>A_p.}
```

The seam root therefore never minimizes the singleton profile. At the
displayed mechanical trough,

```math
A_0=M_{u,z},
\qquad
Q_0=\frac{\omega_p}{2},
\qquad
G_0=M_{u,z}-\frac{\omega_p}{2}.
```

Writing $h_i=A_i-M_{u,z}$ gives the exact tropical response

```math
\boxed{
M_{u,z}-R(e_p)
=\max_{i\ne p}(Q_i-h_i),
}
```

and hence

```math
\boxed{
\Delta_{\mathrm{rot}}(e_p)
=\max_{i\ne p}(Q_i-h_i)-\frac{\omega_p}{2}.
}
```

Away from the seam, the transported amplitude and contrast
$C_i=Q_i-h_i$ obey

```math
2^{a_i+1}Q_{i+1}=3Q_i,
```

```math
\boxed{
2^{a_i+1}C_{i+1}
=3C_i+(2^{a_i+1}-3)M_{u,z}-D.
}
```

Since $a_i\in\{0,1\}$, the contrast is governed by the two-branch affine walk

```math
C_{i+1}
=
\begin{cases}
(3C_i-M_{u,z}-D)/2,&a_i=0,\\
(3C_i+M_{u,z}-D)/4,&a_i=1.
\end{cases}
```

These identities follow directly from the gap-prefix numerator formula and
the adjacent-root recurrence $2^{a_i+1}A_{i+1}=3A_i+D$. They were independently
checked against exact expanded profiles for every eligible singleton in every
positive-denominator row with $2\le u<30$: $2{,}841$ cases, with no failure.

**Status:** verified exact derivation in the work ledger; promotion to the
results file awaits a focused proof write-up and regression tests.

The remaining response problem is no longer to derive the profile. It is to
classify maximizers of

```math
C_i=Q_i-h_i
```

into a small mechanically defined dangerous set, an excluding clearance sign,
or a rigid equality/return family.

### 3. Singleton quarter reduction

For $L=e_p$, the bridge returns to zero immediately after phase $p$. Every
later cut is therefore a mechanical contact. Let

```math
b_p=\left\lfloor\frac{pn}{u}\right\rfloor,
\qquad
B=\left\lceil\frac n4\right\rceil.
```

This gives a direct split.

- **Late defect, $b_p\ge B$.** The defect lies in the aligned low-entry tail;
  use the R17 cylinder pin and suffix no-lift conditions directly.
- **Early defect, $b_p<B$.** Choose the deterministic later mechanical contact
  at the quarter cut. Under the stated R18–R19 contact hypotheses, the prefix
  residual is not merely low rank but exactly

  ```math
  K_{B_k}
  =\frac{\omega_p^{(k)}}2
  =2^{p+\lfloor pz/u\rfloor-1}3^{k-1-p}.
  ```

  Under the additional R25 no-lift factorization, R26 reduces the arithmetic
  front to

  ```math
  \boxed{
  A-\Xi(U,V)
  =2^{p+\lfloor pz/u\rfloor-1}3^{k-1-p}.
  }
  ```

The early-branch equation is conditional on the exact quarter-contact and
no-lift hypotheses. It replaces a broad tuple search by one monomial equality
when those hypotheses hold.

### 4. Singleton coordinate dictionary

The next formal interface should align

```math
p,
\quad b_p,
\quad G_i,
\quad Q_i,
\quad C_i,
\quad X_i^{(p)}=G_i/D,
\quad r_2(s),
\quad h_s,
\quad K_B,
\quad \Xi(U,V).
```

The fundamental common object is $X_i^{(p)}$. The response side writes it as
$(A_i-Q_i)/D$ and locates its minimum. The integer-supply side requires the
same coordinate at a justified cut to equal the pinned binary entrance or
ternary endpoint. A useful meeting theorem should express those as the same
coordinate before comparing their cleared numerators.

### 5. Boundary-source propagation and the middle spectrum

The proper propagation test is not support one followed immediately by
support two. It is:

1. adjacent dipole: $L=e_p$;
2. separated dipole: $L=\mathbf1_{[p,q)}$;
3. two disjoint dipoles: two disjoint level-one intervals;
4. nested dipoles: one level-two token inside a level-one interval.

For a separated dipole,

```math
g-a=-e_{p-1}+e_{q-1},
```

while its rooted loss and congruence remain the exact R11 quantities

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}
=\frac12W[p,q),
```

```math
W[p,q)\equiv2(M_{u,z}-D)\pmod{4D}.
```

This class can have support $q-p\asymp u$ yet only two Green sources. It is
therefore the most plausible middle-spectrum family for a two-arc sign law,
recursive Christoffel/return-word evaluation, RLL equality rigidity, and an
exact quarter-cylinder intersection.

### 6. Immediate order

1. Promote the singleton dipole identities after a focused proof and tests.
2. Classify maximizers of $C_i=Q_i-h_i$.
3. Build the singleton coordinate dictionary at an actual cut coordinate.
4. Prove the early/late quarter split with exact ceiling conventions.
5. Reduce the early branch to the singleton monomial equality and use the
   aligned tail directly in the late branch.
6. Extend from the adjacent dipole to a separated dipole before treating two
   dipoles.
7. Treat a uniform continued-fraction, determinant-ray, or return-word modular
   recurrence as a valid global mechanism; the negative diagnostic is only
   row-specific ad hoc exclusion or failure to propagate by boundary-source
   rank.

No new computation is requested until one of the maximizer classification,
coordinate dictionary, or early/late interface identities supplies a precise
predicate.

## Entry 2: Verify And Promote The Exact Singleton Response

The singleton identities from Entry 1 have been promoted as R34 after a
standalone proof audit and focused executable verification. Canonical notation
renames the transported amplitude from the update's local $Q_i$ to
$E_i^{(p)}$, because $Q_i$ is already reserved repository-wide for return
quality. The contrast is correspondingly

```math
C_i^{(p)}=E_i^{(p)}-(A_i-M_{u,z}).
```

The proof in the results file derives the nonseam formula by showing that the
adjacent dipole lowers exactly one cyclic prefix exponent. It treats the seam
separately, derives the two tropical loss identities, and obtains both
transport recurrences by subtracting the exact adjacent-root recurrences.
The recurrence domain is stated precisely as
$i\notin\{p-1,p\}$.

Reusable exact evaluators now live in `collatz.christoffel`. The focused tests
compare the gap-profile evaluator with direct binary-word expansion and check
every legal positive-denominator singleton with $2\le u<18$ for:

- the full mechanical and singleton profiles;
- the root loss and tropical minimum identities;
- homogeneous amplitude transport; and
- the two-branch affine contrast recurrence.

The focused test file passes all ten tests. R34 is therefore established; the
live response debt is now the classification of maximizers of
$C_i^{(p)}$, not derivation of the profile.

## Entry 3: Highest-Value Immediate Compute — Dangerous-Phase Atlas

The most useful next computation is a counterexample-first atlas for the
maximizers of R34's exact contrast

```math
C_i^{(p)}=E_i^{(p)}-(A_i-M_{u,z}).
```

Its structural question is whether every maximizing phase belongs to a small
mechanically defined candidate set, rather than merely where the maximum lies
in a finite panel. Before implementation, define three nested candidates:

1. mechanical local troughs and the two dipole boundaries;
2. endpoints generated by the Christoffel standard-pair return recursion;
3. the corresponding semiconvergent/Ostrowski return boundaries.

For every legal $(u,z,p)$ in an initial exhaustive panel, the streaming probe
should record the exact maximizing set, ties, $r_i$, $P_i^a(r_i)$, $h_i$,
$E_i^{(p)}$, $C_i^{(p)}$, local branch itinerary, return discrepancy, and the
least candidate level containing every maximizer. Each failed level should
emit its first exact witness immediately. Aggregate output should report
coverage and candidate-set size relative to $u$.

This experiment directly selects the next theorem. Uniform small recursive
coverage would support a return-word maximizer classification; growing or
unclassified winner sets would show that the exact singleton response has not
yet produced a tractable exclusion coordinate. Start with a benchmarked
exhaustive panel, not large-row sampling, and expand the bound only after the
candidate definitions and streaming implementation are validated.

## Entry 4: Gauge Linearization And The Arithmetic Barrier

Source: user-supplied GPT theory update on 2026-07-16, beginning “I selected
the affine cocycle and Green-operator algebra of a singleton bridge.”

The update reconciles the two singleton descriptions. It is an adjacent dipole
in the original gap variables,

```math
g-a=-e_{p-1}+e_p,
```

but becomes one positive point source after the exact diagonal gauge
$y_i=2^{-L_i}x_i$. The audit promotes two results:

- R35 proves the gauge equation and exact level-set Green superposition for
  every legal bridge;
- R36 proves the Green-column partition, the singleton half-floor theorem, and
  the near-critical $O(1/u)$ relative-loss bound.

The affine-matrix calculation in the update is also exact. With

```math
M_g=
\begin{pmatrix}
3/2^{g+1}&1/2^{g+1}\\
0&1
\end{pmatrix},
```

one has

```math
M_{c+1}M_{b-1}-M_cM_b
=
\begin{pmatrix}
0&-2^{-(c+2)}\\
0&0
\end{pmatrix},
```

and the strictly upper-triangular translation ideal is square-zero. This is a
matrix explanation of the same exact superposition, not a separate exclusion
theorem.

Reusable rational evaluators in `collatz.ab_green` now solve the cyclic Green
equation, construct formal singleton columns, and verify the gauge response of
an arbitrary legal bridge. Focused tests establish:

- agreement of the gauged response with independently expanded gap profiles;
- exact level-set superposition for a height-two bridge;
- the Green-column partition on every tested positive-denominator row; and
- agreement with R34 plus both R36 floor bounds for every tested legal
  singleton with $2\le u<12$.

All ten focused tests pass.

The strategic conclusion needs one qualification. R36 proves that singleton
Green response alone cannot force a fixed finite-basin entry along
$m_A\to\infty$. It does not prove that every conceivable Archimedean
structural exclusion is impossible. For the current two-front architecture,
however, arithmetic nonattainment or cylinder incompatibility is now an
essential closure component, not downstream cleanup.

This supersedes Entry 3's atlas as an unconditional next experiment. A
dangerous-phase atlas is worth running only if its candidate sets compress the
actual quarter/contact coordinates presented to the arithmetic front. The
immediate theorem target is the coordinate-level meeting of R34–R36 with the
early/late quarter split.

## Entry 5: Adaptive Two-Arc Cylinder Before The Quarter Gate

Source: user-supplied GPT theory update on 2026-07-16, beginning “Yes. The most
transferable part of Layer 2 is not the specific parent-anchor construction.”

The update identifies a valid intrinsic cylinder for singleton Green
transport. Put

```math
\sigma=\log_2\frac32,
\qquad
\varepsilon=n-u\log_2 3=z-\sigma u>0.
```

For a source-to-cut arc of $L$ mechanical gap slots containing
$N$ one-increments, define

```math
d=N-\sigma L.
```

The arc Green multiplier and full-cycle multiplier are exactly

```math
B=\frac{3^L}{2^{L+N}}=2^{-d},
\qquad
A=\frac{3^u}{2^n}=2^{-\varepsilon}.
```

Therefore

```math
\boxed{
A<B<1
\iff
0<d<\varepsilon.
}
```

The complementary discrepancy is $\varepsilon-d$, so the good-sign cylinder
is precisely the regime in which both complementary arcs have positive
critical discrepancy. If $0<\varepsilon<1$, membership forces
$N=\lceil\sigma L\rceil$, connecting candidate cuts to close upper
approximations of $\sigma$.

**Status:** the multiplier/discrepancy dictionary is exact. The proposed
singleton repointing theorem is open. Nothing in the update yet proves that an
actual maximizing phase of R34's $C_i^{(p)}$ lies in this cylinder or in a
bounded contact/seam exception set. That is the next structural lemma to prove
or refute.

This reframes Entry 3's dangerous-phase atlas. Its first predicate should be
the exact cylinder $0<d<\varepsilon$ plus explicitly defined seam/contact
sets. Continued-fraction compression is useful only after coverage of actual
maximizers is proved. The quarter construction remains the arithmetic terminal
gate applied after adaptive cut selection.

The parent-anchor phase, determinant-one parent, fixed local cylinder, and old
Layer 2 closure obligations are not imported.

## Entry 6: Knight Has Exact Cancellation, Not A Stability Margin

Source: user-supplied GPT theory update on 2026-07-16, beginning “Not
directly—but there is a plausible one-defect extension of Knight's argument.”

The original paper was audited from the local PDF and extracted text. The
suggested margin comparison does not match Knight's proof. Theorem 5.4 uses
the exact Christoffel reversal factorization

```math
v_h=1c0,
\qquad
v_h^R=0c1,
```

to obtain

```math
3f(v_h)-f(v_h^R)+1
=\frac{2^{n-1}}D.
```

If the high cycle were integral, the left side would be integral, while the
odd denominator $D>1$ cannot divide a power of two. No analytic lower or upper
bound supplies this contradiction. Knight's earlier high-cycle value bounds
and cycle-length discussion are separate from the main proof.

Keeping Knight's reverse rotation $q=u^{-1}\pmod n$ and applying it to the
singleton gives the correct first variation. If $E_0$ and $E_q$ are the local
adjacent-swap monomials at the displayed and reverse-aligned roots, then

```math
\boxed{
3\rho(s_p)-\rho(s_p^{(q)})+D
=2^{n-1}-3E_0+E_q.
}
```

This has been proved and promoted as R37. Singleton integer admissibility
requires

```math
D\mid2^{n-1}-3E_0+E_q.
```

The exact implementation verifies Knight's base cancellation, both local
monomial corrections, and the perturbed identity for every tested legal
singleton in every coprime positive-denominator row with $2\le u<15$. The
focused `ab_green` test file now passes all eleven tests.

The result confirms the broader diagnosis: Knight's pure power-of-two
obstruction is destroyed by one defect and becomes a sparse modular residual.
The live question is whether R37's three monomials can be excluded by size,
valuation, continued-fraction recurrence, or intersection with the adaptive
cylinder and quarter/no-lift constraints. No such exclusion is currently
proved.
