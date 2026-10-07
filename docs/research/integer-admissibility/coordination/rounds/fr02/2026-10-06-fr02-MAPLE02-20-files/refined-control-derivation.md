# MAPLE02 / 20 — refined cell-integer control after root-sensitive saturation

- Owning identity: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Derivation: internal event-structure helper, with the specified fifteen-stratum support and coarse-integer refinement proposed by the owning MAPLE02 researcher. No separate identity or reservation.
- Object: refined control retaining ordinary-cell residue capacities, distinct positive odd source integers in common-root cell ranges, root-sensitive parity codes, exact selected phase weights and unit occupancy, local formal words and the coarse renewal-length budget.
- Source cutoff: 192c374f9e3fa912256a652345653c50c0f6c2fe.
- Status: author analytic construction, submitted for noncoauthor review.
- Resources: analytic identities, closed binomial sums and finite-set existence only. No research enumeration, probe, phase listing or numerical data generation.
- Scope: one explicitly declared necessary-condition relaxation, uniformly for each scalar root in the strip $R_0$ defined below, with the exact fixed-row $\Lambda$. Fine phase-corridor incidence, full integer word realization, head attachment and common global paths remain unconstructed.

## 1. Strongest prior and precise change

FIR20 owns terminal saturation and erasure of the stopping overshoot and all tails. MAPLE17 transfers that quotient to actual bulk cells. MAPLE19 retains the root scale and actual mechanical-cell weight, proves selected length at most 63 and excludes the MAPLE18 fixed-renewal support.

The first mixed-renewal replacement at precision $h+66$ still overcounted what the narrowest individual cell could hold. This revised control uses the coarser projection modulus $2^{h+62}$, whose period is shorter than every ordinary cell's ideal common-root state range. It assigns actual distinct odd integers to those code classes inside those ordinary cell ranges. Consequently ordinary interval residue-count inequalities are retained; they are not merely omitted under the name of a uniform width.

The remaining omissions are sharper: an assigned integer need not lie in its assigned phase's fine corridor. It realizes the recorded pre-saturation prefix and source residue projection; terminal positivity and the chosen full-word completion remain unproved. The local words need not glue into one height field. Passing this control is not genuine-target accommodation.

| Source | Exact blob | Input |
| --- | --- | --- |
| MAPLE02/11 PC1 | 3221aadc05c17afb33c8d1525c7a60adcbe3989d | One ordinary mechanical cell and common-root geometry |
| FIR02/20 PC2 | e91723db503ead2f6ebd66521f751bcc2e7b08f2 | Terminal-saturation quotient and closed count |
| MAPLE02/17 SQ-r1 | e4269b70cea7f4fa771d6a3774366e92aad17e9b | Actual bulk transfer |
| MAPLE02/18 FC3-r1 | 5c1ad9292c3ba772c8faf2c0c68477356fae8598 | Exact selected phase weights and the missing fine-incidence predicate |
| MAPLE02/19 SQ-r2 | 1c82ef278b6f76c06c19e844c282714132b8e99a | Root-sensitive and phase-weighted capacity; correct mechanical55 cut set |
| MAPLE02/12 OE-r1 | 743cd044e94b14abcd50c8ad0423ae8f82b722b1 | Full representative-word OE price and one slack resource |
| MAPLE02/15 PE-r1 | e428f4955327ef3273a21e20c98b273daee03f0f | Required selected share and late-excess condition |
| WILLOW02/11 RL1 | a2f0f814b1b42f5b826998a98c1ac8965e1d6b35 | $53z=31u+d$, $d=414308493$, $331d<u$ |
| CEDAR12/01 A1 | 1cf8328e6c25df9115cec3f6add28e2d9aa793ad | Exact root floor and root-product lower bound |
| ELM02/14 M32.11–12 | 32f10dcd19d3cd452528639f4d9a232a01839969 | Existing scalar slack floors |

MAPLE19 was directly fetched at the stated source cutoff. MAPLE18 was directly fetched at 09a30fe25608e3ca92cc2f32e9d1c1a3afcdfe80, and CEDAR12/01 at a4886433f530608560f10a9c507459b65c24efd4.

Retain the exact fixed row and scalar normalization

~~~math
(n,u,z)=(217976794617,137528045312,80448749305),
\quad \Lambda=2^n/3^u=1+\delta,
\quad 0<\delta<2^{-40},
\quad X_{\rm lo}=2^{71}+3,
\quad x\in R_0:=\left[X_{\rm lo},\frac{13}{12}2^{71}\right),
\quad W=3\delta x/\Lambda.
~~~

The selected-mass requirement is $M>7781W/5440000$. Unlike the previous convenient control, this construction does not need or claim $M>W/600$. All code families, phase indices and selected weights are independent of $x$. The coarse integer representatives and formal scalar resource vary with $x$; each instance uses one common $x$ for every selected object.

The endpoint $X_{\rm lo}$ supplies a reference scalar certificate, not an attached canonical head. In fact its first two odd-map exponents are $e_0=1$ and $e_1=4$: the first successor is $3\cdot2^{70}+5$, and its numerator is $9\cdot2^{70}+16=16(9\cdot2^{66}+1)$. Since $\lfloor2n/u\rfloor=3$, this gives $L_2=3-(1+4)=-2<0$. Thus this endpoint itself cannot be the licensed canonical root. The construction is uniform throughout the scalar strip and does not depend on choosing that excluded endpoint. Any proposed genuine root must still pass the surviving head filters; no existence or attachment of such a head in this strip is claimed.

## 2. Fifteen specified types and exact scales

Use all combinations of $h\in\{6,7,8\}$ with the following five renewal/excess pairs; in every case the complete positive run has length $\ell=33$.

| $r$ | $Q_r$ | First-block length | Exponent sum | Gap sum |
| --- | --- | --- | --- | --- |
| 32 | 11 | 65 | 109 | 44 |
| 33 | 11 | 66 | 110 | 44 |
| 34 | 12 | 67 | 112 | 45 |
| 35 | 12 | 68 | 113 | 45 |
| 36 | 13 | 69 | 115 | 46 |

These are fifteen specified strata, not the output of a search over types. All satisfy $2\ell+5Q_r\le3r+29$.

The exact scale condition is checked separately from that cone. For the base type,

~~~math
c_{32}=\frac{3^{65}}{2^{109}}>\frac1{64}.
~~~

Indeed $3^{12}>(81/80)2^{19}$, because $80\cdot531441>81\cdot524288$. Therefore

~~~math
3^{65}
=(3^{12})^5\,3^5
>2^{95}\,243(1+1/80)^5
>2^{95}\,243\frac{17}{16}
>2^{103}.
~~~

Relative to this base scale, the other four scales have factors $3/2$, $9/8$, $27/16$ and $81/64$, respectively. Hence all are strictly greater than $1/64$.

This separate check matters. The tempting $r=34,\ell=33,Q=13$ variant passes the cone but has $3^{67}/2^{113}<1/64$, since $\log_2 3<n/u<65/41$ implies $67\log_2 3<107$. That invalid variant is not used.

## 3. Saturation codes and closed counts

At height $h$ use the projection modulus and threshold

~~~math
2^{H_h},\qquad H_h=h+62,\qquad L=H_h-r.
~~~

Here $H_h$ is a parity-projection precision below the cell width proved in Section 4. It is not a one-state capture threshold. The genuine necessary-condition model allows the ordinary interval capacities for a class; unit occupancy is a choice of this constructed point, not an asserted universal upper bound of one.

For each specified type, take every formal saturation code with total excess cap $Q_r$. If its first stop is at $j$ and its recorded prior entries sum to $s$, then

~~~math
s\le\min(Q_r,L-2j+1),\qquad 2j+Q_r\ge L.
~~~

Choose a full representative with terminal entry $d_j=Q_r-s$ and all later excesses zero. Before that position $2(j-1)+s<L$, and at it $2j+Q_r\ge L$. Thus this representative has precisely the stated first capture and exact total excess $Q_r$. Terminal overshoot and tail choices are not separate slots.

All captures occur by position 19, strictly before the end of the positive word. Distinct codes at fixed $(h,r)$ have distinct source residues modulo $2^{H_h}$ by the exact first-difference valuation.

Across different renewal values at a fixed height, the classes are also distinct. After $r$ exponent-one edges,

~~~math
U+1=\frac{3^r}{2^r}(X+1).
~~~

The next exponent is at least 2, so $U\equiv1\pmod4$, and therefore

~~~math
\nu_2(X+1)=r+1.
~~~

The five types have different such valuations. They cannot reuse a parity class modulo $2^{H_h}$.

The closed inventory is

~~~math
N(L,Q)=
\sum_{j=\lceil(L-Q)/2\rceil}^{\lceil L/2\rceil}
\binom{\min(Q,L-2j+1)+j-1}{j-1}.
~~~

The following table evaluates this fixed stars-and-bars expression. It does not enumerate words, phases or trajectories.

| $r$ | $Q_r$ | $N(68-r,Q_r)$, height 6 | $N(69-r,Q_r)$, height 7 | $N(70-r,Q_r)$, height 8 | Early-only deletion per height |
| --- | --- | ---: | ---: | ---: | ---: |
| 32 | 11 | 1,982,269 | 2,875,195 | 3,505,386 | 78 |
| 33 | 11 | 1,598,358 | 1,982,269 | 2,875,195 | 78 |
| 34 | 12 | 1,735,989 | 2,245,004 | 3,334,347 | 91 |
| 35 | 12 | 1,155,661 | 1,735,989 | 2,245,004 | 91 |
| 36 | 13 | 1,077,748 | 1,653,081 | 2,233,409 | 105 |

For example, the three $Q=13$ entries are the closed sums

~~~math
\begin{aligned}
N(32,13)
&=\binom{22}{9}+\binom{21}{10}+\binom{20}{9}
+\binom{19}{7}+\binom{18}{5}+\binom{17}{3}+16,\\
N(33,13)
&=\binom{23}{10}+\binom{21}{10}+\binom{20}{8}
+\binom{19}{6}+\binom{18}{4}+\binom{17}{2}+1,\\
N(34,13)
&=\binom{23}{10}+\binom{22}{11}+\binom{21}{9}
+\binom{20}{7}+\binom{19}{5}+\binom{18}{3}+17.
\end{aligned}
~~~

Delete the representatives with all excess in the first three positive positions. There are exactly $\binom{Q_r+2}{2}$ of these at each type. Each is captured after position 3, and its recorded first-three entries identify it uniquely. The retained counts by height are

~~~math
n_6=7,549,582,\qquad
n_7=10,491,095,\qquad
n_8=14,192,898.
~~~

Every retained representative has an excess unit after position 3 and by position 19. This lies inside its corresponding older MAPLE capture index.

The number of codes in each cell and their dyadic weighted capacity are

~~~math
K=n_6+n_7+n_8=32,233,575<33,000,000,
~~~

~~~math
S=\frac{n_6}{64}+\frac{n_7}{128}+\frac{n_8}{256}
=\frac{65,373,416}{256}>255,300.
~~~

Thus $56S<14,400,000$.

## 4. Positive odd integer representatives in ordinary common-root cell ranges

Let the exact mechanical55 cell be $C=[a_C,b_C)$ in ordinary integer $q$ coordinates, with $b_C=u$ for the last cell. Its cut set is

~~~math
\{[kz]_u:-1\le k\le54\}.
~~~

This is the incoming54-plus-outgoing-bit partition. It is not the shifted set $\{[kz]_u:0\le k\le55\}$.

Every cell has width at least $d=414308493$. To verify this, put $\varepsilon=d/(53u)$ and use $z/u=31/53+\varepsilon$. For a difference $1\le k\le55$, $k\ne53$, the rational part has distance at least $1/53$ from an integer, so

~~~math
\left\|\frac{kz}{u}\right\|
\ge\frac{u-55d}{53u}>\frac du.
~~~

For $k=53$ the circular distance is exactly $d/u$.

For height $h$, define the ideal common-root cell interval

~~~math
J_{C,h}=\bigl(x2^{h+a_C/u},\,x2^{h+b_C/u}\bigr).
~~~

It lies inside the ordinary containing envelope

~~~math
I_{C,h}=\bigl(\Lambda^{-1}x2^{h+a_C/u},
                 \,\Lambda x2^{h+b_C/u}\bigr),
~~~

which contains every genuine phase corridor at that height and in that cell. The model's necessary coarse range is $I_{C,h}$; using its subinterval $J_{C,h}$ is only a construction choice, not a claim that every genuine state lies in $J_{C,h}$.

The exact constants give $u<332d$, and $\log2>56/81$. Hence

~~~math
2^{d/u}-1>\frac{\log2}{332}
>\frac{56}{26892}>\frac1{512}.
~~~

Since $x>2^{71}$,

~~~math
|J_{C,h}|
=x2^{h+a_C/u}\bigl(2^{(b_C-a_C)/u}-1\bigr)
>2^{h+62}=2^{H_h}.
~~~

Every residue class modulo $2^{H_h}$ therefore has an integer representative inside $J_{C,h}$. For each selected code choose the least such integer in its class. It is positive and odd. Distinct classes give distinct integers within a height/cell; the intervals $J_{C,h}$ for distinct cells or heights are pairwise disjoint. Thus all selected source integers are genuinely distinct.

These integers realize their assigned residues modulo $2^{H_h}$ and every exact recorded pre-saturation edge. The latter follows because each recorded edge has cumulative exponent at most $H_h-1$, so its exact valuation is determined by at most $H_h$ source bits.

Even terminal positivity is not automatic in every class. If the raw terminal threshold $L-2j-s$ is $-1$, the preceding cumulative exponent is $H_h-1$; requiring the next exponent to be at least 2 needs an additional source bit. Such cases can contain many prefixes: for example $L=38$, $Q=12$, $j=14$ and $s=11$ admit every thirteen-entry prefix of sum 11. They cannot be removed by claiming at most one exceptional code per stratum. No pruning of these classes is asserted.

Thus the construction does not prove terminal positivity, the full saturation condition at the terminal edge, or realization of the chosen full positive-word representative. Those requirements can be finer than the retained residue modulus. Coprimality of the chosen coarse integers to 3 is also unproved.

In particular all ordinary translated interval/residue counting inequalities are satisfied by the chosen integers: they are actual distinct points in those intervals. At the code level, for any dyadic modulus $2^k$ with $k\le H_h$, at most $2^{H_h-k}$ selected classes can occupy one residue class, while $|J_{C,h}|>2^{H_h}$ supplies at least that much translation-independent interval capacity. At finer moduli, use the actual chosen integers; no extra full-word residue is silently assigned.

This establishes coarse integer placement in one common-root cell range. It does not place the integer in its assigned fine phase corridor, and does not assert all subset-of-phases corridor capacities.

## 5. Distinct, spread chronological indices and exact selected weights

Use chronological buffers

~~~math
t\ge129,\qquad t+70<u.
~~~

At most 199 indices are excluded from the period. The second buffer keeps the longest 69-edge word and its outgoing gap-zero edge before the canonical seam.

In each cell, assign the fifteen $(h,r)$ types to the fifteen integer $q$ residue pools modulo 15. The bijection $t\mapsto q_t=[zt]_u$ identifies each eligible $q$ with one chronological index. Every pool has more than

~~~math
\lfloor d/15\rfloor-199>27,000,000
~~~

eligible indices, while every individual type uses fewer than four million codes.

For a pool with $m$ eligible indices in increasing $q$ order and a type with $N$ codes, select the ranks

~~~math
1+\left\lfloor\frac{j(m-1)}{N-1}\right\rfloor,
\qquad 0\le j\le N-1.
~~~

These are strictly increasing, include both extreme eligible ranks and spread each type across its cell. Pair its codes bijectively with those ranks in any fixed order. Different types use disjoint residue pools; different cells are disjoint. All assigned chronological indices are therefore distinct and in their correct mechanical cells. This is a finite-set construction, not an evaluated list.

Assign each phase its type's height and exact canonical weight

~~~math
w_t=2^{-h-q_t/u}\Lambda^{t/u-1}.
~~~

For a phase in $C=[a_C,b_C)$,

~~~math
\Lambda^{-1}2^{-h-b_C/u}<w_t<2^{-h}.
~~~

It remains to bound the sum of the right-endpoint factors. Write $f(v)=2^{-v}$ and let $S_{\rm left}=\sum_C f(a_C/u)$. The correct cut set consists of indices $0,\ldots,52$ and the three extras $-1,53,54$. The first 53 rational-grid residues permute $0,\ldots,52$; the extras are $22,0,31$. For every one of these indices the perturbation is less than $1/300$ from above. The negative index has a negative perturbation, which only improves the lower bound. Thus

~~~math
S_{\rm left}
>2^{-1/300}
\left[\sum_{j=0}^{52}2^{-j/53}
      +2^{-22/53}+1+2^{-31/53}\right].
~~~

Strict convexity and the trapezoid inequality give

~~~math
\sum_{j=0}^{52}2^{-j/53}
>\frac{53}{2\log2}+\frac14.
~~~

A short analytic logarithm bound is

~~~math
\log2
=2\sum_{k\ge0}\frac{(1/3)^{2k+1}}{2k+1}
<\frac{56}{81}+\frac1{540}
=\frac{1123}{1620}<\frac{25}{36}.
~~~

Therefore the grid sum exceeds $3841/100$. Also $22/53<1/2$ gives $2^{-22/53}>7/10$, and $31/53<3/5$ gives $2^{-31/53}>13/20$. The latter follows by raising to the fifth power. Consequently

~~~math
S_{\rm left}>2^{-1/300}\frac{1019}{25}.
~~~

The right endpoints replace $0$ by $1$, so their sum is exactly $S_{\rm right}=S_{\rm left}-1/2$. Using $\log2<7/10$,

~~~math
S_{\rm right}
>\left(1-\frac7{3000}\right)\frac{1019}{25}-\frac12
=\frac{3,012,367}{75,000}>40.16.
~~~

Since $\Lambda<1.001$, this proves

~~~math
\frac{S_{\rm right}}{\Lambda}>40.
~~~

The exact total selected weight therefore satisfies

~~~math
M_{\rm phase}>40S>10,212,000,
\qquad
M_{\rm phase}<56S<14,400,000.
~~~

Uniformly for $x\in R_0$,

~~~math
W<13\cdot2^{29}<7,000,000,000.
~~~

Moreover $7781/5440000<1/699$, and $7,000,000,000/699<10,020,000$. Hence

~~~math
M_{\rm phase}>10,212,000>10,020,000
>\frac{7781}{5440000}W.
~~~

These are exact canonical selected weights and unit occupation counts. No Haar density is converted into a finite-weight claim. The chosen coarse integer attached to a code has not been shown to fit the fine corridor of the phase attached to that same code.

## 6. Legal local heights and the coarse length budget

For the five block lengths, the mechanical carries are respectively

~~~math
\begin{array}{c|ccccc}
r+33&65&66&67&68&69\\ \hline
C&38\text{ or }39&38\text{ or }39&
39\text{ or }40&39\text{ or }40&40\text{ or }41 .
\end{array}
~~~

For length 65, use $\beta=z/u>31/53$ to obtain $65\beta>38$; its upper bound follows from $\beta<24/41$. For the other lengths, $7/12<\beta<24/41$ gives the displayed carries directly.

Subtracting the corresponding gap sums 44, 44, 45, 45, 46, every endpoint height is $h-6$ or $h-5$. These are nonnegative for all selected heights. The initial zero-gap run makes height nondecreasing, and the positive run makes it nonincreasing toward that endpoint. Every intermediate local height is therefore legal. Appending the outgoing gap-zero edge preserves nonnegativity.

The sum of the selected first-renewal lengths obeys

~~~math
\sum_{\rm selected}(r+\ell)
\le69\cdot56K
<69\cdot56\cdot33,000,000
=127,512,000,000<u.
~~~

This retains the coarse disjoint-renewal-length budget. It is not a proof that the assigned intervals are actually disjoint or that their local words agree at intersections.

## 7. Full representative-word OE cost and the one scalar resource

Every representative has $Q\le13$ and all excess by position 19. The full OE coefficient obeys the conservative bound

~~~math
\eta
=\frac12\left(\frac23\right)^r
 \left[2+\sum_i\left(\frac43\right)^i
 (2^{K_i}-2^{K_{i-1}})\right]
\le\frac12\left(\frac23\right)^{32}
 \left[2+\left(\frac43\right)^{20}(2^{13}-1)\right]<9.
~~~

Indeed $(2/3)^{32}<(9/4)2^{-19}$ and $(4/3)^{20}<2^9$. The right-hand side is bounded strictly by

~~~math
\frac98\,2^{-19}\left[2+2^9(2^{13}-1)\right]<9.
~~~

Therefore the total full representative-word price is

~~~math
\sum_{\rm selected}\eta_t w_t
<9M_{\rm phase}<129,600,000.
~~~

Retain the formal scalar values

~~~math
\Delta_{\rm formal}=W/10,\qquad
V_{\rm formal}=\Delta_{\rm formal}+\frac W6(1+1/x)-1.
~~~

CEDAR's exact fixed-row normalization gives $W(X_{\rm lo})>6,365,666,462$. Since $W(x)$ is increasing in $x$ with the fixed $\Lambda$, the same lower bound holds throughout $R_0$, so the selected charge is strictly below $\Delta_{\rm formal}$. The displayed renewal identity is exact, $0<V_{\rm formal}<W/2$, and the existing scalar slack floors are satisfied.

The price is the price of the selected full formal representative sharing the code. No assertion is made that the chosen coarse integer realizes that full word. This coupling is one of the retained model's explicit remaining omissions; it cannot be silently supplied by the residue choice.

The complete period's canonical weight sum has not been constructed to equal $W$. No second resource is introduced.

## 8. Exact acceptance boundary

The construction retains:

- the exact fixed-row $\Lambda$, one common scalar root $x\in R_0$ in each instance, and $W=3\delta x/\Lambda$;
- the specified fifteen types, the root-sensitive code quotient at modulus $2^{h+62}$, and disjoint code classes across renewal values;
- distinct positive odd source integers in one common-root ordinary cell envelope, satisfying their code residues;
- ordinary translated interval/residue count inequalities for those chosen integers;
- distinct chronological phase indices spread within the correct mechanical cells, unit code occupancy and exact canonical selected weights;
- the compulsory selected-mass lower share, exact local scales, cone, late excess and individual formal height legality;
- the coarse selected renewal-length budget;
- full formal representative-word OE prices and the displayed scalar renewal relation and floors.

It does not retain or construct:

- the joint condition that each chosen integer lies in its assigned fine phase corridor;
- terminal positivity and completion of that chosen integer along its assigned full formal word, its nondivisibility by 3, or exact incoming integer genealogy;
- compatibility at shared phases, actual disjoint renewal intervals, or one global height/exponent field;
- every selected-subinterval corridor-capacity constraint induced by the chosen phase subsets;
- the compulsory inversion matching, repeated actual earlier labels or paired-path incidence;
- any surviving root head, the complete period's weight sum or full cyclic successor/closure equations.

The ideal intervals are a convenient subset of the necessary ordinary envelopes; they are not a replacement for actual phase corridors. Choosing an integer in such an interval is not proof of its fine placement or its full future word.

This provides a surviving control uniformly throughout $R_0$ after ordinary root/cell residue capacities, exact selected weights and the gross length budget have been retained. It does not reverse MAPLE19's exclusion of the earlier support and does not establish actual common-root accommodation. The remaining decisive relation is joint code–integer–phase incidence with a compatible full word and shared path assignment.

## 9. Uniform finite-lift boundary for the remaining phase incidence

The whole-cell envelope also has a uniform upper width throughout the strip. MAPLE19's bound gives

~~~math
\operatorname{diam}I_{C,h}
<\frac{\Lambda x}{35}2^h
<\frac{104\Lambda}{105}2^{h+66}
<2^{h+66},
~~~

because $\Lambda<1.001<105/104$. Hence every selected residue modulo $2^{h+62}$ has at most sixteen candidate integer lifts in the ordinary envelope. The ideal-interval construction supplies at least one coarse representative, but does not settle which, if any, has the required fine placement and full completion.

For a candidate integer $X$, put $\lambda=\log_2\Lambda$ and

~~~math
\mathcal L_X=u\log_2\frac{X}{2^h x}.
~~~

Its membership in the fine phase corridor at $(t,q)$ is exactly

~~~math
0<\mathcal L_X-q+t\lambda<u\lambda<\frac14.
~~~

This implies $|\mathcal L_X-q|<1/4$, so $q$ must be the unique nearest integer to $\mathcal L_X$. If that integer is outside $\{0,\ldots,u-1\}$ there is no phase; otherwise the chronology is uniquely determined by $t=[z^{-1}q]_u$. The exact corridor inequality still has to be checked, as do the correct cell, height, word and genealogy restrictions.

Thus throughout the scalar strip, each code has at most sixteen coarse integer candidates, and each such integer has at most one fine phase candidate. No edge of this finite incidence relation is asserted to survive merely because the separate code, integer and phase constructions exist. The complete matching and shared-path problem remains open.
