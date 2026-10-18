# H15B1 independent review — HERON15 sections 9–11

Date: 2026-10-18.

Reviewer: H15B1, an internal analytic reviewer. H15B1 did not coauthor H15-AFF1, H15-AFF2, H15-COMP1, or the section 11 separating calibration. H15B1 separately contributed to the earlier native-alias audit; that work is outside this independent acceptance scope. This label is not a reserved CR15 agent identity.

## 1. Frozen review object and verdict

The object reviewed is sections 9–11 of:

`Collatz_Project/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-01-work.md`

| Identifier | Exact value |
|---|---|
| File length | 44216 bytes |
| SHA256 | `f86ecd6ab50a061458d191663bfc07a7995741cddddb0ee1fba275192a35179e` |
| Git blob | `4377c01e8b1d9ae8aa7aa6591fc2415b7bc1fda8` |
| Scientific baseline commit | `b268038aa8f25cf5df14a8f4eeffa6b68950dbd0` |

The exact bytes, SHA256, and Git blob were checked directly. The HERON file was not edited by this reviewer. Sections 1–8 are not being newly accepted by this receipt.

**Verdict: ACCEPT H15-AFF1, H15-AFF2, H15-COMP1, both exact calibrations, the stated method-class coverage boundaries, and the section 10 source comparison. No mathematical correction remains required in this snapshot.** The affine proof supplies the claimed fixed closing-leg relation and a genuine ordinary-integer return trajectory under the declared native hypotheses. It supplies neither unrestricted cycle exclusion nor an original indexed-join conclusion. H15-COMP1 proves a strict implication between the printed sufficient guards on their shared native local domain; strictness on the stronger global target population is not established.

The prior review identified one local wording clarification: the subsidiary classification of nonmatching branches in section 9.3 needs its nonunit hypothesis to be explicit. The exact snapshot now includes “For nonunit multipliers,” and resolves the issue. H15-AFF1 itself is valid on the stated larger positive-coefficient algebraic domain, including unit multipliers. The reason for distinguishing these two scopes is documented in section 3 below.

This is independent semantic review of a scoped candidate. It is not a canonical-result adoption, a claim of external novelty, or a replacement for the round's intake procedure.

## 2. Independent algebraic audit of H15-AFF1

All four boundary functions have strictly positive slopes, and the fixed maps have positive multipliers and positive intercepts. Hence all six factors of the product equation are nonconstant affine polynomials with positive leading coefficients.

Equality at infinitely many exact parameter values makes the cubic product equation and the affine first-moment equation polynomial identities. The unbounded positive parameter set pays the intended growing-family interpretation; mere asymptotic or pointwise affine approximation would not pay this identity step.

Unique factorization gives a bijection of the three source and three terminal factors up to positive constants. Repeated roots are matched with multiplicity and do not create a new case. Choosing one such matching gives fixed polynomial proportionalities, so no parameter-dependent permutation is being assumed.

The matching enumeration is complete. A source $s$ cannot be proportional to $F(s)=as+b$: comparison of the nonconstant coefficient forces the multiplier of $s$ to cancel, after which the positive intercept cannot cancel. The same argument excludes a pairing of $t$ with $G(t)$. Of the six bijections, precisely the two three-cycles and the outside self-match with a transposition remain.

The latter matching would force

```math
s=\beta G(t),\qquad t=\gamma F(s),\qquad
s=\beta\gamma ac\,s+\beta\gamma cb+\beta d.
```

Nonconstancy forces $\beta\gamma ac=1$, whereas the remaining constant is strictly positive. This excludes that entire case, including repeated-root instances.

For the first three-cycle, I independently checked the coefficient calculation from

```math
r=\alpha F(s),\qquad s=\beta G(t),\qquad
t=\gamma z,\qquad \alpha\beta\gamma=1.
```

After expressing $t=(s-\beta d)/(\beta c)$ and $z=\alpha\beta t$, the moment identity gives exactly

```math
\alpha(\beta d+bc)=d+bc,
\qquad
\alpha\beta(1-ac)+\beta c(a-1)+(c-1)=0.
```

Substitution of the first equation into the second uses only the strictly positive denominator $\beta d+bc$ and division by $c>0$. The resulting quadratic is

```math
d(a-1)\beta^2-
\bigl(d(a-1)+b(c-1)\bigr)\beta+b(c-1)
=(\beta-1)\bigl[d(a-1)\beta-b(c-1)\bigr].
```

The boundary identity is $r=ac\,z+\alpha(a\beta d+b)$. In the first branch, $\beta=1$ forces $\alpha=1$, giving $r=F(G(z))$. In the second branch,

```math
d(a-1)\beta=b(c-1)
\quad\Longrightarrow\quad
a\beta d+b=\beta d+bc,
```

so the intercept is $cb+d$, giving $r=G(F(z))$. Swapping the two fixed maps treats the other three-cycle and preserves this union of conclusions. No factor matching or intercept branch is omitted.

## 3. Degeneracies and the stronger multiset refinement

The proof does not divide by $a-1$, $c-1$, or $ac-1$. Therefore the named algebraic theorem is valid for the entire stated positive-coefficient domain.

- If exactly one multiplier is one, the second branch cannot occur with positive $\beta$; the first branch applies.
- If both multipliers are one, the second branch condition is automatic, and the first coefficient relation gives $r=z+b+d$. Both compositions are the same translation.
- If $ac=1$ with both multipliers nonunit, their differences from one have opposite signs, so only the unit-scaling branch is possible.
- Coincident compositions or a common fixed point create overlapping conclusions rather than an omitted case.

Under $(a-1)(c-1)<0$, the second quadratic factor cannot vanish for positive $\beta$. Thus all three proportionality constants are one. The two displayed terminal tuples are correctly oriented: the first closes the original three-block order, while the second closes the alternate order. With pairwise-distinct source boundaries, the second orientation indeed has all three original joins false.

For nonunit multipliers on the same side of one, the second root and the common-fixed-point refinement are correct. The sentence about the necessity of same-side multipliers and different fixed points now explicitly retains that nonunit scope. An algebraic illustration of why the scope matters is

```math
F(v)=v+1,\qquad G(v)=v+1,\qquad
(r,s,t,z)=(4\tau+2,\,6\tau+2,\,3\tau,\,4\tau),\qquad \tau>0.
```

Both scalars hold identically, while the original endpoint multisets are generically different. Nevertheless $r=z+2=F(G(z))=G(F(z))$, exactly as H15-AFF1 requires. These translations are not native nonempty Collatz block maps, so this example does not affect the native construction-class conclusion.

## 4. Ordinary-integer and genealogy audit of H15-AFF2

The composed fixed closing leg is paid by the existing ordinary integer endpoints $z,r$. For a prescribed positive exponent word with full map

```math
H(v)=\frac{3^m v+B_m}{2^N},
```

an equality $H(v)=w$ with $v$ a positive integer and $w$ a positive odd integer forces all prefix divisions to be integral. Reducing full divisibility at a prefix uses the odd factor $3^{m-j}$, which is invertible modulo the prefix power of two. Each prefix is positive by its positive affine formula. Every nonterminal state is odd because the next prescribed positive power-of-two division is integral, and the last state is odd by hypothesis. Therefore each prescribed outgoing valuation is exact.

This proves a single complete positive odd integer history for the concatenated fixed word. It does not combine separate local-field witnesses. Concatenating it after the independently given genuine outside history $r\to z$ supplies an actual return trajectory through $r$.

The full outside word may vary with the parameter; no fixed complete three-word transcript is slipped into the argument. Original native attainment at $s,t$ is explicitly part of the stated relaxation, although the closing-leg proof correctly observes that its conclusion needs only the native maps and the actual endpoints/outside history.

Because $r$ grows, admitted sufficiently large parameters have $r>1$, so a closed trajectory through such a state is nontrivial. Least period need only divide the concatenation length. In the same-side branch the new return leg may contain states different from the original $s,t$ and their terminals. Thus the theorem does not prove closure of the original indexed inventory, preserve its canonical root or caps, or retain its distinctness, height, determinant, gcd, or detuning gates. The exact snapshot correctly states these limits.

“Cycle-free” must mean absence of a genuine nontrivial closed trajectory through the admitted orbit. An acyclic finite inventory of the originally assigned states is insufficient to contradict H15-AFF2. This distinction is included in the reviewed statement.

## 5. Exact calibration audit

I checked the displayed contracting maps $F(v)=(3v+1)/4$ and $G(v)=(3v+1)/8$, all six affine formulas, the three proportionalities, both scalar identities, and the claimed order and parity of the endpoints. The original terminal and source multisets are disjoint for $j\ge0$.

The original sources have the required native residues for exponents 2 and 3. The claimed new return leg is exactly

```math
z\ \xrightarrow{\;2\;}\ 1680j+1549
\ \xrightarrow{\;3\;}\ r,
\qquad
r=\frac{9z+7}{32}=G(F(z)).
```

Its intermediate state is different from the original fixed-block sources. The three-unit restriction on $j$ and the stated obstruction when $j\equiv1\pmod3$ are correct. Crucially, the example supplies no actual outside history $r\to z$. It is a guard example and a native closing-leg calibration, not a fully attained three-block escape or a hard-domain counterexample.

## 6. Strongest-prior overlap and coverage

The proposed incremental claim is the explicit affine-family classification with two fixed maps and a third word that may vary. The scalar resources themselves and the native full-endpoint converse are inherited mathematics. The snapshot acknowledges these dependencies.

The relevant prior comparisons are correctly scoped:

- AOP-R55 and R60 already provide the product/moment setting and its native interpretation; no new independent conservation resource is claimed.
- AOP-R56 and R59 concern their stated fixed-outside or repeated-word fibers. Their cardinality conclusions do not directly supply this boundary identity across an arbitrary varying outside word.
- AOP-R61 does not absorb a conclusion involving three false original joins or newly generated closing-leg states as original indexed closure.
- CPR1/25 already controls fixed complete words; allowing the outside word to vary is essential to the present comparison.
- RAVEN15 CUT1/CUT2 retains three fixed maps and can have nonlinear scalar branches. Those curves are not contradicted by a theorem requiring exact affine boundaries.
- IBEX15's repeated bounded inventories and changing block counts are outside this four-growing-boundary affine domain.

No inclusion of the target cycle problem in the classified family is established. Nonlinear boundaries, variation of either fixed map, constant boundaries, more blocks, finite collections without a common exact affine identity, or missing outside genealogy remain outside the theorem. It is correct to prune only the declared class of cycle-free attained affine constructions.

This is a repository-local source comparison, not a claim that every external mathematical source has been searched or that the result is an unrestricted obstruction.

## 7. Section 10 and exact source provenance

I directly checked the relevant OTTER15/01 ENV1 argument. Its finite-segment mechanical transport estimate, its elimination of the same positive KITE alias, and its root suffix threshold $3^s\ge M$ support section 10's comparison. The positive native progression proof and ENV1 are two routes to the same seam/root consequences; counting them as separate rejecting resources would be incorrect. The snapshot explicitly avoids that mistake.

The real finite-segment envelope is an additional statement of ENV1, while HERON's exact capped local population and defect-set interface are a distinct interface. Neither local result supplies simultaneous shared receiver identities automatically, and the all-zero-seam branch remains open. Agreement or publication does not establish canonical adoption.

The following stated remote blob pins were checked against the local source mirror bytes after removal of the known single extra final LF. Every pin matched:

| Source | Canonical Git blob |
|---|---|
| AOP-R55–R61 source file | `7726e50008a7e30f054a41757f4dc0953fee2a10` |
| IAQH-R13/R14 source file | `d1e5fbaded3d67573075620a1aa6aff64649ce6a` |
| CPR1/25 | `3d028ada63b7a1c2e075f3d2293b0987663607d7` |
| RAVEN15/01 | `41a8313c63760732c479e9e2c2a2bcdae89c5f38` |
| IBEX15/01 | `42744cbfd3a87b2997e3f65baeda2a6a956676b0` |
| OTTER15/01 | `dd595e7e937be78037bf370c2d89170a9327f945` |

The reviewed HERON snapshot itself required no newline normalization and matches the exact identifiers in section 1.

## 8. Independent audit of H15-COMP1 and its strict calibration

The comparison has the correct shared domain: a nonempty proper original segment in a legal canonically rooted word, a genuine positive odd internal history with its original source cap, and an independently assigned positive odd receiving value with its original receiver cap and past congruence. Interior caps and the sharper genuine-root source bound are not hypotheses of either printed local guard.

Using the notation in section 11, the positive-intercept mechanical segment identity gives

```math
KR=A+\frac{B_{\mathrm{mech}}}{X_t^{\mathrm{mech}}}>A.
```

Therefore the printed ENV1.B guard implies

```math
A\ge C,\qquad A\ge CR>\frac{CA}{K},
\qquad K>C,
```

and hence $\min(K,A)\ge C$. Positivity pays every multiplication and division. The implication needs no product or first-moment equation. Its strict intermediate inequality is justified by the nonempty mechanical word's positive intercept.

I independently checked the displayed separating calibration analytically. Since

```math
\frac{44}{27}=\frac{13}{8}+\frac1{216},
```

the floors agree for all $0\le j<27$: the perturbation $j/216$ is less than $1/8$, the smallest positive distance from an eighth-fractional part to the next integer. At $j=27$ the final increment is raised by one. This gives the claimed lower mechanical word $W^3V$, all $L_j=0$, and a legal canonical root at phase zero.

The word numerators are independently confirmed by the exact prefix expansion:

```math
B_W=2187+1458+1944+1296+1728+2304+1536+2048=14501,
\qquad B_V=9+6+8=23.
```

Composition of $W,W,W,V$ gives the displayed numerator, with the correct order of multipliers and powers of two. I checked the integer arithmetic by hand: $D=9\,966\,588\,559\,429$, $\rho_{\mathrm{mech}}=76\,816\,949\,883\,943$, and both printed signed differences are correct. They establish the strict rational bounds $67/9<M<8$ without numerical approximation.

At original phases $0\to2$, the actual exponent word is $(1,2)$, with $(P,A,B)=(8,9,5)$. The states $11\to17\to13$ are positive odd and have exact exponents 1 and 2. The original receiver $y=13$ satisfies $8y-5=9\cdot11$. Since $M>67/9$, both capped endpoint values 11 and 13 are less than $2M$. The source and receiver are therefore in the shared local population, and it is nonempty.

The H15 guard holds strictly because $\min(8,9)>M$. The mechanical phase ratio is exactly

```math
R=\frac{9M+5}{8M}>1.
```

Thus ENV1.B would require $9\ge(9M+5)/8$, equivalently $M\le67/9$, which fails strictly. This is a valid strict separation of the two printed sufficient gluing guards. The fact that the particular pair already joins does not invalidate a comparison between sufficient tests for certifying such joins.

The excluded stronger gates are correctly reported. The interior value 17 exceeds $2M$ because $M<8$, and source 11 exceeds $M$. The example does not supply a full 27-phase vector, two exact global scalars, a genuine rooted closed endpoint, global distinctness, or hard-basin admission. Consequently it proves no strict separation on the stronger global target population.

The routing statement also keeps the correct distinctions: the exact native cap counts are a finer local interface than the simpler uniform guard; the comparison does not subsume ENV1.A's real-trajectory envelope; neither printed guard is necessary for a specified local pair to join; and simultaneous receiver identities, the subcritical coupled complement, and the all-joining branch remain unresolved.

## 9. Review method and disposition

This review used direct source reading, independent symbolic reasoning, hand verification of the displayed exact example, and document byte/hash checks. It used no numerical search, Lean, external model call, installation, or remote write. No HERON-owned mathematical text or coordination board was modified.

H15-AFF1 and H15-AFF2 are accepted within their explicit affine/native domain. H15-COMP1 and its nonempty strict calibration are accepted within the common local domain stated above. The subsidiary nonunit wording issue is resolved. Any later mathematical amendment is a new review object. This receipt identifies the exact snapshot it accepts and does not silently extend that acceptance to later text.
