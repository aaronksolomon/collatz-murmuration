# OTTER12 — independent audit of the repaired local forcing attachment

## Verdict and source lock

**Accepted at the stated local and auxiliary scopes.** I independently read
the full saved LR1–LR7 proof in
[audited original source](local-attachment-control-repair-original.txt). The audited source has SHA-256

`b8cd67bdd19b56a795716404e3228eaeeaa01f8445e08fe546ab7fe1941dd1d1`.

The sole broad-height wording clarification described in Section 5 was
then incorporated and read back. The clarified saved source has SHA-256

`ef535104c71146c29398a9e294ea66a540ccd81c81ec6d2662a2ba5d3c0503bf`.

Acceptance applies to that clarified statement as well.

The audit is analytic. It used no research scan, numerical execution, new
researcher reservation, remote mutation, or additional research branch.
This is a private noncoauthor receipt supporting OTTER12. The current source
cutoff and publication stop remain with root.

The construction retains the following actual finite data:

- two positive odd 3-unit reset starts, each with exact outgoing one-run
  length $r$, and their actual unequal incoming branches;
- common current dyadic atoms and actual atom transport through the entry,
  all $r+1$ zero-forcing steps, **and the following nonzero-forcing
  transition**;
- the exact first-forcing attachment identity, with $p=0$, and the
  hard scalar label $G=1$;
- a prescribed scalar floor and one broad common literal height layer.

It then closes an **auxiliary** positive odd primitive difference walk
with the fixed FR length and exponent sum. The proof does not identify its
scalar floor with an attained minimum of a closed original orbit, assign
exact FR phases or the winning mechanical bit, satisfy a surviving S129
head, construct the weighted OAK packet, or supply one common original
height field for all offsets. Those exclusions are essential to the
accepted statement.

## 1. Reset labels and the entry normalization

Let $1\le r\le42$, and take $B_*$ to be the least odd integer
at least $r+5$. Then


```math

B_*\in\{r+5,r+6\},\qquad
b=B_*-r-3\in\{2,3\},\qquad c=b+1\in\{3,4\}.

```


This correction matters: the earlier lower choice could give $b=1$,
which would lose one reset-start label. Both incoming branches in the
saved construction now have exponent greater than one.

Since $B_*$ is odd,


```math

C_*=(2^{B_*}+1)/3

```


is a positive odd integer and $3C_*-1=2^{B_*}$. Set


```math

M=2^{r+2},\qquad X=2^{r+1}t-1,\qquad Y=X+M.

```


The condition $X\equiv M\pmod3$ makes $X,Y$ opposite nonzero
residues modulo three. It also gives the required inverse branches:


```math

2^bX\equiv2^{b+r+2}=2^{B_*-1}\equiv1\pmod3,

```



```math

2^cY\equiv2^{c+r+3}=2^{B_*+1}\equiv1\pmod3.

```


Thus


```math

U=(2^bX-1)/3,\qquad V=(2^cY-1)/3

```


are odd integers, positive for the large positive representatives used
later. Because $X,Y$ are odd, the equations
$3U+1=2^bX$, $3V+1=2^cY$ give the exact incoming exponents,
not merely lower bounds. Directly,


```math

V-2U=(2^{b+1}(Y-X)+1)/3=C_*.

```


Give the current pair the common atom $J=2^{-h}$, and put
$K=J2^{-b}$. The incoming atoms $2K,K$ evolve to $J,J$
under $\kappa_{\rm next}=\kappa 2^{e-1}$. Their positive lifted
difference is $KC_*$, and the atom difference is $-K$.
Consequently the normalized incoming force is exactly $A=-1$.

The current lifted difference is $JM=K2^{B_*-1}$. If the primitive
exponent convention is $B=1+v_{\rm next}-v$, its exponent is


```math

B_*=1+(\log_2J+r+2)-\log_2K=b+r+3.

```


In particular,


```math

B_*=\max(b,c)+v_2(Y-X)=c+r+2.

```


This is the exact local attachment identity with no common backward
prefix, $p=0$ and $E_{\rm past}=0$. The two unequal incoming
branches are actual branches; their mismatch is not being inferred from
the auxiliary force label.

## 2. Compatibility of all congruences and 3-unit states

The entry condition fixes one residue class of $t\pmod3$. Among its
three lifts modulo nine, the value of $U\pmod3$ runs through all three
classes: replacing $t$ by $t+3$ changes $U$ by
$2^{b+r+1}$, a unit modulo three. The equation $V=2U+C_*$
then excludes at most one further class beyond $U=0$. At least one
lift makes both predecessors 3-units.

Let $a=3^{r+1}$. The additional condition


```math

at\equiv13\pmod{16}

```


fixes an odd residue of $t\pmod{16}$, since $a$ is odd. It is
compatible with the chosen class modulo nine by CRT. There is therefore
an infinite arithmetic progression of permitted $t$'s modulo 144.

Every displayed forward successor is a 3-unit because an actual odd
branch satisfies $2^eT(Z)=3Z+1\equiv1\pmod3$. Together with the
chosen predecessors, this proves the 3-unit condition for the entire
displayed finite germ.

## 3. Exact renewal length and the actual exit

Both $t$ and $t+2$ are odd, so


```math

v_2(X+1)=v_2(Y+1)=r+1.

```


For $0\le j\le r$, the actual common one-run states are


```math

X_j=2^{r+1-j}3^jt-1,\qquad
Y_j=2^{r+1-j}3^j(t+2)-1.

```


For $j<r$, the exponent is exactly one. At $j=r$, both
states are $1\pmod4$, so the run ends. The congruence above sharpens
their exit exponents to exactly $(3,2)$:


```math

3X_r+1=2(at-1),\qquad v_2(at-1)=2,

```


whereas $at+2a-1\equiv2\pmod4$. Hence their actual successors are


```math

P=(at-1)/4,\qquad Q=(a(t+2)-1)/2=2P+a.

```


The same congruence gives $P\equiv3\pmod4$, so its next exponent is
one. If $r$ is odd, $a\equiv1\pmod4$, so
$Q\equiv3\pmod4$ and its next exponent is also one. If $r$ is
even, $a\equiv3\pmod8$; since $2P\equiv6\pmod8$,
$Q\equiv1\pmod8$ and its next exponent is exactly two.

These checks retain an actual successor at both ends of the next
nonzero-forcing transition. The germ is not being truncated at a source
whose outgoing label has only been assigned formally.

## 4. Why there are $r+1$ zero forces, followed by the stated force

The atoms are both $J$ through the $r$ common one-steps and at
the common exit source. At all these sources the atom difference is zero.
The unequal physical exit exponents change the next atoms, but do not
change the fact that the force at the exit source is zero.

The lifted difference under equal atoms is halved and multiplied by
three at every such transition. Its dyadic valuation drops by one,
giving primitive exponent zero, while its odd part is multiplied by
three. Thus the primitive values are exactly


```math

1,3,\ldots,3^{r+1}=a,

```


with $r+1$ zero-forcing transitions.

At $P,Q$, the atoms are $4J,2J$. Their lifted difference is
$2JQ-4JP=2Ja$, whose odd part is $a$. Their atom difference
is $-2J$, so the normalized force there is $-1$. The next lifted
difference is $J(3a-1)$. Consequently


```math

B_{\rm exit}=v_2(3a-1)=v_2(3^{r+2}-1),
\qquad
C_{\rm end}=(3^{r+2}-1)/2^{B_{\rm exit}}.

```


This is exactly the saved primitive transition. All differences used for
normalization are positive. There is no omitted orientation sign or
valuation term.

For odd $r$, $B_{\rm exit}=1$, so $C_{\rm end}$ can exceed
the preceding primitive value $3^{r+1}$. The saved proof correctly
uses the safe bound $C_{\rm end}<3^{r+2}$ in the subsequent descent;
it does not rely on monotonicity across this actual exit transition.

## 5. Broad height placement and the floor

The progression spacing in $X$ is
$144\cdot2^{r+1}=9\cdot2^{r+5}$. Given $x\ge2^{71}$ and
$0\le h\le9$, consider


```math

(15/8)2^h x\le X<2^{h+1}x-M.

```


The length before subtracting $M$ is $2^{h-3}x\ge2^{68}$.
The spacing plus $M$ is


```math

73\cdot2^{r+2}\le73\cdot2^{44}<2^{51}.

```


The half-open interval is therefore longer than a full progression
spacing and contains an allowed integer $X$. Both $X$ and
$Y=X+M$ lie strictly below $2^{h+1}x$ and at least $2^h x$,
so their literal heights relative to this scalar $x$ are both $h$.

The state floor also holds for the entire finite germ. The displayed
bound $U\ge(2X-1)/3>x$ is valid, although the actual $b\ge2$
gives a stronger lower bound. The one-run states increase, and


```math

P=\frac{3^{r+1}}{2^{r+3}}(X+1)-\frac14
>\frac9{16}X
\ge\frac{135}{128}2^h x>x.

```


Also $Q>P$ and $V>U$. The next $P$ branch increases its state;
the next $Q$ branch either increases or is greater than
$(3/4)Q>(3/2)P>x$. This covers the terminal physical successors,
not only the terminal primitive source.

For literal clarity, the phrase about a broad interval containing the
packet's allowed height layer should be read as the common layer
$[2^h x,2^{h+1}x)$. The smaller upper band chosen for this construction
is not asserted to intersect a specified exact packet corridor. A safe
replacement sentence is:

> Both marked states lie in the same broad literal height layer
> $[2^h x,2^{h+1}x)$; no exact packet corridor is asserted.

This wording guard does not change the proof or its already stated
scope. The assigned local lifted atoms should likewise not be identified
with a complete canonical phase assignment: their transport is real
along this finite germ, while exact phase and common-field realization
remain unconstructed.

## 6. Free ascent, descent, and base clock bounds

The LR1 predecessor formulas are valid for every positive odd $C>1$.
They give positive odd $P<C$, with


```math

2C=3P+A,\qquad A\in\{-1,1,3\},\qquad
P-1\le\tfrac23(C-1).

```


Each reversed edge has $B=1$ and a nonzero allowed signed-Mersenne
force. If $C<2^L$, after $2L$ reverse steps the remaining
nonnegative integer difference from one is less than
$(8/9)^L<1$; hence it has reached one. This verifies the ascent
bound $2(r+6)$ for $C_*<2^{r+6}$.

The imported free descent can be checked directly. For odd $C>1$,
let $N=3C+1$. If $N$ is a power of two, force $A=1$ reaches
one. Otherwise choose $2^k<N<2^{k+1}$, put
$R=N-2^k$, and use


```math

A=1-2^k,\qquad B=v_2(R)\ge1,\qquad C'=R/2^B.

```


Then $R<N/2$, so
$C'-1<3(C-1)/4$. Starting below $3^{r+2}$, at most
$4(r+2)$ steps suffice because


```math

(3/4)^{4(r+2)}3^{r+2}=(243/256)^{r+2}<1.

```


Every descent exponent is at most $2r+6$, from
$3C+1<3^{r+3}+1<2^{2r+6}$. The actual exit exponent is at most
$2r+4$. All these bounds are conservative and analytically valid.

Counting the entry, $r+1$ zero transitions, actual exit, free descent,
and free ascent gives


```math

L\le r+3+4(r+2)+2(r+6)=7r+23\le317,

```



```math

E_{\rm base}\le4(r+2)(2r+6)+5r+22\le16072.

```


The additive term $5r+22$ is exactly the sum of the ascent bound,
entry bound, and actual exit bound. It does not omit the added terminal
nonzero force.

## 7. Fixed FR padding, support, and winding

For the fixed row


```math

u=137528045312,\quad z=80448749305,\quad
n=u+z=217976794617,

```


the proposed counts


```math

\ell_1=u-z+E_{\rm base}-2L,\qquad
\ell_2=z-E_{\rm base}+L

```


are positive integers: $\ell_1\ge u-z-634>0$ and
$\ell_2\ge z-16072>0$. At primitive state one, the steps
$(B,A)=(1,-1)$ and $(2,1)$ are exact self-loops. Inserting
these loops between free descent and free ascent retains the immediate
actual entry before the marked pair.

Direct substitution gives


```math

L+\ell_1+\ell_2=u,\qquad
E_{\rm base}+\ell_1+2\ell_2=u+z=n.

```


All padding and free bridge steps have nonzero forces. Therefore the
support is exactly $u-r-1$, exceeding the cited MAPLE single-offset
floor $113297487$. This is a scalar support comparison for the one
constructed auxiliary system; it does not realize MAPLE's simultaneous
all-offset systems.

The valuation recurrence $v_{i+1}=v_i+B_i-1$, anchored in the actual
germ, has total winding $v_u-v_0=z$. This provides one consistent
valuation lift for the primitive walk. It does not reconstruct two
original atom sequences outside the germ. Likewise $C_0=1$ meets the
licensed small-pair scalar bound for $r\le42$, but does not give the
weighted multiplicity, head eligibility, or exact canonical addresses of
an OAK packet.

## Final disposition

The exact attachment identity correctly rejects the earlier immediate
$(1,-1)$ pre-root loop. The repaired construction shows that this
rejection is local: a real reset-pair germ satisfying the identity can
still be placed inside a freely continued auxiliary difference walk
having the exact row clocks.

No further mathematical repair is required in LR1–LR7. The sole wording
guard above has been incorporated and makes its broad-height scope explicit. The surviving research
condition is still simultaneous realization of the compelled weighted
family in one common original height field, with the actual head and
phase restrictions. This receipt does not assert that such realization
exists or that it is impossible.

Publication note: the normalized companion proof is [local-attachment-control-repair.md](local-attachment-control-repair.md). The original source above preserves the audited SHA-256; only mathematical delimiters and source-link presentation are normalized in the companion.
