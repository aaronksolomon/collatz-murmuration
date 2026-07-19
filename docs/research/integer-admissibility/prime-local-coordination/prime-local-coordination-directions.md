# Prime-Local Coordination Directions

Date: 2026-07-18  
Status: active exploration directions; no new theorem claimed

## 1. Objective

Find the least complicated exact rule that excludes every legal candidate in
a declared family by coordinating distinguished representatives of the one
RE-R6 obstruction class.  A successful rule should select a deficient prime
power, prove a direct sparse nonvanishing statement, or force the remaining
arithmetic hard core into an incompatible bridge/Green or cylinder/address
configuration.

The program begins with legal two-Knight-interval caps because R51 gives a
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

For a coprime positive-$D$ row and a legal two-interval cap $J$, R51 gives a
five-term polynomial $Q_J$.  RE-R4 and R51 give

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

Define the canonical R54 norm projection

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
3. **Simple deterministic choice:** one canonical prime
   selected by endpoint parity, smallest/largest prime, unramified status, or
   a short multiplicative-order rule always kills.
4. **Direct Knight selector:** a simple rule chooses $p^e\parallel D$ with
   $d_p<e$, avoiding norms and switching.
5. **Complementary deficiency:** every cap has $m_p>0$ for some prime, with a
   theorem-visible selector or margin.
6. **Off-diagonal incapacity:** on RBN-R3's tame residual family, switching
   occurs but $s_{2,p}$ cannot fill all missing exact depth at every prime
   power; isolate $p\mid un$ as a separate wild family.
7. **Coordinated representative obstruction:** the arithmetic hard core is
   forced into an incompatible bridge/Green, cylinder/address, first-loss, or
   suffix configuration.

Numerical smallness of a gcd or rarity of witnesses is not itself a theorem
candidate.

## 5. Reserved Switch Micro-Atlas

Do not develop this atlas while the $R_2$ theorem has a credible direct route.
It is a fallback only if a specific off-diagonal or ramified obstruction
appears in the one-resultant proof.

Only records with $x_p>0$ enter the initial switch atlas.  For each such
record, retain full exact resultants and later derive, as needed:

- factor-degree signatures of $\gcd(Q_J,X^u-2)$ and
  $\gcd(Q_J,X^n-3)$ over $\mathbb F_p$;
- minimal extension degrees of the switching roots;
- simple-root and ramification flags, including $p\mid n$, $p\mid u$, and
  repeated factors of $Q_J$;
- interval lengths, separation, margins, and normalized exponent
  differences;
- multiplicative orders and any small endpoint determinant containing the
  switching factor.

Every pattern comparison must include matched nonswitching controls from the
same $(n,u,p)$ context.  A promising classification signal is bounded
extension degree, ramification-only higher depth, a finite normalized
interval-template list, or divisibility by one explicit endpoint invariant.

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

## 8. First Computation Round And Reorientation

PLC-E1 has now reconstructed the existing E1 domain at greater local
resolution without expanding it.  On all `738,963` caps, both fixed
one-resultant statements survive independently:

```math
D\nmid R_2(Q_J),
\qquad
D\nmid R_3(Q_J).
```

The local-depth refinement selects $R_2$ rather than leaving the two
projections tied. Every one of the `2,064,674` prime-power records has
$a_p\le b_p$, with `18,108` strict records. The full-threshold equivalence is
false in `17,499` records, always because $R_3$ is full while $R_2$ is
deficient. The next arithmetic task is therefore the uniform $R_2$
nondivisibility theorem, beginning with RBN-R4's modular factor-degree
criterion. RBN-R3's off-diagonal sums and wild-prime classification are
reserved for the residual shared-factor family. Do not build the switch atlas,
run another probe, or join other representatives unless that proof exposes a
specific obstruction requiring them.

The completed round followed this sequence:

1. Validate the schema and the known $(32,19)$ switch on a focused unit test.
2. Run a detached pilot through the first modulus-relevant switch rows.
3. Check the one-resultant predicates and the four prime-local categories.
4. Audit output size, factorization cost, and witness completeness.
5. Run the full $n\le60$ table only after the pilot confirms that the schema
   answers the theorem ladder without redundant columns.

All runs must use `tools/probe_two_knight_prime_local.py`, stream cap and
prime-power CSV rows, stream switch witnesses to JSONL, update a durable
checkpoint, and append interpretation to one summary under
`working_data/prime_local_coordination/`.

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
