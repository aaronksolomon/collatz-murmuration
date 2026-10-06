# OTTER12 — repairing the local attachment in an auxiliary difference control

## Result and declared scope

The first-forcing identity


```math

B_*=\max(b,c)+E+v_2(\Delta X)

```


is a valid actual-pair condition. It rejects the immediate
$(B,A)=(1,-1)$ pre-root loop in the earlier auxiliary control.
It does not, by itself, exclude an auxiliary closed difference walk.

For every $1\le r\le42$, the construction below supplies:

- a pair of actual positive odd, 3-unit reset starts in one broad
  literal height interval, with difference $2^{r+2}$, exact common
  exponent-one renewal length $r$, and primitive difference one;
- actual unequal incoming exponents and odd 3-unit predecessors
  realizing the required first forcing;
- actual local dyadic atoms through that entry, the following
  $r+1$ zero-forcing steps, and one following nonzero forcing;
- an auxiliary positive odd signed-Mersenne difference walk
  containing that genuine finite pair germ, with the exact FR
  length $u$, total exponent $n$, and support $u-r-1$.

The auxiliary continuation outside the displayed finite germ is not
asserted to come from original states or one height field. No
simultaneous realization for all offsets, no weighted OAK packet,
no surviving S129 head, no fixed canonical phase assignment, and
no original integer Collatz cycle are constructed.

In particular, the broad interval used here must not be identified
with an individual phase's exact common-root corridor or with the
winning mechanical bit of OAK's packet.

Root supplied the initial repair idea. The explicit actual pair,
finite germ, free ascent, and padding were derived and checked in
the OTTER12 internal collaboration. The proof is analytic; there
were no scans, numerical executions, remote writes, or new identities.

**Independent review:** the identity_check helper read and accepted
the complete saved LR1–LR7 proof, including the reset-label repair,
the actual terminal nonzero forcing, the size estimates, and the
exact row padding. Its requested broad-window wording clarification
is incorporated in LR4.

## LR1. Every positive odd primitive value has a free path from one

For an odd integer $C>1$, define


```math

P(C)=
\begin{cases}
(2C+1)/3,&C\equiv1\pmod3,\\
(2C-1)/3,&C\equiv2\pmod3,\\
(2C-3)/3,&C\equiv0\pmod3.
\end{cases}
\tag{LR1}

```


In each case $P(C)$ is a smaller positive odd integer. Moreover


```math

2C=3P(C)+A,\qquad
A=-1,\ +1,\ \text{or }+3

```


in the respective cases. These are allowed signed-Mersenne forcings,
with $B=1$. Repeated application of $P$ reaches one; reversing
the list gives an allowed nonzero-forcing path from one to any
prescribed positive odd target.

The contraction


```math

P(C)-1\le\frac23(C-1)
\tag{LR2}

```


also bounds this path. If $C<2^L$, at most $2L$ reverse steps
suffice, because $(2/3)^2<1/2$.

Together with the earlier constructive descent from every odd
primitive value to one, this shows that the directed graph of
allowed free primitive steps connects every positive odd value to
every other one. This statement concerns that auxiliary graph,
not the original Collatz map.

## LR2. A first forcing satisfying exact incoming attachment

Fix $1\le r\le42$. Let $B_*$ be the least odd integer at least
$r+5$. Thus


```math

r+5\le B_*\le r+6.

```


Put


```math

b=B_*-r-3,\qquad c=b+1,\qquad
C_*=\frac{2^{B_*}+1}{3}.
\tag{LR3}

```


Here $b\in\{2,3\}$, $c\in\{3,4\}$, and $C_*$ is positive
and odd. Both incoming exponents are at least two, retaining the
reset-start predicate at both marked states. The primitive entry
equation is


```math

2^{B_*}\cdot1=3C_*-1.
\tag{LR4}

```


We now realize this equation by actual local original states.

Let


```math

M=2^{r+2},\qquad
X=2^{r+1}t-1,\qquad Y=X+M,
\tag{LR5}

```


where $t$ will be an appropriate positive odd integer. Both
states have


```math

v_2(X+1)=v_2(Y+1)=r+1,

```


so each has exactly $r$ consecutive exponent-one steps. Also
$v_2(Y-X)=r+2$.

Require


```math

X\equiv M\pmod3.
\tag{LR6}

```


Since $M$ is a 3-unit, this makes $X,Y$ opposite nonzero
residues modulo three. Because $b$ has the same parity as $r$,


```math

U=\frac{2^bX-1}{3},\qquad
V=\frac{2^cY-1}{3}
\tag{LR7}

```


are actual positive odd integers, with exact outgoing exponents
$b,c$, respectively. Since both are at least two and $X,Y$
start exponent-one runs, the two marked states are actual resets.
Direct subtraction gives


```math

V-2U=\frac{2^{b+r+3}+1}{3}=C_*.
\tag{LR8}

```


The condition $3\nmid U,V$ can also be imposed. Once the required
class of $t\bmod3$ is fixed, its three lifts modulo nine cycle
through all values of $U\bmod3$. The relation $V=2U+C_*$
forbids at most two of those values: $U=0$ and $V=0$.
At least one lift is allowed.

### Actual dyadic atoms

Give the current pair $X,Y$ the common atom $J=2^{-h}$. Give
their predecessors the atoms


```math

\kappa_U=J2^{1-b}=2K,\qquad
\kappa_V=J2^{1-c}=K,\qquad K=J2^{-b}.

```


These obey the actual atom transport
$\kappa_{\rm next}=\kappa_{\rm current}2^{e-1}$.
The incoming normalized difference is


```math

\kappa_VV-\kappa_UU=K C_*,

```


whose primitive odd part is $C_*$. Its forcing is $A_*=-1$.
At the current pair, the normalized difference is $J2^{r+2}$,
whose primitive odd part is one. Therefore the DG exponent is


```math

1+(\log_2J+r+2)-\log_2K
=b+r+3=B_*.

```


In particular,


```math

B_*=c+v_2(Y-X)=c+r+2,

```


exactly the attachment identity with $p=0,E=0$. The unequal
actual exponents witness the first backward mismatch; they are
not inferred from a free forcing label.

## LR3. A controlled exit and a longer genuine finite germ

Set $a=3^{r+1}$, and additionally require


```math

at\equiv13\pmod{16}.
\tag{LR9}

```


This is compatible with the chosen class modulo nine by the
Chinese remainder theorem. In particular $t$ is odd.

After the $r$ exponent-one steps, the two states are


```math

X_r=2\cdot3^r t-1,\qquad
Y_r=2\cdot3^r(t+2)-1.

```


Their next exponents are exactly three and two. Indeed,
$3X_r+1=2(at-1)$, and (LR9) gives $v_2(at-1)=2$;
adding $2a$ reduces that valuation to one for the $Y$ state.
The next physical states are therefore


```math

P=\frac{at-1}{4},\qquad
Q=\frac{a(t+2)-1}{2}=2P+a.
\tag{LR10}

```


At the preceding $r$ common one-steps the two atoms are both
$J$. Their forcing is zero. At the common exit source the
atoms are still equal, so that forcing is also zero. Thus the
primitive values from the marked pair are exactly


```math

1,3,\ldots,3^{r+1}=a.
\tag{LR11}

```


After the exit the atoms are $4J,2J$, giving normalized
difference $2Ja$, primitive value $a$, and next forcing
$A=-1$.

Condition (LR9) also gives $P\equiv3\bmod4$, so its next
exponent is one. If $r$ is odd, $a\equiv1\bmod4$ and
$Q\equiv3\bmod4$, so its next exponent is one. If $r$ is
even, $a\equiv3\bmod8$ and $Q\equiv1\bmod8$, so its next
exponent is exactly two. Hence the following actual primitive
step is


```math

2^{B_{\rm exit}}C_{\rm end}=3^{r+2}-1,
\quad
B_{\rm exit}=v_2(3^{r+2}-1),\quad
C_{\rm end}=\frac{3^{r+2}-1}{2^{B_{\rm exit}}}.
\tag{LR12}

```


It is positive, odd, and has the declared forcing $-1$.
All displayed physical successors are 3-units, as follows directly
from their genuine odd Collatz equations.

The resulting genuine finite primitive germ is


```math

C_*
\xrightarrow{(B_*,-1)}
1
\xrightarrow{\ r+1\text{ zero-forcing steps}\ }
3^{r+1}
\xrightarrow{(B_{\rm exit},-1)}
C_{\rm end}.
\tag{LR13}

```


## LR4. Broad height windows and the retained state floor

The congruences on $t$ amount to one permitted class modulo
$144=16\cdot9$. Thus the admitted $X$'s form a progression of
spacing


```math

144\cdot2^{r+1}=9\cdot2^{r+5}.

```


Given a retained scalar root $x\ge2^{71}$ and $0\le h\le9$,
choose $X$ in the interval


```math

\frac{15}{8}2^h x\le X<2^{h+1}x-M.
\tag{LR14}

```


Such a progression member exists: the full upper-eighth interval
has length $2^{h-3}x\ge2^{68}$, while the progression spacing
plus $M$ is


```math

73\cdot2^{r+2}\le73\cdot2^{44}<2^{51}.

```


Both $X,Y$ therefore have the same literal height $h$ relative
to $x$, in the broad literal height layer
$[2^h x,2^{h+1}x)$. No exact packet corridor is asserted.

The displayed finite germ stays above $x$. The smaller incoming
state obeys


```math

U\ge(2X-1)/3>x

```


at the retained floor. The one-run states increase. At the
subsequent exit,


```math

P=\frac{3^{r+1}}{2^{r+3}}(X+1)-\frac14
>\frac9{16}X
\ge\frac{135}{128}2^h x>x.

```


Also $Q>P$. The following $P$ step increases its state; the
following $Q$ step either increases it or is larger than
$(3/4)Q>(3/2)P>x$. The other incoming state satisfies
$V=2U+C_*>U$.

This proves genuine local odd-state and atom attachment together
with the common state floor and a broad height layer.
It does not assign the exact angular phases, the canonical
mechanical bit, the surviving head, or all common-root labelled
corridors. Those requirements are deliberately not claimed by
this local construction.

## LR5. Free closure around the actual finite germ

Close the germ as follows:

1. From $C_{\rm end}$, use the constructive free descent from
   the earlier control receipt to reach one.
2. Use LR1 in reverse to obtain a free path from one to $C_*$.
3. Return through the genuine marked entry (LR4).

All added steps have nonzero signed-Mersenne forcing and positive
odd primitive states. Only the $r+1$ steps in (LR11) have zero
forcing.

The finite germ, including its attached atoms, remains unchanged.
Atoms are not supplied for the added free paths. Thus this
closure does not silently claim an original common height field.

### Analytic size bounds

Since $C_{\rm end}<3^{r+2}$, the previous descent contraction
$C'-1<(3/4)(C-1)$ gives at most $4(r+2)$ descent steps,
each with $B\le2r+6$.

Since $C_*<2^{r+6}$, LR2 gives at most $2(r+6)$ ascent
steps, all with $B=1$. The entry has $B_*\le r+6$, and
the real exit step has $B_{\rm exit}\le2r+4$.

Thus the base closed walk has length $L$ and exponent sum
$E_{\rm base}$ bounded by


```math

L\le r+3+4(r+2)+2(r+6)=7r+23\le317,

```



```math

E_{\rm base}
\le4(r+2)(2r+6)+5r+22\le16072.
\tag{LR15}

```


No specific descent or ascent word is enumerated.

## LR6. Exact row padding and support

For the exact FR row, insert at a free occurrence of state one


```math

\ell_1=u-z+E_{\rm base}-2L

```


copies of $(B,A)=(1,-1)$, and


```math

\ell_2=z-E_{\rm base}+L

```


copies of $(B,A)=(2,1)$.

Both counts are positive by (LR15):
$\ell_1\ge u-z-634>0$ and
$\ell_2\ge z-16072>0$. Place them between the free descent
and free ascent, so the genuine marked entry remains immediately
before the marked pair.

Then


```math

L+\ell_1+\ell_2=u,\qquad
E_{\rm base}+\ell_1+2\ell_2=u+z=n.
\tag{LR16}

```


The support is exactly $u-r-1$, exceeding MAPLE FS4's floor
for this one auxiliary difference system.

If desired, a valuation lift can be assigned along this one
walk by $v_{i+1}=v_i+B_i-1$, anchored at the genuine
marked pair. The exact row total gives $v_u-v_0=z$, the
correct one-system winding. This still does not supply the
original pair of dyadic atoms outside the finite germ, much
less one common field realizing all offsets.

The marked value $C_0=1$ satisfies the small-pair scalar
bound on the licensed root floor. The CT1 label is the
allowed hard branch $p=0,G=1$; no control for prescribed
larger shifted-lattice factor $G$ is claimed.

## LR7. Meaning of the repair

The failed earlier pre-root loop and this repaired entry have
different scopes. The former fails a concrete local integer
attachment. The latter realizes that attachment by actual
odd states and predecessors and includes the actual zero
block and one actual exit forcing before free closure.

Therefore the entry identity removes invalid local summaries,
but it does not remove the freedom to close an auxiliary
walk once the original common height field is discarded.
It is automatically respected by the actual finite incoming
and renewal germ constructed here.

This is a constructive boundary for the present single-pair
model. It is not a no-go theorem for every intermediate
representation. In particular it supplies neither the
whole weighted OAK family nor its common-root head
eligibility, and does not realize all pair systems from
one original state assignment.

The retained research discriminator is the simultaneous
common-field requirement across that compelled weighted
family. The local theorem remains a valid partial even
though this one locally attached auxiliary control survives.
