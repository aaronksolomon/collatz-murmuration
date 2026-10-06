# OTTER12 independent audit — an auxiliary signed-forcing walk and its attachment boundary

## Verdict and scope

Root's proposed construction is valid for the following primitive
equations and extracted scalar marks:


```math

2^{B_i}C_{i+1}=3C_i+A_i,\qquad
C_i\in\mathbb Z_{>0}\text{ odd},

```



```math

A_i\in\{0\}\cup\{\pm(2^k-1):k\ge1\},\quad
B_i\ge0,\quad B_i=0\Longleftrightarrow A_i=0,

```


with exact total length $u$, exponent sum $n$, primitive start
$C_0=1$, at least $r+1$ initial zero-forcing positions, an
immediately preceding nonzero forcing, and extensive nonzero support.

It does not supply the original dyadic atoms or integer endpoints.
In particular, its chosen immediately preceding self-loop violates
the exact local attachment identity DA13a in
[paired-forcing-attachment.md](paired-forcing-attachment.md). Therefore this
walk is a control for the listed primitive equations and marks, not
for that augmented actual-pair condition.

The construction was supplied by root and independently checked here.
The separate local attachment identity was derived in the paired
receipt and independently counterchecked by the identity_check helper.
No numerical execution, scan, remote write, or additional identity
claim was used.

## FC1. A finite descent from every odd primitive value

Fix $1\le r\le42$. Start at $C_0=1$ and take $r+1$ steps
$(B,A)=(0,0)$, arriving at


```math

C=3^{r+1}.

```


For any current odd $C>1$, let $N=3C+1$, a positive even integer.

If $N$ is a power of two, take


```math

A=1,\qquad B=\log_2N,\qquad C'=1.

```


Otherwise let $2^k$ be the largest power of two strictly below $N$.
Then


```math

2^k<N<2^{k+1},

```


and the remainder $R=N-2^k$ is positive and even. Put


```math

A=1-2^k,\qquad B=v_2(R),\qquad C'=R/2^B.
\tag{FC1}

```


This is an allowed negative Mersenne forcing, $B\ge1$, and $C'$
is positive and odd. Moreover $2^k>N/2$, so


```math

C'\le R/2<N/4=(3C+1)/4<C.
\tag{FC2}

```


Thus every descent step is nonzero forcing and strictly decreases the
positive odd state until it reaches one.

The stronger contraction


```math

C'-1<\frac34(C-1)
\tag{FC3}

```


holds also on a terminal power-of-two step. If the procedure had not
already terminated after $4(r+1)$ steps, it would give


```math

C'-1<
\left(\frac34\right)^{4(r+1)}(3^{r+1}-1)
<
\left(\frac{243}{256}\right)^{r+1}<1.

```


A nonnegative even integer below one is zero, so termination has
occurred. Consequently the descent length $m$ satisfies


```math

m\le4(r+1).
\tag{FC4}

```


At every step, $C\le3^{r+1}<2^{2r+2}$, and
$3C+1<4C<2^{2r+4}$. Hence the conservative bound
$B\le2r+4$ holds. These are analytic bounds; the particular descent
sequence is not enumerated.

## FC2. Exact fixed-row length and exponent sum

After the descent returns to one, append one fixed self-loop
$(B,A)=(1,-1)$ at one. Regard the marked root $C_0$ as the state
immediately after that loop and immediately before the $r+1$
zero-forcing steps.

Let $L$ and $E$ be the length and exponent sum of this base closed
walk, including the fixed loop. Then


```math

L=r+1+m+1\le5(r+1)+1\le216,

```



```math

E\le4(r+1)(2r+4)+1\le15137.
\tag{FC5}

```


At state one the two further self-loops


```math

(B,A)=(1,-1),\qquad (B,A)=(2,1)

```


are exact, since $2=3-1$ and $4=3+1$.

For the fixed FR row


```math

u=137528045312,\qquad z=80448749305,\qquad n=u+z,

```


insert respectively


```math

\ell_1=u-z+E-2L,\qquad
\ell_2=z-E+L
\tag{FC6}

```


copies of these loops. Both are positive integers: (FC5) gives


```math

\ell_1\ge u-z-432>0,\qquad
\ell_2\ge z-15137>0.

```


Their counts and exponent sums satisfy


```math

L+\ell_1+\ell_2=u,\qquad
E+\ell_1+2\ell_2=n.
\tag{FC7}

```


Insert them before the fixed final loop, preserving its position
immediately before the marked $C_0$.

The only zero-forcing positions are the $r+1$ displayed initial
ones. Thus the support count is exactly


```math

u-(r+1)\ge u-43=137528045269>113297487.
\tag{FC8}

```


This exceeds MAPLE FS4's support floor for the single difference
system represented by this auxiliary walk. There is no claim that
all offsets arise from one common original height field.

## FC3. What scalar marks the walk retains

The primitive start $C_0=1$ satisfies the coarse marked bound
$C_0<2^{55-r}$ for every $1\le r\le42$.

It also satisfies the exact scalar upper bound from the selected
OAK pair on the licensed basin floor. Indeed $x\ge2^{71}$ and
$r\le42$ give


```math

\frac{x}{375000\,2^{r+2}}
\ge\frac{2^{27}}{375000}>1.

```


This only checks the scalar inequality for a retained root value;
the walk does not construct that root or verify its determinant.

The immediately preceding nonzero forcing realizes the first-backward
forcing mark at distance one, corresponding to $p=0$ in the
extracted packet profile. No actual incoming exponent word is
constructed by this mark alone.

If CT1's shifted-lattice factor $G$ is included, the choice $C_0=1$
retains $3^pG\mid C_0$ only on the allowed $p=0,G=1$ branch.
It is not a control for every prescribed $G>1$, nor for an even
alphabet-gcd branch with compulsory positive triadic baseline.

The primitive values need not be distinct or have least period $u$;
that is permitted by the genuine DG representation of a difference
system. They are not asserted to be original Collatz states.

## FC4. The omitted local attachment can be tested exactly

For a genuine packet pair, let its first backward nonzero forcing
have unequal actual exponents $b,c$. Let $E_{\rm past}$ be the
total of the following $p$ shared actual exponents, and let
$\Delta X$ be the physical difference at the equal-height packet
pair. The original dyadic atoms force


```math

B_*=\max(b,c)+E_{\rm past}+v_2(\Delta X).
\tag{FC9}

```


The exact common renewal length gives
$v_2(\Delta X)\ge r+2$, and hence


```math

B_*\ge |b-c|+E_{\rm past}+r+3\ge p+r+4.
\tag{FC10}

```


The constructed pre-root step has $B_*=1$, so it fails this
necessary actual-pair condition for every $r\ge1$.

There is also a direct diagnostic without the full formula. At a
genuine unequal-atom pair with primitive value one and $A=-1$,
the two dyadic atoms would be $2K,K$, where $K$ is the smaller
atom. The normalized difference would be $K$. A
$(B,A)=(1,-1)$ step to primitive value one keeps the next normalized
difference equal to $K$.

If the successor atoms are equal, their common value must be at least
$2K$, because original exponents are at least one and each atom is
multiplied by $2^{e-1}$. Distinct odd integer successors would then
have normalized difference at least $2(2K)=4K$, a contradiction.

This does not refute the free primitive recurrence. It identifies
precisely the original atom/integer-attachment condition that recurrence
has omitted. The control must therefore be labeled accordingly; it
cannot be cited as realizing the final paired profile once (FC9) is
retained.

## FC5. Exact boundary and one focused continuation

The construction proves that positive odd primitive values, the
signed Mersenne alphabet, a small initial value, a bounded backward
forcing location, a long zero-forcing block, exact fixed-row totals,
and a large support count do not by themselves exclude an auxiliary
walk.

The next focused discriminator is already a provable finite
condition: retain (FC9), or at least (FC10), at the *same* first
forcing for the actual selected packet pair. This rejects the
displayed auxiliary attachment without reconstructing the full
original field. It does not reject all possible auxiliary walks
respecting that stronger local condition.

A further exclusion would still need to constrain the family of
these marked entries through one common height field, their actual
incoming assignments, and any claimed head/root eligibility. No
claim about realizability of that family or a universal no-go result
is made here.

This bounded analytic control audit is complete.

## Subsequent local repair

The original failed attachment above is preserved as written.
A subsequent construction in
otter12-local-attachment-control-repair.md replaces its invalid
pre-root loop by an actual odd-state reset-pair germ satisfying
(FC9), then uses free bridges outside that finite germ to close
the auxiliary walk with the exact fixed-row totals. That separate
construction received a full independent saved-text audit.

It does not repair the original loop or realize a common original
height field. It establishes the narrower boundary that the valid
finite local attachment still permits auxiliary exact-row closure
when the remaining common-field and weighted-family constraints
are omitted.
