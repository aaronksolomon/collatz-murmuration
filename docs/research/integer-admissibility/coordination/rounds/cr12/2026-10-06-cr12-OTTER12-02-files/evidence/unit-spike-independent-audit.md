# OTTER12/02 — independent unit-residue spike audit

Private analytic receipt by identity_check for the existing OTTER12 lineage. No remote writes, researcher reservation, numerical experiment, scan, or integer-cycle existence claim. This receipt audits the formulas sent by parent and author independent_structure. A saved-author-text hash will be appended after the final text is available.

## 1. Relevant prior and precise question

Directly read at the pinned source cutoff 664b3a2dec8861ca94eb2305efd8fc60587efb64:

- PUMA12/19, blob 4b53d7c4967e44bc17f204a500b65ca66de98e10, QPA1–3;
- PUMA12/20, blob 076ba1220c399e8fa32eb2ee8e169b2b02ca6a26, PDEN1–3 and its next discriminator.

Their files are under docs/research/integer-admissibility/coordination/rounds/cr12/2026-10-06-cr12-PUMA12-19-work.md and the corresponding -20-work.md.

QPA already constructs primitive inclusion-minimal quotient profiles of large perimeter. Its principal-downset proof combines a dyadic divisor of every mass difference with a strict width bound. That mechanism receives priority here.

PDEN asks whether high-perimeter primitive minimal atoms can also have a mass coprime to the reduced modulus. The spike family supplies exactly that added unit-residue condition. On quotient-coprime rows OTTER's previously audited QM theorem already strengthens PDEN's near-unit distinguished-target condition to an exact unit condition. The family does not identify its unit residue with that distinguished target.

## 2. Generic setup and exact floor calculations

Let v and kappa be positive coprime integers with
~~~math
\frac12<\frac{\kappa}{v}<\frac35,\qquad
A=2^{v+\kappa}>B=3^v.
~~~
For an integer t>=1, put
~~~math
u=tv+1,\quad k=t\kappa+1,\quad n=u+k=t(v+\kappa)+2,
\quad D=4A^t-3B^t>0.
~~~
Use a=1, $q_j=\lfloor jk/u\rfloor$, and the profile
~~~math
H_{iv}=1\quad(1\le i\le t),\qquad H_j=0
\quad\hbox{at all other }0\le j\le u.
~~~
The generic upper-slope condition k/u<3/5 additionally requires
~~~math
t(3v-5\kappa)>2.
\tag{US1}
~~~
It does not follow for every t>=1 solely from kappa/v<3/5. It holds for all t>=1 in the explicit (41,24) family, and eventually in the growing family below.

For 1<=i<=t,
~~~math
\frac{ivk}{u}=i\kappa+\frac{i(v-\kappa)}{tv+1},
~~~
with the last fraction strictly between zero and one. Thus $q_{iv}=i\kappa$.

Also
~~~math
\frac{(iv-1)k}{u}
=i\kappa+
\frac{i(v-\kappa)-t\kappa-1}{tv+1}.
~~~
The last numerator is negative because i<=t and v<2kappa. It is greater than -(tv+1) because $(i+t)(v-\kappa)>0$. Hence $q_{iv-1}=i\kappa-1$.

For i<t,
~~~math
\frac{(iv+1)k}{u}
=i\kappa+
\frac{i(v-\kappa)+t\kappa+1}{tv+1},
~~~
whose last fraction lies in (0,1). Consequently $q_{iv+1}=i\kappa$. For i=t, iv+1=u and $q_u=t\kappa+1$.

## 3. Legality, exact gap gcd, and primitivity

Let
~~~math
b_j=q_{j+1}-q_j+H_j-H_{j+1}.
~~~
Immediately before each spike, the mechanical increment 1 is cancelled by the upward height step, giving b=0. Immediately after each nonterminal spike, the mechanical increment is 0 and the downward height step gives b=1. At the terminal spike j=u-1, the mechanical increment and downward height step are both 1, giving b=2. Elsewhere b is the mechanical 0/1 symbol.

Thus all b are nonnegative, exactly one symbol equals 2, and every other symbol is 0 or 1. The word is legal and primitive because a unique symbol cannot be repeated across a proper temporal period.

Its total is k. It contains k-2=t kappa-1>0 symbols equal to 1, so its exact gap gcd is indeed a=1, not merely a common-divisor declaration. Each isolated height-one spike has one rise and one fall, giving
~~~math
C_q=2t.
\tag{US2}
~~~

Every subset of the spikes is also a legal profile below H. Conversely every integral profile between zero and H is such a subset.

## 4. Exact mass and unit-residue certificate

The single cell at j=iv has mass
~~~math
w_i=2^{iv+q_{iv}-1}3^{u-1-iv}
=\frac{A^i}{2}B^{t-i}.
~~~
Therefore
~~~math
S(H)=\frac A2\sum_{j=0}^{t-1}A^jB^{t-1-j}.
\tag{US3}
~~~
Let $G_t=\sum_{j=0}^{t-1}A^jB^{t-1-j}$. Its elementary geometric identity is
~~~math
(A-B)G_t=A^t-B^t.
~~~
If d divides both S(H) and D, it is coprime to six because D is. Thus A/2 is a unit modulo d and d divides G_t. The geometric identity then gives $A^t\equiv B^t\pmod d$. Substitution in D gives
~~~math
0\equiv 4A^t-3B^t\equiv B^t\pmod d.
~~~
Since B is a unit modulo d, d=1. Hence
~~~math
\boxed{\gcd(S(H),D)=1.}
\tag{US4}
~~~
No division by A-B modulo d is used or licensed.

## 5. Downset injection and phase minimality

Every cell on the spike downset has valuation
~~~math
\nu_2(w_i)=i(v+\kappa)-1\ge v+\kappa-1=:L.
~~~
Hence every difference of two downset masses is divisible by $2^L$.

Two different subsets have unequal scalar mass: at the first differing spike, its dyadic valuation is strictly smaller than every later differing term, so that term cannot cancel. This gives scalar injectivity on this downset directly, without an additional appeal to QLD.

Let xbase be the ordinary mechanical root on this row. For a=1, QNF is
~~~math
\rho(J)=\rho_{\rm base}-S(J)>0
~~~
for every legal profile J. Consequently $0\le S(J)<\rho_{\rm base}=xbase\,D$. If two downset masses have the same residue modulo D, their difference is divisible by $2^LD$, because D is odd. But when
~~~math
xbase<2^L,
\tag{US5}
~~~
its absolute value is strictly less than $2^LD$. It must vanish, so scalar injectivity makes the profiles identical.

Therefore the residue map is injective on the full principal downset [0,H]. Every member of that downset, in particular the full spike profile, is inclusion-minimal in its own residue fiber. This is QPA's width mechanism on the present sparse profile. It does not assert uniqueness among incomparable profiles elsewhere in the lattice.

## 6. Root-scale bound and the explicit (41,24) example

For any ordinary mechanical root, its prefix position satisfies $j_r=\lfloor rn/u\rfloor\le rn/u$, so
~~~math
xbase
=\frac1D\sum_{r=0}^{u-1}2^{\lfloor rn/u\rfloor}3^{u-1-r}
\le \frac1{2^{n/u}-3}
=:R.
\tag{US6}
~~~
Here
~~~math
\frac nu
=\frac{v+\kappa}{v}
+\frac{1-\kappa/v}{tv+1}
>\frac{v+\kappa}{v}.
~~~
Thus $R<R_0:=1/(A^{1/v}-3)$. Factoring A-B gives
~~~math
R_0=
\frac{\sum_{j=0}^{v-1}A^{(v-1-j)/v}3^j}{A-B}
<\frac{vA}{A-B}.
\tag{US7}
~~~

For v=41,kappa=24,
~~~math
A=2^{65},\qquad
A-B=420491770248316829>2^{58}.
~~~
These exact integer inequalities imply
~~~math
R_0<41\,2^7<2^{13}<2^{64}=2^{v+\kappa-1}.
~~~
The parent's looser proposed bound $R_0<41\,2^{22}<2^{28}$ is therefore also valid. US5 holds for every t>=1.

A common divisor of $41t+1$ and $24t+1$ divides
~~~math
41(24t+1)-24(41t+1)=17.
~~~
Both quantities are divisible by 17 exactly when $7t+1\equiv0\pmod{17}$, or $t\equiv12\pmod{17}$. Thus the row is quotient-coprime exactly outside that congruence class.

This example gives an explicit primitive unit-residue minimal atom with arbitrarily large perimeter. Its root ceiling is bounded independently of t and lies below the retained basin floor. Its fixed slope also has total drift growing with t. It is not a retained-basin or bounded-total-drift integer control.

## 7. Growing quotient-coprime bounded-drift family

Let $\alpha=\log_2(3/2)$, and take infinitely many coprime upper convergents satisfying
~~~math
\alpha<\frac{\kappa}{v}<\alpha+\frac1{v^2}.
~~~
Set $t=v-\kappa$, which is positive for sufficiently large v. Write $\delta=\kappa/v-\alpha$ and $\beta=1-\alpha$.

Every common divisor of u=tv+1 and k=t kappa+1 divides $v-\kappa=t$, while u is congruent to 1 modulo t. Thus
~~~math
\gcd(u,k)=1.
~~~
Moreover $u\sim\beta v^2$, and the total logarithmic drift is
~~~math
\tau=n-u\log_2 3=tv\delta+\beta.
~~~
Because $0<\delta<1/v^2$ and $t/v=1-\kappa/v<\beta$,
~~~math
\beta<\tau<2\beta.
\tag{US8}
~~~
In particular its closure drift stays in a positive compact interval, and
~~~math
R=\frac1{3(2^{\tau/u}-1)}=\Theta(u)=\Theta(v^2).
~~~
Since $v+\kappa-1$ grows linearly with v, US5 eventually follows from US6. All unit, primitive, and phase-minimality conclusions therefore persist.

For any phase and prefix length j, the ordinary mechanical floor difference exceeds jn/u-1. The height difference contributes at worst -1 because 0<=H<=1. The actual exponent prefix sum E_j therefore exceeds jn/u-2. Summing its cyclic numerator yields
~~~math
X_{\rm phase}>
\frac1{4D}\sum_{j=0}^{u-1}2^{jn/u}3^{u-1-j}
=\frac R4.
\tag{US9}
~~~
Thus every rational phase eventually clears any fixed positive state floor, including the retained absolute floor. This does not establish denominator-one integrality.

The total drift remains bounded away from zero, so $u\tau\to\infty$. The construction is still outside the fixed-FR small-total-drift regime.

## 8. The displayed quadratic QFI perimeter floor is met

For a=1, put $\lambda=\log_3 2=1/(1+\alpha)$. The positive root of the QFI quadratic in Cq+1 is strictly smaller than $\sqrt{(u-1)/\lambda}$, since the linear coefficient $B_n+1$ is positive.

For the spike family,
~~~math
\frac{C_q^2\lambda}{u-1}
=\frac{4t^2\lambda}{tv}
=4\lambda\,\frac tv
\longrightarrow
\frac{4(1-\alpha)}{1+\alpha}>1.
\tag{US10}
~~~
The final strict inequality follows from $\alpha<3/5$. Hence eventually even Cq, and therefore Cq+1, exceeds that quadratic threshold.

This verifies only the stated scalar perimeter obligation.

## 9. Stronger low-height factor injection still excludes integer realization

The growing control has actual canonical maximum height 1, not height of order Cq. TRA factor injection therefore uses
~~~math
s=\min\{j\ge1:3^j\ge4M\}=O(\log u),
~~~
because $M=xbase\le R=\Theta(u)$. Its quotient word differs from the mechanical word at at most Cq=2t positions. Thus
~~~math
p_b(s)\le s+1+sC_q
=O(\sqrt u\log u)<u
~~~
for sufficiently large u.

If these phases were a least-period positive integer cycle, low-height factor injection would require $u\le p_b(s)$, a contradiction. Accordingly the family does not retain the full integer factor-injection predicate, even though it meets the weaker quadratic perimeter consequence that replaced the true height bound by Hmax<=Cq.

This is a precise surviving boundary, not an unspecified disclaimer. The construction demonstrates that unit residue, primitive temporal word, inclusion-minimality, large perimeter, bounded total drift, and a large rational state floor do not by themselves replace target attainment or the stronger integer injection condition. It is not an accommodation of every PUMA/TRA integer precondition.

## 10. Audit disposition

The generic formulas, exact unit proof, dyadic downset certificate, explicit arithmetic family, growing family, and quadratic-perimeter comparison are accepted with US1 and the scope guards above.

The new information beyond PUMA QPA is the exact unit residue in the same primitive minimal profile. The QPA width mechanism is reused with credit. No equality to the distinguished target, denominator-one cycle, full factor-injection accommodation, selected packet, or common-field construction is claimed.

## 11. Final saved-author-text audit

I read the complete frozen author proof:

/workspace/scratch/1d32c8145f54/otter12-02-unit-residue-spike-control.md

Checked SHA256: a2a4aa33f17ca883297cebb6f46e8f92b28fe5571b7dc23059790a884fdf2c8f.

Checked Git blob: 90f50038985bacea9f3816191a1573084a291e13.

The author's final spacing-only changes were followed by another complete
read of the saved text before recording these hashes.

Author sections US0–US8 and displayed equations US1–US23 are accepted.
No literal repair is required. The generic construction does not assert
that every resulting small-t row has k/u<3/5; that slope is checked
separately in its explicit and growing branches, consistently with US1
of this receipt.

In addition to the derivations above, I checked the saved author's
explicit bounds u/3<R_t<5u/3. They follow from
2/5<tau<5/6, convexity 2^x-1<=x on [0,1], and
exp(y)-1>=y with log(2)>1/2. The strict phasewise upper bound
X_i<4R_t follows from the other side of the same floor-discrepancy
calculation used for the lower bound in this receipt.

The author's rational-itinerary statement is valid: each rotated numerator
is odd and prime to three, D is prime to six, and the recurrence gives
the exact 2-adic outgoing valuation. Thus the unique exponent-three
symbol prevents repeated rational states as well as repeated exponent
words.

Finally the saved proof explicitly concludes that the growing controls
miss the distinguished target on all sufficiently large terms. This
follows from the accepted low-height factor-injection contradiction:
target attainment would make the root integral, rotated-numerator
divisibility would make all states integral, and primitivity would then
give the forbidden integer injection. This is a proved failure of the
control at the strongest retained prior, not an untested omission.

The final changed-prior check of PUMA21–22 is recorded separately in
otter12-02-puma21-22-changed-prior-review.md. Neither source supplies
the high-perimeter unit-residue spike control, and neither alters its
explicit factor-injection failure.
