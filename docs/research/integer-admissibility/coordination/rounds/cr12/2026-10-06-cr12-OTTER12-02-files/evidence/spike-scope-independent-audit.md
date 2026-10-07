# OTTER12/02 independent scope receipt — explicit spike-family state floor

Private independent analytic check of the quantitative scope guards requested
by root. No remote write, identity claim, research computation, or scan.
This receipt checks the bounds below; it does not duplicate or independently
certify the companion spike construction's endpoint, unit-target, or
phase-minimality proof.

## SS1. Row and profile conventions

For a positive integer t, retain
~~~math
u=41t+1,\qquad k=24t+1,\qquad n=u+k=65t+2.
~~~
Write
~~~math
A=2^{65}=36893488147419103232,\quad
B=3^{41}=36472996377170786403,
~~~
~~~math
\Delta=A-B=420491770248316829>0.
~~~
Then
~~~math
D=2^n-3^u=4A^t-3B^t>0.
~~~
Set
~~~math
c_j=\left\lfloor\frac{(j+1)k}{u}\right\rfloor-
    \left\lfloor\frac{jk}{u}\right\rfloor,\qquad
e_j=1+c_j+H_j-H_{j+1},
~~~
with periodic H, taking values in {0,1}. The proposed profile has
$H_{41i}=1$ for $1\le i\le t$ and H=0 elsewhere. In particular $H_0=0$.

The state-floor argument below actually applies to any legal positive-exponent
profile with $0\le H\le1$. Legality of the stated spike word and its exact
alphabet gcd are part of the companion construction; they are not inferred
solely from the displayed range of H.

For this row define
~~~math
R_t=\left(2^{n/u}-3\right)^{-1},\qquad
\alpha_0=2^{65/41},\qquad R_0=(\alpha_0-3)^{-1}.
~~~
Here R_0 denotes the limiting row radius, not the t=0 member of the family.

## SS2. Every rational phase exceeds R_t/4

Fix any rotation q and let
~~~math
E_q(j)=\sum_{\ell=0}^{j-1}e_{q+\ell},
\qquad E_q(0)=0.
~~~
Telescoping the height and mechanical terms gives
~~~math
E_q(j)
=j+\left\lfloor\frac{(q+j)k}{u}\right\rfloor
 -\left\lfloor\frac{qk}{u}\right\rfloor
 +H_q-H_{q+j}.
~~~
The difference of floors is strictly greater than $jk/u-1$, and
$H_q-H_{q+j}\ge-1$. Therefore, uniformly in the rotation and prefix,
~~~math
\boxed{E_q(j)>j\,n/u-2.}
\tag{SS1}
~~~
This also holds at j=0. The floors are evaluated on an integer lift of the
phase, while H is periodic, so the argument remains valid for prefixes
crossing the phase seam.

The unique rational state at that rotation has the usual affine numerator
~~~math
X_q=\frac1D\sum_{j=0}^{u-1}3^{u-1-j}2^{E_q(j)}.
~~~
Using SS1 term by term yields
~~~math
X_q>
\frac1{4D}\sum_{j=0}^{u-1}3^{u-1-j}
       \left(2^{n/u}\right)^j
=\frac1{4D}
 \frac{2^n-3^u}{2^{n/u}-3}.
~~~
Hence
~~~math
\boxed{X_q>R_t/4\quad\text{at every phase}.}
\tag{SS2}
~~~
This is a full rational-state floor, not merely a bound at the displayed
root. It does not establish integrality.

## SS3. The requested limiting bound, with exact integer comparisons

Strict Bernoulli gives
~~~math
(3+1/1028)^{41}
=B(1+1/3084)^{41}
>B(1+41/3084).
~~~
The needed integer comparison is
~~~math
3084\Delta
=1296796619445809100636
<
1495392851464002242523
=41B.
~~~
Thus $B(1+41/3084)>A$, so
~~~math
\alpha_0<3+1/1028,\qquad
\boxed{R_0>1028.}
\tag{SS3}
~~~

Also
~~~math
\frac nu=\frac{65}{41}+
\frac{17}{41(41t+1)}.
\tag{SS4}
~~~
The correction decreases to zero. Therefore $R_t$ increases strictly
to R_0, and SS3 alone proves the existence of an eventual full floor
$X_q>257$. No decimal approximation of R_0 is needed.

## SS4. An explicit sufficient threshold: t>=512

One slightly stronger Bernoulli comparison makes the threshold explicit:
~~~math
3300\Delta
=1387622841819445535700
<
1495392851464002242523
=41B.
~~~
Consequently
~~~math
(3+1/1100)^{41}
>B(1+41/3300)>A,
\qquad
\alpha_0<3+1/1100.
\tag{SS5}
~~~

Let
~~~math
\varepsilon_t=\frac{17}{41(41t+1)}.
~~~
For t>=512,
~~~math
0<\varepsilon_t<
\frac{17}{1681t}
\le\frac{17}{860672}
<
\frac{72}{1028\cdot3301}.
\tag{SS6}
~~~
The last exact comparison is
~~~math
17\cdot3393428=57688276
<
61968384=72\cdot860672.
~~~
For $0\le\varepsilon\le1$, convexity of $2^\varepsilon$ places its
graph below the chord joining its values at 0 and 1:
$2^\varepsilon\le1+\varepsilon$.
Using SS4--SS6,
~~~math
2^{n/u}
=\alpha_0\,2^{\varepsilon_t}
<
(3+1/1100)(1+\varepsilon_t)
<
3+1/1028.
~~~
Indeed
~~~math
\frac{3+1/1028}{3+1/1100}-1
=\frac{72}{1028\cdot3301}.
~~~
Therefore
~~~math
\boxed{
t\ge512\quad\Longrightarrow\quad
R_t>1028,\quad \min_qX_q>257.
}
\tag{SS7}
~~~
These are symbolic inequalities and exact integer products, not a search
over t or a numerical experiment.

## SS5. Primitive rows, period size and slope

The determinant identity
~~~math
41k-24u=17
~~~
shows that $\gcd(u,k)$ divides 17. If t is a multiple of 17, then
u and k are both 1 modulo 17, so
~~~math
\boxed{\gcd(u,k)=\gcd(u,n)=1.}
\tag{SS8}
~~~
More exactly, the gcd is 17 precisely when $t\equiv12\pmod{17}$, and
is one otherwise; only the sufficient multiple-of-17 subsequence is needed.

Thus taking
~~~math
\boxed{t=17m,\qquad m\ge31}
\tag{SS9}
~~~
simultaneously gives t>=527>512, the full floor SS7, primitive row data,
and u>=512. The last period-size condition is far weaker than this choice.
This is an explicit infinite parameter subsequence; it is not a claim about
availability of genuine integer cycles.

For every t>=1,
~~~math
\frac{k}{u}<\frac35
\quad\Longleftrightarrow\quad
120t+5<123t+3,
~~~
which holds. Also $12k-7u=t+5>0$, so $k/u>7/12$.
Positivity D>0 already gives the exact slope inequality
$k/u>\log_2(3/2)$. No fixed-FR premise is imported.

Coprime row data is the arithmetic primitivity premise required by the
quotient-mechanical diagnostic. This receipt does not substitute that
statement for the companion proof of the modified word's actual least
period or its phase-minimality property.

## SS6. Root upper bound needed in the companion argument

For the baseline quotient-mechanical root,
~~~math
E_{\rm base}(j)=j+\lfloor jk/u\rfloor\le jn/u.
~~~
The same finite geometric sum as before gives
~~~math
X^{\rm base}_0\le R_t.
~~~
For the spike profile $H_0=0$,
~~~math
E_0(j)=E_{\rm base}(j)-H_j\le E_{\rm base}(j),
~~~
and so its displayed root also satisfies
~~~math
\boxed{X_0\le X^{\rm base}_0\le R_t<R_0.}
\tag{SS10}
~~~
No equality between this root and the minimum state is asserted.

A coarse exact upper bound for R_0 suffices. Since $3<\alpha_0<4$,
~~~math
\Delta=\alpha_0^{41}-3^{41}
=(\alpha_0-3)\sum_{j=0}^{40}\alpha_0^{40-j}3^j
<(\alpha_0-3)\,41\,2^{80}.
~~~
Also
~~~math
\Delta=420491770248316829
>288230376151711744=2^{58}.
~~~
Therefore
~~~math
\boxed{R_0<41\cdot2^{22}<2^{28}<2^{64}.}
\tag{SS11}
~~~
This confirms the baseline polynomial/constant bound requested for the
companion phase-minimality comparison. It does not independently prove that
comparison's other ingredients.

## SS7. Exact admitted scope

The explicit subsequence SS9 preserves:

- positive determinant and large period parameter;
- the requested slope bound $k/u<3/5$;
- primitive row data;
- the requested uniform rational-state floor above 257;
- and a displayed-root upper bound below $2^{64}$.

It does **not** preserve the full strong CR12 basin floor $2^{71}$:
SS10--SS11 give $X_0<2^{28}$, and hence the minimum is also below
$2^{28}$. The family is therefore a rational structural diagnostic on the
weaker floor-257 domain, not a control inside every licensed CR12 target
premise.

Its total logarithmic drift is
~~~math
\log_2\Lambda
=n-u\log_2 3
=t(65-41\log_2 3)+(2-\log_2 3).
~~~
The coefficient of t is positive because A>B. Thus total drift grows
linearly; no bounded-total-drift or fixed-FR nearcritical claim is available.

Finally, no integer closure, root/minimum equality, simultaneous realization
of unrelated packets, or full target survivor is supplied by this receipt.
The accepted contribution is the quantitative scope SS1--SS11.

