# OTTER12 / 02 — independent successor-floor and selected-window audit

## Accepted claims and scope

The successor-floor strengthening, general depth formula, and root's two
new finite-window constants are independently accepted analytically. This
receipt initially audited the formulas exchanged with root and
independent_structure. The subsequent full saved-text audit is recorded in
Section 7 below. No research experiment, enumeration, remote edit, or identity claim
was performed.

Use one actual positive odd cycle with minimum $m\ge257$, total
$z=\sum_t(e_t-1)$, $s=z/u<3/5$, and the licensed third-shell tiling by
`1110` and `11110`. Every positive gap is at least $a$, as it is when
the alphabet-gap gcd equals $a$. Let

~~~math
R=(2^{(u+z)/u}-3)^{-1},\quad
H=\sum_tX_t^{-1},\quad J=\sum_t(X_t+1)^{-1},
\quad\mathcal W=\sum_t\log(1+1/(3X_t)).
~~~

For $k\ge1$, the selected depth cell is

~~~math
I_k=\{t:d_t^{(3)}=1,\ e_{t-k}=\cdots=e_t=1\}.
~~~

In particular $I_1$ is the already audited exact incoming/outgoing-one
cell. A bound inside $X\le cR$ refers to that exact cell in that window.
For $c=100$ or $c=1$, it is **not** a strong-extreme conclusion.

## 1. Successor-floor bound

For a non-one branch, write $Y=X_{t+1}\ge m$ and $q=2^{e_t}$. The
actual branch equation gives

~~~math
X_t=(qY-1)/3,
\qquad
\frac{J_{t+1}}{J_t}
=\frac{qY+2}{3(Y+1)}.
~~~

For $q>2$, this ratio increases with $Y$ and with $q$. Since
$e_t\ge a+1$,

~~~math
\frac{J_{t+1}}{J_t}\ge
\eta'_a(m):=\frac{2^{a+1}m+2}{3(m+1)}.
\tag{SF1}
~~~

This uses the actual successor minimum, already part of the same-cycle
hypotheses. It is stronger than substituting the minimum only into the source
state formula; no extra lower-bound premise is being introduced.

Let $J_N$ be the shifted mass at non-one sources. The one-branch ratio is
exactly $2/3$. Stationarity gives

~~~math
0=\sum_t(J_{t+1}-J_t)
\ge-\tfrac13(J-J_N)+(\eta'_a(m)-1)J_N.
~~~

Since

~~~math
3\eta'_a(m)-2=\frac{m(2^{a+1}-2)}{m+1},
~~~

we obtain

~~~math
\boxed{J_N\le\frac{m+1}{m(2^{a+1}-2)}J.}
\tag{SF2}
~~~

The direction is an upper bound on non-one source mass. It remains valid with
consecutive non-one branches and does not assume one non-one source per run.

## 2. Depth-dependent selected shifted mass

Put $\rho=2/3$. In a maximal one-run of length $B$, write its start
weight as $J_0$ and the first non-one source weight as
$J_{\rm exit}=\rho^BJ_0$. Positions eligible for $I_k$ are $j\ge k$.
Their unselected-zero mass is at most
$\rho^kJ_0/(1-\rho^4)$, because zeros are at least four positions apart.
Thus this run's selected mass is at least

~~~math
\frac{114}{65}\rho^kJ_0-3J_{\rm exit}.
~~~

If $B\le k$, the right side is negative, so the same lower bound remains
valid for the empty eligible portion. The exact one-run total is
$3(J_0-J_{\rm exit})$. Summing over runs, and using that their distinct
exit sources form a subset of non-one sources, gives

~~~math
\boxed{
J(I_k)\ge A_kJ-(3-2A_k)J_N,
\qquad A_k=\frac{38}{65}\left(\frac23\right)^k.
}
\tag{SF3}
~~~

The coefficient of the exit sum is negative, which is why replacing it by
the upper bound $J_N$ has the stated inequality direction.

## 3. Window tails and the positivity guard

Let $\Gamma=585/211$. The finite selected-tail argument independently
audited in `otter12-02-selected-tail-independent-audit.md` gives, for each
one-run, selected shifted mass above $cR$ strictly below
$\Gamma/(cR+1)$. Its proof extends only comparison weights past the actual
run, so it remains valid if the first forced zero lies beyond the finite tail.
The deeper cell $I_k$ is a subset of those selected positions.

The number of maximal one-runs is at most $z/a$. Using $H\ge u/R$,

~~~math
J(I_k\cap\{X>cR\})
<\frac{\Gamma z}{a(cR+1)}
<\frac{3\Gamma}{5ac}H.
\tag{SF4}
~~~

Substitute (SF2) in (SF3). Before replacing $J$ by
$mH/(m+1)$, its coefficient must be positive. Define

~~~math
F_{a,k}(m)=\frac{m}{m+1}A_k-
\frac{3-2A_k}{2^{a+1}-2},
~~~

~~~math
\delta_{a,k}(m,c)=F_{a,k}(m)-\frac{3\Gamma}{5ac}.
\tag{SF5}
~~~

If $\delta_{a,k}(m,c)>0$, then the preceding coefficient of $J$ is
positive automatically. Therefore

~~~math
\boxed{
H(I_k\cap\{X\le cR\})>
\delta_{a,k}(m,c)H.
}
\tag{SF6}
~~~

The strictness follows from the strict upper-tail bound; the endpoint
$X=cR$ belongs to the low window. If only the global statement is needed,
$F_{a,k}(m)>0$ similarly gives $H(I_k)\ge F_{a,k}(m)H$, sufficient for
the strict comparisons below.

For fixed $k$, the displayed coefficients increase with $m$, and the
window coefficient increases with $a$. Thus their evaluations at the
smallest stated $m,a$ prove the corresponding at-least branches.

## 4. The previously uncovered $a=2$ branch

For $k=1$,

~~~math
A_1=76/195,\qquad3-2A_1=433/195.
~~~

At $m=257,a=2$, the global coefficient is exactly

~~~math
F_{2,1}(257)
=\frac{76}{195}\frac{257}{258}-\frac{433}{195\cdot6}
=\frac{913}{50310}.
~~~

Since $913\cdot56=51128>50310$,

~~~math
\boxed{a\ge2:\quad H(I_1)>H/56.}
\tag{SF7}
~~~

For the finite window $c=100$, the subtracted tail coefficient is
$351/42200$, and

~~~math
\delta_{2,1}(257,100)
=\frac{913}{50310}-\frac{351}{42200}
=\frac{2086979}{212308200}.
~~~

The exact comparison

~~~math
2086979\cdot102=212871858>212308200
~~~

proves

~~~math
\boxed{a\ge2:\quad H(I_1\cap\{X\le100R\})>H/102.}
\tag{SF8}
~~~

This includes $a=2$ itself. It does not select the strong-low threshold
$(4R-1)/5$, and it does not imply any strong-extreme label.

## 5. The $a\ge5$ window at $R$

At $m=257,a=5$,

~~~math
F_{5,1}(257)
=\frac{76}{195}\frac{257}{258}-\frac{433}{195\cdot62}
=\frac{109927}{311922}.
~~~

For $c=1$, subtracting $351/1055$ gives

~~~math
\delta_{5,1}(257,1)
=\frac{6488363}{329077710}.
~~~

Since

~~~math
6488363\cdot51=330906513>329077710,
~~~

we obtain

~~~math
\boxed{a\ge5:\quad H(I_1\cap\{X\le R\})>H/51.}
\tag{SF9}
~~~

This threshold is still distinct from the strong-low threshold. The result
retains the exact third-shell/incoming-one/outgoing-one selector, but not the
strong-extreme label from a different theorem.

## 6. Logarithmic shares and retained genealogy

The pointwise inequalities

~~~math
\log(1+1/(3X))>\frac1{3X+1}
\ge\frac{m}{3m+1}\frac1X,
\qquad \mathcal W<H/3
~~~

convert a harmonic fraction $1/q$ to a logarithmic fraction greater than
$771/(772q)$ on $m\ge257$. The comparisons

~~~math
771\cdot103>772\cdot102,\qquad
771\cdot52>772\cdot51
~~~

give

~~~math
\boxed{a\ge2:\quad
\mathcal W(I_1\cap\{X\le100R\})>\mathcal W/103,}
~~~

~~~math
\boxed{a\ge5:\quad
\mathcal W(I_1\cap\{X\le R\})>\mathcal W/52.}
\tag{SF10}
~~~

For the depth cell, the $k$ actual incoming one-branches give
$X_t+1=(3/2)^k(X_{t-k}+1)$. If the same cycle has shifted lattice factor
$G$, then $G$ is odd: a non-one source is $1\pmod4$, so its
$(X+1)/2$ is odd. Such a source exists because an all-one positive cycle
would strictly increase at every step. The ordinary $2G$ divisibility transports to
$3^kG\mid X_t+1$. The current exponent-one branch gives
$4\mid X_t+1$, hence the full exact-cell modulus
$4\cdot3^kG\mid X_t+1$. This is a same-cycle genealogy consequence,
not a fresh independent density charge.

The mass theorem itself requires no lower bound on $G$. It gives a
compulsory selected population; comparison with capacity must retain the
specific window and the exact selector. No row exclusion or strong-extreme
conclusion is asserted here.

## 7. Full saved-text audit of the depth hierarchy

I subsequently read the complete saved source
`otter12-02-depth-selected-low.md`, including DL0–DL20, both its original
weaker source-floor estimates and the stronger successor-floor branches.
The checked source has SHA-256

`c6e6e0eb1ee8c4218bb2cd1911b7194ecde03ebbe7ad8cd2764bdd99633b09c7`.

**The full displayed proof is accepted; no repair is needed.** The following
are the additional independently checked branch calculations requested by root.

For $k=2,a\ge9$, the strong-low coefficient is bounded below by

~~~math
\frac{19532}{75465}-\frac{1451}{597870}-\frac{195}{844}
>\frac{2588-25-2311}{10000}
=\frac{252}{10000}>\frac1{40}.
~~~

The positive cross-product margins for the three term comparisons are,
respectively, $16580$, $436750$, and $484$. The last comparison uses
$252\cdot40=10080>10000$.

For $k=3,a\ge13$, the three term bounds are

~~~math
\frac{39064}{226395}>\frac{17250}{100000},\qquad
\frac{4657}{28750410}<\frac{17}{100000},\qquad
\frac{1755}{10972}<\frac{15996}{100000}.
~~~

Their positive cross-product margins are $1086250$, $23056970$, and
$8112$. Thus the coefficient is greater than
$1237/100000>1/81$, since $1237\cdot81=100197$.

For $k=3,a\ge14$, the first bound is unchanged. The non-one correction
is $4657/57504330<1/10000$, with positive cross-product margin
$10934330$. The tail satisfies
$1755/11816<14853/100000$, with margin $3048$. Hence the coefficient
is greater than $2387/100000>1/42$, since $2387\cdot42=100254$.

Therefore the saved source's stronger depth table is accepted:

| Actual retained incoming one-depth | Alphabet branch | Cutoff | Harmonic share | Logarithmic share |
|---|---|---|---|---|
| $k=2$ | $a\ge9$ | $X\le L_R$ | $>1/40$ | $>1/41$ |
| $k=3$ | $a\ge13$ | $X\le L_R$ | $>1/81$ | $>1/82$ |
| $k=3$ | $a\ge14$ | $X\le L_R$ | $>1/42$ | $>1/43$ |

The logarithmic comparisons all follow from $771/772$: for the harmonic
denominators $q=40,81,42$, the positive cross-product margin in
$771(q+1)>772q$ is $771-q$.

The weaker displayed DL11/DL12 source-floor fractions were also checked:
their unreduced cross-products, the $1/46$ and $1/49$ conclusions, and
their logarithmic conversions are valid. They are retained as weaker prior
forms, not independent populations whose masses can be added.

The claimed smallest integer alphabet thresholds for this coefficient are
also correct. At $a=8$, the tail alone exceeds $A_2$, by the comparison
$1026675>1026304$. At $a=12$, it exceeds $A_3$, by
$3080025>3078912$. Smaller $a$ only worsens that comparison. This checks
the positivity thresholds of this specific bound, without excluding cycles
on the nonpositive branches.

## 8. Exact depth tradeoff and final scope checks

In DL16 let $D_a=2^{a+1}-2$ and $c_m=m/(m+1)$. Directly expanding the
strong-low coefficient gives

~~~math
\widehat\delta_{a,k}
=\frac{38}{65}\left(c_m+\frac2{D_a}\right)(2/3)^k
-\left(\frac3{D_a}+\frac{1755}{844a}\right).
~~~

Thus the saved definitions

~~~math
U=\frac{38}{65}(c_m+2/D_a),\qquad
V=3/D_a+1755/(844a)
~~~

are exact, and $\widehat\delta_{a,k}=U(2/3)^k-V$. Since $U,V>0$,
only finitely many depths have a positive coefficient for fixed $a,m$.
Moreover

~~~math
3^{k+1}\widehat\delta_{a,k+1}
-3^k\widehat\delta_{a,k}
=3^k\bigl(U(2/3)^k-2V\bigr).
~~~

This proves the stated spacing-adjusted increase criterion, with its sign
and factor of two correct. The saved text appropriately withholds a claim
that this scalar comparison computes the actual finite progression capacity.

The full-text scope checks also pass: the cells retain at least $k$ past
one-edges, not exact maximal incoming depth; they are nested; the stronger
$4\cdot3^kG$ progression uses actual genealogy; the minimum-derived lower
bound belongs to the same selected source; and the finite capacity set is
explicitly an overapproximation. DL17–DL20 correctly keep the $100R$ and
$R$ windows separate from the strong-low cutoff $L_R$.
