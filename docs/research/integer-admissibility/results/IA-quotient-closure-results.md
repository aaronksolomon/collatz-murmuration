# Integer admissibility — quotient complexity and exact closure

Date: 2026-10-07. Status: canonical, audited algebra and conditional integer-cycle
bounds. This file follows the [results standard](../../results-file-standard.md).
Codes IAQH-R1–R7 are globally scoped; auxiliary symbols are local to this family
and retain the CR12 source notation.

The independent reviews are [HERON12/15, completed A2](../coordination/rounds/cr12/2026-10-07-cr12-HERON12-15-rev.md)
and [ORCA12/19, A4](../coordination/rounds/cr12/2026-10-07-cr12-ORCA12-19-rev.md).
[CPR1/02](../coordination/rounds/cr12/2026-10-07-cr12-CPR1-02-int.md)
records integration, source corrections and the boundary of promotion.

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
