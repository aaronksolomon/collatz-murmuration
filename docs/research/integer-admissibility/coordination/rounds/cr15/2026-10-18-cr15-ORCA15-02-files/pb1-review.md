# Independent PB1 semantic review — ORCA15 internal support

Reviewer: peer_delta, internal ORCA15 support, not a constructor of PB1.
Date: 2026-10-19 UTC.

## Exact reviewed object

The reviewed object is section 3, headed "PB1 — product-balanced
subinventories and prime connectivity", of:

/workspace/scratch/ab29802e6911/cr15_resume/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-02-work.md

The byte span starts with the section-3 heading and ends immediately
before the section-4 heading, including the trailing separating newlines.

- Section length: 6,287 bytes.
- SHA-256: 409c2f362ecbf950616b921fb947fa32c1c6e6b6d515f56212ba6d4b33c55022.

**Disposition: ACCEPT within the printed scope.**

This is independent analytic review of this section, not coauthorship,
a numerical research experiment, formal verification, or canonical adoption.
The file was read and its bytes hashed. The calibration arithmetic was
checked manually against the displayed already existing native inventory.
No source or remote file was changed.

## 1. Product-balanced groups and integer component arithmetic

A separately product-balanced group with positive native block intercepts
satisfies exactly

$$
N_j-l_j\log_2 3
=\sum_{i\in G_j}\log_2\left(1+\frac{B_i}{3^{\ell_i}r_i}\right)>0.
$$

The group may be scattered, and neither matching nor joining nor moment is
used. This correctly transfers the positive component-detuning hypothesis
of the earlier ORTH1 arithmetic to a weaker product-inventory premise.
It does not turn the group into a closed trajectory.

In the coprime case, a proper positive group length l_j<u cannot have
J_j=l_j n-uN_j=0. The J_j sum to zero. If q are negative, the common
absolute total of the positive and negative integers is at least
max(c-q,q), and each positive J_j<l_j eta. The negative groups use at least
q original odd-step positions, so

$$
\eta>\frac{\max(c-q,q)}{u-q}.
$$

The minimization in P4 is correct. For q<=c/2, the function
(c-q)/(u-q) is nonincreasing since u>=c; for q>=c/2,
q/(u-q) is strictly increasing. If c is odd, the two nearest candidates
have the same numerator and the q=floor(c/2) choice has the larger
denominator. Thus the minimum is

$$
\frac{\lceil c/2\rceil}{u-\lfloor c/2\rfloor}.
$$

The inequalities remain strict. In particular, the weak close boundary
eta<=1/(u-1) rules out c=2 and hence every nonempty proper balanced subset,
because its complement is also balanced. The equality endpoint has not
been lost.

## 2. Noncoprime and zero-J branches

For d=gcd(u,n), every J_j is divisible by d. A zero is equivalent to

$$
(l_j,N_j)=a_j(u_0,n_0),\qquad a_j\ge1.
$$

The c_0 zero groups use at least c_0 u_0 positions. There cannot be exactly
one nonzero J_j. If there are c_1>=2, the same integer argument has a
factor d in its numerator and has at most u-c_0u_0 positions available
before subtracting the at least q negative-group positions. Its effective
length is at least c_1, so the same minimization is valid and gives P6.

If any nonzero groups remain, the right side of P6 is at least
d/(u-1). Consequently eta<=d/(u-1) forces all J_j to vanish.
Summing their positive integer multipliers gives sum a_j=d and c<=d.
This is arithmetic proportionality of group totals. The text correctly
does not infer a repeated original word.

## 3. Prime support and every valuation routing

For the maximal prime-support graph, every occurrence of a given prime
lies in one connected component. Global product equality therefore forces
each prime's source and terminal valuations to balance within that
component. Unique factorization gives its product equality. Boundary
values equal to one do not invalidate this reasoning, including components
containing no prime at all.

For any complete valuation routing, each matched source occurrence and
terminal occurrence lie in the same connected component of the resulting
multigraph. Hence each prime's total valuation balances in every component
of every routing, including routings with loops and repeated edges.
This is enough for P4–P6 to apply. Therefore, on P5's domain, every routing
is connected.

The quantifiers are correct: connectivity of one graph is not asserted
sufficient for product equality, and product indecomposability is not
asserted sufficient for original receiver joining. A disconnected
prime-separated split gives a contradiction to exact product only while
retaining the printed native, coprime and close premises.

## 4. FALCON unmatched calibration

The five actual native maps are, by direct arithmetic,

$$
7\longmapsto11,\quad
737\longmapsto553,\quad
1027\longmapsto1541,\quad
1265\longmapsto949,\quad
73\longmapsto55,
$$

with the displayed actual exponents 1,2,1,2,2. The sums are both 3109.
Both products have prime factorization

$$
5\cdot7\cdot11^2\cdot13\cdot23\cdot67\cdot73\cdot79
=489270867085.
$$

The two boundary multisets are disjoint, so all five original joins fail
and the numerical matching premise is absent. The cyclic one-step
incoming residues are correct: the required source residues modulo three
are 1,2,1,2,1, exactly those of the displayed sources.

The row (u,n)=(5,8) is coprime and has positive determinant. The close
claim is exact: (256/243)^4<2 is equivalent to 3^20>2^31. One elementary
verification is

$$
3^{20}=2^{30}(9/8)^{10}
>2^{30}(1+10/8)>2^{31}.
$$

Thus eta<1/4, as required for P5.

The four indicated primes give a particularly direct indecomposability
certificate. Valuation balance at 7 forces indicators 1=2; at 67 it
forces 2=3; at 13 it forces 3=4; and at 73 it forces 4=5.
All five inclusion indicators are equal. Their factorizations in the
work are correct. This also exhibits edges that occur in every routing.

The source-cap and hard-basin losses are accurately retained. The original
five-step word is mechanical, with M=319/13 and U_j=638/13, so its high
states are outside those physical caps. Every displayed number is far
below the declared hard basin.

## 5. Calibration outside the guard and final scope

Two copies of the balanced inventory and the native exponent-two step
1 to 1 have length 11 and exponent sum 18. The word is primitive because
its length is prime and it is nonconstant; it is coprime with n.
The two copies and the last singleton give three separately balanced
groups of lengths 5,5,1. Both scalar equalities and the cyclic one-digit
incoming residues persist. The final singleton alone has detuning
2-log_2 3>1/3, so the total is outside the close threshold 1/10.
The repeated states and original physical/basin failures are not repaired.

Repeating only the inventory gives proportional groups on a noncoprime
row, exactly the type allowed by the zero-J branch. No stronger word-period
conclusion is drawn.

PB1 correctly includes a genuine target's global product. It does not
prove that a target must admit a forbidden proper balanced subinventory,
a disconnected prime-support split, or a disconnected routing.
It therefore adds a necessary coupling statement on the stated domain,
not a cycle exclusion, a new scalar resource, or a solution of the
remaining integer history-admission problem.

