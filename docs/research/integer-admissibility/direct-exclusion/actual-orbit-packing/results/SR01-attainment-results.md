# SR01 rational attainment and integer attachment

Date: 2026-10-28. Status: canonical, scoped theoretical results.
Namespaced labels: **SRAT-R1–R3**. These results separate rational return
from ordinary integer attachment; they do not exclude the target row.

## Common Result Context

Use chronological shortcut branches $T_0(x)=x/2$ and $T_1(x)=(3x+1)/2$.
A binary word $w$ has length $n$, weight $u>0$, and positive determinant
$D=2^n-3^u$. Its affine numerator is
$\rho(w)=\sum_{t:w_t=1}2^t3^{\sum_{v>t}w_v}$.
A rational cyclic profile means the exact branch recurrence with
$x_n=x_0=\rho(w)/D>0$; it is not assumed integral. All its phases are positive.
For a prefix of length $j$ and weight $s$, write $D_j=2^j-3^s$ and
$2^jx_j=3^sx_0+P_j$. Denominators below are positive reduced denominators.
No convergence basin or external period bound is used.

<a id="srat-r1"></a>
## SRAT-R1 — Denominator retained at determinant-two proper cuts

**Status: Proved.**

For any such profile, with $q=\operatorname{den}(x_0)$,

```math
q\mid D,\quad \gcd(q,6)=1,\quad
\operatorname{den}(x_j)=q,\quad
\operatorname{den}(x_j-x_0)=\frac{q}{\gcd(q,D_j)}.
\tag{SRAT-R1a}
```

For $h=uj-ns\ne0$,

```math
\gcd(D,D_j)\mid\gcd(2^{|h|}-1,3^{|h|}-1).
\tag{SRAT-R1b}
```

In particular, on $(n,u)=(10456,6597)$, at any of the ten cuts
$(j_i,s_i)=(485+1054i,306+665i)$, $0\le i\le9$,

```math
\operatorname{den}(x_{j_i}-x_0)=q,
\qquad x_{j_i}-x_0\in\mathbb Z
\iff x_0\in\mathbb Z
\iff \text{the whole profile is a native integer return}.
\tag{SRAT-R1c}
```

**Proof.** The fixed-point expression gives $q\mid D$. Since $u>0$,
$D$ is odd and prime to three. The recurrence preserves every prime-power
factor of $q$ in a reduced numerator; cyclic closure removes any possible
powers of two from phase denominators. Thus every phase has denominator $q$.
Writing $x_0=A/q$, with $(A,q)=1$, gives
$2^jq(x_j-x_0)=qP_j-D_jA$. Cancellation at primes dividing $q$ is exactly
$\gcd(q,D_j)$, and the difference already belongs to $q^{-1}\mathbb Z$.
This proves (a), including zero displacement.

Modulo $g=\gcd(D,D_j)$, both 2 and 3 are units and
$2^n=3^u$, $2^j=3^s$. Raising these identities respectively to $s,u$
and to $j,n$ yields $2^{uj-ns}=3^{uj-ns}=1$ modulo $g$.
Invert for negative $h$ to obtain (b). At the stated cuts, $h=9-2i$;
for $|h|=1,3,5,7,9$ the pairs
$(2^{|h|}-1,3^{|h|}-1)$ are
$(1,2),(7,26),(31,242),(127,2186),(511,19682)$, each coprime.
Thus (c)'s first equality and integer equivalence follow.
If an integral starting value first takes the wrong branch, its next
value has an odd numerator over 2. Each subsequent branch doubles that
uncancellable denominator, so an integer final return is impossible.
Hence an integral fixed point follows its native word. Conversely a native
integer return has integral phases. This proves the last equivalence.

**Discussion.** These are the complete proper-first-hit count pairs from
[SRNP-R1](SR01-native-placement-results.md). The arithmetic identity holds
at any cut with those counts. It does not apply to the full-period cut,
whose displacement is always zero. At a general cut cancellation can occur.
Writing $\rho_j=Dx_j$ for the rotated full-row numerator, this is exactly
$D\mid(\rho_j-\rho_0)\iff D\mid\rho_0$ at these ten cuts, since
$2^j(\rho_j-\rho_0)=-D_j\rho_0+DP_j$ and $2,D_j$ are units modulo $D$.
It is an equivalent zero condition, not an independent obstruction.

<a id="srat-r2"></a>
## SRAT-R2 — Known-denominator displacement decoder

**Status: Proved.**

Suppose $x,y\in q^{-1}\mathbb Z$ share a known odd denominator $q$,
$0<y-x\le W$, and their $h$-bit native branch words are known.
Let $r_x,r_y$ be the corresponding inverse residues modulo $2^h$,
computed as $-3^{-a}\rho$ from each prefix's weight $a$ and numerator.
Then

```math
qW<2^h\quad\Longrightarrow\quad
q(y-x)=[q(r_y-r_x)]_{2^h}\in\{1,\ldots,2^h-1\}.
\tag{SRAT-R2}
```

Here congruences for rationals with odd denominator use its inverse modulo
$2^h$. The conclusion recovers the displacement, not either endpoint.

**Proof.** Native inverse cylinders give $x\equiv r_x$ and
$y\equiv r_y$ modulo $2^h$ in $\mathbb Z_2$. Multiplication by known $q$
turns the positive displacement into an integer at most $qW<2^h$.
Its residue therefore determines it uniquely in that interval.
The weaker condition $W<2^h$ alone does not suffice when $q>1$.

<a id="srat-r3"></a>
## SRAT-R3 — Rational controls for absent and abundant zero seams

**Status: Proved.** **Bound Result.**

For the fixed target row define
$\eta=2^{10456}/3^{6597}-1$ and $d_j=665j-1054a_j$, where $a_j$
counts prefix ones. There are positive rational profiles with true displayed
minimum $X$, full-period first coefficient contraction, and respectively

```math
\begin{array}{c|c|c}
 w & \text{minimum interval} & \text{proper zero seams}\hline
 (1110)^{1369}(10)^{2490} & 605<X<68052 & \varnothing\\
 (1^{665}0^{389})^9 1^{612}0^{358} & 748.125<X<10000 &
 (j,a_j)=(1054k,665k),\ 1\le k\le9
\end{array}
\tag{SRAT-R3}
```

Neither profile is integral. Both have exact length/weight $(10456,6597)$;
there is no averaging of different words.

**Proof.** The exact integer inequalities
$1000\,2^{10456}>1001\,3^{6597}$,
$665\,2^{10456}<667\,3^{6597}$, and
$2^{10456}<\tfrac43 3^{6597}$ give
$1/1000<\eta<2/665$ and $1+\eta<4/3$.
Also $2^{1054}<3^{665}$ and
$3^{5985}<2\cdot2^{9486}$. These are finite integer power comparisons,
not floating-point estimates or numerical trajectory premises.

For the first word, the block maps are
$A(x)=(27x+19)/16$, $B(x)=(3x+1)/4$.
Solving $B^{2490}A^{1369}(X)=X$ gives

```math
X=1+\frac{30}{11\eta}
 \left[1-(1+\eta)(3/4)^{2490}\right].
\tag{SRAT-R3a}
```

The bracket exceeds $3/4$: use
$(1+\eta)(3/4)^{2490}<(4/3)(3/4)^6<1/4$.
It is less than 1. Thus
$1+45\cdot665/44<X<1+30000/11$, within the stated interval.
Every $A$ block strictly raises positive states, including its three odd
intermediates. The $B$ blocks strictly decrease values above 1 back to $X$;
their odd intermediates lie above their entrances. Hence $X$ is the unique
minimum. Prefix coefficients in the $A$ region exceed 1. The penultimate
$B$ endpoint has coefficient $4/[3(1+\eta)]>1$, and earlier ones are larger;
odd intermediates increase it. Only the final coefficient contracts.
Each $A$ block changes $d$ by $-502$ and each $B$ block by $276$.
Their endpoints are $-502j$ and $-687238+276k$, respectively: all proper
ones are negative, and the final value is 2. Intermediate odd steps decrease
$d$ further; no proper zero occurs.
For any integer $x$ realizing six initial $A$ blocks,
$11A^6(x)+19=27^6(11x+19)/2^{24}$ implies
$2^{24}\mid11x+19$. But for $0<x\le960407$,
$0<11x+19\le10564496<2^{24}$. This excludes integral attachment.

For the second word put $a_0=3^{665}/2^{1054}>1$ and
$c_0=1-(2/3)^{665}>1/2$. Its normalized full numerator is

```math
\frac{\rho(w)}{3^{6597}}
 =c_0\sum_{j=0}^{8}a_0^{-j}
  +a_0^{-9}\left[1-(2/3)^{612}\right].
\tag{SRAT-R3b}
```

As $a_0^9<2$, this lies between $9/4$ and 10. Divide by $\eta$
to obtain the displayed interval. The first nine grouped blocks expand
and raise their entrances; within each block odd steps raise the state and
subsequent halvings descend only to a larger endpoint. The final grouped
block descends back to $X$, so $X$ is again the unique minimum.
Inside each grouped block $d$ is negative relative to its entrance;
the first nine endpoints have $d=0$ and the last has $d=2$.
The penultimate step of the last block has $d=-663$, so only the final
step contracts. This also follows directly from each coefficient, since
the only positive determinant level is the final 2.
Finally fourteen initial odd branches require
$x\equiv-1\pmod{2^{14}}$: iteration gives
$T_1^{14}(x)+1=3^{14}(x+1)/2^{14}$.
No positive integer below 10000 has this residue.

## Open boundary and source map

The controls show what rational height and exact return fail to force. They
supply no integer cycle, and no claim that every integer survivor repeats a
block or has a zero seam. Fine decimal bounds and denominator fingerprints
are not promoted.

- [TOPAZ1/11, T11.1–T11.4](../../../coordination/rounds/sr01/2026-10-27-sr01-TOPAZ1-11-work.md),
  with [review closure](../../../coordination/rounds/sr01/2026-10-27-sr01-TOPAZ1-11-files/review-closure.md): SRAT-R1.
- [TOPAZ1/11 final handoff](../../../coordination/rounds/sr01/2026-10-27-sr01-TOPAZ1-11-files/final-handoff.md),
  [ONYX1/10 copy correction](../../../coordination/rounds/sr01/2026-10-27-sr01-ONYX1-10-files/final-destination-review.md): SRAT-R2.
- [AGATE1/08](../../../coordination/rounds/sr01/2026-10-27-sr01-AGATE1-08-work.md)
  and [seam addendum](../../../coordination/rounds/sr01/2026-10-27-sr01-AGATE1-08-files/seam-packing-addendum.md): SRAT-R3.
- [QUARTZ1/07 final review](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-07-rev.md): accepted E.1/E.2 scopes.
