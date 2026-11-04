# SR02 Periodic Fragment and Repair Bounds

Date: 2026-11-04. Status: canonical integration; destination review recorded in
[CPR1/06](../../../coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-int.md).
This file follows the [results standard](../../../../results-file-standard.md).
TOPAZ2's original proofs and noncoauthor reviews are preserved at source.

## Common Result Context

Use the shortcut branches $T_0(x)=x/2$, $T_1(x)=(3x+1)/2$.
The cycle target is a positive ordinary-integer cycle of least period
$(n,u)=(10456,6597)$. Its global minimum satisfies $605\le m\le960407$
by [SRNP-R2](SR01-native-placement-results.md#srnp-r2), with no basin import.
Put $A=1110$, $B=10$. A periodic fragment is a nonempty finite contiguous
substring of $A^\infty$ or $B^\infty$, with arbitrary starting phase.
A representation labels each piece A or B, including pieces admitting both.
A circular representation partitions the cyclic word into such pieces.
No bound on the number of fragments is assumed for the target.
For a word $W$ read in chronological order with odd positions $p_t$,
$\rho(W)=\sum_{t=0}^{a(W)-1}3^{a(W)-1-t}2^{p_t}$, so
$2^{|W|}T_W(x)=3^{a(W)}x+\rho(W)$. On the target row
$D=2^{10456}-3^{6597}>0$.

Integer endpoint equality at a positive integer entrance forces every
prescribed branch to be native: the first wrong branch creates an odd
numerator over two; every later branch preserves an odd numerator and
increases its dyadic denominator. For a closed word on this coprime row,
$\gcd(n,u)=1$ forces its least period to be $n$ (any repeat count divides both).

<a id="srpf-r1"></a>
## SRPF-R1 — Thirty circular fragments cannot close

**Status:** Proved. **Bound Result.** Every target cycle and every circular
A/B representation of its word satisfy

```math
q\ge31.\tag{SRPF-R1}
```

**Proof.** The following same-cycle length envelopes and minimum-cut cases
exhaust all circular representations. Labels and heights are shared by the
forward and backward estimates.

### Fixed-row demand on one labeled representation

Use the common context:

```math
n=10456,\quad u=6597,\quad 605\le m\le960407.
```

Choose any minimum-rooted fragment representation. Give each short piece one
definite A or B label and retain that labeling in BOTH arguments below.
Let $a,b$ be the two fragment counts, $q=a+b$, and $L_A,L_B$ their respective
total bit lengths. An A fragment's odd count differs from $3h/4$ by at most
$3/4$; a B fragment's differs from $h/2$ by at most $1/2$. Thus one signed
error $\varepsilon$ satisfies

```math
u=\frac34L_A+\frac12L_B+\varepsilon,\quad
|\varepsilon|\le\frac{3a+2b}{4},\quad
L_A+L_B=10456,
```

and hence

```math
L_A=5476-4\varepsilon,\qquad L_B=4980+4\varepsilon,
\qquad |L_A-5476|=|L_B-4980|\le d:=3a+2b.
\tag{SRPF-R1.1}
```

These are linked demands, not two independently chosen extremizers.
If $q\le30$, both demands are positive, so $a,b\ge1$.

### Forward native gates bound the total A length

Put $Y=x+38/11$ and $\lambda=\log_2 3$. For all four rotations, $T_A(x)=(27x+\rho)/16$ with
$\rho\in\{19,23,29,38\}$; the two B rotations have
$T_B(x)=(3x+d_B)/4$, $d_B\in\{1,2\}$. Therefore
a complete rotated A period multiplies $Y$ by at most $27/16$;
a complete rotated B period does not increase it; each leftover forward
bit multiplies it by at most $3/2$. Also

```math
11Y_0=11m+38\le10564515<2^{24},\qquad
\lambda<8/5
```

where the latter follows from $3^5<2^8$.

Before the next A fragment, suppose $i$ A fragments of total length $p$
have already occurred. They contribute at most $3i$ leftover bits. All B
fragments, including any not yet encountered, contribute at most $b$.
Discarding B contractions and overcharging those future leftovers is a valid
upper bound:

```math
\log_2(11Y)
<24+\frac p5+\frac{9i}{5}+\frac{3b}{5}.
```

For the next A fragment $h=4r+s$, $0\le s\le3$, the exact native gate is
$16^r\mid11x+\rho>0$, with $\rho\in\{19,23,29,38\}$. Therefore
$h\le\log_2(11Y)+3$. The cumulative A length obeys

```math
p_{\mathrm{next}}
<\frac65p+\frac95i+27+\frac35b.
```

Solving its equality envelope from $p_0=0$ gives, for $a\ge1$,

```math
L_A<U_A(a,b)
:=(180+3b)\bigl[(6/5)^a-1\bigr]-9a.
\tag{SRPF-R1.2}
```

No relative order of the A and B fragments was assumed.

### Backward native gates bound the total B length

Run backward from the SAME actual minimum and put $S=x+1$.
For one complete rotated A period and B period respectively,

```math
F_\rho^{-1}(y)+1=\frac{16}{27}(y+1)+\frac{11-\rho}{27}
<\frac{16}{27}(y+1),
```

```math
G_{d_B}^{-1}(y)+1=\frac43(y+1)-\frac{d_B+1}{3}
<\frac43(y+1),\qquad d_B\in\{1,2\}.
```

Each individual inverse native branch multiplies $S$ by at most 2.
Decompose every fragment FROM ITS RIGHT: its full-period suffix is traversed
first backward, and its leftover prefix afterward. The rotation of that
suffix may differ from the forward decomposition's rotation; both estimates
are uniform over all phases.

Before the next backward B fragment, let $i$ completed B fragments have
total length $p$. The B leftovers contribute at most $i$ inverse bits;
all A leftovers contribute at most $3a$. Since $m+1<2^{20}$,

```math
\log_2 S
<20+\frac{\log_2(4/3)}2p+i+3a.
```

For the next B fragment $h=2r+s$, $0\le s\le1$, its full-period suffix
has the current right endpoint $y$. Native inverse admission requires

```math
3^r\mid y-d_B>0.
```

The positivity uses the actual cycle's lower minimum bound, not a selected
terminal language. Consequently $h\le2\log_3 S+1$. Before rounding constants,

```math
p_{\mathrm{next}}
<\frac2\lambda p+\frac2\lambda i+\frac{40+6a}{\lambda}+1.
```

The exact inequality $3^{12}=531441>524288=2^{19}$ gives
$\lambda>19/12$, so

```math
p_{\mathrm{next}}
<\frac{24}{19}p+\frac{24}{19}i+\frac{499+72a}{19}.
```

Its equality envelope is, for $b\ge1$,

```math
L_B<U_B(a,b)
:=
\frac{2951+360a}{25}\bigl[(24/19)^b-1\bigr]-\frac{24}{5}b.
\tag{SRPF-R1.3}
```

### Thirty fragments cannot meet both demands

Suppose $a+b\le30$.

**Case 1: $a\le18$.** The A envelope increases with $b$, so replace $b$
by $30-a$. For $f(a)=U_A(a,30-a)$,

```math
f(a+1)-f(a)
=\frac{252-3a}{5}(6/5)^a-6>0
\qquad(0\le a\le17).
```

Thus its maximum is at $(a,b)=(18,12)$. Using the exact
comparison $3\cdot6^{18}<80\cdot5^{18}$,

```math
L_A<U_A(18,12)
<216(80/3-1)-162=5382.
```

But (SRPF-R1.1) gives $d\le60+a\le78$, hence $L_A\ge5398$.
This is a contradiction.

**Case 2: $a\ge19$.** Now $b\le11$. The B envelope increases with $a$,
so replace $a$ by $30-b$. For $g(b)=U_B(30-b,b)$,

```math
g(b+1)-g(b)
=\frac{12023-360b}{95}(24/19)^b+\frac{48}{5}>0
\qquad(0\le b\le10).
```

Its maximum is at $(a,b)=(19,11)$. The exact comparison is

```math
2\cdot24^{11}=3043362286338048
<3145236990251913=27\cdot19^{11}.
```

Therefore

```math
L_B<U_B(19,11)
<\frac{9791}{2}-\frac{264}{5}
=\frac{48427}{10}<4890.
```

But $d\le3q\le90$ gives $L_B\ge4890$, again a contradiction.
The two cases exhaust all possibilities, proving $q\ge31$.

### The split at an actual minimum is not arbitrary

Take a circular representation with $a$ A fragments and $b$ B fragments,
where $a+b\le30$. If the actual minimum is already a fragment boundary,
The minimum-rooted argument above supplies the contradiction. Otherwise it splits one fragment.
There are two cases, both retaining the same ordinary integer cycle.

- If an A fragment is split, the new final A piece immediately before the
  minimum has length at most **2**. Its last source bit must be 0: an odd
  step strictly increases a positive input and cannot end at the minimum.
  Any A fragment ending in 0 and having length at least 3 ends in $110$.
  But $T_{110}(x)=(9x+5)/8>x$, so that suffix could not end at $m$
  from an actual state $x\ge m$.
- If a B fragment is split, the new first B piece immediately after the
  minimum has length at most **1**. Its first bit must be 1, because an
  even step would descend below $m$. If its length were at least 2, its
  prefix would be $10$, and $T_{10}(m)=(3m+1)/4<m$ for $m>1$.

Density still forces positive total lengths of both types; a representation
using only one type is excluded by (SRPF-R1.1), even allowing this one split.
In the estimates below $a,b$ always denote the ORIGINAL circular counts.

### Splitting an A fragment

The minimum-rooted representation has $a+1$ A pieces and $b$ B pieces.
Write $h\le2$ for the final A piece. Removing that final piece from the
forward A count changes no preceding entrance, so

```math
L_A-h<U_A(a,b).
```

The density error is bounded by

```math
d_A=3a+2b+3.
```

If $a\le18$, the preceding unchanged maximization gives
$U_A(a,b)<5382$, while $d_A\le60+a+3\le81$. Consequently

```math
L_A<5384,\qquad L_A\ge5476-81=5395,
```

a contradiction.

If $a\ge19$, then $b\le11$. In the backward B estimate, the short final
A piece contributes at most TWO inverse bits. The other $a$ A pieces
contribute at most $3a$ leftover bits. Thus its envelope is
$U_B(a+2/3,b)$, where the fractional argument is just notation for this
remainder allowance; no fractional number of actual fragments is claimed.

For fixed $b$, maximize at $a=30-b$. The successive difference of
$U_B(30-b+2/3,b)$ is the positive difference from the minimum-rooted calculation plus
$\frac{240}{25}\frac5{19}(24/19)^b$. Hence its maximum for $b\le11$
is at $(a,b)=(19,11)$. Using

```math
10\cdot24^{11}=15216811431690240
<15260223915666689=131\cdot19^{11},
```

gives

```math
L_B<U_B(19+2/3,11)
<\frac{10031}{25}\frac{121}{10}-\frac{264}{5}
=\frac{1200551}{250}<4887.
```

But $d_A\le3(a+b)+3\le93$, so $L_B\ge4980-93=4887$.
This disposes of the split-A case.

### A slightly sharper forward envelope

For use in the other case, retain the sharper rational bound

```math
\lambda<65/41,\qquad R=195/164.
```

This is a bound on $\log_2 3$, not on $\log_2(3+1/m)$.
The shifted variable $Y=x+38/11$ already absorbs the additive term.
The exact forward recurrence underlying the forward calculation is

```math
p_{\mathrm{next}}
<\frac{3\lambda}{4}p+3(\lambda-1)i+27+(\lambda-1)b'.
```

Here $b'$ is the total number of permitted B leftover bits.
Using $\lambda<65/41$ and solving the envelope gives

```math
U_A^\sharp(a,b')
:=
\frac{184500+2976b'}{961}(R^a-1)-\frac{288}{31}a.
\tag{SRPF-R1.4}
```

Thus the total A length is less than this expression for $a\ge1$.
The sharper inequality is the exact integer comparison $3^{41}<2^{65}$.

### Splitting a B fragment

The linear representation now has $a$ A pieces and $b+1$ B pieces.
Let $h\le1$ be its first B piece, and put

```math
d_B=3a+2b+2.
```

In the backward traversal, removing this FINAL encountered short piece
changes no entrance of the other B fragments. Hence
$L_B-h<U_B(a,b)$.

If $a\ge19$, then $b\le11$. The minimum-rooted calculation gives
$L_B<1+48427/10=48437/10$, whereas
$L_B\ge4980-92=4888$, a contradiction.

If $a\le18$, the forward A argument permits $b'=b+1\le31-a$
leftover B bits. Its envelope increases with $b'$. Set

```math
f^\sharp(a)=U_A^\sharp(a,31-a).
```

Its exact successive difference is

```math
f^\sharp(a+1)-f^\sharp(a)
=
\frac{(7999116-92256a)R^a-976128}{157604}>0
\qquad(0\le a\le17).
```

Positivity follows already by replacing $R^a$ by 1 and $a$ by 17
in the positive numerator coefficient. The maximum is at $a=18,b'=13$.
For a convenient coarse upper bound, $R<119/100$ gives

```math
R^4<201/100,\qquad
(201/100)^4<(41/10)^2<17,\qquad
R^2<10/7.
```

It follows that $R^{18}<170/7<49/2$. Since
$223188/961<233$ and $5184/31>167$,

```math
L_A<U_A^\sharp(18,13)
<233\cdot\frac{47}{2}-167
=\frac{10617}{2}<5396.
```

But $d_B\le60+a+2\le80$ gives $L_A\ge5476-80=5396$.
This disposes of the split-B case.


Every minimum is at a boundary, inside an A piece, or inside a B piece.
The three cases give the contradiction. Every linear representation also
induces a circular representation with no more pieces.

<a id="srpf-r2"></a>
## SRPF-R2 — Seven arbitrary interval exchanges fail at every root

**Status:** Proved. **Bound Result.** Starting from $W_*=A^{1369}B^{2490}$,
let $W$ result from at most seven successive operations
$PXQZR\mapsto PZQXR$, exchanging disjoint subwords in the current word.
Then its unique positive affine fixed point is not an ordinary integer:

```math
s\le7\quad\Longrightarrow\quad
\frac{\rho(W)}{2^{10456}-3^{6597}}\notin\mathbb Z_{>0}.
\tag{SRPF-R2}
```

**Proof.** Each operation makes at most four new cuts in the current
fragment representation and reorders its pieces. The result has at most
$2+4s\le30$ pieces. A positive integer fixed point would give a native
cycle of least period $n$, contradicting SRPF-R1. Rerooting preserves that
contradiction. Windows may have unequal lengths and weights; supports of
successive operations may overlap or be nested.

**Discussion.** This does not establish sharpness, sufficiency of eight
exchanges, or exclusion of unrestricted target words. The aggregate
minimum-rooted length envelopes allow the numbers $a=19,b=12$,
$L_A=5476,L_B=4980$; that scalar allocation is not a native word.

<a id="srpf-r3"></a>
## SRPF-R3 — Selected-end finite-path fragment capacity

**Status:** Proved. **Bound Result.** This result overrides the cycle context.
Let $x_0,y$ be positive integers, $y>2$, $x_0+1<2^{56}$, and let $M$ be a
binary word of length $N\ge9102$ with a representation by $q\le18$ periodic
fragments. No weight or minimum-rooting hypothesis is imposed. Then

```math
T_M(x_0)\ne y.\tag{SRPF-R3}
```

**Proof.** Equality would force the full path native. No state could be
1 or 2, since those remain in their two-cycle and $y>2$; all states are at
least 3. Put $Y=x+38/11$, $\alpha=27/16$. A full A rotation multiplies $Y$
by at most $\alpha$; a full B rotation does not increase it. Each remaining
bit multiplies $Y$ by at most $3/2$. After $j$ pieces and $p_j$ bits,
$Y_j\le Y_0\alpha^{p_j/4}(3/2)^{3j}$.
For an A piece of length $4r+s$, native admission requires
$16^r\mid11x+\rho>0$; for a B piece of length $2r+s$ it requires
$4^r\mid x-d_B>0$. Thus in either case its length is at most
$\log_2(11Y)+3$. Since $11Y_0=11(x_0+1)+27<2^{60}$,
$\log_2\alpha/4<1/5$ and $3\log_2(3/2)<9/5$, induction gives

```math
p_{j+1}<\frac65p_j+\frac95j+63,\qquad
p_q<360((6/5)^q-1)-9q.\tag{SRPF-R3.1}
```

The envelope increases with $q$. At $q=18$, using
$3\cdot6^{18}<80\cdot5^{18}$, it is less than $9078<9102$, a contradiction.
For the source's selected E64 head, $m\le68052$ gives
$x_0+1\le(3/2)^{64}(m+1)<2^{56}$. Its selected native backward tail has
$y>m$, length $5k$, $2\le k\le258$ even; its middle length is
$10456-64-5k\ge9102$. Thus the selected middle cannot be replaced by any
18-fragment word connecting those same ends. In particular four arbitrary
exchanges of its original two-piece middle fail. This consequence is
restricted to those ends, not arbitrary tails or every full cycle.

## Open boundary and source map

These are periodic-description exclusions, not an all-word normal form.
They neither bound every cycle's peak nor prove the row empty.

Source: [TOPAZ2/02 Entries 1, 6–7](../../../coordination/rounds/sr02/2026-10-31-sr02-TOPAZ2-02-work.md),
blob `a7b5e43f4b8027b44cd950b8b861cb1de642f6a9`.
Independent original reviews:
[selected middle](../../../coordination/rounds/sr02/2026-10-31-sr02-TOPAZ2-02-files/fragment-review.md),
[joint envelopes](../../../coordination/rounds/sr02/2026-10-31-sr02-TOPAZ2-02-files/joint-fragment-review.md),
[circular cut](../../../coordination/rounds/sr02/2026-10-31-sr02-TOPAZ2-02-files/circular-fragment-review.md).
The older 24/five and 30/six statements are absorbed at matching domains;
selected-end quantifiers remain separate. Exact arithmetic and destination
review are recorded in CPR1/06.
