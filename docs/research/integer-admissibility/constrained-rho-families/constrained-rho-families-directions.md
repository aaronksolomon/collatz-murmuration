# Constrained Word–$\rho$ Families — Current Directions

Date: 2026-07-18
Status: canonical arithmetic-arm directions under the accepted IA framework

This program begins where the generalized $\rho$ local-ladder exploration
branches.  RLL supplied exact rooted recurrences, plateau geometry,
zero-return language, monodromy normal forms, and falsification of overly
broad convexity principles.  The full local-ladder conjecture is not required
for the present arithmetic target.

The governing results and notation are in
[`constrained-rho-families-results.md`](./constrained-rho-families-results.md);
new work belongs in
[`constrained-rho-families-work-03.md`](./constrained-rho-families-work-03.md).

The repository-wide governing architecture is
[`../integer-admissibility-directions.md`](../integer-admissibility-directions.md).
This module supplies its exact arithmetic arm.  Structural localization comes
from wall unification; Green and basin bounds are supporting Archimedean
coordinates rather than a required serial stage.

## 1. Primary Objective

Classify canonically AB-rooted legal gap words by the attainable values of

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
=M_{u,z}-F_{r_{\mathrm{AB}}}(\boldsymbol\gamma),
```

and determine whether those values can meet

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
\equiv
M_{u,z}-D
\pmod{2D}.
```

One canonical root per necklace is sufficient for this arithmetic question.
The target is therefore constrained canonical word families and their
$\rho$-loss spectra, not ascent of $\rho_{\min}([\boldsymbol\gamma])$ across the full row.

### Priority A — Cycle-facing row routing

CRF-R32 supplies the first row-specific family reduction. Put

```math
\beta_{\mathrm{basin}}=1-\frac{2^{71}}{m_A}.
```

Every hypothetical cycle bridge obeys

```math
\sum_{t:L_t>0}\omega_t
\le2M_{u,z}\beta_{\mathrm{basin}},
\qquad
s(L)<4S_u(\Lambda_{n,u})\beta_{\mathrm{basin}}.
```

Use the exact weighted budget before invoking a general obstruction module.
When it forces support at most one or two, CRF-R11 already exhausts the rooted-loss
families and the remaining target is their total rooted-plus-rotation response.
Canonical rank-one optimality is not required for this reduction.

## 2. Proved Foundation — Legal Maximum-Rooted Bridge Language

The exact rooted inverse is now proved:

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

Legal maximum-rooted bridges are exactly the arrays satisfying

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

Primitivity remains a refinement for general bridge families, although CRF-R12
closes it for every singleton.  The chosen canonical maximum-plateau tie-break
also remains a refinement.  Neither is required for the lossless one-root
divisibility criterion.

## 3. Priority B — Attainable Rooted-Loss Bands

For a stated structural or certificate question, compute exact values of

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_t\omega_t(1-2^{-L_t})
```

for legal canonical bridges, retaining:

- exact loss and residue modulo $2D$;
- support phases, weighted support, area, maximum height, and excursions;
- first and last AB contact;
- primitive/imprimitive status and canonical-root tie type;
- distance to the required residue class.

The canonical loss is injective on canonical rooted words (Results CRF-R5), so
equal-loss collisions do not provide compression.  The aim is not an
undifferentiated word census: group residue behavior and exact loss formulas
by bridge family, local factor language, return skeleton, and sparse defect
template.

`mechanical_interval_weight_sum` now evaluates every CRF-R11 interval syndrome
from a compressed Christoffel increment program, either exactly or modulo a
requested modulus.  Future interval computation should use this primitive and
must still be tied to a stated family-exhaustion or obstruction question.

## 4. Priority C — Low-Loss Constrained Families

The exact marginal law makes broad new support expensive and concentrated
defect comparatively cheap.  Classify low-loss words by increasingly precise
constraints:

1. defect support size and weighted duration;
2. excursion count and height;
3. sparse interval templates;
4. AB/Sturmian local factor type;
5. repeated lattice contacts and return skeleton;
6. primitive cyclic closure.

The desired output is a finite or recursively generated family language for
the residue-near spectrum, with exact loss formulas for each family.

The unrestricted rooted minimum is now proved to be a single unit spike:

```math
\min_{L\ne0}\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\min_{a_{p-1}=1}\frac{\omega_p}{2}.
```

CRF-R12 proves that every legal singleton bridge is primitive.  CRF-R13 proves that
all of its maximum-walk rerootings remain singleton bridges and identifies the
unique root selected by the canonical minimum-$F$ rule.  The $n\le18$ panel
proves more only in its finite domain: the minimum positive canonically rooted
loss among primitive words is a singleton.  That stronger canonical rank-one
optimality remains open; primitivity and singleton rerooting do not.

## 5. Priority D — Closed Singleton Gate And Rank Propagation

The legal singleton bridge $L=e_p$ is now excluded completely without a
verified-basin import. CRF-R42 excludes every noncoprime singleton by the exact
geometric cofactor $S_d$. The strengthened CRF-R44 uses a three-term
resultant, the explicit two-log denominator estimate CC-R11, and an exact
repository scan of all $7{,}741{,}675$ legal singleton profiles on the
$30{,}112$ coprime positive rows with $u\le488$. Its direct asymptotic onset
is

```math
u\ge489
```

with the terminal edge separately certified from $u\ge189$. The exact finite
front has zero full-$D$ hits. CRF-R45 is therefore an unconditional complete
singleton-bridge exclusion theorem. The earlier Bařina-dependent proof is
retained in the results file as alternative provenance.

CRF-R34 still gives the complete cyclic singleton response. In CRF-R34 notation,

```math
M_{u,z}-\rho_{\min}([e_p])=\max_{i\ne p}C_i^{(p)},
\qquad
\Delta_{\mathrm{rot}}(e_p)
=\max_{i\ne p}C_i^{(p)}-\frac{\omega_p}{2}.
```

CRF-R35 shows that the singleton is simultaneously an adjacent dipole in gap
coordinates and one positive point source after the exact diagonal gauge.
CRF-R36 then proves

```math
m(e_p)>
m_A\left(1-\frac{2\Lambda_{n,u}}{S_u(\Lambda_{n,u})}\right),
```

so its relative floor loss is $O(1/u)$ near criticality. Green structure alone
does not explain the exclusion; the decisive obstruction is modular-algebraic.
Singleton maximizer classification is no longer a closure debt.

CRF-R35 also settles algebraic interaction for higher bridge rank: level-set
interval responses superpose exactly. The unresolved rank effects lie in the
inverse gauge, cyclic minimum, and arithmetic gate, not in Green-source
interaction.

The next sparse gate is rank two: one interval or two laminar singleton
sources. Use CRF-R35's exact source superposition to seek either a two-defect
resultant/cofactor reduction or a proved compression to finitely many
interaction types. Layer 2 clearance and quarter/no-lift arithmetic are
optional interfaces for those higher-rank families, not prerequisites inherited
from singleton closure.

CRF-R46–CRF-R47 provide the universal arithmetic starting point. In noncoprime rows,
admissibility forces $S_d\mid\Delta(L)$. In coprime rows, it is equivalent to
vanishing of the $u$-term Laurent polynomial

```math
\mathcal P_L(\gamma)
=
\sum_{t=0}^{u-1}\gamma^{-(r_t+uL_t)}.
```

The research problem is therefore compression or anti-cancellation, not
construction of another nominal congruence coordinate.

## 6. Rank-Two Nonattainment And Meeting Interface

CRF-R16–CRF-R17 now supply a universal first-defect factor before any family split. If
$p$ is the first positive bridge phase and
$e=\lfloor pn/u\rfloor-1$, then every nonzero legal bridge satisfies

```math
v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\right)=e,
```

with its admissible band index and AB-prefix cylinder pinned modulo $2^e$.
The least representative of that class may still be small.

For each constrained family, test structural mechanisms capable of excluding
the required residue:

- exact congruences of the weighted defect sum;
- valuations and gcd structure of loss increments;
- interval or semigroup gaps in attainable losses;
- recursion under Christoffel/Sturmian or return-skeleton decomposition;
- separation between the smallest family losses and the first congruent
  target value;
- primitive-root descent when a bridge family repeats.

Smith normal form shows that there is only one lattice obstruction; it does
not show that the required residue is unattainable. The work here must
describe the image of legal constrained words under that obstruction map and
seek an exact meeting with the same family's localization or Archimedean
coordinate: WU-R17's finite progression, a pinned loss, quarter residual
$K_B$, cross determinant $\Xi(U,V)$, or exact clearance interval. The target
is an empty intersection between an exact gate and an arithmetic progression
or cylinder image, not a count of nominally independent modular filters.

## 7. Root Competition And Supporting Structural Coordinates

Root competition

```math
F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)-\rho_{\min}([\boldsymbol\gamma])
```

and the paired ceiling bridge $U$ remain useful for classifying difficult
families and connecting back to RLL. Root competition is redundant for the
one-root divisibility criterion.  The singleton response is already a
completed structural model; for higher rank, root competition is a supporting
Archimedean coordinate only when it localizes the same arithmetic family or
places one rotation in a finite verified basin.

Canonical-root exchange tests from the convexity round may be used to discover
family recursions or chamber boundaries.  They should not displace the direct
bridge-spectrum computation unless they produce an exact constraint on legal
loss values.

## 8. Interface With IA

The program supplies IA with a lossless canonical representation:

```math
\text{potential integer-cycle necklace}
\longrightarrow
\text{canonical AB-rooted bridge }L
\longrightarrow
\text{constrained loss family}
\longrightarrow
\text{residue nonattainment or residual class}.
```

RLL results may rigidify a residual family after this import.  No ladder path
is required to preserve integer admissibility, and no full RLL theorem is
assumed.

CRF-F8 also supplies an aligned explicit low-entry interface. The Rhin
two-logarithm import gives $m_A<0.211n^{14.3}$ after retaining
$u<n/\log_2 3$; canonical lift-zero holds from $n=91$, and for the quarter cap
the canonical bridge root has a zero-address tail for every $n\ge505$. When $3B+C<n$, its
long suffix entrance is pinned to a single integer residue. The remaining work
is to connect that pinned suffix to a residual sparse/contact family.

The retained residual formulation is a prefix–bulk–suffix wall: late first
loss is pinned by CRF-R17 and CRF-F8; early return to $L=0$ leaves a pinned long
mechanical suffix; and central defect support is charged through rooted loss
and root competition.  WU-R13--WU-R17 now govern the repository-wide
first-loss split; the contact-cut objects below remain possible exact
connectors, not a separate current architecture.  CRF-R18 replaces the proposed
suffix-branch upper bound by an exact prefix-completion residual. At a contact
cut $B=b_k$,

```math
h_s=\frac{3^{u-k}r_2(s)+\rho(s)}{2^{n-B}},
\qquad
K_B=\frac{\rho(sa)-Dr_2(s)}{2^{n-B}}.
```

CRF-R19 then forces at most one first-defect phase from $v_2(K_B)$ and bounds the
prefix support by $s_{<k}<4K_B/3^{k-1}$. The remaining suffix-branch question
is exact representability of this pinned $K_B$ by a legal AB-prefix bridge,
but only after the suffix endpoint passes the cap gate.

CRF-R20–CRF-R22 expose that earlier gate. The mechanical suffix endpoint has a ternary
carry address

```math
h_k=\sum_{i=k}^{u-1}q_i3^{u-1-i},
\qquad q_i\in\{0,1,2\}.
```

If $h_k<2^{B_k}$, every carry from $k$ through
$t_k-1$, where
$t_k=u-\lceil B_k/\log_2 3\rceil$, vanishes and $h_k=h_{t_k}$. When
$3^{t_k-k}>2^{n-B_{t_k}}$, the intermediate suffix residue is pinned exactly
in both radices:

```math
r_{t_k}=r_2(s_{t_k})
=\left[2^{-(B_{t_k}-B_k)}\rho(v_{k,t_k})\right]_{3^{t_k-k}}.
```

The retained suffix obstruction is therefore the cross-radix gap predicate

```math
2^{71}\le h_k<2^{B_k}.
```

Prefix completion through $K_B$ is downstream of a cut surviving this gate.
CRF-R23 shows that direct modular use of the CRF-R20 backward recurrence is not the
needed compressed evaluator: testing a length-$L$ zero interval through the
remaining $c$ blocks requires exponent $L+c=u-k$. Any scalable evaluator must
therefore use a different representation or exploit specified family
structure.

CRF-R24–CRF-R26 replace the four separate endpoint quantities by the mixed-radix
cylinder pair

```math
\mathcal C(W)=(R(W),H(W))
```

and its binary and ternary lift quotients $(a,b)$. For $W=UV$, a zero ternary
block is the scalar condition $b=0$. Under $3^{u_U}>2^{n_V}$, CRF-R25 forces the
exact no-lift match

```math
a=0,
\qquad H(U)=R(V),
\qquad \mathcal C(UV)=(R(U),H(V)).
```

CRF-R26 then compresses residual prefix completion to

```math
\Xi(U,V)=2^BR(U)-3^kH(V),
\qquad K_B=A-\Xi(U,V).
```

Proposed CRF-R27, iterated cap descent, is not a theorem and is currently deferred.
Ignoring ceilings, its inherited fractions are

```math
\alpha_j=\frac{1}{\alpha^{-1}-2j}.
```

CRF-R30–CRF-R31 close the neighboring standard-pair implementation that was intended
to supply its compressed block witness. Reopen CRF-R27 only after a distinct
factor theorem explains how its recursion avoids that incompatibility.

## 9. Bounded Ordered-Grammar Excursion

Status: bounded investigation completed on 2026-07-15; no IA reorientation
decision is recorded here

CRF-R28 introduces the ordered fixed-point cross determinant

```math
\Omega(U,V)=D_V\rho_U-D_U\rho_V.
```

Under the two ordered Christoffel moves, it remains a signed monomial
$\pm2^\alpha3^\beta$, with $(\alpha,\beta)$ updated additively from block
metadata. CRF-R29 turns a $3$-favorable node into a hard no-lift exclusion when

```math
3^{u_U}>2^{n_V},
\qquad
u_U>u_V,
\qquad
\beta\ge u_U.
```

This is a genuine compact certificate: it tracks only word dimensions,
grammar order, sign, and two valuations. It does not compute $R(W)$, $H(W)$,
$a$, or $b$.

The excursion had three bounded stages:

1. establish the ordered recurrence and favorable-node theorem (CRF-R28–CRF-R29);
2. parse forced cap segments using only grammar metadata and record the first
   favorable node, its depth, directive prefix, and failure class;
3. test whether favorable-node depth is uniformly bounded on the declared
   continued-fraction, semiconvergent, and determinant-family panels.

The metadata audit covered all $101$ positive-denominator catalog rows at four
caps and found no abstract favorable node among $94{,}672$ oriented grammar
nodes. CRF-R30 explains the zero coverage exactly:

```math
\beta=u(U_{\mathrm L})-1
```

throughout the standard-pair grammar, so valuation domination and the required
odd-count orientation are incompatible. The excursion therefore meets its
stopping criterion at the neighboring standard-pair level. A distinct
intercept-aware factor grammar would be a new theorem object, not a reason to
extend this computation automatically. No broader IA reorientation is decided
or recorded here.

CRF-R31 records the strongest exact boundary statement left by this closed route.
In the standard orientation $U=U_{\mathrm L}$, whenever $b=0$ and the CRF-R29
size conditions hold,

```math
R(V)-H(V)=c(U,V)3^{u_U-1},
\qquad
c(U,V)\in\{-2,-1,1,2\}.
```

The parity of $n_U$ fixes a two-element signed residue class for $c(U,V)$.
This is one-ternary-digit confinement, not a sign theorem or an exclusion. It
may be used as a source term in a future structured clearance or Green
argument only after a proved interface places this factor in that argument's
domain.

## 10. Guardrails

- Cite Lagarias for the rational-cycle and classical integer-cycle framework;
  do not present one-root divisibility as a new theorem.
- Cite the repository Smith normal form theorem as a rederivation of the
  complete lattice obstruction, not as the historical source of the cycle
  criterion.
- Positive canonical rooted AB loss alone is not exclusion.
- Formal bridge convexity is not convexity of the legal bridge set.
- Use one canonical root for arithmetic, but retain cyclic data when studying
  primitivity, root competition, or structural RLL interfaces.
- Separate legal gap words from abstract height arrays and formal bridges.
- Use computation to expose or test one structural mechanism on the smallest
  discriminating domain. Do not combine open obstructions into a composite
  survivor probe or target hot-row exact states whose time, memory, or output
  size grows with the full row length.
- A theory proposal need state only its exact predicate, intended domain, and
  a rough tractability judgment. Codex is responsible for checking concrete
  resource and representation costs, then tailoring, sampling, or shrinking
  the run without changing its structural question. Large rows are permitted
  only through a credible compressed certificate, recurrence, or
  theorem-defined finite check; frontier sampling is not evidence of uniform
  exclusion.
- Keep proved identities, finite computations, and conjectural family
  reductions visibly labeled.

## 11. Immediate Arithmetic-Arm Order Of Work

E1 now exhausts all `738,963` legal two-Knight caps through $n=60$.  Every
complementary gcd lies below $D$, but `73` modulus-relevant root switches show
that the complementary gcd is not the exact Knight fiber.  PLC-E1 further
verifies $D\nmid R_2$ and $D\nmid R_3$ separately for every cap in this finite
domain.  The corrected `2,064,674` local records have `18,093` cases with
$a_p<b_p$, `18,035` with $a_p>b_p$, and `2,028,546` equalities, so neither
resultant is uniformly locally stronger.  Every tested cap nevertheless has
a common deficient prime power for both resultants.  The canonical CRF-R54
statement $D\nmid R_2$ remains the first arithmetic target as the simplest
sufficient one-resultant gate; the common-prime paired statement, $R_3$, and
complementary prime-local deficiency are fallbacks.

1. Prove $D\nmid\operatorname{Res}(Q_J,X^u-2)$ for every legal two-Knight cap.
2. If that route meets a precise obstruction, seek the stronger finite-data
   inspired statement that some $p^e\parallel D$ satisfies both
   $v_p(R_2(Q_J))<e$ and $v_p(R_3(Q_J))<e$, or prove
   $D\nmid\gcd(\operatorname{Res}(Q_J,X^u-2),
   \operatorname{Res}(Q_J,X^n-3))$ for every legal two-Knight cap.  It is
   enough to find one $p^e\parallel D$ at which the smaller resultant
   valuation is below $e$.
3. Use RE-R4 for a direct Laurent nonmembership route, or separate the
   diagonal ideal $(Q_J,X^u-2,X^n-3)$ from the saturated off-diagonal ideal
   $(Q_J(X),Q_J(Y),X^u-2,Y^n-3):(X-Y)^\infty$, and seek a Fitting, Smith,
   subresultant, local-length, or exact factor/dilation deficiency.  Ramified
   primes require scheme-theoretic multiplicity control rather than point
   counting.  ER9 rules out another uniform Mahler-size route but not exact
   dual-fiber nonvanishing.
4. In noncoprime rows, classify zero component resultants and bound nonzero
   components through CRF-R46, CRF-R48, and CRF-R53.
5. Extend the successful formulation to one bridge interval and two laminar
   tokens.
6. Use CRF-R35's inverse gauge and cyclic minimum only when they localize the same
   family or define an exact interval for the arithmetic progression.
7. Use WU-R17--WU-R20, Green, Christoffel, ABC, selector, or RLL to prove an
   exact general-bridge to bounded-circuit reduction; do not join modules
   without that output contract.
8. Keep the basin symbolic in new higher-rank theorems; instantiate a
   numerical front only after a uniform obstruction is explicit.
