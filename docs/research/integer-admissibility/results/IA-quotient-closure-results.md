# Integer admissibility — quotient complexity and exact closure

Date: 2026-10-09. Status: canonical, audited algebra and conditional integer-cycle
bounds. This file follows the [results standard](../../results-file-standard.md).
Codes IAQH-R1–R14 are globally scoped; auxiliary symbols are local to this family
and retain the CR12 source notation.

The independent reviews are [HERON12/15, completed A2](../coordination/rounds/cr12/2026-10-07-cr12-HERON12-15-rev.md)
and [ORCA12/19, A4](../coordination/rounds/cr12/2026-10-07-cr12-ORCA12-19-rev.md).
[CPR1/02](../coordination/rounds/cr12/2026-10-07-cr12-CPR1-02-int.md)
records integration, source corrections and the boundary of promotion.


CR13 additions R8–R14 were independently reviewed at their source scopes;
[integration receipt](../coordination/rounds/cr13/2026-10-09-cr13-CPR1-11-int.md)
records exact texts, editorial repairs and retained holds.

## Common Result Context

Fix positive integers $u,a,k$ with

~~~math
z=ak,\quad n=u+z,\quad 0<z<u,\quad D=2^n-3^u>0.
\tag{IAQH-C1}
~~~

At a canonical maximum-walk cut, a length-$u$ exponent word $e_t\ge1$ has
prefix sums $E_t=\sum_{i<t}e_i\le m_t:=\lfloor tn/u\rfloor$. Every cyclic
word admits such a cut, with ties permitted. Its ordinary height is
$L_t=m_t-E_t\ge0$, with $L_0=L_u=0$. Put

~~~math
q_t=\lfloor tk/u\rfloor,\quad c_t^{(q)}=q_{t+1}-q_t\in\{0,1\},
\qquad r_t=\lfloor tak/u\rfloor-aq_t\in\{0,\ldots,a-1\}.
\tag{IAQH-C2}
~~~

For a legal profile whose gaps $e_t-1$ are divisible by $a$, write
$b_t=(e_t-1)/a$. The quotient height $H$ and its legal domain are specified
in R1. Define its rooted numerator and positive rational root by

~~~math
\rho(H)=\sum_{t=0}^{u-1}2^{m_t-r_t-aH_t}3^{u-1-t},
\qquad X_0(H)=\rho(H)/D.
\tag{IAQH-C3}
~~~

The quotient-mechanical baseline is $H\equiv0$, with ordinary height $r$;
write $\rho_0:=\rho(H\equiv0)$. This differs from the **ordinary** mechanical
numerator $\rho_{\rm mech}=\sum_t2^{m_t}3^{u-1-t}$ used in
$M:=\rho_{\rm mech}/D$ below.

R1–R3 concern legal words and do not assume integer states or least period.
Whenever an **actual target** is required, it means a nontrivial positive odd
integer cycle with these exponents and least odd period $u$:

~~~math
2^{e_t}X_{t+1}=3X_t+1,\qquad X_t\in2\mathbb Z_{\ge0}+1,
\qquad X_t\ne X_{t'}\ (t\not\equiv t'\pmod u).
\tag{IAQH-C4}
~~~

For an actual target, $u<n<2u$ follows from the recurrence (CC-R7a).
The canonical root is not identified with the numerical minimum.
The extra basin hypothesis $X_t>K:=2^{71}$ appears explicitly in R5–R6.

## Imported foundations

- **Imported proved:** [CC-R5–R6](../../cycle-bounds/cycle-bounds-results.md#cc-r5--one-root-integer-cycle-criterion).
  $D\mid\rho(H)$ is equivalent to an integer cyclic profile with the prescribed
  itinerary; $D>0$ makes it positive. Least period remains a separate predicate.
- **Imported proved:** [CC-R11](../../cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound)
  gives $D>2^n/(1000n^{13.3})$ on C1.
- **Imported proved:** [TRA-S135–S137](../shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md).
  For every legal positive rational profile,

~~~math
0<X_t<2^{L_t+1}M,\qquad M<\frac{1000}{3}n^{14.3}.
\tag{IAQH-I1}
~~~

For an actual target, phases with $L_t\le h$ have distinct past factors of
length $s$ whenever $1\le s<u$ and $3^s\ge2^{h+1}M$.
At $h=L_{\max}$, the least such $s$ is $<u$ if $u\ge512$.
The separation argument is also reproduced in R4.

## IAQH-R1 — Exact legal quotient coordinates

**Status: Proved.** Canonically rooted legal profiles with gaps divisible by
$a$ are in bijection with

~~~math
\mathscr H_{u,k}=\{H\in\mathbb Z_{\ge0}^{u+1}:
H_0=H_u=0,\ H_{t+1}\le H_t+c_t^{(q)}\},
\qquad 0\le H_t\le q_t.
\tag{IAQH-R1.1}
~~~

The maps and exact-gcd qualification are

~~~math
H_t=q_t-\sum_{i<t}b_i,\qquad b_t=c_t^{(q)}+H_t-H_{t+1},
\qquad L_t=r_t+aH_t,\qquad e_t=1+ab_t;
\qquad \gcd_t(e_t-1)=a\iff\gcd_t b_t=1.
\tag{IAQH-R1.2}
~~~

**Proof.** Since $E_t=t+a\sum_{i<t}b_i$,
$L_t=r_t+a(q_t-\sum_{i<t}b_i)$. The integer in parentheses is nonnegative:
otherwise $0\le r_t<a$ would give $L_t<0$. Nonnegativity of $b_t$ gives the
displayed step constraint. Conversely that constraint gives $b_t\ge0$;
telescoping gives $\sum_t b_t=k$, and $L_t=r_t+aH_t$ supplies the canonical
legal profile. Induction from $H_0=0$ gives $H_t\le q_t$. The two maps are
inverse, and the gcd formula follows by scaling. $\square$

**Scope.** Full indexed $H$ reconstructs the word. Calling this full profile
lossy is incorrect. The divisor-$a$ domain is larger than the exact-gcd stratum:
for $u=3,k=2,a=1$, $H=(0,0,1,0)$ gives $b=(0,0,2)$ and actual gap gcd $2$.

## IAQH-R2 — Reduced weighted-mass endpoint equation

**Status: Proved.** Define

~~~math
Q=2^a-1,\quad C=\gcd(D,Q),\quad R=Q/C,\quad D_*=D/C,
\qquad
S(H)=\sum_{t=0}^{u-1}\sum_{h=1}^{H_t}
2^{t+a(q_t-h)}3^{u-1-t}.
\tag{IAQH-R2.1}
~~~

Every cell weight is a positive integer, and

~~~math
\rho_0-\rho(H)=Q S(H),\qquad C\mid\rho_0,\quad C\mid\rho(H),
\qquad \gcd(R,D_*)=1.
\tag{IAQH-R2.2}
~~~

With $A_0=\rho_0/C$, integer endpoint attainment is exactly

~~~math
D\mid\rho(H)
\iff \exists X_0\in\mathbb Z_{>0}:\ A_0-RS(H)=D_*X_0.
\tag{IAQH-R2.3}
~~~

For $D_*>1$ this is equivalently

~~~math
S(H)\equiv R^{-1}A_0\pmod{D_*}.
\tag{IAQH-R2.4}
~~~

For $D_*=1$ the congruence condition is vacuous. If an external integer root
$x$ is specified at the same canonical cut, replace R2.4 by the exact equality
$RS(H)=A_0-D_*x$.

On the quotient-coprime subdomain,

~~~math
\gcd(u,k)=1,\quad D\mid\rho(H)
\quad\Longrightarrow\quad
\text{the resulting positive integer profile has least odd period }u.
\tag{IAQH-R2.5}
~~~

**Proof.** R1 gives $h\le H_t\le q_t$, so cell exponents are nonnegative.
For each $t$, telescope the difference between its baseline summand and its
height-$H_t$ summand using
$2^{v}-2^{v-a}=(2^a-1)2^{v-a}$. This proves the first identity.

For any cyclic root, let $E_t(j)$ be its length-$j$ exponent sum. Because
$e_i\equiv1\pmod a$, $E_t(j)\equiv j\pmod a$. Thus modulo $C$ its numerator
is $\sum_{j<u}2^j3^{u-1-j}=3^u-2^u$. But $a\mid z$ gives
$D\equiv2^u-3^u\pmod C$, which is zero. This proves the two divisibilities
without assuming integrality. For each prime $p$, the valuations of $R,D_*$
are respectively $\max(v_p(Q)-v_p(D),0)$ and
$\max(v_p(D)-v_p(Q),0)$; hence they are coprime. Dividing
$\rho(H)=\rho_0-QS(H)$ by $C$ proves the endpoint equivalence and congruence.
The resulting root is positive because $\rho(H)>0,D>0$. CC-R5 supplies the
full positive integer profile. For R2.5, a quotient word repeated $m>1$
times would force $m\mid u$ and $m\mid k$. Thus $b$, and its injective image
$e=1+ab$, are primitive when $\gcd(u,k)=1$. A shorter odd-state period would
repeat the exponent itinerary, so cannot occur. $\square$

**Scope.** Outside R2.5, least period remains an additional predicate;
if required, $\gcd b=1$ must also be imposed on the same reconstructed word.
A specified root at another cut requires rerooting
the numerator and baseline. Absorbed Mersenne content $C$ is automatic common
content; it is not an additional endpoint-divisibility cost.

## IAQH-R3 — Equivalent positive-mass and physical-root ladders

**Status: Proved.** Put

~~~math
g_0=\gcd(A_0,D_*),\qquad \widehat A=A_0/g_0,\qquad \widehat D=D_*/g_0.
\tag{IAQH-R3.1}
~~~

Every endpoint-attaining profile satisfies $g_0\mid S(H)$. For $\widehat D>1$,
let $m_0\in\{1,\ldots,\widehat D-1\}$ represent
$R^{-1}\widehat A\pmod{\widehat D}$. For $\widehat D=1$, set $m_0=1$ for the
positive-mass branch. With $X_*=(\widehat A-Rm_0)/\widehat D\in\mathbb Z$,
the endpoint equation for a legal $H$ with $S(H)>0$ is equivalent to

~~~math
S(H)=g_0(m_0+\ell\widehat D),\qquad X_0(H)=X_*-R\ell,
\qquad \ell\in\mathbb Z_{\ge0}.
\tag{IAQH-R3.2}
~~~

The separate zero-mass branch obeys

~~~math
S(H)=0\iff H\equiv0,\qquad D\mid\rho_0\iff\widehat D=1.
\tag{IAQH-R3.3}
~~~

**Proof.** Reduce R2.3 modulo $g_0$. Since $\gcd(R,g_0)=1$, $g_0\mid S(H)$.
Writing $S(H)=g_0m$ reduces the equation to
$\widehat A-Rm=\widehat D X_0$.
Both $\widehat A$ and $R$ are coprime to $\widehat D$. The positive solutions
of its congruence are exactly $m=m_0+\ell\widehat D$; substitution gives the
root formula. This includes modulus one under the stated convention.
Positive cell weights give the zero-mass equivalence. Finally
$D\mid\rho_0\iff D_*\mid A_0\iff g_0=D_*\iff\widehat D=1$. $\square$

**Scope.** These are two coordinates for R2.3, not independent restrictions.
The mass spacing is $g_0\widehat D=D_*$; the physical root spacing is $R$.
Only ladder levels attained by legal profiles give endpoints. Positive roots,
basin bounds, exact gcd and least period are not supplied by an arbitrary
integer ladder level. In particular full absorption $Q\mid D$ gives $R=1$.

## IAQH-R4 — Quotient factor counting and integer injection

**Status: Proved conditional where integer injection is used.**
**Bound Result.** Define $C_q=\#\{t:H_t\ne H_{t+1}\}$ and let $p_b(s)$
count distinct cyclic length-$s$ factors. For every legal profile and
$1\le s<u$,

~~~math
p_{e-1}(s)=p_b(s)\le s+1+sC_q.
\tag{IAQH-R4.1}
~~~

For an actual target and any subset $P$ of its phases with $L_t\le h$ on $P$,
if $N,h\in\mathbb Z_{\ge0}$, $N\le|P|$ and
$s_h:=\min\{s\ge1:3^s\ge2^{h+1}M\}<u$, then

~~~math
C_q+1\ge\left\lceil\frac{N-1}{s_h}\right\rceil.
\tag{IAQH-R4.2}
~~~

For an actual target with $u\ge512$, put
$\lambda=\log_3 2$ and $B_n=\log_3((1000/3)n^{14.3})$. Then

~~~math
u-1\le[\lambda a(C_q+1)+B_n+1](C_q+1),
\qquad
C_q+1\ge
\frac{2(u-1)}{B_n+1+\sqrt{(B_n+1)^2+4\lambda a(u-1)}}.
\tag{IAQH-R4.3}
~~~

**Proof.** The symbol map $b\mapsto ab$ is injective. The quotient mechanical
word $c^{(q)}$ has at most $s+1$ factors: its floor-coding thresholds split
the phase interval into at most $s+1$ pieces. The word $b$ differs from it
only at the $C_q$ changed edges. Each edge meets at most $s$ cyclic windows,
proving R4.1.

Equal past exponent factors of length $s$ imply $3^s\mid X_t-X_{t'}$:
subtract the composed integer recurrences and cancel the power of two modulo
$3^s$. Distinct states at heights at most $h$ differ by less than
$2^{h+1}M\le3^s$, a contradiction. Thus $N\le p_b(s_h)$, proving R4.2.
This uses one subset of the same actual cycle; it does not assert that any
particular packet has positive size.

Positive rises of $H$ have size one by R1. Consequently
$H_{\max}\le\sum_t(H_{t+1}-H_t)_+\le C_q$ and
$L_{\max}+1\le a(H_{\max}+1)\le a(C_q+1)$.
The imported depth guard gives $s_{L_{\max}}<u$ when $u\ge512$, and I1 gives
$s_{L_{\max}}\le\lambda a(C_q+1)+B_n+1$.
Apply injection to all $u$ phases and use R4.1. Solving the resulting quadratic
and rationalizing its positive root proves R4.3. $\square$

**Scope.** R4.2 is the general injection interface underlying conditional
selected-packet strengthenings such as HSO28. It requires no positive quotient
height within the packet. It does not supply packet activation, linear packet
size or logarithmic packet depth.

## IAQH-R5 — Absorption-independent alphabet-gcd ceiling

**Status: Proved conditional on the imported basin.** **Bound Result.**
For an actual target with $X_t>K=2^{71}$ and actual gap gcd $a$, define

~~~math
\alpha=\log_2(3/2),\quad \delta_K=\log_2(1+K^{-1}),\quad
\mathcal R=(2^{n/u}-3)^{-1},\quad
\varepsilon_a=\log_2\frac{K+1}{K+2^{-a}}.
\tag{IAQH-R5.1}
~~~

Then, independently of $\gcd(D,2^a-1)$,

~~~math
a<\varepsilon_a+\alpha\log_2(\mathcal R+1)
<A_{u,n}:=\delta_K+
\alpha\log_2\left(\frac{1000}{3}u n^{13.3}+1\right).
\tag{IAQH-R5.2}
~~~

**Proof.** Let $m=\min_t X_t$. Its outgoing exponent is one: an exponent
at least two would give the next state at most $(3m+1)/4<m$.
Let $B\ge1$ be the maximal run of ones starting there, let $r=B+1$, and
let $c>1$ be the next exponent. Such an exponent exists since $D>0$.
Then $c\ge a+1$ and $X_B+1=(3/2)^B(m+1)$.
The following state is at least $m$, including if the run closes the circuit.
Hence $3X_B+1\ge2^{a+1}m$ and

~~~math
r\alpha\ge\log_2\frac{2^am+1}{m+1}>a-\varepsilon_a.
\tag{IAQH-R5.3}
~~~

The strict inequality uses $m>K$ and monotonicity in $m$, so no assertion
that the post-run state differs from $m$ is needed. Since $X_B$ is odd,
$2^B(X_B+1)=3^B(m+1)$ gives $2^{B+1}\mid m+1$. Therefore
$m+1\ge2^r>2^{(a-\varepsilon_a)/\alpha}$.
Multiplication of the actual recurrences gives
$2^{n/u}=(\prod_t(3+1/X_t))^{1/u}<3+1/m$, because the nontrivial least-period
cycle has a state greater than $m$. Thus $\mathcal R>m$.

Put $\Delta=\ln(2^n/3^u)>0$. CC-R11 implies
$\Delta=-\ln(1-D/2^n)>1/(1000n^{13.3})$, so
$\mathcal R=1/[3(e^{\Delta/u}-1)]<u/(3\Delta)<(1000/3)u n^{13.3}$.
Combine these inequalities with $0<\varepsilon_a<\delta_K$. $\square$

**Scope.** This imports only the minimum-run part of HSO20 needed for the
ceiling. No shifted-content factor or nonabsorption assumption is needed.

## IAQH-R6 — Uniform nonmechanical quotient complexity

**Status: Proved conditional on the imported basin.** **Bound Result.**
For an actual target with $u\ge512$, $X_t>2^{71}$ and actual gap gcd $a$,
using $A_{u,n}$ from R5 and $B_n,\lambda$ from R4,

~~~math
C_q+1>
\frac{2(u-1)}{B_n+1+
\sqrt{(B_n+1)^2+4\lambda A_{u,n}(u-1)}}.
\tag{IAQH-R6.1}
~~~

Uniformly along any hypothetical unbounded family in this domain,

~~~math
C_q=\Omega\!\left(\sqrt{u/\log u}\right).
\tag{IAQH-R6.2}
~~~

In particular a conservative explicit form is

~~~math
u\ge10^6\quad\Longrightarrow\quad
C_q>0.4\sqrt{u/\log_2u}-1.
\tag{IAQH-R6.3}
~~~

**Proof.** The right side of R4.3 strictly decreases with $a$. Substitute
$a<A_{u,n}$ from R5. The transfer uses only the rotation-invariant parameter
$a$, and does not identify the canonical root with the numerical minimum.
Since $u<n<2u$, both $B_n$ and $A_{u,n}$ are $O(\log u)$, proving R6.2.

For the explicit constant let $L=\log_2u$, $u\ge10^6$. Elementary bounds give
$A_{u,n}<8.365L+12.683<9.04L$,
$B_n+1<9.023L+15.311<9.83L$ and $\lambda<0.631$.
Using $\sqrt{x+y}\le\sqrt x+\sqrt y$, the denominator in R6.1 is less than
$19.66L+4.777\sqrt{Lu}<4.87\sqrt{Lu}$, since $L/u<1/50000$.
Thus its right side exceeds $[2(1-10^{-6})/4.87]\sqrt{u/L}$, which is
greater than $0.4\sqrt{u/L}$. $\square$

**Discussion.** TRA-S137 already forces $\Omega(\sqrt u)$ changes of the
ordinary height $L$. That is a numerically stronger scale for a different
quantity: $L_t=r_t$ can change frequently while $H\equiv0$. R6 forces
nonmechanical changes after the deterministic residue signal is removed.
R4.3 also excludes $H\equiv0$ whenever $u-1>\lambda a+B_n+1$.

## IAQH-R7 — Service coordinates and restricted resonance

**Status: Proved.** **Bound Result.** In the common legal domain, label the
$k$ quotient units by $j=0,\ldots,k-1$. Define arrivals
$p_j=\lceil(j+1)u/k\rceil$ and nondecreasing service times
$v_j=\min\{t:\sum_{i<t}b_i\ge j+1\}$. Here $v_j$ is the source QSA service
coordinate $q_j$, renamed to distinguish it from the floor $q_t$ in C2.
These give equivalent legal coordinates and mass:

~~~math
p_j\le v_j\le u,\qquad
H_t=\#\{j:p_j\le t<v_j\},\qquad
S(H)=\sum_{j=0}^{k-1}2^{aj}\bigl(F(p_j)-F(v_j)\bigr),
\quad F(t)=2^t3^{u-t}.
\tag{IAQH-R7.1}
~~~

Assume $D_*>1$ and put $\tau_*=\operatorname{ord}_{D_*}(3\,2^{-1})$.
A legal advance of one service time by $d>0$ preserves its mass residue iff

~~~math
S(H')\equiv S(H)\pmod{D_*}\iff \tau_*\mid d.
\tag{IAQH-R7.2}
~~~

Let $\mathscr Z_*=\{H\in\mathscr H_{u,k}:D\mid\rho(H)\}$ be the full
divisor-$a$ target set. For any inclusion-minimal $H$ in this set,
with $v_{-1}=0$,

~~~math
v_j-\max\{p_j,v_{j-1}\}<\tau_*.
\tag{IAQH-R7.3}
~~~

For any maximal equal-service batch $j_0,\ldots,j_1$ with common service time
$v$, one also has

~~~math
v-\max\{p_{j_1},v_{j_0-1}\}<\tau_*.
\tag{IAQH-R7.4}
~~~

For $u\ge512$, set $\eta=n-u\log_2 3>0$ and use $\lambda,B_n$ from R4.
The resonance length and the number of units whose arrival even permits a
$\tau_*$-advance satisfy

~~~math
\tau_*>u-\lambda a+\lambda\eta-B_n,\qquad
N_{\rm head}:=\#\{j:p_j\le u-\tau_*\}
=
\begin{cases}
0,&\tau_*\ge u,\\
\lfloor (u-\tau_*)k/u\rfloor,&\tau_*<u.
\end{cases}
\tag{IAQH-R7.5}
~~~

In the latter branch,

~~~math
N_{\rm head}<\frac{k}{u}(\lambda a+B_n-\lambda\eta).
\tag{IAQH-R7.6}
~~~

If additionally $z/u<3/5$ (in particular under the basin in R5), this implies
$N_{\rm head}<\frac35(\lambda+B_n/a)$.

**Proof.** The cumulative service count is
$\sum_{i<t}b_i=q_t-H_t$. Thus every unit arrives before it is served.
Conversely a sorted vector $p_j\le v_j\le u$ has cumulative count at most
$q_t$, and reconstructs a legal $H$. Cumulative-count dominance also gives
$H\le H'$ iff $v_j(H)\le v_j(H')$ for all $j$.
Reindex a cell by $j=q_t-h$: it exists precisely for $p_j\le t<v_j$.
Its weight is $2^{aj}2^t3^{u-1-t}$, and
$F(t)-F(t+1)=2^t3^{u-1-t}$ proves R7.1.

Advancing $v_j=v$ to $v-d$ decreases mass by
$2^{aj+v-d}3^{u-v}(3^d-2^d)$.
Since $D_*\mid D$ and $D$ is coprime to six, its prefactor is a unit modulo
$D_*$. This proves R7.2. If R7.3 failed, advancing that coordinate by
$\tau_*$ would remain legal, preserve the endpoint class and strictly lower
$H$, contradicting minimality. Advancing an equal-service batch by the common
displacement $\tau_*$ preserves each term's residue and gives R7.4.

Since $C\le Q<2^a$, CC-R11 gives
$D_*>2^{n-a}/(1000n^{13.3})$. Also
$D_*\mid3^{\tau_*}-2^{\tau_*}$, so $\tau_*>\log_3D_*$.
Use $B_n>\log_3(1000n^{13.3})$ for $n>3$ and
$\lambda n=u+\lambda\eta$ to obtain R7.5's bound.
No service time exceeds $u$, so an advance by $\tau_*$ requires
$p_j\le u-\tau_*$. Counting these arrivals gives the displayed piecewise
formula, and the strict resonance bound gives R7.6.
Finally $k/u=(z/u)/a$ and $\eta>0$ give the stated specialization. Under the
basin, the recurrence gives $n/u<\log_2(3+2^{-71})<8/5$. $\square$

**Scope.** The service identity is an equivalent representation; R7.2–R7.6
are restrictions on the indicated moves. Minimality here is in the full
divisor-$a$ endpoint set, not a subset with extra exact-gcd, root or basin
restrictions that a descent might leave. Arbitrary simultaneous advances with
different displacements can have cancelling mass changes; no complete
classification of such moves follows. For $D_*=1$ all mass residues coincide;
no nontrivial-modulus order theorem is asserted.

<a id="iaqh-r8"></a>

## IAQH-R8 — exact cyclic quotient-mass capacity and same-word integer injection

**Status: Proved.** Combinatorial bound; integer injection is conditional on the displayed actual-cycle premises.
**Bound Result.**
Preserve the accepted IAQH common context. For this result choose any divisor $a\ge1$ of every actual gap $e_t-1$, with $n=u+ak$, $0<ak<u$, $D>0$, one canonical maximum-walk cut, quotient gaps
$b_t=(e_t-1)/a$, total quotient mass $k$, and IAQH legal
$H_t=q_t-\sum_{i<t}b_i$, $q_t=\lfloor tk/u\rfloor$.
The actual gap gcd equals $a$ **only if** $\gcd b=1$.
Put $\beta=k/u$, $B=\max H_t$, $L_{\max}=\max(r_t+aH_t)$,
$M=\rho_{\rm mech}/D$ (the **ordinary** mechanical root),
and $p_b(s)$ the number of distinct cyclic length-$s$ past factors of $b$.
For every integer $1\le s<u$, put $m_s=\lceil s\beta\rceil+B$.

~~~math
\boxed{\quad
p_b(s)\le\binom{s+m_s}{m_s}
\le\exp[sG(m_s/s)],\quad
G(x)=(1+x)\ln(1+x)-x\ln x .
\quad}
\tag{IAQH-R8.1}
~~~

If this **same** word is an actual nontrivial positive integer cycle of least odd period $u$, and $3^s\ge2^{L_{\max}+1}M$, then additionally

~~~math
\boxed{\quad u\le p_b(s)\le\binom{s+m_s}{m_s}.
\quad}
\tag{IAQH-R8.2}
~~~

In particular with $B=\max H_t$, one may replace the physical threshold by the looser but uniform sufficient choice $3^s\ge2^{a(B+1)}M$, since $L_{\max}+1\le a(B+1)$.

**Proof.** Extend $H_{t+u}=H_t$ and $q_{t+u}=q_t+k$.
For each cyclic $s$-block, telescope the **same** quotient word:

~~~math
\sum_{j=t}^{t+s-1}b_j
=q_{t+s}-q_t+H_t-H_{t+s}
\le\lceil s\beta\rceil+B=m_s.
\tag{IAQH-R8.3}
~~~

Nonnegative integer length-$s$ strings with sum at most $m_s$
are in bijection with weak compositions of $m_s$ into $s+1$
parts (the final coordinate is the remaining slack), counted by
$\binom{s+m_s}{m_s}$. The entropy inequality follows by expanding
the binomial theorem at $q=m_s/(s+m_s)$ (with $m_s=0$ by a direct limit);
this is an **upper** bound including strings not extendible to legal cyclic words.

For the second assertion, every actual odd integer phase has
$0<X_t<2^{L_t+1}M\le2^{L_{\max}+1}M\le3^s$ by imported TRA-S135.
If two distinct phases had equal cyclic length-$s$ past $b$ factors,
their past exponent factors $e=1+ab$ would agree. Subtract the actual
composed integer recurrences: $3^s$ divides the nonzero difference of
these two distinct odd states, impossible in $(0,3^s)$.
Thus all $u$ past factors are distinct, proving R8.2. $\square$

**Scope.** R8.1 is combinatorial for every legal divisor-$a$ rational
profile. R8.2 imports **genuine integer least-period** distinctness on
the **same indexed word/root**. It does not assert $D\mid\rho(H)$ for an
arbitrary legal profile; it is a necessary consequence if the distinguished
endpoint is attained. For $\gcd(u,k)=1$, accepted IAQH-R2.5 supplies
least period whenever its endpoint is integral, so a strict
$\binom{s+m_s}{m_s}<u$ gives a finite zero-fiber certificate on that
entire divisor-$a$ legal height stratum. No independent determinant
or reciprocal-root congruence is charged.


<a id="iaqh-r9"></a>

## IAQH-R9 — all-detuning-above-$c/u$ logarithmic quotient height

**Status: Proved conditional.**
**Bound Result.**
Fix any real $c>0$. For all sufficiently large odd periods $u$
(with a threshold depending on $c$ but **not** on $a$),
every nontrivial positive integer cycle of least odd period $u$,
actual $a=\gcd_t(e_t-1)\ge3$ allowed to vary with $u$,
and **all** odd states $X_t>2^{71}$, whose row satisfies

~~~math
n=u+ak,\quad0<ak<u,\quad D=2^n-3^u>0,\qquad
\eta=n-u\log_2 3\ge c/u,
\tag{IAQH-R9.1}
~~~

must at its canonical cut satisfy

~~~math
\boxed{\quad
B:=\max H_t>\frac{\ln u}{500\ln(a+1)}.
\quad}
\tag{IAQH-R9.2}
~~~

This holds without an upper $\eta\le C/u$ restriction, binary
quotient alphabet, prime $D$, or $R=1$. In particular it
includes the genuinely absorbed $a>1,Q=2^a-1\mid D,R=1$
branch whenever the target hypotheses apply. Since actual
IAQH-R5 gives $a=O(\ln u)$ in the basin, it also forces
$B=\Omega(\ln u/\ln\ln u)$ uniformly on such unbounded families.

**Proof.** The basin recurrence product gives $n/u<8/5$
and hence $\beta=k/u=(n/u-1)/a<3/(5a)$; IAQH-R5
gives $a=O(\ln u)$. Write $M=\rho_{\rm mech}/D$,
$\Lambda=\ln u$, $\xi=3/5$. The elementary termwise
mechanical comparison gives

~~~math
M<\frac{u}{3(1-2^{-\eta})}
<K_cu^2,\qquad
K_c=1+\frac2{3c\ln2},
\tag{IAQH-R9.3}
~~~

for sufficiently large $u$, because
$1-2^{-c/u}\ge c\ln2/(2u)$. No lower $M=\Omega(u^2)$
assumption is introduced. Assume contrary to R9.2 that
$B\le\Lambda/[500\ln(a+1)]$ and define

~~~math
s=\left\lceil
\frac{2\Lambda+a(B+1)\ln2+\ln K_c}{\ln3}
\right\rceil,\quad
v=\frac{B+1}{\Lambda},\quad
A=\frac2{\ln3},\quad\lambda=\frac{\ln2}{\ln3}.
\tag{IAQH-R9.4}
~~~

Since $a=O(\Lambda)$ and $B=O(\Lambda)$,
$s=O(\Lambda^2)<u$. The chosen $s$ satisfies
$3^s>2^{a(B+1)}M$, so **one** actual-cycle R8.2
imposes $u\le p_b(s)$. Let
$G(x)=(1+x)\ln(1+x)-x\ln x$ and
$S=A+\lambda av$. The exact quotient quota and
the ceiling in R9.4 give, uniformly for
$3\le a=O(\Lambda)$,

~~~math
\frac{\ln p_b(s)}{\Lambda}
\le F_a(v)+o(1),\quad
F_a(v)=S\,G\!\left(\frac{\xi}{a}+\frac vS\right),
\tag{IAQH-R9.5}
~~~

because $s/\Lambda=S+O_c(1/\Lambda)$,
the derivative of $tG(\xi/a+v/t)$ is
$\ln(1+x)+(\xi/a)\ln(1+1/x)>0$,
$G'(x)=O(\ln(a+1))$ for $x\ge\xi/a$, and
$a=O(\Lambda)$ makes all normalized rounding
corrections $o(1)$ uniformly.

The baseline bound is exact:

~~~math
F_a(0)\le\frac2{\ln3}G(1/5)<\frac{197}{200}.
\tag{IAQH-R9.6}
~~~

To certify the last strict inequality without decimal arithmetic, write
$R_0=5^{10}/(2^{12}3^7)$.
Exact integers give
$100\cdot5^{10}=976562500>
976416768=109\cdot2^{12}3^7$.
The positive four-term binomial expansion gives
$(109/100)^{10}>2.35198>23/10$,
so
$R_0^{40}>(23/10)^4>3^3$.
Thus $2^{480}3^{283}<5^{400}$, algebraically
equivalent to R9.6.

For fixed $a$ and $S=A+\lambda av$, $x=\xi/a+v/S$,
straight differentiation yields

~~~math
F'_a(v)=\lambda aG(x)+\frac A S G'(x)
<\frac{26}{5}\ln(a+1)\quad(a\ge3).
\tag{IAQH-R9.7}
~~~

Indeed $G(x)\le x[1+\ln(1+1/x)]$,
$\xi/a\le x\le(\xi+1/\lambda)/a$,
$\lambda<0.632$, and
$\ln(1+a/\xi)\le\ln(a+1)+\ln(1+1/\xi)$;
the last constants give the displayed conservative
$26/5$ multiplier on $a\ge3$ (independently
checked in HERON13/16).
Since $v\le1/[500\ln(a+1)]+1/\Lambda$,

~~~math
F_a(v)<\frac{197}{200}+\frac{26/5}{500}
+\frac{26\ln(a+1)}{5\Lambda}
=\frac{4977}{5000}+o(1)<1 .
\tag{IAQH-R9.8}
~~~

Here $197/200+26/2500=0.9954=4977/5000$;
$\ln(a+1)/\Lambda=o(1)$ uniformly because
$a=O(\Lambda)$. Therefore R9.5 yields
$p_b(s)<u$ for large $u$, contrary to R8.2.
This proves R9.2. $\square$

**Scope.** R9 is FALCON13-FH12 with the exact rational
baseline certificate explicitly displayed. It absorbs ORCA-SP6's
identical coefficient on $c/u\le\eta\le C/u$; that
earlier source remains preserved. R9 does not assert the actual
cycle's height is small, nor that any arbitrary rational legal
word attains integer endpoint. It is not a generic positive-cycle
exclusion. Its first missing connector is a **separately proved
upper** quotient-height or target-rejecting middle integer genealogy
on these same cycles. The automatic $a=1$ (possibly prime/full
$D$), $a=2$, ultra-close $\eta=o(1/u)$ and unverified-basin
cases remain uncovered.


<a id="iaqh-r10"></a>

## IAQH-R10 — physical height or superquadratic detuning

**Status: Proved conditional.**
**Bound Result.** Suppose $a=\gcd_t(e_t-1)\ge3$ on
one nontrivial positive integer cycle of least odd period $u$,
with canonical **ordinary/physical** height
$L_{\max}=\max_t(\lfloor tn/u\rfloor-E_t)$
and row gap $\eta=n-u\log_2 3>0$ satisfying
$\eta/u\le1/1000$. For all sufficiently large $u$
(uniformly in actual $a$),

~~~math
\boxed{\quad
\eta<\frac1u\quad\text{or}\quad
L_{\max}>\frac{\ln u}{50}.
\quad}
\tag{IAQH-R10.1}
~~~

No verified $2^{71}$ basin is needed if the normalized
slope premise is independently supplied. On the actual
$X_t>2^{71}$ basin, the recurrence product automatically gives
$\eta/u<\log_2(1+1/(3\cdot2^{71}))<1/1000$,
so this is also a basin-conditional dichotomy
for **every** $\eta>0$.

**Proof.** Assume $\eta\ge1/u$ and
$L_{\max}\le\delta\Lambda$, where
$\delta=1/50$, $\Lambda=\ln u$.
IAQH quotient coordinates on this SAME word give
$B\le\delta\Lambda/a\le\delta\Lambda/3$,
and with $r=\log_2 3-1$,

~~~math
\beta=\frac{k}{u}
=\frac{r+\eta/u}{a}
\le\frac{r+1/1000}{3}.
\tag{IAQH-R10.2}
~~~

The first inequality in R9.3, together with $\eta\ge1/u$ and
$1-2^{-1/u}\ge(\ln2)/(2u)$, gives $M<2u^2/(3\ln2)$ eventually. Put
$s=\lceil\log_3(2^{L_{\max}+1}M)\rceil$;
then $s\le A_\delta\Lambda+O(1)<u$, with
$A_\delta=(2+\delta\ln2)/\ln3$.
The actual R8.2 injection yields $u\le p_b(s)$,
while the legal quota gives

~~~math
\frac{\ln p_b(s)}{\Lambda}
\le A_\delta G\!\left(
\frac{r+1/1000}{3}+\frac{\delta}{3A_\delta}
\right)+o(1).
\tag{IAQH-R10.3}
~~~

The strict coefficient $<1$ admits a **rational comparison**
rather than an unaudited floating-point constant.
The elementary bounds $r<17/29$ (from $3^{29}<2^{46}$)
and $\ln3<11/10$ yield
$A_\delta>20/11$, so

~~~math
\frac{r+1/1000}{3}+\frac{\delta}{3A_\delta}
<\frac{17/29+12/1000}{3}<\frac15 .
\tag{IAQH-R10.4}
~~~

Moreover $\ln2<7/10$ and R9.6 give

~~~math
A_\delta G(1/5)
=\left(1+\frac{\ln2}{100}\right)
\frac{2G(1/5)}{\ln3}
<\frac{1007}{1000}\frac{197}{200}
=\frac{198379}{200000}<1.
\tag{IAQH-R10.5}
~~~

Thus R10.3 forces $p_b(s)<u$,
contradicting the *same actual integer* factor
injection. The basin conclusion follows by
multiplying $2^{e_t}X_{t+1}=3X_t+1$,
dividing by $\prod_t X_t$, and bounding
$(3+1/X_t)$ by $3+2^{-71}$.
$\square$

**Scope.** The height in R10 is $L$, NOT the quotient
height $H$. Precisely
$aB\le L_{\max}\le a(B+1)-1$;
the conversion from R10's physical lower bound to a
quotient lower bound loses an additive offset and a
factor $a$, so it does not pointwise subsume R9's
varying-$a$ quotient theorem. It asymptotically
improves the physical consequence of FALCON-UNI1 on
their common basin $\eta\ge1/u$ scope, but does
not delete UNI1's exact source statement.
Neither high $L$ nor ultra-close $\eta<1/u$
forces the distinguished endpoint absent.


<a id="iaqh-r11"></a>

## IAQH-R11 — all-row large-$a$ quotient-height necessity

**Status: Proved conditional.**
**Bound Result.**
Suppose one nontrivial positive integer least-$u$ cycle
has all odd states $X_t>2^{71}$, actual exponent-gap
gcd $a\ge100$, $n=u+ak$, $D>0$ and one
canonical maximum-walk quotient profile. No bound
beyond $\eta=n-u\log_2 3>0$ is imposed.
For all sufficiently large $u$, uniformly in
$100\le a=O(\ln u)$,

~~~math
\boxed{\quad
B>\frac{\ln u}{20\ln(a+1)}.
\quad}
\tag{IAQH-R11.1}
~~~

**Proof — exact rational baseline and derivative.**
Every cyclic quotient factor obeys the quota R8.3
and $\beta=(n/u-1)/a<1/a$.
By accepted TRA-S135/CC-R11,

~~~math
M<M_*:=\frac{1000}{3}(2u)^{14.3},\qquad
s_*=\left\lceil\log_3(2^{a(B+1)}M_*)\right\rceil.
\tag{IAQH-R11.2}
~~~

Under the contrary bound $B\le\Lambda/[20\ln(a+1)]$,
IAQH-R5 gives $a=O(\Lambda)$, so
$s_*=O(\Lambda^2)<u$ and R8.2 forces
$u\le p_b(s_*)$.

Put $A=14.3/\ln3$, $\lambda=\ln2/\ln3$,
$v=(B+1)/\Lambda$, $S=A+\lambda av$ and
$F_a(v)=S\,G(1/a+v/S)$. The legal quota and
$s_*/\Lambda=S+O(1/\Lambda)$ yield the
UNIFORM entropy upper bound

~~~math
\frac{\ln p_b(s_*)}{\Lambda}\le F_a(v)+o(1)
\quad (100\le a=O(\Lambda)).
\tag{IAQH-R11.3}
~~~

The derivative of $tG(1/a+v/t)$ is positive and
$G'(x)=O(\ln(a+1))$ for $x\ge1/a$;
hence all rounding errors are $o(1)$ uniformly
under the stated $a=O(\Lambda)$.

**Exact rational certificate replacing the source's
decimal baseline.** Since $100^5=10^{10}<
3^{21}=10460353203$, $\ln100<(21/5)\ln3$.
Also $\ln(101/100)<1/100$. Therefore

~~~math
\begin{aligned}
F_a(0)&\le\frac{143}{10\ln3}
G(1/100),\\
G(1/100)&=
\frac{101}{100}\ln(101/100)+\frac1{100}\ln100\\
&<\frac{101}{10000}+\frac{21}{500}\ln3,\\
F_a(0)&<
\frac{14443}{100000\ln3}+\frac{3003}{5000}
<\frac{74503}{100000}<\frac34,
\end{aligned}
\tag{IAQH-R11.4}
~~~

where $\ln3>1$ follows from $e<3$.
The inequalities use only rational numbers and
the displayed exact integer $100^5<3^{21}$,
not a numerical logarithm evaluation.

For $x=1/a+v/S$, $1/a\le x\le(1+1/\lambda)/a$,
we have

~~~math
F_a'(v)=\lambda aG(x)+\frac A S G'(x)
\le (1+\lambda)+(2+\lambda)\ln(a+1)
<\frac{31}{10}\ln(a+1).
\tag{IAQH-R11.5}
~~~

Indeed $\lambda=\ln2/\ln3<2/3$ because
$2^3<3^2$, and $\ln(a+1)\ge\ln101>4$
because $e^4<3^4=81<101$;
hence $5/3+(8/3)\ln(a+1)<
(31/10)\ln(a+1)$ for every $a\ge100$.

Now $v\le1/[20\ln(a+1)]+1/\Lambda$,
so R11.4–5 give

~~~math
F_a(v)
<\frac{74503}{100000}
+\frac{31}{200}
+\frac{31\ln(a+1)}{10\Lambda}
=\frac{90003}{100000}+o(1)<1 .
\tag{IAQH-R11.6}
~~~

Uniformity follows from $\ln(a+1)=O(\ln\Lambda)$.
Therefore R11.3 contradicts $u\le p_b(s_*)$.
This supplies a wholly exact conservative proof
of the original SP7 conclusion, **subject to
independent review of this new proof presentation**.
$\square$

**Scope.** R11 is genuinely stronger than R9 for $a\ge100$:
it removes the lower detuning premise entirely and improves
the coefficient from $1/500$ to $1/20$. R11 is NOT
a generalization to $3\le a<100$, a no-basin result,
an all-word nonattainment theorem, or a prime-$D$
existence claim. A large high-height target still
satisfies it. This paragraph must remain with any
shortened export.


<a id="iaqh-r12"></a>

## IAQH-R12 — sharper fixed-divisor-3 critical height

**Status: Proved conditional.**
**Bound Result.** For any fixed $0<c<C<\infty$ and all sufficiently
large positive rows $n=u+3k$, $0<3k<u$ with

~~~math
c/u\le\eta=n-u\log_2 3\le C/u,
\tag{IAQH-R12.1}
~~~

no legal **divisor-3** quotient word with
$B=\max H_t\le(\ln u)/150$
can attain an actual positive least-period-$u$
integer orbit. No $X_t>2^{71}$ basin is assumed,
and $\gcd b=1$ is **not** required: the divisibility
language may contain higher exact gap gcds.
If $\gcd(u,k)=1$, the accepted IAQH-R2.5
makes any integer endpoint primitive, so the
complete height-bounded divisor-3 zero fiber
is empty on those rows.

**Proof.** On this strip,
$M=\Theta_{c,C}(u^2)$ and
$s_B=\lceil\log_3(2^{3(B+1)}M)\rceil<u$
for large $u$. The actual R8.2 would give
$u\le p_b(s_B)$.
Write $\Lambda=\ln u$, $v=B/\Lambda\le1/150$,
$A=2/\ln3$, $T=3\ln2/\ln3$.
Then the exact quota yields

~~~math
\frac{\ln p_b(s_B)}{\Lambda}
\le (A+Tv)\,
G\!\left(\frac{\log_2 3-1}{3}
+\frac v{A+Tv}\right)+o(1).
\tag{IAQH-R12.2}
~~~

The right-hand main function is strictly increasing in
$v\ge0$ (both $A+Tv$ and $v/(A+Tv)$ increase).
At $v=1/150$, put $\delta=1/50$;
then $A+Tv=A_\delta=(2+\delta\ln2)/\ln3$ from R10.
Its entropy argument is strictly smaller than
the R10.4 comparison argument, which is below $1/5$ for all large rows,
a strict upper envelope for the present critical-strip argument,
because $\eta/u=O_{c,C}(u^{-2})$.
Therefore the coefficient is strictly below
$198379/200000<1$ by R10.5, contradicting
$u\le p_b(s_B)$.
This replaces the original COMP2 decimal
$0.9865813229\ldots$ with an independently
checkable rational *margin*, with assembled-text acceptance in KITE13/25. $\square$

**Scope.** The fixed-divisor-3 coefficient
$1/150$ is sharper in its narrow no-basin domain
than R9's $\ln u/[500\ln4]$ at exact $a=3$.
The physical R10 gives only
$B>(\ln u/50-2)/3$ via
$L_{\max}\le3(B+1)-1$; this does NOT
pointwise imply the precise R12 constant.
R12 remains a distinct weaker-hypothesis
subdomain, but does not cover the high-height
or ultra-close branches.


<a id="iaqh-r13"></a>

## IAQH-R13 — Exact physical past-state PIN gluing

**Status: Proved.** Under the displayed legal-word and licensed-depth hypotheses.

Fix a positive integer row
~~~math
u<n<2u,\qquad D=2^n-3^u>0
~~~
and one canonically maximum-walk-rooted legal length-$u$ exponent word $e=(e_0,\ldots,e_{u-1})$, $e_i\ge1$, $\sum_i e_i=n$. Define $E_t=\sum_{i<t}e_i$, $m_t=\lfloor tn/u\rfloor$, the **ordinary physical height** $L_t=m_t-E_t\ge0$ and $L_0=L_u=0$. These are *not* quotient heights $H_t$ or the quotient mechanical floor $q_t$ of IAQH-R1/R7. Put
~~~math
 M=\frac{\rho_{\mathrm{mech}}}{D},
\quad \rho_{\mathrm{mech}}=\sum_{j=0}^{u-1}2^{m_j}3^{u-1-j},
\quad U_t=2^{L_t+1}M.
~~~
For each cyclic phase $t\in\mathbb Z/u\mathbb Z$, denote its positive **rational** periodic root by
~~~math
 Y_t^{\mathrm{rat}}=\frac{\rho_t(e)}{D},\qquad
 \rho_t(e)=\sum_{j=0}^{u-1}
 2^{\sum_{0\le i<j}e_{(t+i)\bmod u}}3^{u-1-j}.
~~~
All $Y_t^{\mathrm{rat}}$ are $3$-adic integers since $3\nmid D$, and the imported TRA-S135 strict phase cap is
$0<Y_t^{\mathrm{rat}}<U_t$. An **actual** positive odd integer cycle realizing this same indexed word would have integer states $X_t=Y_t^{\mathrm{rat}}$.

For any integer $1\le s<u$, let $f_i=e_{(t-s+i)\bmod u}$ for $0\le i<s$, and define the **cyclic chronological past** exponent sum, block numerator, and ordinary least residue
~~~math
\mathcal E_{t,s}=\sum_{i=0}^{s-1}f_i,\qquad
\mathcal B_{t,s}=\sum_{j=0}^{s-1}
 2^{\sum_{0\le i<j}f_i}3^{s-1-j},\qquad
 \mathsf{Pin}_t(s)=
 \left[2^{-\mathcal E_{t,s}}\mathcal B_{t,s}\right]_{3^s}
 \in\{0,\ldots,3^s-1\}.
\tag{IAQH-R13.1}
~~~
The bracket chooses the least **ordinary integer** representative; parity is not a property of a $3$-adic residue class. The actual same-word cyclic past identity gives
$2^{\mathcal E_{t,s}}Y_t^{\mathrm{rat}}
=3^sY_{t-s}^{\mathrm{rat}}+\mathcal B_{t,s}$,
hence
~~~math
\mathsf{Pin}_t(s)\equiv Y_t^{\mathrm{rat}}\pmod {3^s}
\quad\text{in }\mathbb Z_3.
\tag{IAQH-R13.2}
~~~
This congruence is imported $3$-adic integer-history information, not an additional independent closure modulus.

**Licensed-depth hypothesis — NOT automatic for every legal rational word.** Select a cyclic vector of integers $s_t$ satisfying
~~~math
1\le s_t<u,\qquad 3^{s_t}\ge U_t,\qquad
s_{t+1}\le s_t+1\quad(t\bmod u),
\qquad
\pi_t:=\mathsf{Pin}_t(s_t).
\tag{IAQH-R13.3}
~~~
When **every** minimal depth $s_t^{\min}=\min\{s\ge1:3^s\ge U_t\}$ obeys $s_t^{\min}<u$, the minimal depth vector satisfies (R13.3): writing $\omega_t=m_{t+1}-m_t\in\{1,2\}$, legality gives $L_{t+1}-L_t=\omega_t-e_t\le1$ and $U_{t+1}\le2U_t$, whence $3^{s_t^{\min}+1}>U_{t+1}$. Independently, **if** some integer $r<u$ satisfies $3^r\ge\max_t U_t$, the uniform choice $s_t=r$ is valid. The imported TRA-S137 large-cycle depth guard applies only with its original hypotheses; neither its actual-target factor-injection implications nor $s_t<u$ should be assumed on an arbitrary short rational calibration row.

**Local gluing conclusion.** At any original indexed edge $t\to t+1$, suppose its two PIN representatives are positive **odd** integers within their **respective physical** caps, and the PIN at the outgoing phase has the prescribed actual $2$-adic valuation:
~~~math
 \pi_t,\pi_{t+1}\in2\mathbb Z_{\ge0}+1,\qquad
 \pi_t<U_t,\quad \pi_{t+1}<U_{t+1},\qquad
 \nu_2(3\pi_t+1)=e_t.
\tag{IAQH-R13.4}
~~~
Then the **full exact original indexed odd-step transition** is forced without separately imposing neighbor equality:
~~~math
\boxed{2^{e_t}\pi_{t+1}=3\pi_t+1.}
\tag{IAQH-R13.5}
~~~

**Weaker ordinary-rise clause.** If $L_{t+1}=L_t+1$, the **positive/odd/physical-cap conditions alone**, i.e. R13.4 without its outgoing-valuation hypothesis, already imply R13.5. This rise is in **ordinary physical height $L$**; it is not a universal statement about quotient $H$ changes.

**Proof.** Let $\omega_t=m_{t+1}-m_t\in\{1,2\}$, and write
$y=(3\pi_t+1)/2^{e_t}$. Under R13.4, $y$ is a positive **odd integer**. Equation R13.2 and the rational recurrence
$2^{e_t}Y_{t+1}^{\mathrm{rat}}=3Y_t^{\mathrm{rat}}+1$
show
~~~math
y-Y_{t+1}^{\mathrm{rat}}
=\frac3{2^{e_t}}(\pi_t-Y_t^{\mathrm{rat}})
\in3^{s_t+1}\mathbb Z_3.
~~~
Depth compatibility in R13.3 gives $y\equiv\pi_{t+1}\pmod{3^{s_{t+1}}}$. Using
$U_{t+1}=2^{\omega_t-e_t}U_t$, $\omega_t\ge1$, $e_t\ge1$, and strict physical caps yields
~~~math
0<y<\frac3{2^{\omega_t}}U_{t+1}+2^{-e_t}
\le\frac32U_{t+1}+\frac12
<2U_{t+1}\le2\cdot3^{s_{t+1}}.
\tag{IAQH-R13.6}
~~~
The penultimate strict comparison is justified by $U_{t+1}>\pi_{t+1}\ge1$. Also $0<\pi_{t+1}<2\cdot3^{s_{t+1}}$. Two odd integers in this open interval that are congruent modulo odd $3^{s_{t+1}}$ differ by a multiple of $2\cdot3^{s_{t+1}}$, which the common open interval forbids unless the difference is zero. Hence $y=\pi_{t+1}$, proving R13.5.

If instead $L_{t+1}-L_t=1$, the identity $\omega_t-e_t=1$ forces $\omega_t=2,e_t=1$ because $e_t\ge1$. In particular $U_{t+1}=2U_t>1$. Without any outgoing-valuation assumption, put
$d_t=2\pi_{t+1}-3\pi_t-1$. Equation R13.2 and R13.3 imply $3^{s_{t+1}}\mid d_t$, and the two odd PIN values make $2\mid d_t$. Their strict positive boxes imply
~~~math
1-\frac32U_{t+1}<d_t<2U_{t+1}
\le2\cdot3^{s_{t+1}}.
\tag{IAQH-R13.7}
~~~
Since $U_{t+1}>1$, its lower bound exceeds
$-2\cdot3^{s_{t+1}}$ as well. The **only** even integer divisible by $3^{s_{t+1}}$ and strictly between those bounds is zero; thus $d_t=0$. This proves the ordinary-rise clause. $\square$

**Scope.** For an actual positive odd integer profile with a depth vector satisfying R13.3, the imported TRA-S135 cap and the same-word past congruences give $\pi_t=X_t$, making all tests **necessary**. Conversely, if all $u$ phase PINs are positive odd under their caps and all their prescribed outgoing valuations hold, R13.5 gives a genuine positive odd integer *cyclic profile* realizing $e$. CC-R5 identifies this with endpoint integrality $D\mid\rho(e)$. Its **least odd period remains separately checked** (e.g. from primitive $e$, or the applicable IAQH-R2.5 quotient-coprime condition). Thus the **complete all-phase PIN/valuation transcript reconstructs exact endpoint closure**; it does **not** independently exclude a singleton integer cycle, prove a universally rejecting phase, or form a second congruence budget. R13 includes the automatic $a=1,R=1,D_*=D$ branch, possible prime $D$ **only conditionally per row**, and the nonautomatic $a>1,Q\mid D,R=1$ and $D_*=1$ cases algebraically where the displayed depths/caps exist; no infinite prime supply, nearcritical transfer or high-height activation is asserted.

**Discussion.** For a fixed ordinary-height cap $L_t\le h$, every exponent satisfies $1\le e_t\le h+2$. **If** a common integer depth $r<u$ exists with $3^r\ge2^{h+1}M$, a finite time-inhomogeneous graph can track the original phase, ordinary height, and a cyclic length-$r$ past exponent memory. It retains only positive odd $\mathsf{Pin}_t(r)<U_t$ and $\nu_2(3\mathsf{Pin}_t(r)+1)=e_t$, and requires *both* height closure and cyclic past-memory closure. R13 glues its accepted neighboring phases automatically; the separate explicit equality in KITE13-H2's older exact graph is redundant under these stronger local tests. This remains a **reconstructive fixed-height exact decision procedure**. On the licensed $u\ge512$, fixed-$h$ domain where TRA-S135's $M$ bound supplies $r=O_h(\log n)<u$, the graph has $(h+1)(h+2)^r=n^{O_h(1)}$ memory/height states (plus phase and cyclic-wrap book-keeping) as a function of numerical $n$, **not** polynomial cost in binary input length $\log n$.

**Distinct binary occupied-rise corollary, with all hypotheses.** Suppose additionally **the specific word** is binary $e_t=1+b_t$, $b_t\in\{0,1\}$, in the **divisor-one ordinary-height** clock
$c_t=\lfloor(t+1)(n-u)/u\rfloor-\lfloor t(n-u)/u\rfloor\in\{0,1\}$;
then $L_{t+1}-L_t=c_t-b_t\in\{-1,0,1\}$, so its cyclic number of rises equals its number of drops and equals $C_q/2$, where $C_q=\#\{t:L_t\ne L_{t+1}\}$ is IAQH-R4's change count when $a=1,H=L$.
For **this same word**, if all $u$ cyclic length-$s$ **past** binary factors are pairwise distinct for some $1\le s<u$, IAQH-R4.1 (pure word counting) gives
~~~math
u=p_b(s)\le s+1+sC_q
\quad\Longrightarrow\quad
\#\{\text{ordinary }L\text{-rises}\}
=\frac{C_q}{2}\ge\frac{u-s-1}{2s}.
\tag{IAQH-R13.8}
~~~
**Only if** the two requisite full physical PINs are positive odd/inside their caps **at every one of these rises**, the weaker rise clause forces **at least that many original true edges** in the one PIN vector without imposing outgoing valuations at those edges. There is **no theorem forcing that occupied-PIN population on a selected nonclosing legal word**, and no right to use this binary count at $a>1$, for nonbinary gaps, or at unlicensed phase depths. The factor-unique word condition is not an independently established integer cycle.

**Open boundary.** The theorem gives lossless integer closure when *all* original physical PINs and outgoing valuations are retained, while proper selected-phase PIN rejection remains a potential zero-selective route. Neither R13 nor R4 forces an unavoidable rejecting proper subset on every hypothetical nontrivial cycle. Subcritical-past/sparse-seam nonclosing integer vectors (RAVEN/15–19; KITE and BOBCAT, subject to their independent composite audits and product-balance limitations) **do not meet R13's full attached PIN premise**, and are not countercycles. Generic prime-$D$, nontrivial absorption $a>1$, ultra-close gaps, arbitrary height and actual least-period exclusion remain open.

**Source map:** KITE13/09 G1 (blob `3fcd03e063a842de463dc60256dce2f7c42c37e9`), KITE13/10 H2 (blob `2084365212709ddcfda3ac10aec73c472ac59703`) provide prior phase past-state/finite graph. RAVEN13/12 PIN1 (blob `321e24690cf0666f4da93f9f41dfc5318bbf3498`) gives predecessor orientation. RAVEN13/19 PG1/PG2 (blob `74a30f7a2506891c46ba406c83dfea279b2f1fac`) proves extra local integer gluing; OTTER13/11 §6 (blob `2d2cad5e927f3ec949b7530a64cae3d424b46037`) and FALCON13/13 C-P (blob `4301f28e1ea5064b93fbd249741778b422c15991`) independently ACCEPT the source and earlier export algebra, the latter **requiring precisely the depth and rise restrictions incorporated here**. Canonical TRA-S135–S137 (blob `d08d6c0501acbdd5aec8fb136771edced1faca82`), IAQH-R1/R4/R7 (blob `85598188154b393be9d1f909d176c4260e6ef9f8`), XRS-R30a (blob `00abffb8376c2c05519a6572628f63df29a11d6a`) and CC-R5 (blob `eb79bac106bfe8941d964d0c83a40de95b1a5655`) are imports, not newly proved independent conditions.
<a id="iaqh-r14"></a>

## IAQH-R14 — Defect-tolerant ordinary factor capacity and linear exception density

**Status: Proved conditional.**
**Bound Result.** One finite inequality and its eventual-density consequence.

### Common result context

Suppose a **nontrivial positive odd integer cycle of least odd period** $u$ has actual odd integer states $X_t$, actual accelerated exponents $e_t=\nu_2(3X_t+1)\ge1$, and
~~~math
2^{e_t}X_{t+1}=3X_t+1,\quad X_u=X_0,\quad
n=\sum_{t<u}e_t=u+z,\quad 0<z<u,\quad D=2^n-3^u>0.
\tag{IAQH-R14.1}
~~~
Choose a *canonical maximum-walk root*; it is **not** assumed to be the numerical minimum. Put
~~~math
m_t=\lfloor tn/u\rfloor,\quad
E_t=\sum_{i<t}e_i,\quad L_t=m_t-E_t\ge0,\quad
L_0=L_u=0,\quad
c_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor\in\{0,1\},
\quad b_t=e_t-1=c_t+L_t-L_{t+1}.
\tag{IAQH-R14.2}
~~~
The indexed ordinary height $L$ is used even if the **actual gap gcd** $a=\gcd_t(e_t-1)>1$; it is not silently replaced by the quotient height $H$.

Define the **single union** of exceptional starting edges, charging an overlap only once:
~~~math
\mathcal E=\{t\pmod u:L_t\ge2\ \textbf{or}\ e_t\ge3\},\qquad
N=|\mathcal E|,\quad
M=\rho_{\mathrm{mech}}/D,\quad
\rho_{\mathrm{mech}}=\sum_{t=0}^{u-1}2^{m_t}3^{u-1-t}.
\tag{IAQH-R14.3}
~~~
Let $\varphi=(1+\sqrt5)/2$ and $F_1=F_2=1$ be the Fibonacci sequence. The mechanical word $c$ has at most $s+1$ distinct cyclic length-$s$ factors, for $1\le s<u$.

**Imported proved:** IAQH-R1 (canonical legal coordinates at $a=1$), the ordinary phase state ceiling from TRA-S135,
$0<X_t<2^{L_t+1}M$, and the IAQH-R4/TRA-S136 *integer past-factor injection*: at phases of height at most $h$, equal length-$s$ cyclic past exponent factors imply $3^s\mid X_t-X_{t'}$; if $3^s\ge2^{h+1}M$ and $s<u$, the distinct actual integer phases cannot share that factor. This is **one** inherited actual-state restriction, not a new endpoint congruence.

### IAQH-R14a — Exact finite defect-tolerant factor bound

**Status: Proved.**
**Bound Result.** Set
~~~math
s=\lceil\log_3(4M)\rceil,\quad 1\le s<u,\quad 0\le r\le s,\qquad
P_r(s)=2\varphi^2(s+1)\varphi^s\sum_{j=0}^r\binom{s}{j}300^j.
\tag{IAQH-R14.4}
~~~
Then **on that same genuine integer cycle**
~~~math
\boxed{\quad
u\le P_r(s)+\left(2+\frac{s}{r+1}\right)N,
\qquad
N\ge\max\!\left\{0,\,
\frac{u-P_r(s)}{\,2+s/(r+1)\,}\right\}.
\quad}
\tag{IAQH-R14.5}
~~~
The formula is an exact finite necessary condition, not an experimentally calibrated estimate. It is meaningful whenever the stated depth $s<u$ is available. No particular exponent alphabet, determinant primality, gap-gcd, basin $X_t>2^{71}$, or quotient-root/minimum identification is assumed.

**Proof — local factor-language lemma.** Fix a length-$s$ cyclic mechanical $c$-factor and a set $J\subseteq\{0,\ldots,s-1\}$ of $j$ *permitted* exceptional starting edges. Outside $J$, impose the clean conditions $L_i\le1$ and $b_i=e_i-1\le1$. An edge of type $c_i=0$ or $1$ between clean binary heights has the standard two-state Fibonacci path grammar; the number of length-$\ell$ clean paths, with both initial and terminal heights at most one, is at most $F_{\ell+3}\le\varphi^{\ell+2}$, allowing both initial states. Only the **last** clean transition can finish at height two (it necessarily has $c_i=1,L_i=1,b_i=0$). Replace that final height two with one; this injects the additional clean-terminal-two paths into ordinary binary-height paths. Thus every nonempty clean interval has at most $2F_{\ell+3}\le2\varphi^{\ell+2}$ paths; the same inequality harmlessly overcounts empty clean intervals.

Break $J$ into $g\le j$ maximal nonempty *bad runs*, interspersed with $g+1$ (possibly empty) clean intervals. Every bad run begins at an actual height $h\in\{0,1,2\}$: at the global window start the height is assumed at most one; after a clean interval the final height is at most two. Within a bad run of $m\ge1$ transitions, no height or exponent-size bound is needed beyond ordinary legality $h_{i+1}\le h_i+c_i\le h_i+1$.

Set $d_i=h_i+1-h_{i+1}\ge0$, and encode the bad-run height sequence by
~~~math
\boxed{\quad
\mathsf U^{h_0}
\left(\prod_{i=0}^{m-1}\mathsf U\mathsf D^{\,d_i}\right)
\mathsf U\mathsf D^{\,h_m+1}.
\quad}
\tag{IAQH-R14.6}
~~~
Here $\mathsf U,\mathsf D$ are formal up/down **Dyck** steps, not the quotient service variables. The final $\mathsf U$ is an **essential delimiter**: for fixed $h_0$, the down-runs following the first $m$ new up-steps recover every $d_i$, **including** the last; then the final descent recovers $h_m$. Before the delimiter the formal walk is nonnegative because it tracks the actual nonnegative $h_i$; the last descent returns to zero. Hence this is an *injective* Dyck word of semilength $m+h_0+1$.

Let $\operatorname{Cat}_q=\binom{2q}{q}/(q+1)$ denote the Catalan number. The number of all possible bad-run height sequences for the three initial heights is bounded by
~~~math
\sum_{h=0}^{2}\operatorname{Cat}_{m+h+1}
\le4^m\left(\frac4{m+2}+\frac{16}{m+3}+\frac{64}{m+4}\right)
\le\frac{272}{15}4^m<21\cdot4^m,
\quad m\ge1.
\tag{IAQH-R14.7}
~~~
All arbitrary peaks and large downward exponent jumps are accounted for. For a fixed $c$-factor and $J$, overcounting even incompatible segment endpoints gives
~~~math
\begin{aligned}
\#\{\text{admissible local }(L,b)\text{ paths}\}
&\le (2\varphi^2)^{g+1}\varphi^{s-j}\,21^g4^j\\
&\le 2\varphi^2\varphi^s(168\varphi)^j
<2\varphi^2\varphi^s300^j,
\end{aligned}
\tag{IAQH-R14.8}
~~~
since $g\le j$ and $168\varphi<300$. Given the mechanical word and the height path, $b_i=c_i+L_i-L_{i+1}$ is determined, so the same bound applies to distinct exponent factors. There are at most $s+1$ cyclic mechanical length-$s$ factors and $\binom sj$ choices of $J$. Summing $0\le j\le r$ proves that **all length-$s$ exponent factors with two low boundary heights and at most $r$ exceptional starting edges** have cardinality at most $P_r(s)$.

**Proof — genuine integer-state attachment.** Among the $u$ indexed length-$s$ cyclic *past* windows of the one true cycle, at most $2N$ have an initial or terminal height $L\ge2$. Every edge in $\mathcal E$ belongs to exactly $s$ cyclic length-$s$ windows; by double counting, at most $sN/(r+1)$ windows contain more than $r$ exceptional edges. The remaining at least
$u-2N-sN/(r+1)$ windows end at **different actual integer states** of height at most one. The imported ceiling makes each such state $<4M\le3^s$. Two with equal exponent past factors would have state difference divisible by $3^s$, forcing equality in contradiction with least period $u$. Thus those remaining exponent factors are pairwise distinct, and their total number is bounded by the just-proved $P_r(s)$. Rearranging proves (IAQH-R14.5). $\square$

### IAQH-R14b — Linear ordinary exception population away from ultra-close detuning

**Status: Proved conditional.** On the genuine cycle in IAQH-R14.1.
**Bound Result.** Put $\eta=n-u\log_2 3>0$. Along **any hypothetical unbounded family** of the genuine cycles in the common context for which $\eta\ge1/u$,
~~~math
\boxed{\quad
N=\#\{t:L_t\ge2\ \textbf{or}\ e_t\ge3\}
\ge\bigl(\tfrac1{202}-o(1)\bigr)u.
\quad}
\tag{IAQH-R14.9}
~~~
The $o(1)$ is as $u\to\infty$ on this specified domain; it is **not** a claim $N\ge u/202$ at every finite $u$, nor a statement for the residual ultra-close class $\eta<1/u$.

**Proof.** Termwise
$2^{m_t}3^{u-1-t}\le2^n/3$, so
~~~math
M=\rho_{\mathrm{mech}}/D\le\frac{u}{3(1-2^{-\eta})}.
~~~
When $\eta\ge1/u$, the elementary $1-2^{-1/u}>1/(3u)$ holds for all sufficiently large $u$. Consequently $M<u^2$, and
~~~math
s=\lceil\log_3(4M)\rceil
\le\frac{2\ln u}{\ln3}+O(1)<u.
\tag{IAQH-R14.10}
~~~
Choose $r=\lfloor s/200\rfloor$ and $\epsilon=1/200$. With the binary entropy
$\mathcal H(\epsilon)=-\epsilon\ln\epsilon-(1-\epsilon)\ln(1-\epsilon)$,
~~~math
P_r(s)\le 2\varphi^2(s+1)^2
\exp\{s[\ln\varphi+\mathcal H(\epsilon)+\epsilon\ln300]\}.
\tag{IAQH-R14.11}
~~~
The exponent is **strictly subcritical**, with an exact integer certificate:
~~~math
2[\ln\varphi+\mathcal H(1/200)+(\ln300)/200]<\ln3.
\tag{IAQH-R14.12}
~~~
Indeed, $\varphi<13/8$, $\mathcal H(1/200)\le[1+\ln200]/200$ and $e<3$ reduce (IAQH-R14.12) to
$(192/169)^{100}>180000$. It follows from the direct integer chain
~~~math
(192/169)^{100}>(17/15)^{100}>
(37/20)^{20}>21^4=194481>180000.
\tag{IAQH-R14.13}
~~~
Therefore $P_r(s)=o(u)$ uniformly in this asymptotic domain. Since $r+1>s/200$, the finite bound (IAQH-R14.5) gives
$u\le o(u)+202N$, which is precisely (IAQH-R14.9). $\square$

**Scope and nonduplication.** This is a **linear** lower bound on the union of physical-height and large-exponent exceptional edges in ONE actual cycle, with no exact gap-gcd, alphabet, prime-$D$, $R=1$, or verified basin assumption. It covers both $a=1$ automatic full-$D$ minimal-spacing rows and nontrivially absorbed $a>1,Q\mid D,R=1$ rows *when their other actual-cycle hypotheses hold*. The finite bound (IAQH-R14.5) also applies outside $\eta\ge1/u$ whenever its own $s<u$ guard holds.

It uses the same accepted integer-state past-factor injection as IAQH-R4 and the same height-one Fibonacci base grammar as KITE13/03 and BOBCAT13/02. OTTER13-LANG1's $N=\Omega(u/\ln u)$ is asymptotically absorbed on the **shared** $\eta\ge1/u$ domain, but its simpler exact bound and broader fine-window cases remain useful. The original HERON13/09 proof used a **noninjective** Dyck code; the terminal-$\mathsf U$ repair is essential. HERON13/10's valid $600^j$, $1/252$ repair is weaker on the same scope and need not be separately promoted. These are successive proofs/strengthenings of **one** integer-factor budget.

**Open boundary.** This theorem does **not** show $\mathcal Z_{u,z}=\varnothing$, prohibit a singleton endpoint zero, force a contradictory *upper* exception population or establish integer-cycle likelihood. The hard survivor can have $N$ of positive linear order; any future exclusion needs a *separately proved* genuine-cycle upper constraint incompatible with (IAQH-R14.9), or a target-sensitive long-middle integer-genealogy obstruction on the same word/root. The $\eta<1/u$ branch and finite-row coverage remain separate.

**Source map:** Original defect-tolerant statement [HERON13/09](../coordination/rounds/cr13/2026-10-09-cr13-HERON13-09-work.md), **proof encoding falsified**; valid weaker [HERON13/10](../coordination/rounds/cr13/2026-10-09-cr13-HERON13-10-work.md); exact terminal-delimiter repair [OTTER13/08](../coordination/rounds/cr13/2026-10-09-cr13-OTTER13-08-rev.md), independently checked [ORCA13/15](../coordination/rounds/cr13/2026-10-09-cr13-ORCA13-15-rev.md) and [KITE13/22](../coordination/rounds/cr13/2026-10-09-cr13-KITE13-22-rev.md). Independent final insertion review: KITE13/26; the Catalan notation repair preserves its accepted proof.

## Open boundary

R2–R3 specify an exact integer-attainment problem, not an exclusion of its
legal solutions. R6 forces complexity but does not control its weighted mass
modulo $D_*$. Neither result proves the other impossible. Fixed-scale
[rare-return local mechanicality](IA-rare-return-results.md#iarr-r5--conditional-asymptotic-local-mechanicality)
does not supply such a comparison: its exceptional set has a different
coordinate and no global weighted-mass bound.

## Source map

- R1–R3: PUMA12/12 MAC, /14 QNF, /18 QIL, /21 SPL and /22 SLD;
  independent HERON12/15 A2-C1–C4, including exact-gcd, zero-mass and
  modulus-one repairs. These are a consolidated equivalent formulation,
  not several independent closure budgets.
- R4: PUMA12/13 QFI with TRA-S135–S137; its selected-subset interface is the
  factor-injection part of KITE12/19 HSO28, reviewed in OTTER12/03 and
  ORCA12/19. No WQH positive-incidence premise is imported.
- R5: KITE12/14 HSO20, independently reviewed in ORCA12/19. The proof above
  uses the weaker always-valid post-run inequality and the strict basin margin.
- R6: ORCA12/19 A4.22–A4.24, composing QFI and HSO20 on one actual target.
- R2.5 and R7: FALCON12/19 QSA1–6, independently reviewed in the final
  HERON12/15 A2-E1–E5. The early-arrival count includes HERON's
  $\tau_*\ge u$ repair. Equivalent root-output formulas are not separately
  promoted as new restrictions.
- Exact source blobs and pruning dispositions are preserved in the linked
  audits and CPR1/02. BISON's target-blind QFC control remains supporting
  method-limit evidence in its source and the completed audit.

- R8–R12: ORCA13/17, independently KITE13/25; R13: RAVEN13/23,
  independently FALCON13/14 and OTTER13/18; R14: HERON13/17,
  independently KITE13/26. See the integration receipt for exact revisions.
