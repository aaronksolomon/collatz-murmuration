# OTTER12/02 private proof — unit-residue primitive minimal spike profiles

Status: analytic control and explicit integer-facing boundary. No research
scan, numerical execution, remote edit, or additional identity.

The construction supplies legal quotient profiles that are simultaneously
primitive, inclusion-minimal in their reduced phase, of large perimeter,
and of unit quotient-cell mass modulo the reduced determinant. A growing
variant also has nearcritical total drift, arbitrarily large rational
states, and perimeter above QFI's weakened quadratic floor. It nevertheless
fails QFI's stronger height-sensitive factor-injection precursor. No claim
of survival of the full integer target is made.

## US0. Exact source scope and prior comparison

The directly read source gate is main
664b3a2dec8861ca94eb2305efd8fc60587efb64:

| Source | Blob | Retained statement |
|---|---|---|
| PUMA12/19 QPA | 4b53d7c4967e44bc17f204a500b65ca66de98e10 | Primitive high-perimeter phase-minimal controls; dyadic divisibility versus downset mass-width certificate |
| PUMA12/20 PDEN | 076ba1220c399e8fa32eb2ee8e169b2b02ca6a26 | Distinguished-target gcd restriction and the explicit question whether primitive minimal high-perimeter profiles can have unit mass residue |
| PUMA12/13 QFI | e46d1bc0019a62c19a0acad396d83533833b99b3 | Full low-height factor-injection test, edit-factor upper bound, and its weaker quadratic perimeter consequence |

PUMA19's displayed TeX has escape damage. This proof uses its mathematical
definitions reconstructed explicitly below and does not copy damaged
formula text. The a=1 quotient-mechanical full-denominator fact is an
existing prior, credited in OTTER QM9 to the ordinary Knight/rotation
mechanism; it is not claimed new here. On coprime quotient rows, QM9
already gives exact baseline normalized gcd one, stronger than merely a
small gcd fraction. The new control concerns the perturbed high-perimeter
profile's cell sum, not that already known baseline denominator.

## US1. Rows and the isolated-spike height profile

Fix coprime integers v,kappa with

~~~math
\frac12<\frac\kappa v<\frac35,\qquad
A:=2^{v+\kappa}>B:=3^v.
\tag{US1}
~~~

For an integer t>=1, set

~~~math
u=tv+1,\qquad k=t\kappa+1,\qquad n=u+k=t(v+\kappa)+2,
~~~

~~~math
D=2^n-3^u=4A^t-3B^t>0.
\tag{US2}
~~~

Take alphabet gcd a=1. Thus Q=2^a-1=1, the absorbed content C=1,
the reduced determinant D_*=D, and R_sh=1.

Write q_j=floor(jk/u) for 0<=j<=u, and c_j=q_(j+1)-q_j. Define

~~~math
H_j=\begin{cases}
1,&j=iv\text{ for some }1\le i\le t,\\
0,&\text{otherwise},
\end{cases}
\qquad H_0=H_u=0.
\tag{US3}
~~~

The last spike is at tv=u-1. Let

~~~math
b_j=c_j+H_j-H_{j+1},\qquad e_j=1+b_j.
\tag{US4}
~~~

The relevant floor identities, including the terminal exception, are

~~~math
q_{iv}=i\kappa,\qquad q_{iv-1}=i\kappa-1
\quad(1\le i\le t),
~~~

~~~math
q_{iv+1}=i\kappa\quad(1\le i<t),
\qquad q_u=t\kappa+1.
\tag{US5}
~~~

For the first identity, (iv)k/u=i*kappa+i(v-kappa)/(tv+1), with the
last term strictly between zero and one. The inequality
i(v-kappa)<t*kappa+1, a consequence of kappa>v/2, puts the preceding
floor one lower. For i<t, the next numerator increment remains below
tv+1; at i=t it is exactly tv+1. This proves all of US5.

At the edge entering each spike, c=1 and the height rises by one, so
b=0. At a nonterminal spike's exit, c=0 and b=1. At the terminal
spike's exit, c=1 and b=2. All other edges have b=c in {0,1}.
Hence the profile is legal, and

~~~math
\boxed{b_{u-1}=2\text{ is unique};\quad b_j\in\{0,1\} (j<u-1).}
\tag{US6}
~~~

The symbol 2 occurs exactly once, so the cyclic b word has least period
u, as does e=1+b. Its sum is k, and the number of symbols b=1 is
k-2=t*kappa-1>0. Thus the actual exponent-gap gcd is exactly one,
not merely a declared quotient parameter.

Every subset of the isolated spikes is also legal: removing a spike
replaces its modified entry/exit pair by the original nonnegative
mechanical pair. The full profile has

~~~math
\boxed{H_{\max}=1,\qquad C_q=\#\{j:H_j\ne H_{j+1}\}=2t.}
\tag{US7}
~~~

## US2. The cell sum is a geometric series and a unit modulo D

For a=1 the occupied cell at j=iv has exact QNF weight

~~~math
\omega_i=2^{iv+q_{iv}-1}3^{u-1-iv}
=\frac{A^i}{2}B^{t-i}.
~~~

Therefore

~~~math
\boxed{
S(H)=\frac A2\sum_{i=0}^{t-1}A^iB^{t-1-i}.
}
\tag{US8}
~~~

Let G_t denote the displayed geometric sum. Since D is odd and prime
to three, A/2 and B are units modulo D. If d divides both S(H) and D,
then d divides G_t. The exact identity

~~~math
(A-B)G_t=A^t-B^t
~~~

then gives d|(A^t-B^t). But

~~~math
D-4(A^t-B^t)=B^t,
~~~

so d|B^t. Its coprimality with D forces d=1. No division by A-B
modulo D has been used. Thus

~~~math
\boxed{\gcd(S(H),D_*)=\gcd(S(H),D)=1.}
\tag{US9}
~~~

This holds for every t under US1, whether or not gcd(u,k)=1.

## US3. A direct downset phase-minimality certificate

For any spike subprofile K<=H, its cumulative exponent is

~~~math
E_K(j)=j+q_j-K_j.
~~~

The rooted affine numerator is

~~~math
\rho(K)=\sum_{j=0}^{u-1}2^{E_K(j)}3^{u-1-j}.
~~~

If rho_0 denotes the mechanical baseline K=0, then directly, term by
term,

~~~math
\rho(K)=\rho_0-S(K)>0.
\tag{US10}
~~~

The inequality follows because the legal positive exponent word has a
positive affine numerator and D>0. Write x_base=rho_0/D.

All spike cell valuations are distinct:

~~~math
v_2(\omega_i)=i(v+\kappa)-1.
~~~

Consequently, for different subprofiles K,K', the earliest differing
spike supplies the unique term of least dyadic valuation. Thus

~~~math
S(K)-S(K')\ne0,\qquad
2^{v+\kappa-1}\mid S(K)-S(K').
\tag{US11}
~~~

This gives scalar injectivity directly; no separate fixed-numerator
decoding assertion is needed for this downset. Also US10 gives

~~~math
|S(K)-S(K')|<\rho_0=x_{\rm base}D.
\tag{US12}
~~~

If the difference were zero modulo D, its nonzero quotient by D would
be divisible by 2^(v+kappa-1), since D is odd. Therefore

~~~math
\boxed{2^{v+\kappa-1}>x_{\rm base}}
\tag{US13}
~~~

makes the reduced phase map S(K) mod D injective on the entire downset.
Each member is then inclusion-minimal in its own phase fiber, because
every strict lower profile is still in that same downset. This is the
QPA dyadic-width mechanism specialized and proved directly for these
isolated cells.

Put

~~~math
R_t=(2^{n/u}-3)^{-1},\qquad
R_0=(2^{(v+\kappa)/v}-3)^{-1}.
~~~

Since q_j<=jk/u, comparison of the baseline numerator with a geometric
sum proves

~~~math
\rho_0\le
\sum_{j=0}^{u-1}3^{u-1-j}(2^{n/u})^j=D R_t.
~~~

Moreover n/u>(v+kappa)/v. Hence

~~~math
\boxed{x_{\rm base}\le R_t<R_0.}
\tag{US14}
~~~

No canonical-minimum assertion is needed for this baseline upper bound.

## US4. An explicit infinite fixed-base control

Take v=41 and kappa=24. Then

~~~math
A=2^{65},\quad B=3^{41},\quad
A-B=420491770248316829>2^{58}.
~~~

If y=2^(65/41), the power-difference factorization and y<4 give

~~~math
R_0=
\frac{\sum_{j=0}^{40}y^{40-j}3^j}{A-B}
<\frac{41\,4^{40}}{2^{58}}
=41\,2^{22}<2^{28}<2^{64}.
\tag{US15}
~~~

The earliest occupied cell valuation is 64. Thus US13 holds for every
t>=1. A sharper but unnecessary estimate follows by bounding the sum
by 41*A: R_0<41*2^7<2^13.

Any common divisor of 41t+1 and 24t+1 divides 17. Reduction modulo17
shows

~~~math
\gcd(41t+1,24t+1)=1
\quad\Longleftrightarrow\quad t\not\equiv12\pmod{17}.
~~~

Taking t a positive multiple of 17 therefore supplies infinitely many
quotient-coprime rows. Their slope k/u lies in (1/2,3/5), since
t(3v-5*kappa)=3t>2.

This fixed-base family has perimeter 2t proportional to u, but bounded
rational state range. It does not retain the strong large-cycle basin
floor or bounded nearcritical total drift as t grows. In particular,
ordinary integer distinct-state capacity already defeats it at large t.
It is an explicit algebraic control of US6, US9 and US13 only.

## US5. A growing nearcritical row family

Let alpha=log_2(3/2). It is irrational by unique prime factorization,
and 7/12<alpha<3/5. Choose an infinite sequence of reduced upper
continued-fraction convergents satisfying

~~~math
\alpha<\frac\kappa v<\alpha+\frac1{v^2}.
\tag{US16}
~~~

The elementary continued-fraction theorem gives infinitely many such
upper convergents: convergents alternate around an irrational, are
coprime, and have error less than the reciprocal square of their
denominator. For all sufficiently large terms they also satisfy US1.

Now take

~~~math
t=v-\kappa.
\tag{US17}
~~~

Every common divisor of u=tv+1 and k=t*kappa+1 divides
v-kappa=t, whereas u=1 modulo t. Therefore gcd(u,k)=1 automatically.
Also

~~~math
t/v\longrightarrow1-\alpha,\qquad
u\sim(1-\alpha)v^2.
\tag{US18}
~~~

The total logarithmic drift is

~~~math
\tau:=n-u\log_2 3
=tv(\kappa/v-\alpha)+(1-\alpha),
~~~

and the convergent error gives

~~~math
\boxed{1-\alpha<\tau<2(1-\alpha).}
\tag{US19}
~~~

Thus tau remains in the fixed positive interval (2/5,5/6). The actual
row slope k/u tends to alpha from above and is eventually below 3/5.

Since

~~~math
R_t=\frac1{3(2^{\tau/u}-1)},
~~~

elementary bounds on 2^x-1 show R_t=Theta(u). For example, convexity
gives 2^x-1<=x for 0<=x<=1, and exp(y)-1>=y with ln2>1/2 gives

~~~math
\frac u3<R_t<\frac{5u}{3}.
\tag{US20}
~~~

In particular x_base<=R_t=O(v^2), while 2^(v+kappa-1) grows
exponentially in v. Hence US13 holds on all sufficiently large terms:
the full spike downset is phase-injective and every member is
inclusion-minimal. The unit-residue conclusion US9 is unchanged.

## US6. Rational state floor and the exact quadratic-perimeter comparison

The positive exponent word has the unique positive rational periodic
solution X_j=rho_j/D. Every numerator is odd and prime to three, so
the state denominator is prime to six and each prescribed exponent is
its exact 2-adic accelerated exponent. The unique symbol3 in e makes
this actual rational itinerary primitive; repeated states would force
equal future itineraries and contradict that primitivity.

Extend q periodically by q_(j+u)=q_j+k and H periodically. At every
temporal rotation i, the first ell exponents have total

~~~math
E_i(\ell)=\ell+q_{i+\ell}-q_i+H_i-H_{i+\ell}.
~~~

The floor discrepancy is strictly between minus one and one, and
|H_i-H_(i+ell)|<=1. Thus

~~~math
\ell n/u-2<E_i(\ell)<\ell n/u+2.
~~~

Comparing each rotated numerator with the same geometric sum gives

~~~math
\boxed{R_t/4<X_i<4R_t\quad\text{for every phase}.}
\tag{US21}
~~~

On the growing family, all rational states therefore exceed every fixed
state floor eventually; by US20 they exceed u/12. This includes any
specified fixed numerical basin floor. It does not make them integers.

QFI uses lambda=log_3 2=1/(1+alpha), not the varying row ratio u/n.
Its quadratic lower bound for C_q+1 is smaller than
sqrt((u-1)/lambda) when a=1. Our perimeter C_q=2t satisfies

~~~math
\frac{\lambda C_q^2}{u-1}
=\frac{4\lambda t}{v}
\longrightarrow\frac{4(1-\alpha)}{1+\alpha}>1,
\tag{US22}
~~~

where the last inequality is exactly alpha<3/5. Thus the growing
family eventually lies above QFI's weakened quadratic perimeter floor.

This verifies the stated geometric and row-scale controls. It must not
be substituted for QFI's stronger height-sensitive factor-injection
condition, which this same family fails.

## US7. The stronger retained integer test rejects the growing family

Here H_max=1 and a=1, so the original canonical height also has maximum
one. More directly, US21 already bounds every rational state by 4R_t,
with R_t=Theta(u). Put

~~~math
\ell=\left\lceil\log_3(4R_t)\right\rceil=O(\log u).
~~~

If these states were integers, any two phases sharing an incoming
length-ell exponent word would have difference divisible by 3^ell.
Distinctness and 0<X_i<4R_t<=3^ell make that impossible. Hence an
integral primitive realization would require u distinct incoming factors.

But the exponent word differs from its mechanical binary baseline only
at the 2t height-change edges. QFI's retained edit-factor bound gives

~~~math
p_e(\ell)=p_b(\ell)\le\ell+1+2t\ell.
~~~

Since t=Theta(sqrt(u)),

~~~math
\boxed{
p_e(\ell)=O(\sqrt u\log u)<u
}
\tag{US23}
~~~

for all sufficiently large family members. This contradicts integer
factor injection. The argument is exactly the stronger QFI precursor,
credited to PUMA13 and its TRA genealogy inputs, rather than a new
exclusion theorem.

For a=1 the distinguished target is T=rho_0 mod D. Attaining it would
mean S(H)=rho_0 mod D, hence rho(H)=0 mod D. The numerator recurrence,
with D prime to six, would then make every rational state an integer.
Therefore US23 also shows that the growing controls miss the distinguished
target on all sufficiently large terms.

The family thus accommodates the unit-gcd invariant, primitivity,
phase-minimality, nearcritical row drift, arbitrarily large rational
state floors and the weakened quadratic perimeter inequality. It does
not accommodate the full height-sensitive factor-injection requirement,
and it does not occupy the distinguished target phase.

## US8. Exact contribution and regrouping boundary

PUMA19 already supplies primitive high-perimeter phase-minimal atoms.
US8–US9 add an explicit cell geometry whose phase residue is a unit:
the geometric sum is eliminated against 4A^t-3B^t by the coefficient
identity 4-3=1. This answers the narrow target-blind unit-residue control
question posed in PUMA20.

It does not answer PUMA20's stronger question of attaining the
distinguished target. The growing construction deliberately keeps its
strongest failed integer prerequisite visible. The remaining useful
discriminator must retain unbounded height together with sufficient
factor complexity and distinguished-target incidence; perimeter and
unit residue alone do not encode those conditions.

Return state: proof complete; final noncoauthor saved-text audit requested.
No remote publication or numerical family search has been attempted.
