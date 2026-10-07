# OTTER12/02 private receipt — a depth hierarchy of the same low selected cell

Status: analytic derivation and independent audit of root's proposed
extension, followed by the stronger actual-successor-floor refinement.
No new identity, remote write, research scan, or numerical execution.
The few constants below are checked by displayed rational arithmetic.

The strongest explicit consequences in this receipt, all with m>=257,
are:

| Retained past one-depth | Alphabet branch | Same-state cutoff | Harmonic share | Logarithmic share |
|---|---|---|---|---|
| k=1 | a>=2 | X<=100R | greater than 1/102 | greater than 1/103 |
| k=1 | a>=5 | X<=R | greater than 1/51 | greater than 1/52 |
| k=2 | a>=9 | X<=L_R | greater than 1/40 | greater than 1/41 |
| k=3 | a>=13 | X<=L_R | greater than 1/81 | greater than 1/82 |
| k=3 | a>=14 | X<=L_R | greater than 1/42 | greater than 1/43 |

The first two cutoffs do not force strong-extreme orientation.

## DL0. Scope and strongest input

Retain one actual nontrivial positive odd integer cycle, its minimum
m>=257, least odd-state period u, exponents e_t, and

~~~math
n=\sum_t e_t=u+z,\qquad s=z/u<3/5.
~~~

Every positive gap e_t-1 is at least a. In particular this holds for
a=gcd_t(e_t-1)>0. Both one and non-one branches occur. Define

~~~math
R=(2^{n/u}-3)^{-1},\qquad L_R=(4R-1)/5,
~~~

~~~math
H=\sum_tX_t^{-1},\quad J_t=(X_t+1)^{-1},\quad J=\sum_tJ_t,
\quad J_N=\sum_{e_t\ne1}J_t,
\quad W=\sum_t\log(1+1/(3X_t)).
~~~

W here is logarithmic closure weight, not the fixed-FR canonical weight.
The exact IBEX third-shell bit d_t^(3) is retained, with its cyclic
1110/11110 tiling. In particular zero bits have mutual distances four
or five.

Sources personally read are the current root SCL proof in
2026-10-06-cr12-OTTER12-02-work.md, its independent selected-tail audit,
and the frozen SC independent exact-cell audit. The preserved SC work
is the OTTER12/01 record at preservation commit
84b227bf9d9caae7b13533c043d8cd83b0729737, work blob
d065fe5cd83f501b471dce4859f68a8f8f681892. The root SCL source comparison
credits PUMA12/09 HTP1, blob 6ace239f9bc8d994f7b0971169a4c75e1e4bae03,
for the one-run high-tail input. This receipt does not independently
re-certify every earlier shell or licensed-floor dependency.

For each fixed integer k>=1, use the same actual selected family with
additional past edges retained:

~~~math
I_k=\{t:d_t^{(3)}=1,\quad e_{t-k}=\cdots=e_t=1\},
\qquad I_{k,-}=I_k\cap\{X_t\le L_R\}.
\tag{DL1}
~~~

This imposes at least k past one-edges and the current outgoing one-edge.
It does not assert that the maximal incoming one-depth is exactly k.
The families are nested and their weights must not be summed as
independent closure resources.

## DL1. The finite-run estimate, including short runs

Put rho=2/3. Take a maximal one-run of length B>=1, starting with
shifted weight J_start and ending at the non-one source of weight
J_exit=rho^B J_start. Its one-sources have weights rho^j J_start for
0<=j<B. The members eligible for I_k have j>=k.

Starting from position k, the comparison geometric mass is
3 rho^k J_start. The zero-bit positions are separated by at least four,
so their mass is at most

~~~math
\frac{\rho^k}{1-\rho^4}J_{\rm start}
=\frac{81}{65}\rho^kJ_{\rm start}.
~~~

When B>k, discard all comparison terms from B onwards, of total
3 rho^B J_start. This proves

~~~math
\boxed{
J(I_k\text{ in this run})
\ge\frac{114}{65}\rho^kJ_{\rm start}-3J_{\rm exit}.
}
\tag{DL2}
~~~

The comparison extension is only a geometric estimate, not an assertion
of exponent-one dynamics beyond the run. Equivalently, subtract the
infinite zero upper bound from the actual finite geometric total.

If B<=k the selected set in this run is empty, and the right side of
DL2 is negative because rho^k<=rho^B and 114/65<3. Thus DL2 remains
valid without a hidden long-run hypothesis.

Complete runs satisfy

~~~math
J-J_N=3\sum J_{\rm start}-3\sum J_{\rm exit},
\qquad \sum J_{\rm exit}\le J_N.
~~~

Let

~~~math
A_k=\frac{38}{65}\rho^k.
~~~

Since A_k<1, summing DL2 and using the last exit bound in the correct
direction gives

~~~math
\boxed{J(I_k)\ge A_kJ-(3-2A_k)J_N.}
\tag{DL3}
~~~

For k=1 this is exactly the already accepted SC/SCL coefficient
76J/195-433J_N/195. Thus this is an extension of that theorem, not
a different selector or an independent mass source.

## DL2. Exact non-one growth and the positive coefficient condition

For a non-one exponent e>=a+1,

~~~math
\frac{J_{t+1}}{J_t}
=\frac{2^e(X_t+1)}{3X_t+1+2^e}
\ge\eta_a(m):=
\frac{2^{a+1}(m+1)}{3m+1+2^{a+1}}.
\tag{DL4}
~~~

The ratio increases with X_t and with 2^e on this domain. Since
J_{t+1}/J_t=rho on one-edges, stationarity gives

~~~math
J_N\le\frac{J}{3\eta_a(m)-2}.
\tag{DL5}
~~~

The denominator is positive on the present domain. Indeed a>=1 gives
eta_a(m)>1. One can make DL5 strict because the minimum state has
outgoing exponent one and every non-one source exceeds m; the weak
version is already sufficient below.

Define

~~~math
C_{a,k}(m)=A_k-
\frac{3-2A_k}{3\eta_a(m)-2}.
\tag{DL6}
~~~

Then J(I_k)>=C_(a,k)(m) J. The conversion
J>=mH/(m+1) can be used for this lower bound only when C_(a,k)>=0.

### The actual successor floor strengthens DL4

The same cycle already gives a floor for the actual successor Y=X_(t+1).
Writing X_t=(2^eY-1)/3 instead yields

~~~math
\frac{J_{t+1}}{J_t}
=\frac{2^eY+2}{3(Y+1)}
\ge\widehat\eta_a(m):=
\frac{2^{a+1}m+2}{3(m+1)}.
\tag{DL6a}
~~~

The expression increases in Y and in 2^e. Its exact stationarity
denominator is

~~~math
3\widehat\eta_a(m)-2
=\frac{m(2^{a+1}-2)}{m+1},
~~~

so the stronger bound is

~~~math
\boxed{J_N\le\frac{m+1}{m(2^{a+1}-2)}J.}
\tag{DL6b}
~~~

This uses no extra hypothesis: both endpoints already lie in the actual
cycle above its minimum. It strictly improves the source-floor estimate
at m>1 and a>=1. The original DL4–DL6 remain valid weaker formulas.

## DL3. The same finite high-tail subtraction

I_k is a subset of the third-shell-one positions in each actual one-run.
The already audited selected-tail argument therefore applies unchanged.
With r the number of maximal one-runs,

~~~math
J(I_k\cap\{X>L_R\})
<\frac{585r}{211(L_R+1)}
\le\frac{2925z}{844a(R+1)}
<\frac{1755}{844a}H.
\tag{DL7}
~~~

The first bound uses the infinite nonnegative comparison tail, so it
remains valid for a finite actual tail that ends before its first forced
zero bit. The last bound retains s<3/5 and H>=u/R. Low states include
X=L_R; the removed high tail uses X>L_R.

Put

~~~math
\boxed{
\delta_{a,k}(m)=
\frac{m}{m+1}\left[
A_k-\frac{3-2A_k}{3\eta_a(m)-2}
\right]-\frac{1755}{844a}.
}
\tag{DL8}
~~~

If delta_(a,k)(m)>0, then C_(a,k)(m)>0 automatically. Only on that
branch apply the J/H comparison to DL6 and subtract DL7. The result is

~~~math
\boxed{
J(I_{k,-})>\delta_{a,k}(m)H,
\qquad H(I_{k,-})>\delta_{a,k}(m)H.
}
\tag{DL9}
~~~

Strictness comes from the tail bound even if the earlier estimates are
kept weak. If the high tail is empty, its zero mass is still strictly
below the positive right side in DL7.

For logarithmic weights, the same actual set obeys

~~~math
\boxed{
W(I_{k,-})>
\frac{3m}{3m+1}\,\delta_{a,k}(m)W.
}
\tag{DL10}
~~~

This follows from log(1+1/(3X))>1/(3X+1) and W<H/3.

Substituting the stronger DL6b gives the final coefficient

~~~math
\boxed{
\widehat\delta_{a,k}(m)=
\frac{m}{m+1}A_k
-\frac{3-2A_k}{2^{a+1}-2}
-\frac{1755}{844a}.
}
\tag{DL10a}
~~~

Whenever this coefficient is positive, DL9–DL10 hold with delta replaced
by widehat(delta). The positivity guard still implies that the coefficient
before J is positive, so the J/H conversion is legitimate.

## DL4. Two explicit deeper branches

These are simple sufficient branches, not an optimization of the hierarchy.
The estimates increase with a and with m on the displayed positive branch,
so checking the stated lower endpoints suffices.

### Two retained incoming one-edges: k=2 and a>=9

At m=257 and a=9,

~~~math
\eta_9(257)=\frac{66048}{449}>147,
\qquad A_2=\frac{152}{585}.
~~~

Consequently

~~~math
C_{a,2}(m)>
\frac{152}{585}-\frac{1451}{585\cdot439}
=\frac{7253}{28535}.
~~~

The resulting low coefficient is greater than

~~~math
\frac{257}{258}\frac{7253}{28535}-\frac{195}{844}
=\frac{137637874}{6213553320}>\frac1{46},
~~~

where 137637874*46=6331342204>6213553320. Thus

~~~math
\boxed{
a\ge9:\quad H(I_{2,-})>H/46,
\qquad W(I_{2,-})>W/47.
}
\tag{DL11}
~~~

The logarithmic comparison uses 3m/(3m+1)>=771/772 and
771*47>772*46.

### Three retained incoming one-edges: k=3 and a>=14

At m=257 and a=14,

~~~math
\eta_{14}(257)=\frac{8454144}{33540}>252,
\qquad A_3=\frac{304}{1755}.
~~~

Hence

~~~math
C_{a,3}(m)>
\frac{304}{1755}-\frac{4657}{1755\cdot754}
=\frac{8317}{49010}.
~~~

For an exact comparison, write

~~~math
\frac{257}{258}\frac{8317}{49010}
=\frac{2137469}{12644580}>
\frac{16904}{100000},
\qquad
\frac{1755}{11816}<\frac{14853}{100000}.
~~~

The positive cross-product differences are respectively 2919680 and 3048.
It follows that the low coefficient exceeds

~~~math
\frac{2051}{100000}>\frac1{49},
\qquad 2051\cdot49=100499>100000.
~~~

Therefore

~~~math
\boxed{
a\ge14:\quad H(I_{3,-})>H/49,
\qquad W(I_{3,-})>W/50.
}
\tag{DL12}
~~~

These populations are narrower than the k=1 SCL packet. They are not
claimed to have more mass than that larger packet.

### Stronger branches from the successor floor

For k=2,a>=9, the final coefficient at the retained floor is

~~~math
\widehat\delta_{a,2}(m)
\ge\frac{19532}{75465}-\frac{1451}{597870}-\frac{195}{844}.
~~~

The three respective terms satisfy

~~~math
\frac{19532}{75465}>\frac{2588}{10000},\quad
\frac{1451}{597870}<\frac{25}{10000},\quad
\frac{195}{844}<\frac{2311}{10000}.
~~~

Hence the coefficient is greater than 252/10000>1/40. Thus DL11
improves to H(I_(2,-))>H/40 and W(I_(2,-))>W/41.

For k=3,a>=13, use

~~~math
\frac{m}{m+1}A_3\ge\frac{39064}{226395}>
\frac{17250}{100000},
~~~

~~~math
\frac{3-2A_3}{2^{14}-2}
=\frac{4657}{28750410}<\frac{17}{100000},\qquad
\frac{1755}{10972}<\frac{15996}{100000}.
~~~

Their difference exceeds 1237/100000>1/81, since
1237*81=100197. Therefore

~~~math
\boxed{a\ge13:\quad H(I_{3,-})>H/81,\quad W(I_{3,-})>W/82.}
\tag{DL12a}
~~~

For k=3,a>=14, the middle term is less than 1/10000, and the final
term is less than 14853/100000, as checked above. The resulting
coefficient exceeds 2387/100000>1/42, because 2387*42=100254. Thus

~~~math
\boxed{a\ge14:\quad H(I_{3,-})>H/42,\quad W(I_{3,-})>W/43.}
\tag{DL12b}
~~~

The starting values a=9 at depth two and a=13 at depth three are the
smallest integer a where this particular geometric coefficient can be
positive. Indeed already without its negative non-one correction,

~~~math
\frac{1755}{844\cdot8}>A_2
\quad\text{because}\quad1026675>1026304,
~~~

~~~math
\frac{1755}{844\cdot12}>A_3
\quad\text{because}\quad3080025>3078912.
~~~

Smaller a only enlarges the tail cost. This is an exact comparison of
the coefficient, not an exclusion of the underlying small-a cycles.

## DL5. Same-state integer genealogy and a root-scale consequence

Let G=gcd_t((X_t+1)/2), the accepted odd shifted-lattice factor. For
t in I_k, actual iteration through its k incoming one-edges gives

~~~math
X_t+1=(3/2)^k(X_{t-k}+1).
\tag{DL13}
~~~

Every X_(t-k)+1 is divisible by 2G. Since G is odd, division by the
displayed power of two preserves the odd factor 3^kG, including its full
3-adic multiplicity. The current outgoing exponent-one edge separately
gives 4|(X_t+1). Thus

~~~math
\boxed{X_t\equiv-1\pmod{4\cdot3^kG}\quad(t\in I_k).}
\tag{DL14}
~~~

No assumption that G is coprime to three is made. This is stronger than
just taking the least common multiple of 4G and 3^k: it uses the actual
k-step incoming genealogy.

Furthermore every member of I_(k,-) satisfies

~~~math
\frac45(R+1)\ge X_t+1
\ge(3/2)^k(m+1).
~~~

Whenever either certified delta coefficient is positive, the selected set
is nonempty by DL9, and therefore

~~~math
\boxed{R+1\ge\frac54(3/2)^k(m+1).}
\tag{DL15}
~~~

The inequality is weak because the low threshold is included. It is a
necessary same-cycle consequence, not a separately chosen root witness.

For a retained state floor K, the corresponding finite capacity can be
written on the progression x_l=4*3^k*G*l-1, with

~~~math
\max\{K,(3/2)^k(m+1)-1\}\le x_l\le L_R
~~~

and the same current third-shell selected test

~~~math
\left\lfloor3\log_2\frac{3x_l+1}{2}\right\rfloor
-\left\lfloor3\log_2x_l\right\rfloor=2.
~~~

The harmonic capacity of this finite overapproximation must exceed the
certified positive coefficient times H, hence that coefficient times u/R.
It may contain nonrealizable
integer states. No evaluation or capacity contradiction is claimed.

## DL6. The analytic depth tradeoff and exact delta from the prior

For fixed a,m, the stronger coefficient has the same transparent depth
tradeoff. Put

~~~math
D=2^{a+1}-2,\qquad c=m/(m+1),
~~~

~~~math
U=\frac{38}{65}(c+2/D),\qquad
V=3/D+1755/(844a).
~~~

Then the coefficient has the exact form

~~~math
\widehat\delta_{a,k}=U(2/3)^k-V.
\tag{DL16}
~~~

Thus only finitely many depths have a positive coefficient for fixed
a,m. Multiplying by the triadic spacing factor gives

~~~math
3^k\widehat\delta_{a,k}=U2^k-V3^k.
~~~

Passing from k to k+1 increases this coefficient exactly when
U(2/3)^k>2V. This is a transparent algebraic comparison, not a claim
that progression density alone computes the actual finite capacity.
At the first positive a-threshold, a deeper packet need not beat the
shallower packet even on this spacing-adjusted measure. Actual capacity
also retains the shell test, interval endpoints and minimum constraint.

The strongest prior used here is SCL's unconditional low selected mass
for k=1: H/49 at a>=6 and H/13 at a>=7, with its already credited
SC and PUMA one-run ingredients. The new useful delta is compulsory low
mass while retaining any fixed number k of actual incoming one-edges,
on precisely the explicit positive-coefficient branch. The modulus and
minimum lower bound then belong to those same selected states.

The nonpositive-coefficient branches remain open at this cutoff. There
is no all-row exclusion, no new determinant condition, and no independent
addition of the nested populations' mass.

## DL7. Weak finite windows reach smaller alphabet branches

Keep the same actual I_k, but replace the strong-low cutoff by X<=cR
for a fixed real c>0. The identical selected one-run tail gives

~~~math
J(I_k\cap\{X>cR\})
<\frac{585r}{211(cR+1)}
<\frac{351}{211ac}H.
\tag{DL17}
~~~

The second inequality uses r<=z/a, s<3/5, H>=u/R, and
R/(cR+1)<1/c. Consequently the successor-floor proof gives

~~~math
\boxed{
\widehat\delta_{a,k}(m;c)=
\frac{m}{m+1}A_k
-\frac{3-2A_k}{2^{a+1}-2}
-\frac{351}{211ac}.
}
\tag{DL18}
~~~

Whenever DL18 is positive,

~~~math
H(I_k\cap\{X\le cR\})>
\widehat\delta_{a,k}(m;c)H,
~~~

with the same logarithmic conversion as DL10. The positivity guard
justifies the J/H conversion exactly as before. The earlier strong-low
cutoff is not obtained by merely setting c=4/5: L_R=(4R-1)/5 has the
separate shifted denominator already treated in DL7.

For k=1,a>=2,m>=257, the global coefficient before tail removal is at
least

~~~math
\frac{257}{258}\frac{76}{195}-\frac{433}{195\cdot6}
=\frac{913}{50310}>\frac1{56}.
~~~

At c=100 the final coefficient is at least

~~~math
\frac{913}{50310}-\frac{351}{42200}
=\frac{2086979}{212308200}>\frac1{102},
~~~

since 2086979*102=212871858>212308200. Hence

~~~math
\boxed{
a\ge2:\quad H(I_1\cap\{X\le100R\})>H/102,
\quad W(I_1\cap\{X\le100R\})>W/103.
}
\tag{DL19}
~~~

For k=1,a>=5 and c=1, the final coefficient is at least

~~~math
\frac{257}{258}\frac{76}{195}
-\frac{433}{195\cdot62}-\frac{351}{1055}
=\frac{6488363}{329077710}>\frac1{51},
~~~

since 6488363*51=330906513>329077710. Thus

~~~math
\boxed{
a\ge5:\quad H(I_1\cap\{X\le R\})>H/51,
\quad W(I_1\cap\{X\le R\})>W/52.
}
\tag{DL20}
~~~

These are compulsory finite-window populations on the same exact
incoming/outgoing (1,1), third-shell-selected cell. They retain the
12G integer progression, but neither cutoff forces the strong-low
orientation X<=L_R or even the strong-extreme union. No such orientation
is inferred for the a=2 or a=5 branches.

The new smaller-alphabet gain is therefore weighted finite localization,
with actual cell labels and same-state integer genealogy. The a=1 branch
is still uncovered by this positive coefficient argument.

## Independent checks and status

The noncoauthor identity_check helper independently accepted DL2–DL6,
the coefficient simplification 3(A_k eta-1)/(3 eta-2), the k-step
genealogy and scale inequality, and the actual-successor-floor
strengthening DL6a–DL6b with the simplified coefficient DL10a. It
also independently checked the exact a>=2 and a>=5 weak-window
fractions in DL19–DL20, including the logarithmic shares and the absence
of a strong-extreme conclusion. It explicitly retained the
positive-coefficient guard. The deeper-branch fractions are displayed
for direct arithmetic review; no cycle search or capacity computation
was performed.

Return state: private derivation complete; awaiting root integration and
any requested narrow review of the displayed branch arithmetic.
