# Explicit all-time return families and their height price

Date: 2026-11-12. **Document status: adopted after independent destination review.**
This file follows the [results standard](../../../../results-file-standard.md).
Canonical identifiers: **SRRF-R1–R4**. [JASPER2/10](../../../coordination/rounds/sr02/2026-11-12-sr02-JASPER2-10-rev.md)
independently accepts the elementary statements and the deduction of R3.3 from
SRRP-R2.2. [ONYX2/06](../../../coordination/rounds/sr02/2026-11-12-sr02-ONYX2-06-rev.md)
independently accepts that exact dependency. The [adoption record](../../../coordination/rounds/sr02/2026-11-12-sr02-CPR1-08-int.md)
records the completed dependency check; the reviewed mathematical body is unchanged.

## Common Result Context

Use the shortcut map $T(v)=v/2$ for even $v$, $(3v+1)/2$ for odd $v$.
Every start $x>2$ is an ordinary positive integer. Define

```math
E_*(x)=\min_{j\ge1}|T^j(x)-x|,\quad
k_*(x)=\min\{j\ge1:|T^j(x)-x|=E_*(x)\},\quad h(x)=\log_2x,
\tag{SRRF.C1}
```

```math
\operatorname{Prec}(x;E)=\log_2(x/E),\qquad
\operatorname{Qual}(x;E)=\frac{\log_2(x/E)}{\log_2x}\quad(E>0),
\tag{SRRF.C2}
```

with both functions $+\infty$ at $E=0$. These are the source statistics
$P,Q$, and $Q_*$ when $E=E_*$. The definitions allow exact returns.
As in [SRRP common context](SR02-return-precision-results.md#common-result-context),
the minimum and its earliest time exist without a convergence assumption.
Write $\lambda_3=\log_2 3$. No verified basin or external cycle floor is used.

## SRRF-R1 — Complete one-rise, power-terminal class

**Status: Proved.** **Bound Result.** The complete class of starts $x>2$
whose maximal initial odd run has length $u\ge1$ and ends at a power
$2^s$, $s\ge1$, is exactly

```math
x=\frac{2^u(2^s+1)}{3^u}-1,
\qquad s=(2v+1)3^{u-1},\quad v\in\mathbb Z_{\ge0},\quad x>2.
\tag{SRRF-R1.1}
```

For $m=\lfloor\log_2x\rfloor$,

```math
E_*(x)=\min\{x-2^m,2^{m+1}-x\}>0.
\tag{SRRF-R1.2}
```

The earliest minimizing time is $u+s-m-1$ if the upper power wins, including
a tie; otherwise it is $u+s-m$. The only odd tie is $x=3$.
The peak is $2^s$, at time $u$; time $u+s$ reaches $1$ and the future is
the $1,2$ loop. For every member except $x=3,5$,

```math
0<\operatorname{Qual}(x;E_*)
<\frac{\log_2h(x)+3+\lambda_3}{h(x)}\longrightarrow0
\quad\text{uniformly as }x\to\infty\text{ in the class}.
\tag{SRRF-R1.3}
```

**Proof.** Odd iteration gives $T^j(x)=3^j2^{u-j}q-1$ with
$q=(2^s+1)/3^u$. The congruence $2^s\equiv-1\pmod{3^u}$ holds exactly
when $s$ is an odd multiple of $3^{u-1}$. Indeed $2$ has order
$2\cdot3^{u-1}$ modulo $3^u$: cubing $4=1+3$ proves
$v_3(4^{3^j}-1)=j+1$, and the only square roots of $1$ modulo $3^u$
are $\pm1$. The halfway power is $-1$. The quotient $q$ is odd, so all
the first $u$ sources are actually odd and the endpoint is even.

The odd run strictly increases; its first displacement is $(x+1)/2>x/2$.
The subsequent halving path contains both neighboring powers $2^m,2^{m+1}$,
one closer than $x/2$. All other powers and the later $1,2$ loop are farther.
The midpoint is $3\cdot2^{m-1}$, odd only at $x=3$. This proves the
all-time minimum and timing before applying any precision estimate.

For either neighboring power $2^j$, $j\le s$, and

```math
3^u(x-2^j)=2^j(2^{u+s-j}-3^u)-(3^u-2^u),
\qquad E_*(x)>x/(2\cdot3^u)-1.
\tag{SRRF-R1.4}
```

The parenthesized integer is nonzero. Since $2^j>x/2$, the triangle
inequality proves the bound. For $x\ge4\cdot3^u$ it gives
$\operatorname{Qual}(x;E_*)<(2+u\lambda_3)/h(x)$.
The threshold holds except at $3,5$: for $u=1,2$ the next starts are
$21,227$; for $u=3$ the least start is $151>108$.
For consecutive least parameters $s=3^{u-1}$, the ratio of $(x+1)$ values
is $(2/3)(2^{2s}-2^s+1)>3$, so the threshold propagates; increasing $s$
only increases $x$.
Also $h(x)>s-u(\lambda_3-1)-1>s/2$ for $u\ge3$, since
$s\ge3^{u-1}\ge2(u+1)$. It follows that
$u\le1+\log_3(2h(x))$, also directly valid for $u=1,2$ and $x>2$.
Substitution gives (R1.3). $\square$

**Scope.** This is elementary and uniform as run lengths, starts and
minimizing words vary. The forced exponential terminal exponent is specific
to an exact power-of-two terminal; it is not a general integer height bound.

## SRRF-R2 — Changing-word all-time relative closeness

**Status: Proved.** **Bound Result.** Choose infinitely many integer pairs
$(a,r)$ with $r\to\infty$, $r\ge5$, and
$|a-r\lambda_3|<1/r$, as supplied by continued-fraction convergents.
Put

```math
K=3^{r-1},\quad x=\frac{2^r(2^K+1)}{3^r}-1,\quad
y=2^{K+r-a}.
\tag{SRRF-R2.1}
```

These are native members of R1, and

```math
E_*(x)=|y-x|>0,\quad k_*(x)=a,\quad
E_*(x)/x=O(1/r)\longrightarrow0,\quad
\operatorname{Prec}(x;E_*)\longrightarrow\infty,
\quad\operatorname{Qual}(x;E_*)\longrightarrow0.
\tag{SRRF-R2.2}
```

Their scales obey

```math
h(x)=3^{r-1}-r\log_2(3/2)+o(1),\quad
a=r\lambda_3+O(1/r),\quad
\max_jT^j(x)/x\sim(3/2)^r.
\tag{SRRF-R2.3}
```

**Proof.** R1 ensures native integrality and the entire future. Here
$r<a<2r$ and $K\ge4r$, so $y$ and its neighbors occur in the halving tail.
The exact ratio is

```math
\frac{x}{y}=2^{a-r\lambda_3}(1+2^{-K})-2^{a-r-K}.
\tag{SRRF-R2.4}
```

The leading factor lies between $6/7$ and $7/6$ because $(7/6)^5>2$;
the subtractive term is below $2^{-3r}$ and the other correction is
exponentially small. Thus $4/5<x/y<5/4$, inside the midpoint interval
$(3/4,3/2)$ selecting $y$ as the unique nearest power. Odd-run errors exceed
$x/2$, while this error is below $x/4$. Parity makes it nonzero.
The ratio formula gives $E_*/x=O(1/r)$ and hence unbounded bit precision.
Taking logs in R2.1 gives the height expansion. R1.3 then proves the zero
normalized-quality limit with no external logarithmic-form input. $\square$

**Scope.** This disproves a uniform positive constant relative gap, but does
not disprove a universal zero normalized-quality limit. The whole future is
known, rather than censored. In the entire one-odd-run/power-terminal grammar,
$3^r\mid2^K+1$ forces $K\ge3^{r-1}$; the large launch height is therefore
not merely an unnecessarily large choice of lift within that grammar.

## SRRF-R3 — A general terminal with a supplied bounded future

**Status: Proved; the quality rate uses SRRP-R2.** **Bound Result.**
Fix a finite nonempty set $\mathscr C$ of positive odd integers prime to
three. For each $t\in\mathscr C$, supply a proved bound
$\sup_{j\ge0}T^j(t)\le M_t$, and put $M_0=\max_tM_t$.
A finite trace to a repeated state is one possible certificate, not a
hypothesis of universal convergence. For parameters

```math
a\ge0,\ b\ge1,\ c\ge1,\ t\in\mathscr C,\quad
3^b\mid t2^c+1,\quad q=(t2^c+1)/3^b,\quad
v=2^bq-1>1,\quad x=2^av>2M_0,
\tag{SRRF-R3.1}
```

the native core is exactly $0^a1^b0^c$, ending at $t$. Conversely every native
core of this maximal-run form satisfies the divisibility and parametrization;
restricting to $x>2M_0$ gives the guarded class here. Its entire
future closest point is the least-error, earliest-time member of at most
five candidate pairs:

1. $(x/2,1)$ if $a\ge1$;
2. the at most two values bracketing $x$ in the increasing list
   $R_j=3^j2^{b-j}q-1$, $0\le j\le b$, with time $a+j$;
3. the at most two values bracketing $x$ in the list $t2^j$, $0\le j\le c$,
   with time $a+b+c-j$.

For each finite list use its nearest endpoint if $x$ lies outside the range;
exclude $R_0$ when $a=0$, since that is time zero. Then

```math
0<E_*(x)\le x/2,\qquad
k_*(x)<\lambda_3 b+2\le\lambda_3\log_2(x+1)+2.
\tag{SRRF-R3.2}
```

Uniformly as $x\to\infty$ in this guarded class, for every fixed
$\nu=4.1163051+\sigma$, $\sigma>0$,

```math
\operatorname{Qual}(x;E_*)
\le\frac{\nu\log_2\lfloor2\log_2x\rfloor+2}{\log_2x}
\longrightarrow0\qquad\text{eventually}.
\tag{SRRF-R3.3}
```

**Proof.** The integer $q$ is odd. The first $a$ halvings reach odd $v$;
the displayed $R_j$ are odd for $j<b$ and $R_b=t2^c$ is even; the next
$c$ steps reach odd $t$. This also proves the converse by reversing the
identities. The first halving, when present, gives error $x/2$. When $a=0$,
the final halving run starts above $x$ and ends below $x/2$, so it contains
a value in $[x/2,x]$. Every later state is at most $M_0<x/2$ and therefore
farther. Monotonicity on each of the three runs proves the finite candidate
rule. An exact return would trap the orbit in a cycle containing $x$, in
conflict with the supplied terminal-future bound, so $E_*>0$.

The minimizing value $y_*$ is at least $x/2$. If it is a rising value $R_j$,
$R_j+1=(3/2)^j(v+1)>2^{a-1}v$ gives
$a<(\lambda_3-1)j+2$, hence $a+j<\lambda_3b+2$.
If it is on the final descent, then
$2^{c-j}=R_b/y_*<(3/2)^b(v+1)/(2^{a-1}v)$ gives the same time bound.
The first-halving case is immediate. Finally $2^b\le v+1\le x+1$.
Thus the genuine all-time minimizer eventually lies in
$\{1,\ldots,\lfloor2\log_2x\rfloor\}$. Apply
[SRRP-R2](SR02-return-precision-results.md#srrp-r2--universal-short-horizon-precision),
since $2<\ln3/\ln(3/2)$. The equality of finite and all-time minima was
proved first; no inequality between them is reversed. $\square$

**Scope.** The bounded-future certificates and $x>2M_0$ guard are essential.
This retains ONYX's complete native class and time statement while using
TOPAZ's stronger reviewed polynomial-gap rate in the final transfer.
That rate replacement is independently accepted with its adopted SRRP-R2
dependency. The total core length
$a+b+c$ can greatly exceed the closest time. The power-terminal height
lower bound from R1 does not transfer: $t=5,b=3,c=4$ gives $v=23$ with
$c<3^{b-1}$. No general upper bound on future peaks is assumed.

## SRRF-R4 — First descent can precede the all-time closest point

**Status: Proved.** **Bound Result.** For integers $r\ge2$ and positive multiples
$k$ of $2\cdot3^{r-1}$, put $t=(2^k-1)/3^r$ and $x=1+4^rt$.
Then $x\ge113$, the native path begins $(10)^r$, reaches $2^k$,
and halves into the $1,2$ loop. Its first descent and closest return are

```math
\tau(x)=2,\quad k_*(x)=3,\quad
E_{\tau(x)}(x)=\frac{x-1}{4},\quad E_*(x)=\frac{x+7}{8},\quad
\operatorname{Qual}(x;E_*)=\frac{\log_2(8x/(x+7))}{\log_2x}\to0.
\tag{SRRF-R4.1}
```

**Proof.** Cubing $4=1+3$ proves the required ternary divisibility, and
$t$ is positive odd. Since $k\ge6$ and $r\ge2$,
$x=1+(4/3)^r(2^k-1)\ge113$. At the paired boundaries and odd outputs,

```math
b_j=1+3^j4^{r-j}t=1+(3/4)^j(x-1),\qquad
o_j=2+\tfrac32(3/4)^j(x-1).
\tag{SRRF-R4.2}
```

For $j<r$, $b_j$ is odd and $o_j$ even, while $b_r=2^k$.
The first $b_1<x$ occurs at time two; $o_1=(9x+7)/8$ occurs at time three.
All later $b_j$ and powers are at most $b_1$, with error
at least $(x-1)/4>(x+7)/8$ for $x>9$.
The first output $o_0$ has error $(x+1)/2$; for $j\ge2$, outputs
are at most $o_2=(27x+37)/32<x$ and their error exceeds $(x+7)/8$
for $x>65$. This exhausts the future, proving the unique earliest minimum.
The formula then gives the limit. $\square$

**Scope.** Here $\tau(x)$ is the first time below $x$ and $E_{\tau(x)}$
is the minimum through that time. This infinite family separates the
first-descent and all-time observables. It is not a positive limiting-quality
adversary; its minimizing word is fixed. R2 supplies the distinct changing-word
relative-closeness example.

## Open boundary and source map

The explicit native families identify actual all-time minima, but none has
quality bounded away from zero as the start grows. Their failure does not
prove that all native paths fail. An attained high-quality endpoint suffices
to challenge a universal all-time bound; a proposed adversary need not certify
its whole future unless claiming an exact all-time minimum.

- R1: [ONYX2/04 O4.4–O4.9](../../../coordination/rounds/sr02/2026-11-01-sr02-ONYX2-04-work.md#entry-3--complete-one-rise-power-terminal-family-exact-closest-return-and-forced-height),
  with [TOPAZ noncoauthor review](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/late-peer-review.md).
- R2: [AGATE CNR5](../../../coordination/rounds/sr02/2026-11-01-sr02-AGATE2-04-files/changing-word-continuation.md),
  accepted in [TOPAZ Entry 9](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-work.md#entry-9--late-all-time-controls-and-the-surviving-rebound-route)
  and its [late scope review](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-03-files/final-scope-review.md#7-late-changed-source-receipt--entry-9).
- R3: [ONYX2/05 O5.6–O5.9](../../../coordination/rounds/sr02/2026-11-01-sr02-ONYX2-05-work.md#entry-2--releasing-the-power-terminal-while-keeping-one-actual-path),
  [JASPER noncoauthor acceptance](../../../coordination/rounds/sr02/2026-11-01-sr02-JASPER2-07-files/peer-review.md).
  Only the final rate is replaced by the separately reviewed Wu–Wang version.
- R4: [AGATE CNR4](../../../coordination/rounds/sr02/2026-11-01-sr02-AGATE2-04-work.md#4-cnr4--an-infinite-all-time-benchmark-with-a-later-closest-point),
  independently accepted in TOPAZ2/03 Entry 6 and ONYX2/04 Entry 5.
  No numerical panels, inverse-search output or author-only replay is imported.
