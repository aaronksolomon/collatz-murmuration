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

## Entry 7: Bézout Collapse Of The Knight Residual

Source: user-supplied GPT theory update on 2026-07-16, beginning “Yes. The
Knight modular route now looks like the best immediate algebraic attempt.”

The update starts from R37 and proposes a one-generator normalization. That
part was not previously integrated. Its requested reversal classification can
be completed exactly.

Choose $q,k$ with $qu-kn=1$ and define

```math
\gamma=2^q3^{-k}\pmod D.
```

Then $\gamma^u=2$ and $\gamma^n=3$ modulo $D$, so
$2^a3^b=\gamma^{ua+nb}$. For the displayed singleton put

```math
\delta=np-u\left\lfloor\frac{np}{u}\right\rfloor=pz\bmod u.
```

Counting Christoffel one-positions on the two possible sides of Knight's
reverse cut gives the same formula in both cases:

```math
\boxed{\delta_q=\delta+1-n.}
```

This is stronger than the update's proposed finite branch classification.
After substitution, R37 collapses to

```math
\boxed{
\gamma^{\delta+1}-\gamma+1\equiv0\pmod D.
}
```

Singleton legality is exactly $1\le\delta<z$, and legal phases map bijectively
to those $z-1$ remainders. The resulting theorem and its order-theoretic
corollary have been promoted as R38.

The exact implementation now verifies the Bézout identities, reversal
discrepancy, legal-remainder range, and equivalence of the normalized
polynomial to R37's residual throughout the existing coprime singleton test
panel. All eleven focused `ab_green` tests pass.

This changes the immediate modular question. There is no longer a need to
search for a multibranch map $\delta_0\mapsto\delta_q$. The coprime problem is
the one-parameter root question

```math
\gamma^{\delta+1}-\gamma+1=0
\quad\text{in }(\mathbb Z/D\mathbb Z)^\times,
\qquad
1\le\delta<z.
```

A future computation should be counterexample-first and factor-aware, grouped
by prime divisors and multiplicative orders. It should not begin until an
exact obstruction predicate stronger than direct root enumeration is stated.

## Entry 8: First Knight-Polynomial Singleton Remainder Exclusion

Source: user-supplied GPT theory update on 2026-07-16, beginning “Assessment:
R38 gives the clearest current route toward singleton closure,” together with
the subsequent elementary closure of its $\delta=1$ branch.

The update contributes two exact reductions. First, with
$m=z-\delta$, R38 has the complementary form

```math
2\gamma^m-2\gamma^{m-1}-3\equiv0\pmod D.
```

Thus one may always choose a necessary polynomial of degree at most
$\lceil z/2\rceil$. At the opposite edge $m=1$, this gives
$\gamma=5/2$ and an exact radical divisor filter. These statements are
promoted as R39.

Second, the $\delta=1$ family closes completely. R38 becomes

```math
\gamma^2-\gamma+1=0.
```

For every prime $r\mid D$, the sixth-cyclotomic relation and
$\gamma^u=2$, $\gamma^n=3$ imply

```math
r\mid\gcd(2^6-1,3^6-1)=7.
```

Hence $D=7^a$. Modulo $3$, the denominator equation forces $n$ even. But the
two roots $3,5$ modulo $7$ force respectively
$n\equiv1,5\pmod6$. This contradiction proves R40.

Focused regression now checks the cyclotomic prime classification, the two
roots modulo $7$, their required exponent classes, and the absence of an R38
root in every $\delta=1$ member of the existing exact coprime panel. All
twelve focused `ab_green` tests pass.

**Milestone status:** R40 is the first complete coprime singleton remainder
family excluded by the new Knight-polynomial mechanism. R17 already excludes
the distinct first-positive-phase family $p=1$, so R40 is not the first
nonzero-bridge exclusion in the repository. It is not full singleton closure:
it covers only coprime rows and the unique legal phase with
$pz\bmod u=1$. The remaining coprime phases, the opposite edge, interior
boundary distances, and all noncoprime rows remain open.

The update's resultant, companion-matrix, quotient-Knight, and Layer 2
$\delta$-compression proposals remain research directions. No claim that
fixed boundary distance has finitely many possible prime divisors has been
promoted.

## Entry 9: Fixed-Distance GCD Program And The Layer 2 Interface

Source: user-supplied GPT theory update on 2026-07-16, beginning “The next move
I would make is not another finite-field enumeration.”

This entry preserves both the update's exact algebra and its proposed research
directions. The latter have not yet been reviewed as canonical program
direction and are therefore recorded here, the complete theory-agent handoff,
without changing
[`constrained-rho-families-directions.md`](./constrained-rho-families-directions.md).

### 1. Exact strengthening at the opposite edge

At $m=z-\delta=1$, R39 gives

```math
\gamma\equiv\frac52\pmod D,
\qquad
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod D.
```

Because $D$ is odd, powers of $2$ are units modulo $D$. Raising the first
congruence to $u$ and $n$ and clearing denominators gives

```math
D\mid 5^u-2^{u+1},
\qquad
D\mid 5^n-3\cdot2^n.
```

Thus the exact conclusion is stronger than R39's earlier primewise statement:

```math
\boxed{
D
\mid
\gcd\!\left(5^u-2^{u+1},\,5^n-3\cdot2^n\right).
}
```

### 2. Exact fixed-$m$ resultant divisibility

For fixed $m=z-\delta$, define

```math
P_m(X)=2X^m-2X^{m-1}-3,
```

and

```math
U_m(u)=\operatorname{Res}_X(P_m(X),X^u-2),
\qquad
V_m(z)=\operatorname{Res}_X(P_m(X),2X^z-3).
```

R39 gives $P_m(\gamma)=0$ modulo $D$, while
$\gamma^u=2$ and $2\gamma^z=3$ modulo $D$. The integral Bézout identities for
the two resultants therefore imply

```math
\boxed{
D\mid U_m(u),
\qquad
D\mid V_m(z),
}
```

and hence $D\mid\gcd(U_m(u),V_m(z))$. This again strengthens the update's
stated radical divisibility. The exact statements in §§1–2 are promoted as
R41.

### 3. Conditional asymptotic closure schema

The update proposes proving, on near-critical rows,

```math
\log\gcd\!\left(5^u-2^{u+1},5^n-3\cdot2^n\right)=o(n).
```

Combined with the imported effective lower bound

```math
D=2^n-3^u\ge\frac{2^{n-1}}{n^c},
```

this would contradict the divisibility in §1 above all sufficiently large
rows. It would exclude the opposite-edge family above an abstract finite
front, without using the numerical $2^{71}$ basin.

For arbitrary fixed $m$, the corresponding target is

```math
\log\gcd(U_m(u),V_m(z))=o(n)
```

outside genuine multiplicative dependencies. Since $U_m$ and $V_m$ are
fixed-order algebraic recurrence sequences for fixed $m$, this suggests a
ladder $m=1,2,3,\ldots$ based on recurrence-gcd or $S$-unit theorems rather
than separate finite-field tricks.

**Status:** conditional research program. No cited theorem has yet been shown
to apply to these two independent indices, constants, or the near-critical
row cone. Exceptional subtori, recurrence degeneracies, uniformity, and
effectivity remain proof debts. Candidate literature mentioned in the update
includes Bugeaud–Corvaja–Zannier-type gcd estimates, moving-target $S$-unit
extensions, and gcd theorems for linear recurrences; these references require
a primary-source hypothesis audit before import.

### 4. Proposed geometric–arithmetic division of labor

Closing every fixed $m$ would not handle $m\to\infty$. The update therefore
sharpens the desired Layer 2 import to one of the forms

```math
\text{cycle-compatible singleton}
\Longrightarrow
\min(\delta,z-\delta)\le C,
```

or, more generally, membership of $\min(\delta,z-\delta)$ in a finite family
of continued-fraction return depths associated with the row. The adaptive
two-arc cylinder $0<d<\varepsilon$ and endpoint/return machinery would be aimed
at constraining the mechanical remainder $\delta=pz\bmod u$, not merely at
locating a minimizing coordinate.

The proposed interface is then:

```math
\begin{aligned}
\text{Layer 2 geometry}
&\Longrightarrow
\text{fixed or finite boundary-distance families},\\
\text{Knight polynomial plus gcd theory}
&\Longrightarrow
\text{asymptotic exclusion of each family}.
\end{aligned}
```

Quarter/no-lift arithmetic remains a residual gate for genuinely interior
defects and for exceptional subtori or recurrence-degenerate families left by
the gcd theorem.

### 5. Proposed immediate audit sequence

These are recorded recommendations, not adopted canonical directions:

1. Audit whether an existing two-index $S$-unit gcd theorem proves the required
   $m=1$ subexponential bound uniformly in the near-critical cone.
2. State and exclude the theorem's exceptional subtori using the
   multiplicative independence of $2$, $3$, and $5$ in the exact language of
   that theorem.
3. Construct and factor the $m=2$ and $m=3$ resultant recurrences, classify
   root-of-unity ratios and shared recurrence factors, and test whether the
   fixed-$m$ formulation remains nondegenerate.
4. Reframe the Layer 2 research question around bounded or finite-return
   control of $\min(\delta,z-\delta)$.
5. Apply quarter/no-lift only to the structured exceptional or interior
   survivors.

The central proposed first move is therefore the literature and hypothesis
audit for the $m=1$ gcd bound, not another unstructured finite-field
enumeration.

## Entry 10: Standalone Singleton Theory-Agent Handoff

Prepared the self-contained packet
[`prompts/singleton-theory-agent-context-2026-07-16.md`](./prompts/singleton-theory-agent-context-2026-07-16.md)
for a new theory agent with no repository access. It preserves the accelerated
Collatz and row model, AB minimax and zero-bridge scope, canonical bridge/loss
coordinates, singleton profile and Green response, quarter/no-lift interface,
the coprime Knight chain through R41, the transferable Layer 2 two-arc and
endpoint-root results, all current open cases, and known insufficient routes.

The packet asks for a critical independent advance rather than assuming the
$S$-unit program is correct. It gives priority to an exact theorem/hypothesis
audit, a decisive obstruction to that route, fixed-$m$ recurrence analysis, a
Layer 2 boundary-distance compression lemma, or a stronger alternative using
the proved singleton structure. No canonical directions were changed.

## Entry 11: Compact Mathematical Packet Revision

Replaced the first explanatory version of the singleton handoff with a compact
mathematical packet for an expert theory agent. The revision removes the
result-label crosswalk table and other redundant prose, compresses definitions
and implications into displayed identities, retains only status tags and
hypothesis boundaries, and assumes fluency with Collatz, Christoffel/Sturmian
words, Green operators, resultants, recurrence gcds, and $S$-unit theory.

No output format or menu of acceptable returns is prescribed. The agent has
latitude to choose its proof route, critique the current architecture, and
structure its response.

## Entry 12: Geometric-Cofactor Exclusion And Dual-Resultant Finite Front

Source: user-supplied theory-agent return on 2026-07-16, beginning “I found two
substantial reductions.”

The return contains three verified advances, promoted as R42–R44:

1. For $d=\gcd(n,u)>1$, the factorization
   $M_{u,z}=S_dM_{u/d,z/d}$ makes singleton admissibility imply
   $S_d\mid\omega_p/2$. Since $S_d>1$, $\gcd(S_d,6)=1$, and
   $\omega_p/2$ is $2$-$3$-smooth, every noncoprime singleton is excluded
   exactly.
2. In coprime rows, the new $\delta$-side resultant and R41's complementary
   $m$-side resultant are nonzero and satisfy

   ```math
   0<|R_\delta(u)|\le3^{\delta+1+u/2},
   \qquad
   0<|V_m(z)|\le5^m17^{z/2}\quad(m\ge2).
   ```

   The factor $2^z$ in the second resultant is exactly cancelled by the
   leading coefficient in
   $\prod_j\max(1,|\beta_j|)=\mathcal M(P_m)/2$; no normalization is missing.
   At $m=1$, $D\mid5^z-3\cdot2^{z-1}$.
3. The two estimates overlap at normalized exponent
   $0.950810129956\ldots<1$. The Barina cycle-row cone makes this margin
   uniform, and the imported Baker bound makes $D=2^{n-O(\log n)}$.
   Consequently the coprime singleton branch reduces to an effectively finite
   front.

This is not yet a complete singleton exclusion theorem. The effective Baker
constant and onset have not been extracted, and no certified census covers
the resulting front. The return's claimed $n\le1000$ census is external data,
not repository evidence. A repository probe was implemented to reproduce it;
its artifacts and final counts are recorded separately after completion.

The fixed-$m$ recurrence-gcd program and Layer 2 argmax classification are no
longer proof-critical for the asymptotic singleton reduction. They remain
potential tools for shrinking the finite front, interpreting the minimizing
root, and extending the method to higher bridge rank. This strategic change
is preserved here pending explicit review before any directions-file update.

The theory-agent packet and repository guidance now state that theory agents
must not run computations or generate data unless explicitly asked. They may
propose a falsification target; repository-side agents implement and reproduce
accepted probes.

## Entry 13: Explicit Front And Complete Singleton Closure

The abstract Baker debt in Entry 12 is discharged by an explicit primary
source already adjacent to the cycle-length work. Simons–de Weger, Lemma 12,
records Rhin's estimate

```math
\Lambda=n\log2-u\log3
>
\exp\!\left[-13.3\left(0.46057+\log u\right)\right].
```

This implies the numerical denominator bound

```math
D>10^{-3}n^{-13.3}2^n.
```

On a hypothetical nontrivial cycle, Barina's $2^{71}$ basin and the
cycle-product identity give

```math
\log_2 3<\frac nu<1.585.
```

Split singleton remainders at $\theta=\delta/u=0.451$. R43 gives

```math
\theta\le0.451
\Longrightarrow
|R_\delta(u)|\le3\cdot2^{0.951n},
```

and, for $\theta>0.451$, either

```math
m\ge2
\Longrightarrow
|V_m(z)|<2^{0.951n},
```

or the $m=1$ residual is below $2^{0.858n}$. Therefore every coprime
singleton has a necessary nonzero resultant below
$3\cdot2^{0.951n}$.

The explicit comparison

```math
0.049n>13.3\log_2n+\log_2(3000)
```

holds at $n=3423$ with margin greater than $0.0203$ bits and is strictly
increasing thereafter. Thus coprime singleton divisibility is impossible for
every $n\ge3423$.

The canonical standalone cycle-length result CB-R8 excludes every nontrivial
positive cycle through

```math
n=114{,}208{,}327{,}603,
```

conditional on the same Barina import. It therefore covers the whole finite
front with overwhelming overlap; no singleton census through a Baker onset is
needed. R44 is promoted to complete coprime singleton exclusion, and R42 plus
R44 gives R45, complete singleton-bridge exclusion conditional on Barina.

The earlier $n\le1000$ congruence census remains valuable independent bounded
evidence and a regression panel, but it is not part of the closure proof.

## Entry 14: Repository Reproduction Of The Singleton Census

Implemented `tools/probe_singleton_knight_census.py` with exact arithmetic,
row-level CSV streaming, a hit JSONL ledger, periodic metadata checkpoints,
and detached-screen progress. Focused tests verify the row predicate, Bézout
unit identities, incremental polynomial powers, and durable output counts.

The detached run `singleton_knight_n1000_20260716` reproduced the external
report exactly:

```math
39{,}826\text{ coprime AB rows},\qquad
11{,}501{,}261\text{ legal singleton phases},\qquad
0\text{ hits}.
```

The reviewed summary is
`working_data/constrained_rho_families/singleton_knight_census_n1000_20260716_summary.md`;
the durable program-level promotion is E0 in
`constrained-rho-families-emp-results.md`.

A companion exact size-bound scan over the full AB strip left
$1{,}247{,}155$ phases unexcluded by the coarse bounds through $n=1000$.
This is not a counterexample to R44: the broad scan intentionally omitted the
cycle-row cone $n/u<1.585$. It remains an exploratory calibration in the
working-data summary and is not promoted as a research result.

## Entry 15: Post-Singleton Generalization Packet

Before preparing the next theory-agent handoff, two proposed higher-rank
interfaces were checked and promoted as exact results.

For every noncoprime legal bridge,

```math
D\mid F(L)
\Longrightarrow
S_d\mid\Delta(L).
```

This is R46, the universal geometric-cofactor gate. R42 is its singleton
no-cancellation case.

For every coprime legal bridge, with
$r_t=tz-u\lfloor tz/u\rfloor$,

```math
F(L)
\equiv
\gamma^{n(u-1)}
\sum_{t=0}^{u-1}\gamma^{-(r_t+uL_t)}
\pmod D.
```

This is R47, a lossless universal Laurent-polynomial representation. It
exposes the real higher-rank debt: the raw arithmetic expression has $u$
terms, whereas singleton reversal compresses to complementary three-term
polynomials.

Prepared the compact self-contained packet
`prompts/post-singleton-2026-07-16.md`.
It imports R42–R47, the bridge/Green superlevel algebra, the exact Layer 2
arc and endpoint interfaces, and the cycle-facing support gate. It asks for an
independent word-to-geometry-to-arithmetic classification or another
substantial infinite-class exclusion. It forbids computation and prescribes no
output format.

The packet ends with four explicitly non-binding hypotheses for critique:
rank-two complementary polynomials, high-rank clearance-or-compression,
noncoprime cofactor anti-cancellation, and Layer 2 compression of R47 to a
subunit-exponent elimination problem. These hypotheses follow the open task
and are not presented as assumptions or a preferred route.

## Entry 16: Post-Singleton Packet Definition Audit

Audited `prompts/post-singleton-2026-07-16.md` as a standalone packet for an
agent with no repository access. The initial draft was not fully
self-contained: it used several imported symbols without local definitions,
reused $m$ for two unrelated lengths, and used “rank two,” “active contact,”
“laminar,” and “near-AB” without fixed mathematical meanings.

The revised packet now defines the row and cycle matrix, $m(w)$, $m_A$,
$w(L)$, $R_\delta$, $V_m$, $A_d$, $B_d$, $S_d$, $\Lambda_{n,u}$,
$S_u(\Lambda)$, $s(L)$, and every Layer 2 walk/clearance symbol. The Layer 2
skeleton length is $r$, avoiding collision with the Knight parameter
$m=z-\delta$. Rank language is replaced by the explicit invariants $\tau(L)$
and $s(L)$. Proposed endpoint compression now requires an explicit
bridge-to-skeleton map, and the four hypotheses state fixed constants,
bounded-term conditions, divisibilities, and size bounds rather than informal
route labels.

The audit changed no promoted theorem or research direction. It corrected the
packet's AB gap word to “lower mechanical,” restricted the $O(1/u)$ singleton
loss statement to $u\to\infty$ with $\Lambda_{n,u}\to1^+$, and made the R32
support gate explicitly least-period and conditional on the imported basin.
`tools/repair_math.py --check` reports the packet clean.

The packet also carries a brief scope warning: beyond $\tau(L)=2$, direct
iteration of the singleton/Knight route is unlikely to preserve bounded-term
compression and should be treated as a test rather than the default
architecture.

## Entry 17: Generalization Packet Target Correction

The first theory-agent response immediately pursued $\tau(L)=2$. That reading
was reasonable: the packet foregrounded rank two in its final uncertainty and
first hypothesis despite intending a scalable post-singleton architecture.

Revised the task and acceptance criterion. The requested theorem must now
apply to a bridge family with unbounded $\tau(L)$ or $s(L)$, or give a uniform
reduction for every legal bridge. A rank-two result is explicitly insufficient
as the main answer and may be used only diagnostically or as a supporting
lemma for a uniform mechanism. The hypotheses now concern an unbounded family
$\mathcal F$; the bounded-rank Knight hypothesis was removed, and the
noncoprime laminar hypothesis now permits arbitrarily many interval tokens.

## Entry 18: Change-Of-Order Theory Return And Verification

Source: user-supplied theory-agent return on 2026-07-16, beginning “The
packet's missing compression mechanism appears to be change of order.”

The return found two independent exact compression mechanisms.

In a noncoprime row, writing $(n,u,z)=d(n_0,u_0,z_0)$ factors the mechanical
weights blockwise:

```math
\omega_{ju_0+s}
=
2^{jn_0}3^{(d-1-j)u_0}\omega_s^{(0)}.
```

Concatenated reduced bridges therefore obey the exact block-loss formula R48.
After subtraction of a repeated background, the entire background disappears
modulo $S_d$ and only a defect polynomial at
$\vartheta=2^{n_0}3^{-u_0}$ remains. The proposed one-defective-block
exclusion is correct. Verification also gives the stronger R49: the same
legal unit-cell defect may occupy any nonempty proper subset of the repeated
blocks; its residual is a unit times a positive proper subsum of $S_d$ and
cannot vanish.

In a coprime row, sorting by

```math
r_t=tz\bmod u
```

turns the base Laurent exponents into consecutive ranks. Multiplication by
$1-Y^{-1}$ telescopes every constant-height plateau to two endpoints. Since
$1-\gamma^{-1}$ is a unit modulo $D$, this is a lossless equivalence, now R50.
The low-rank cap family

```math
L_t=\mathbf1_J(r_t),
\qquad
J\subseteq\{1,\ldots,z-1\},
```

is automatically legal and yields the signed endpoint polynomial R51. For
$J=[a,b]$, the three-term polynomial

```math
Q_{a,b}(X)=X^{b+1}-X^{b+1-a}+1
```

has a nonzero necessary resultant small enough for the existing Baker and
finite-cycle overlap. R52 therefore excludes this complete coprime family.

Two scope corrections were required before promotion:

1. the exclusion assumes $\gcd(n,u)=1$;
2. it assumes $[a,b]\subseteq\{1,\ldots,z-1\}$, because $b+1\le z$ is used
   in the resultant bound.

It does not yet exclude arbitrary Knight-order intervals or the corresponding
noncoprime cap family. Subject to these corrections, R48–R52 are promoted to
`constrained-rho-families-results.md` and the theory result index.

This round did not use Layer 2 sign, clearance, parent-anchor, or return
machinery. The structural operation is instead modular reordering followed by
an exact discrete derivative. Layer 2 remains a possible way to prove plateau
or complementary-span control for broader families, but it is not an input to
the present exclusions.

## Entry 19: Local Cyclotomic And Mahler Exploration

The noncoprime multi-defect direction has an exact componentwise form. For

```math
f(Y)=\sum_{j=0}^{d-1}\delta_jY^j,
```

R48 admissibility gives $f(\vartheta)=0\pmod{S_d}$, while
$\Psi_d(\vartheta)=0\pmod{S_d}$. Factoring

```math
S_d
=
\prod_{\substack{e\mid d\\e>1}}\Phi_e(A,B)
```

gives the exact component gates

```math
\Phi_e(A,B)
\mid
\operatorname{Res}(f,\Phi_e)
\qquad(e\mid d,\ e>1).
```

This is promoted as R53. Zero resultants are not failures of the method: they
identify exact cyclotomic support patterns that cancel on one homogeneous
component. Full $S_d$ cancellation still requires compatibility across every
component. For two unit defects at separation $h$, putting
$q=d/\gcd(d,h)$ gives the further necessary scalar condition

```math
S_d
\mid
\delta_j^q-(-1)^q\delta_i^q.
```

The most useful next cyclotomic questions are therefore:

1. classify sparse $f$ sharing a factor with $\Phi_e$;
2. for a nonzero component resultant, compare its size with
   $\Phi_e(A,B)$ or isolate a primitive prime divisor whose order is exactly
   $e$;
3. group multiple unit-cell defects by identical defect coefficient before
   treating genuinely different $2$-$3$ monomials;
4. determine whether the two-defect scalar gate produces another
   complementary-resultant pair or merely a generalized-Fermat residue debt.

On the coprime side, every R51 polynomial is monic with constant term $1$, so
its resultant with $X^u-2$ is nonzero. Two exact bounds are now R54:

```math
|R_J(u)|
\le
2^{B_*}(2k+1)^{u/2},
```

from discrete orthogonality on the circle $|X|=2^{1/u}$, and

```math
|R_J(u)|
\le
3^{B_*}M(Q_J)^u,
```

from the multiplicative Mahler measure. The first improves the one-interval
cycle-cone exponent from $0.929$ to less than $0.870$, but it still fails at
$k=2$: the factor $(2k+1)^{u/2}$ already consumes too much exponential
budget. Thus coefficient norm alone cannot be the multi-interval mechanism.

At the full cap edge $B_*=z$, a uniform asymptotic Mahler argument would need
approximately

```math
M(Q_J)<1.5777.
```

This is a sharp research target, not a proved estimate, and is strong enough
that it should be tested before being adopted. The special form

```math
Q_J(X)=X^{B_*}-(X-1)A_J(X),
\qquad
A_J\in\{0,1\}[X],
```

may support a restricted Mahler theorem, but arbitrary $J$ should not be
assumed to have uniformly small measure. The alternative theory-agent idea—a
complementary or reversal polynomial controlled by unused rank span—remains
open and may be more realistic for large $k$.

No main directions file is changed in this round. The cyclotomic and Mahler
routes remain recorded here for review, with their exact proved interfaces in
R53–R54 and their closure debts explicit above.

## Entry 20: Integer-Admissibility Wall Packet

Created the self-contained theory-agent packet
[`../wall-unification/prompts/ia-wall-2026-07-17.md`](../wall-unification/prompts/ia-wall-2026-07-17.md).
It asks for a scalable exact-return obstruction and presents the provisional
classification

```math
\text{structurally remote / far return}
\quad\cup\quad
\text{high return / arithmetically compressed}.
```

The packet does not assume that high return forces AB structure. It asks the
agent to prove, sharpen, falsify, or replace that bridge. Its established
inputs are the exact return defect $E_j=DR_j-\rho_j$, the periodic carry
cocycle, AB minimax and canonical bridges, Green response, the exact clumped
floor, triangular address and integer shadow, the finite cycle front, and the
proved singleton/repeated-block/Knight-interval arithmetic exclusions.

The packet also records the current method boundaries:

```math
\begin{aligned}
&\text{fixed-basin floor exclusion fails in terminal critical rows},\\
&\rho\bmod D\text{ has no observed special zero-residue signature},\\
&\text{uniform two-interval Mahler size is false},\\
&\text{finite word realizability is automatic},\\
&\text{the measured entry/phase mismatch is empirical, not a theorem}.
\end{aligned}
```

The three presently ununified coordinate orders are made explicit:

```math
\text{bridge/Green}
\quad\leftrightarrow\quad
\text{Knight/resultant}
\quad\leftrightarrow\quad
\text{address/carry/shadow}.
```

Candidate directions are supplied only for critique: return-defect rigidity,
a high-return inverse theorem, root-free contact transversality, cylinder
complexity of mechanical factors, and a change-of-order compression. The
agent is instructed not to compute, and no output format is imposed.

During the packet audit, repository ER6 was found to be a vacuous pointer to
a synthesis artifact. The empirical index now defines the canonical
row-scaled floor quantile, DKW bound, Haar-rooted cylinder, cylinder lift,
same-cylinder ratio, Haar loss, first-visible entry exponent, and
candidate-scale gap. ER6 now states five named finite-sample findings with
their numerical domains and limitations: row-supply fit, two-sided-cylinder
lift, same-cylinder low-loss bias, first-visible-entry separation, and the
candidate-scale-gap panel.

No current directions file is changed. The broad wall classification remains
a theory-agent question until reviewed.

## Entry 21: Repository-Wide Empirical Index Audit

Audited ER1--ER9 against the empirical-results standard:

```math
\text{named object}
+\text{standalone claim}
+\text{exact domain/population}
+\text{method/arithmetic}
+\text{uncertainty or census status}
+\text{reproduction/provenance}
+\text{interpretation boundary}.
```

The index now defines and uses the row-scaled floor quantile $C_p$, DKW bound,
dyadic proxy $H_2$, CF rms ratio $R_{\mathrm{CF}}$, Poisson occupancy error
$\Delta_{\mathrm{occ}}$, Haar-rooted cylinder $\mathcal C_{H,K}$, cylinder
lift $\Lambda_{H,K}$, same-cylinder ratio $\mathcal B_C$, Haar loss $L_H$,
first-visible entry exponent $e_F$, candidate-scale gap
$G_{\mathrm{scale}}$, closure-load ratio $\chi_{\mathrm{load}}$, clumped-floor
indicator $B_{\mathrm{clump}}$, singleton Knight residue $K_{n,u}(\delta)$,
and Mahler exceedance fraction $\widehat p_B(\tau)$.

Substantive corrections found during the audit:

1. ER5 now excludes the all-zero word from its positive-cycle count and states
   the exact `17` $q_0=1$ primitive rotations over $n=1,2,3,11$.
2. ER6-A's `matched/seed` quantity is a window rate, not a probability;
   overlapping windows can make it exceed one.
3. ER6 now states the exact selected cylinder/cohort records rather than only
   lift ranges.
4. Nine stale `working_data/` source paths in the tracked integer-cylinder
   summary and its generator now point to their existing topic subdirectories.

ER1--ER9 now state their finite domains and quantitative results directly;
links provide provenance and reproduction rather than mathematical content.
The phase-mismatch panels remain outside the canonical index: they are carried
in the IA-wall packet as targeted legacy evidence because their gates and
minimum-phase transfer have not yet been audited into a standalone uniform
empirical result.

Verification:

```text
uv run pytest tests/test_probe_singleton_knight_census.py \
  tests/test_probe_two_interval_mahler.py -v
```

passed `10/10`; math-repair checks, Markdown-link resolution, generator/data
source-path equality, source-path existence, Ruff lint/format checks, and
`git diff --check` also passed.

## Entry 22: Shadow-Minimum Coordinate and Phase-Transfer Audit

The explainer's former phase-mismatch claim was audited from the raw exact
panels upward. The plotted fields were

```math
\texttt{shadow\_first\_fraction}
=
\frac{\min M_{B,C}(w)}n,
\qquad
\texttt{ab\_first\_fraction}
=
\frac{\min A(n,u)}n,
```

where $M_{B,C}(w)$ is the suffix-multiplier minimum index set and $A(n,u)$
is the canonical AB active-well set. They were not
$\operatorname{frac}(\log_2P_t)$. The earlier unit-circle interpretation was
therefore incorrect.

An independent exact audit re-enumerated all starts $1\leq x<2^B$ in six
panels, reconstructed the accepted shortcut words, computed the multiplier
minima using exact rational arithmetic, reconstructed the AB wells, and
recomputed cyclic distances and the suffix fluctuation gate. Accepted-start
sets and index sets matched exactly; displayed floating fields matched within
$5\times10^{-13}$.

The selected $(233,147),B=24$ panel retains its numerical medians,

```math
\operatorname{med}\theta_{\mathrm{sh}}=0.813,
\qquad
\theta_A=0.369,
\qquad
\operatorname{med}d_{\mathrm{sh},A}=0.444,
```

but the result does not transfer. Nearby caps and other rows have different
medians, and exact zero- or near-separation witnesses occur. The retained
finding is a panel-dependent cyclic-index diagnostic, not a root-free phase
law, uniform separation, AB-well-width comparison, or transfer from the
suffix-shadow minimum to the cyclic-profile minimum.

The correction was promoted to
`integer-admissibility/integer-admissibility-emp-results.md` and ER10, with the
reviewed table `data/ia_shadow_ab_displacement_profile_20260717.csv`. Explainer §8 and
Figure 12 now show all audited panels and their small-distance witnesses. The
same correction was propagated into the IA-wall theory packet.

An explainer-wide support inventory found two remaining empirical promotion
debts: the §5 entry–precision cohorts and the §9 centered-defect fields still
read untracked raw records. These are recorded in
`integer-admissibility-explainer-evidence-audit.md`; the unsupported numerical
one-exchange statement in §11 was removed pending promotion. No directions
file was changed.

## Entry 23: Scope Clarification — Separation Survives, Uniform Transfer Does Not

The audit does not negate the selected-panel separation. It confirms

```math
\begin{aligned}
(n,u,B)&=(233,147,24),\qquad N=62,\qquad
\operatorname{med}d_{\mathrm{sh},A}=0.444206\ldots,\\
\sigma_{\mathrm{arc}}&\leq1.2:\qquad N=27,\qquad
\operatorname{med}d_{\mathrm{sh},A}=0.459227\ldots,\qquad
\min d_{\mathrm{sh},A}=0.081545\ldots.
\end{aligned}
```

Thus the finite displacement in that panel is solid. The audit reverses only
the stronger claims:

```math
\theta=j/n\neq\operatorname{frac}(\log_2P_t),
```

the specific $0.37/0.83$ cross-row landmark, and any inference of a common
positive lower bound or automatic transfer to the cyclic-profile minimum.
Nearby panels continue to show nontrivial median distances, including
$0.399142\ldots$ for the full $(233,147),B=25$ cohort, while their small
witnesses show that additional gates or a different root-free coordinate are
needed for a deterministic wall.

## Entry 24: Canonical Direct Census and Circular Explainer

The shadow--AB finding was recast as the exact finite-population
**shadow--AB cyclic displacement profile**

```math
F_{n,u;B,C,G}(\delta)
=
\frac1{|G|}\#\{x\in G:d_{\mathrm{sh},A}(w(x))<\delta\},
```

with named median displacement $\Delta_{0.50}$ and minimum displacement
$\Delta_{\min}$. The deterministic low-fluctuation cohort is defined by the
declared $\sigma_{\text{arc}}\leq1.2$ rule. These are exact finite-population
statistics: no sampling model, confidence interval, $p$-value, or asymptotic
inference is used.

A fresh direct run enumerated all starts in the six declared panels without
reading the legacy phase tables. It independently reproduced all `12`
full/cohort summary rows, including

```math
\begin{aligned}
(233,147;B,C)&=(233,147;24,32),\qquad |G|=62,\\
\Delta_{0.50}(G)&=0.4442060085\ldots,\qquad
F_G(0.10)=3/62,\qquad F_G(0.15)=4/62,\\
|G_{\mathrm{low}}|&=27,\qquad
\Delta_{0.50}(G_{\mathrm{low}})=0.4592274678\ldots,\\
\Delta_{\min}(G_{\mathrm{low}})&=0.0815450643\ldots,qquad
F_{G_{\mathrm{low}}}(0.15)=3/27.
\end{aligned}
```

Canonical artifacts are
`data/ia_shadow_ab_displacement_profile_20260717.csv`, the `62` selected-panel
records in `data/ia_shadow_ab_displacement_row233_147_B24_20260717.csv`, and
`tools/enumerate_shadow_ab_displacement.py`. Explainer Figure 12 was restored
to an accurate circle of normalized word position $j/n$; its lower-division
caption and prose state the finite result directly, while one technical
footnote records the population, statistic, cohort rule, threshold convention,
arithmetic, and reproduction paths. No directions file was changed.

## Entry 25: Empirical-Result Workspace Naming Correction

The empirical-result audit moved the two selector-facing findings from the IA
root into the selector-phase workspace. The identifiers and canonical path
used by current documents are now SP-ER1--SP-ER2 and
`integer-admissibility/selector-phase/selector-phase-emp-results.md`.
Earlier entries retain the former IA labels and path as historical provenance.

## Entry 26: Complementary Resultants And Corrected Root Switching

**Status: received proposal audited; exact finite census promoted as E1 on
2026-07-18; uniform inequality remains conjectural.**

The follow-up theory pass proposed complementary resultants for each legal
two-Knight-interval cap:

```math
R_2(Q_J)=\operatorname{Res}(Q_J,X^u-2),
\qquad
R_3(Q_J)=\operatorname{Res}(Q_J,X^n-3).
```

The supplied scanner was treated only as reference code because it wrote its
result artifact at normal completion and did not distinguish factors relevant
to the row modulus.  The repository-native reconstruction streams row
summaries, witnesses, progress, logs, and a live summary.  It separately
computes

```math
\gcd(R_2,R_3),
\qquad
\gcd(D,R_2,R_3),
\qquad
\gcd(D,Q_J(\gamma)).
```

The exact census covers all `141` eligible coprime positive-$D$ AB rows
through $n=60$ and all `738,963` legal caps with exactly two maximal Knight
intervals.  There are no cases with $\gcd(R_2,R_3)\ge D$.  The largest ratio
is $11/1909$ at row $(12,7)$ for
$Q=X^4-X^3+X^2-X+1$.

The corrected root-switching statistic materially sharpens the received
report.  The reported large-row factor `71` is coprime to that row's $D$, so
it demonstrates only raw complementary overcount.  In the exhaustive small
domain, however, `73` caps have the genuinely modulus-relevant strict
inequality

```math
\gcd(D,R_2,R_3)
>
\gcd(D,Q_J(\gamma)).
```

The switched factors are in
`{5, 11, 17, 25, 41, 73, 109, 157, 277}`.  None supplies the full modulus,
and no exact complementary-criterion false positive occurs.  Therefore an
equality proof is unavailable even after intersection with $D$, while the
strict size conjecture remains strongly supported on its exact finite domain.

The proof-facing split is now:

1. the diagonal component
   $(Q(X),X^u-2,X^n-3)$, detected by the Knight unit;
2. the saturated off-diagonal component

   ```math
   \left(Q(X),Q(Y),X^u-2,Y^n-3\right):(X-Y)^\infty;
   ```

3. a Fitting, Smith, subresultant, or exact factor bound showing their total
   contribution remains below $D$ for legal two-interval caps.

Artifacts are under
`working_data/constrained_rho_families/two_knight_resultants_n60_20260718*`;
the tool, tests, and detached runner are
`tools/probe_two_knight_resultants.py`,
`tests/test_probe_two_knight_resultants.py`, and
`working_data/run_two_knight_resultants_n60_20260718.zsh`.

## Entry 27: Prime-Local Two-Knight Target

**Status: theory follow-up audited on 2026-07-18; program target sharpened,
uniform theorem still open.**

The completed resonant-extension audit proves in RE-R4 that the simultaneous
Laurent quotient is exactly the distinguished Knight fiber:

```math
(Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma).
```

This separates exact Knight nonvanishing from the two norm projections.
Uniform exclusion of a legal cap needs only

```math
D\nmid\gcd(R_2(Q_J),R_3(Q_J)),
```

not the stronger numerical bound $\gcd(R_2,R_3)<D$ seen throughout E1.
Equivalently, it is enough to find one $p^e\parallel D$ such that

```math
\min\{v_p(R_2),v_p(R_3)\}<e.
```

The exact theory fork is therefore:

1. prove direct Laurent ideal nonmembership for legal two-interval cap
   polynomials, using sparse syzygies or a declared finite relation lattice;
2. or control the norm route prime-locally, separating the diagonal Knight
   point from off-diagonal switching and treating ramified primes through
   local algebra lengths, Fitting ideals, subresultants, or primary data.

The first route avoids root-switch overcount but still needs a legal inverse
theorem.  The second directly exploits complementary resultants but cannot use
finite-field point counting alone at ramified primes.  The active directions
now use prime-local nondivisibility as the first two-Knight theorem target.

## Entry 28: R43 Proof-Completeness Audit

**Status: theorem proof completed and checked 2026-07-19; R43 statement and
downstream numerical constants unchanged.**

The canonical results file previously stated R43's dual divisibility,
nonvanishing, and Mahler bounds without a complete proof section.  The audit
verified and inserted the missing derivation:

1. R38--R39 give $f_\delta(\gamma)=P_m(\gamma)=0\pmod D$, while the Knight
   unit gives $\gamma^u=2$ and $2\gamma^z=3\pmod D$.  Integral resultant
   Bézout identities therefore give both divisibilities.
2. The legal ranges $1\le\delta<z<u$ and $m=z-\delta<z$ put
   $f_\delta$ and $P_m$ below the degrees of the Eisenstein-irreducible
   polynomials $X^u-2$ and $2X^z-3$, proving both resultants nonzero.
3. Landau's inequality gives the exact coefficient-norm bounds
   $\mathcal M(f_\delta)\le\sqrt3$ and
   $\mathcal M(P_m)\le\sqrt{17}$ for $m\ge2$.  The resultant root products
   then give

   ```math
   |R_\delta(u)|\le3^{\delta+1+u/2},
   \qquad
   |V_m(z)|\le5^m17^{z/2}.
   ```

4. For $m=1$, direct evaluation at the root $5/2$ gives
   $V_1(z)=2(5^z-3\cdot2^{z-1})$; oddness of $D$ removes the factor $2$ from
   the divisibility.

No theorem scope or downstream R44 threshold changed.  This entry records a
documentation/proof-completeness repair, not a new result.

## Entry 29: Mechanical-Position Symbol Audit

**Status: notation correction recorded 2026-07-19; R37--R38 identities
rechecked and unchanged.**

R37--R38 formerly used $d_p=\lfloor pn/u\rfloor$ for the $p$th mechanical
one-position. The reciprocal-band/prime-local stack now reserves $d_p$ for
the distinguished capped depth
$\min\{e,v_p(Q(\gamma_p))\}$. The canonical live singleton notation is

```math
\operatorname{pos}(p):=\left\lfloor\frac{pn}{u}\right\rfloor.
```

Substitution in R37--R38 leaves the adjacent-swap monomial,
$j_p=(\operatorname{pos}(p)-q)\bmod n$, and the discrepancy
$np-u\operatorname{pos}(p)=\delta$ verbatim-equivalent to their prior forms.
Earlier ledger entries retain positional $d_p$ as a historical alias.


## Entry 30 — CR11 reviewed core extraction (2026-10-05)

Integrated [CRF-R55–R63](../results/CRF-integrality-results.md) from PACG1's named reviewed subsets,
with the exact source/review and pruning map in
[LOP8/07](../../../coordination/rounds/cr11/2026-10-05-cr11-LOP8-07-int.md).
The same-root interval kernel, selected block carries, sparse transition identity, canonical seam, LCM denominator split and genuine terminal-run remainders are consolidated. Exact decoder parity and private-prime scope guards are retained. SA/MIN/INV and HERON binary run-count bootstraps remain held; no generic cycle exclusion is inferred.
Source history and evidence are preserved. No mathematical search or prior
fixture panel was rerun; no direction change or round closure is implied.

## Entry 31 — CR11 late audits resolve seam and run holds (2026-10-05)

KITE10/37 independently accepts OTTR SA/MIN/INV; BISON10/27 independently
accepts HERON's complete binary run bootstrap with explicit finite onset.
Integrated one [seam-separated branch theorem and one fourteen-run theorem](../results/CRF-seam-run-results.md)
as CRF-R64–R65, preserving the difference between sign activation, low-placement
activation and cycle exclusion. Ten-/twelve-run milestones are supporting steps,
not separate constraints. The active positive-margin, nonactive three-valued,
and binary seven-plus-run branches remain open. Earlier held status is historical,
not rewritten in its receipt. Exact intake and independent assembly review are in
[LOP8/08](../../../coordination/rounds/cr11/2026-10-05-cr11-LOP8-08-int.md).
No mathematical regression or search was rerun and no direction changed.
