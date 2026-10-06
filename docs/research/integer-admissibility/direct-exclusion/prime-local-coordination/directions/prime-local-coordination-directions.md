# Prime-Local Coordination Directions

Date: 2026-07-18  
Status: frozen module directions; superseded as governing strategy by IA
Directions 03 on 2026-07-19; no new theorem claimed

## 1. Objective

Find the least complicated exact rule that excludes every legal candidate in
a declared family by coordinating distinguished representatives of the one
RE-R6 obstruction class.  A successful rule should select a deficient prime
power, prove a direct sparse nonvanishing statement, or force the remaining
arithmetic hard core into an incompatible bridge/Green or cylinder/address
configuration.

The program begins with legal two-Knight-interval caps because CRF-R51 gives a
five-term polynomial, E1 exhausts the exact family through $n=60$, and the
observed root switches expose the precise information lost by complementary
resultants.

WU-R19--WU-R20 now simplify the cycle-facing target. Every hypothetical
positive cycle in scope is phasewise lift-zero and carry-free, and its
canonical quarter split is a reciprocal cylinder contact. Thus a final
coordinated obstruction should join arithmetic to bridge/Green and
cylinder/address constraints; nonzero final carry is no longer an active
degree of freedom.

## 2. Imported Exact Structure

For a coprime positive-$D$ row and a legal two-interval cap $J$, CRF-R51 gives a
five-term polynomial $Q_J$.  RE-R4 and CRF-R51 give

```math
D\mid F(L)
\Longleftrightarrow
Q_J(\gamma)\equiv0\pmod D,
```

where

```math
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod D.
```

Define the canonical CRF-R54 norm projection

```math
R_2(Q_J)=\operatorname{Res}(Q_J,X^u-2).
```

Exact admissibility implies $D\mid R_2$. For comparison, retain the
supplementary projection

```math
R_3(Q_J)=\operatorname{Res}(Q_J,X^n-3).
```

Exact admissibility also implies $D\mid R_3$. E1 verifies
$\gcd(R_2,R_3)<D$ for all `738,963` legal caps through $n=60$, but its `73`
modulus-relevant witnesses prove that the complementary gcd can acquire
factors from different roots rather than the Knight point.

RBN-R3 now proves the exact tame-prime decomposition

```math
a_p=\min\{e,d_p+s_{2,p}\},
\qquad
b_p=\min\{e,d_p+s_{3,p}\},
```

where the two $s$-terms are the cap valuations summed over off-diagonal root
branches. The row intersection itself is transverse at every off-diagonal
root; switching is cap-specific. RBN-R4 gives the clean sufficient criterion

```math
\gcd_{\mathbb F_p}(\overline Q_J,X^u-2)=1
\Longrightarrow
p\nmid R_2(Q_J),
```

and in particular $\mu_p(u,2)>\deg Q_J$ suffices, where $\mu_p(u,2)$ is the
least irreducible-factor degree of $X^u-2$ over $\mathbb F_p$.

RBN-R5 gives the corrected paired residue-field geometry when $p\nmid un$:

```math
\gcd_{\mathbb F_p[X]}(X^u-2,X^n-3)=X-\overline\gamma.
```

After this distinguished Knight factor is removed from the two cap gcds,
their off-diagonal factors are coprime.  This statement does not order
$a_p,b_p$ and does not control higher prime-power lengths.

## 3. Minimum Decisive Dataset

The primary record is one pair $(Q_J,p^e)$ with $p^e\parallel D$.  Define the
capped depths

```math
d_p=\min\{e,v_p(Q_J(\gamma))\},
```

```math
a_p=\min\{e,v_p(R_2(Q_J))\},
\qquad
b_p=\min\{e,v_p(R_3(Q_J))\},
```

and

```math
c_p=\min\{a_p,b_p\}.
```

The exact Knight depth satisfies $d_p\le c_p$.  Record

```math
x_p=c_p-d_p
```

as the **norm-overcount depth** and

```math
m_p=e-c_p
```

as the **resultant-deficiency margin**.  The operational categories are:

| Category | Exact condition | Meaning |
|---|---|---|
| exact hit | $d_p=e$ | full Knight depth at $p^e$ |
| clean killer | $d_p=c_p<e$ | no modulus-relevant norm overcount |
| partial-switch killer | $d_p<c_p<e$ | overcount occurs but remains deficient |
| switch filled | $d_p<e=c_p$ | norms fill the missing exact depth at this prime power |

The complementary theorem target is equivalent to proving that every legal
cap has at least one clean or partial-switch killer.

For the two separate projections also define

```math
K_2(J)=\{p^e\parallel D:a_p<e\},
\qquad
K_3(J)=\{p^e\parallel D:b_p<e\}.
```

The common-prime paired target $K_2(J)\cap K_3(J)\ne\varnothing$ is stronger
than separate $R_2$ and $R_3$ nondivisibility and stronger than complementary
deficiency.  It is supported on the full finite domain but is not proved
uniformly.

The cap-level companion table must state whether $D$ divides $R_2$, $R_3$,
or both; count killing primes by type; and retain the smallest- and
largest-prime categories.  Candidate identity is the canonical tuple
$(n,u,a_1,b_1,a_2,b_2)$, from which the bridge and polynomial can be rebuilt.

## 4. Occam Theorem Ladder

Test the following in order.  Advance only when the stronger, simpler target
is falsified or fails to admit a credible exact formulation.

1. **Clean factor-degree theorem:** every legal two-Knight cap has some
   $p\mid D$ with no modular shared factor between $Q_J$ and $X^u-2$; the
   sufficient row/cap test is $\mu_p(u,2)>\deg Q_J$.
2. **Canonical one-resultant theorem:** $D\nmid R_2$ for every legal
   two-Knight cap, including the residual shared-factor family.
3. **Common-prime paired killer:** if RBN-R5 makes the paired route more
   tractable on the residual family, prove
   $K_2(J)\cap K_3(J)\ne\varnothing$ uniformly.
4. **Simple deterministic choice:** one canonical prime
   selected by endpoint parity, smallest/largest prime, unramified status, or
   a short multiplicative-order rule always kills.
5. **Direct Knight selector:** a simple rule chooses $p^e\parallel D$ with
   $d_p<e$, avoiding norms and switching.
6. **Complementary deficiency:** every cap has $m_p>0$ for some prime, with a
   theorem-visible selector or margin.
7. **Off-diagonal incapacity:** on the RBN-R3/RBN-R5 tame residual family,
   switching occurs but the off-diagonal contributions cannot fill all
   missing exact depth at every prime power; isolate $p\mid un$ as a separate
   wild family.
8. **Coordinated representative obstruction:** the arithmetic hard core is
   forced into an incompatible bridge/Green, cylinder/address, first-loss, or
   suffix configuration.

Numerical smallness of a gcd or rarity of witnesses is not itself a theorem
candidate.

## 5. Completed Switch Classification And Residual Use

The exact `73`-record switch classification is complete.  It contains `72`
tame records and one wild record.  Across all `73`, `63` have no common
diagonal cap factor and `10` carry exactly the distinguished diagonal factor.
On the tame records their off-diagonal parts obey RBN-R5's coprimality
conclusion.  The profile also records singularity, factor degrees, valuation
pairs, and twist orders.

Use this classification only if a specific shared-factor, off-diagonal, or
ramified obstruction appears in the one-resultant or common-prime proof.  The
relevant retained coordinates are:

- factor-degree signatures of $\gcd(Q_J,X^u-2)$ and
  $\gcd(Q_J,X^n-3)$ over $\mathbb F_p$;
- minimal extension degrees of the switching roots;
- simple-root and ramification flags, including $p\mid n$, $p\mid u$, and
  repeated factors of $Q_J$;
- interval lengths, separation, margins, and normalized exponent
  differences;
- multiplicative orders and any small endpoint determinant containing the
  switching factor.

Any later pattern comparison must include matched nonswitching controls from
the same $(n,u,p)$ context.  Do not enlarge the atlas merely to collect more
switches.

## 6. Low-Complexity Handoff Interface

The governing cross-program target is

```math
\text{general legal bridge}
\Longrightarrow
\text{bounded-rank cap or local circuit}
\Longrightarrow
D\nmid R_2.
```

This workspace owns the final arithmetic implication and the exact input
contract for a bounded circuit. RBN-R1--RBN-R2 supply an all-root band of
reciprocal cuts and an additive positive window measure. WU/Green,
first-defect, Christoffel, and continued-fraction work own possible proofs of
the first implication. A cut-invariant repayment span and its isolation/cost
dichotomy are the sharpest current formulation opportunity, but an equivalent
exact complexity reduction is acceptable.

The existing two-Knight caps are the smallest worked model. The next
cross-program theorem must say exactly how a general admissible bridge
contains, factors through, or forces such a cap or another explicitly bounded
Laurent circuit; resemblance or low average complexity is insufficient.

## 7. Coordinated-Lens Escalation

Do not join every available representative onto every cap. First prove the
$R_2$ theorem or identify its exact obstruction. Separately, accept from the
geometric program only a theorem-defined low-complexity population. For that
population derive only the coordinates required to prove the reduction:

- physical first-loss position and early/late WU branch;
- rooted and total bridge loss and selected Green-response data;
- mechanical address continuation $C_B$;
- reciprocal quarter-cylinder endpoints $(x,y)$ and their prefix/suffix
  numerators;
- the WU-R18 suffix numerator after an exact WU-R17 connector exists.

The desired output is a deterministic incompatibility on one candidate, not
a product of apparent scarcities across equivalent obstruction tests.

WU-R19 proves that every final positive-cycle candidate has
$\upsilon_j=\kappa_j=0$ at all phases. Carry features may still diagnose
nonintegral or intermediate populations, but they are not features to collect
for the final cycle-facing hard core.

## 8. Corrected Finite Synthesis

PLC-E1 has now reconstructed the existing E1 domain at greater local
resolution without expanding it.  On all `738,963` caps, both fixed
one-resultant statements survive independently:

```math
D\nmid R_2(Q_J),
\qquad
D\nmid R_3(Q_J).
```

The corrected local-depth refinement does not order the two projections.
Across the `2,064,674` prime-power records there are `18,093` cases with
$a_p<b_p$, `18,035` with $a_p>b_p$, and `2,028,546` equalities.  At cap level
there are `48` incomparable pairs of the two resultant gcds.  Nevertheless,
every one of the `738,963` caps has a common deficient prime power:

```math
K_2(J)\cap K_3(J)\ne\varnothing.
```

The next arithmetic task remains the uniform $R_2$ nondivisibility theorem
because it is the simplest sufficient one-resultant gate, not because $R_2$
is locally stronger.  Begin with RBN-R4's modular factor-degree criterion.
Reserve RBN-R3's higher-depth decomposition, RBN-R5's tame residue-field
separation, and wild-prime analysis for the residual shared-factor family.
The completed switch classification contains `72` tame records and one wild
record, with `63` purely off-diagonal cases and `10` carrying the common
diagonal factor.  Do not expand the census or join other representatives
unless the theorem search exposes a specific obstruction requiring them.

The completed prime-power reconstruction, paired killer-set recount, and
switch factorization are finite classifiers on the original $n\le60$ E1
population.  Their reproducibility commands and raw artifact paths remain in
the prime-local empirical results and `working_data/prime_local_coordination/`
summary.  No row-range extension is currently warranted.  The remaining
full nonzero-depth gcd census and largest-prime factor profiles should run only
if they decide a theorem-local residual case.

## 9. Stop And Promotion Rules

Stop or reframe if:

- the canonical $R_2$ theorem is falsified or meets a precise algebraic
  obstruction;
- switch degrees and depths grow without a compressible invariant;
- joined representative features merely restate $Q_J(\gamma)$ modulo $D$;
- a proposed extension changes the structural question into range growth.

Promote a finding only when it states the exact domain, arithmetic model, raw
paths, reproduction command, and boundary.  Theory selection remains in this
directions file and the active work ledger; factual runs remain in
`working_data/` unless they meet the repository empirical-results standard.
