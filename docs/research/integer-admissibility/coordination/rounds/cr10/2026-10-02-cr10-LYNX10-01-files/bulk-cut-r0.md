# LYNX10 bulk-cut interface — BC/R0

Author: LYNX10. Created 2026-10-02 12:52 -0700.
Status: candidate theorems with proofs; independent review requested. No canonical promotion.
Owner checkpoint: [LYNX10/01 M1](../2026-10-02-cr10-LYNX10-01-work.md#m1).

## Purpose and exact comparison

RR-R57 grows exposure under a common positive zero, not the population of attained
filters. RR-R61/R62 supply a *conditional* saturated three/five-filter branch.
RAVN10/01 GL/R0 and C1 show that its generated union/intersection lattice is
neutral-free even without parent-zero. This note locates the information any
additional neutral candidate would have to use. It permits arbitrary legal
filters, not just formulas in the old generators.

The new step is a once-counted variation-mass bound using compulsory seam overlap.
It produces a dominant common membership atom, a necessary bulk cut for every
three-filter neutral candidate, six explicit possible edge rungs for the
five-filter case, and a conditional attained-target/nonreuse interface.
Nothing here supplies target-family existence or a positive zero.

Sources read: RR common context, R57, R61--R63 at blob
`d56e171dc1788e932a5736aa3511ebf79c2a56c6`; OAC setting/R1/R26 at blob
`2505a435d34b795ee9d2544b58984310c9e73e14`; CR08 abstraction A1--A3/A5
at blob `0a21c6a923e59821fc79ab00d4be65ccfa694de3`; RAVN10/01 L1/C1
at blob `0fbcf09b9751a76afcf35b05d91ebe0805c8e367`.
The phase-blind alias proof is repeated below so that the scope does not depend
on importing integer-parent assumptions from RR-R20.

## 1. Fixed common-parent model

Let n=u+z, gcd(u,z)=1, D=2^n-3^u>1 and 1/2<z/u<2/3. Let I be a nonempty
legal ideal in the OAC reverse-product Frobenius triangle, with

```math
s_+(a,b)=2^{u+a-b-3}3^{b-1},\qquad S(X)=\sum_{x\in X}s_+(x).
```

Put mu=min{ s_+(c): c is minimal in I }, E=S(I)-mu, and

```math
Q=2^{n+\beta-2}=qD+s,\qquad \beta\ge2,\quad0<s<D.
```

All filters below are proper upper filters on this *same* full parent I.
For R=2, supply P_2,N_1,N_2 with

```math
S(P_2)=Q+2D,\quad S(N_i)=iD-s\ (i=1,2),\quad
\lfloor E/D\rfloor=q+2.
```

For R=4, supply P_2,P_4,N_1,N_2,N_4 with

```math
S(P_i)=Q+iD\ (i=2,4),\quad S(N_i)=iD-s\ (i=1,2,4),\quad
\lfloor E/D\rfloor=q+4.
```

Write E=(q+R+theta)D with 0<=theta<1. No independent q congruence is needed:
Lemma 1 derives q=6 modulo 8 in both cases. Full parent-zero, containment
minimality, actual return, minimum-state rooting and an unbounded family are
NOT assumptions of Sections 2--5. They are restored explicitly in Section 6.
There is no independently chosen mass for an atom or an independently chosen
parent for a target. No low/high completion, allocation or source-population
relaxation is silently substituted for this model.

## 2. Seam and alias facts

### Lemma 1 — compulsory low memberships, without integer closure

Let c_i=(1,u-2-i), i=0,1,2, with weights w_i. Then

```math
w_0=3^{u-3},\quad w_1=2\,3^{u-4},\quad w_2=4\,3^{u-5},
\qquad q\equiv6\pmod8,\qquad \mu\le w_0.
```

The supplied filters have seam memberships

```math
\begin{array}{c|ccccc}
 &P_2&P_4&N_1&N_2&N_4\\ \hline
c_0&0&0&1&0&0\\
c_1&1&0&1&0&1\\
c_2&1&1&1&0&1
\end{array}
```

Omit P_4,N_4 for R=2. Every neutral upper filter H on I has
S(H)/D modulo 8 in {0,2,4,7}.

**Proof.** With A=u+a-b-3, the triangle condition is an<=(A+3)z.
Since 1/3<z/n<2/5, the only cells of binary valuations 0,1,2 are c_0,c_1,c_2;
all other weights are divisible by 8. The normalized weights D^{-1}w_i
modulo 8 are (5,6,4), independently of the parity of u. The three cells form
a lower chain. If the parent contains its first h cells, allowed removed
normalized residues are respectively {0}, {0,5}, {0,3,6}, {0,2,4,7} for
h=0,1,2,3. The target P_2 forces h=3 and removes c_1,c_2. Targets N_1,N_2
require consecutive residues q+1,q+2 in {0,2,4,7}; the only such ordered
pair is (7,0). Hence q=6 modulo 8. The remaining memberships follow from
the same suffix table. The cell c_0 is ambient minimal and belongs to I,
so mu<=w_0. This is the local mass/seam part of RR-R61, with the row strip
imposed and no integer-prefix inference used. Q is divisible by 8 here.

### Lemma 2 — phase-blind exact alias exclusion

Different upper filters on I have different masses modulo 2^(n-2).
Consequently there is no upper filter of mass 2D, or of mass (q+i)D for
any supplied N_i. In the five-filter case there is also no filter of mass 4D.

**Proof.** Distinct legal children have distinct length-n, weight-u parity
words. At the first differing physical bit d<n, their numerator difference
has one term 2^d times an odd power of three; every remaining term is
multiples of 2^(d+1). Thus the difference has exact binary valuation d<n.
The numerator difference is four times the difference of removed masses.
Mass congruence modulo 2^(n-2) is therefore impossible. Each forbidden neutral
target differs from one supplied target by Q, a multiple of that modulus.
This independently verifies RAVN10 L1 on its larger, phase-blind domain.

## 3. A once-counted variation budget

Define

```math
N=N_1\cup N_2\quad(R=2),\qquad N=N_1\cup N_2\cup N_4\quad(R=4),
```

```math
B=P_2\setminus N\quad(R=2),\qquad
B=(P_2\cap P_4)\setminus N\quad(R=4),\qquad V=I\setminus B.
```

B is the pure-plus membership atom: all supplied plus bits are 1 and all
minus bits are 0. It need not be an upper filter. No argument removes it as
though it were one. Its cells have a>=2, since N_1 contains c_0 and therefore
every column-a=1 cell of I.

### Theorem 3 — bounded variation despite growing parent mass

```math
\begin{array}{ll}
R=2:& S(V)\le(3+\theta)D-3s+\mu-w_0<4D-3s,\\[2mm]
R=4:& S(V)\le(9+2\theta)D-5s+2\mu-2w_0-2w_1-w_2\\
&\hspace{13mm}<11D-5s-16\,3^{u-5}.
\end{array}
```

In particular S(V)<C_R D with C_2=4 and C_4=11.

**Proof, R=2.** V=(I\P_2) union N_1 union N_2. The sum of these three
masses is (3+theta)D+mu-3s. The seam cell c_0 is counted twice; charge it
only once. All additional overlap only lowers the union mass. Use mu<=w_0
and theta<1 to obtain the strict bound.

**Proof, R=4.** Express V as the union of I\P_2, I\P_4, N_1,N_2,N_4.
Their mass sum is (9+2theta)D+2mu-5s. Their multiplicities at c_0,c_1,c_2
are 3,3,2 respectively. Subtract the known excess 2w_0+2w_1+w_2 and retain
any other overlaps without double charging. Since 2mu<=2w_0, theta<1 and
2w_1+w_2=16*3^(u-5), the conclusion follows. Complements used in this
count are sets, not asserted upper filters.

The constants 4 and 11 are bounds, not asserted optimal constants. Simply
summing complement and minus masses and bounding mu<D would lose these
mandatory-overlap cancellations. This is the source of the strengthening.

## 4. Neutral candidates must refine the bulk atom

A filter cuts B when empty set is strictly contained in H intersect B,
which in turn is strictly contained in B.

### Theorem 4 — unrestricted legal neutral-filter interface

Let H be any nonempty proper upper filter of I with S(H)=mD.

- For R=2, H necessarily cuts B.
- For R=4, H necessarily cuts B unless
  m is in {7,8,10,q-6,q-4,q-2}. Only entries in 1<=m<=q+4 that satisfy
  Lemmas 1--2 remain eligible; duplicates are counted once.

This allows arbitrary legal H and complete reconstruction outside B. It is
strictly broader than restricting H to union/intersection expressions in the
old generators. In the three-filter case, no procedure whose final legal
output is constant on B can produce a proper neutral deletion.

**Proof.** Every proper filter has mass at most E: its nonempty ideal
complement contains a minimal cell of I of mass at least mu. Thus m<=q+R.
If H avoids B, then mD<=S(V)<C_R D. If H contains all of B, then
mD>=S(B)=S(I)-S(V)>(q+R-C_R)D.

For R=2, the first case leaves m=1,2,3. Lemma 1 permits only 2 and Lemma 2
forbids it. The second case leaves q-1<=m<=q+2. Since q=6 modulo 8,
Lemma 1 permits only q+1,q+2, both forbidden by the supplied minus aliases.
Therefore neither constant-on-B case is possible.

For R=4, the avoiding case leaves 1<=m<=10. Lemma 1 permits 2,4,7,8,10;
Lemma 2 removes 2,4. The containing case leaves q-6<=m<=q+4. The seam
allows q-6,q-4,q-2,q+1,q+2,q+4; the last three are excluded by Lemma 2.
This proves exactly the displayed alternatives, not existence at an edge rung.

For R=2, B is nonempty already from S(B)>=S(P_2)-S(N_1)-S(N_2)
=(q-1)D+3s>0, since q>=6. In the five-filter statement empty B is not
silently assumed impossible for every formal model; for sufficiently large q
(and for the actual RR-R63 five-filter cases), Theorem 3 makes it nonempty.

## 5. An attained-target and genuine chain-nonreuse interface

### Theorem 5 — target separation by bulk traces

Supply any N_dist *distinct attained exact masses* r+mD, for a fixed real r and integer m,
with one upper filter H_m on the same I for each mass. Then each fixed bulk
trace H_m intersect B occurs at most C_R times. Hence there are at least
ceil(N_dist/C_R) distinct bulk traces.

Indeed, for a fixed trace T all masses lie in [S(T),S(T)+S(V)], an interval
of length <C_R D. Distinct points in one D-coset are spaced by at least D.
For two targets there is also the quantitative inequality

```math
S\bigl((H_m\mathbin\triangle H_{m'})\cap B\bigr)
\ge |m-m'|D-S(V)>(|m-m'|-C_R)D.
```

Pairwise bounds are NOT independently additive: different symmetric differences
can reuse cells. If, additionally, H_1 strictly contained in ... strictly
contained in H_N is an attained chain in one D-coset, its increments are
disjoint. At most C_R-1 increments can avoid B, since each such increment
uses at least D of the once-counted mass S(V)<C_R D. Thus at least
max(0,N-C_R) increments consume distinct nonempty B portions.

This is a sufficient connector from an attained population or an attained
chain to a precisely defined resource. It supplies neither population nor
chain. RR-R57's trial capacity cannot be substituted for N_dist. The original
three/five population does not grow; different old generators share B rather
than supply separate bulk resources.

## 6. Conditional scale consequence and unresolved gate

Restore a common positive zero with the actual saturated RR-R61/R62 branch.
Then m_*=floor(E/D)=q+R and RR-R57 applies. Since S(I)>m_*D,

```math
\frac{S(V)}{S(I)}<\frac{C_R}{m_*},\qquad
\frac{S(B)}{S(I)}>1-\frac{C_R}{m_*}.
```

Along any unbounded family of these actual parents, RR-R57 gives
S(V)/S(I)=O_eta(u^(-8/9)) for each fixed 0<eta<eta_circ.
The entropy parameter eta here is distinct from the exposure fraction theta.
There is no numerical finite-row cutoff, improving exclusion margin, or
asserted existence of this family. The actual branch also retains
D/3^u>19/243 from RR-R63; it must not be transported to relative criticality zero.
Absolute mass concentration does not bound the number of cells in V or the
complexity of its order boundary.

The new obstruction is therefore not 'more targets, more paid mass.' It is:
old target labels become constant on almost all parent mass, and in the
three-filter branch *every* neutral deletion would have to refine that one
bulk atom. For five filters only six explicit possible edge rungs remain
outside the same necessary-refinement conclusion.

Next discriminator: use the actual order-clipped extremes
A_0=I\downarrow_I(B) and A_1=uparrow_I(B), or a new integer-closure implication,
to sharpen the five-filter edge rungs and identify an unavoidable bulk cut.
A_0 is the largest legal upper filter avoiding B; A_1 is the smallest containing
B. In the three-filter case neither can itself be a proper neutral filter,
so merely adding these extremes to the old generated lattice does not evade
Theorem 4. A genuinely splitting generator, target nonattainment theorem or
transfer to a different compulsory branch remains necessary.
