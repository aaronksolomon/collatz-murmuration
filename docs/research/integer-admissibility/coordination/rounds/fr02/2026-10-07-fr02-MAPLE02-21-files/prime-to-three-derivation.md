# MAPLE02 / 21 — prime-to-three coarse integers realizing the stopped prefix

- Owning identity: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Derivation: internal event-structure helper, developing the owning MAPLE02 researcher's specified long-cell and one-bit refinement.
- Object: refinement of FC4 retaining nondivisibility by 3 and actual realization of the complete stopped prefix, including terminal positivity.
- Source cutoff: 8a0220f5c470080a39d95a75362038875aa10913.
- Status: author analytic proof, submitted for noncoauthor review.
- Resources: exact identities, interval arguments and finite-set existence only; no research enumeration, probe or numerical run.
- Scope: a declared relaxation on a uniform scalar-root strip. Fine phase placement, canonical head attachment, full-word realization and common global paths remain unconstructed.

## 1. Strongest prior, retained support and scalar strip

MAPLE20 FC4 already provides distinct positive odd source integers in common-root ordinary cell envelopes, their projected code residues and exact recorded pre-saturation prefixes, distinct chronological phase assignments with exact selected weights, individual formal full words, and the coarse length and displayed scalar OE budgets. It does not prove terminal positivity or nondivisibility by 3.

This refinement removes precisely those two omissions. It discards three narrow cells, uses one additional source bit from each formal representative, and selects a source integer not divisible by 3. The selected integer now realizes the exact recorded prefix and the terminal valuation lower bound defining the stopping code. Its terminal overshoot and complete word are still uncontrolled.

| Source | Exact blob | Input |
| --- | --- | --- |
| MAPLE02/20 FC4-r1 and PI-r1 | bc4bc8b54b1c6fefb7fd239afd36179960ace661 | Published control, selected weight, source-to-phase interface |
| MAPLE02/20 refined-control-derivation.md | ce9d22edde2f25212cd43b350ba9a630597785d4 | Fifteen specified strata, counts, exact scale/height and phase-weight proofs |
| MAPLE02/11 PC1 | 3221aadc05c17afb33c8d1525c7a60adcbe3989d | Incoming54 gap multiset and ordinary cell geometry |
| MAPLE02/19 SQ-r2 | 1c82ef278b6f76c06c19e844c282714132b8e99a | Correct incoming54-plus-outgoing mechanical55 partition and root-sensitive envelope |
| FIR02/20 PC2 | e91723db503ead2f6ebd66521f751bcc2e7b08f2 | Stopping-code quotient |
| CEDAR12/01 A1 | 1cf8328e6c25df9115cec3f6add28e2d9aa793ad | Fixed-row scalar root-product certificate |
| MAPLE02/12 OE-r1 | 743cd044e94b14abcd50c8ad0423ae8f82b722b1 | Existing representative-word OE price and scalar renewal resource |

The published MAPLE20 work was directly read at the source cutoff. Its code stock and the proof of its phase-weight bound are reused unchanged.

Keep the exact fixed-row $\Lambda=2^n/3^u=1+\delta$ and choose one common scalar root in each instance:

~~~math
x\in R_1:=\left[2^{71}+3,\frac{51}{50}2^{71}\right),
\qquad
W(x)=\frac{3\delta x}{\Lambda},
\qquad 0<\delta<2^{-40}.
~~~

This strip is contained in MAPLE20's strip. The phase assignments and their weights are independent of $x$; the coarse integer representatives vary with the one common root.

The fifteen types remain $h\in\{6,7,8\}$, $\ell=33$, with

~~~math
(r,Q_r)=(32,11),(33,11),(34,12),(35,12),(36,13).
~~~

Their projection precision is $H=h+62$. The per-cell retained code stock is

~~~math
n_6=7,549,582,\quad n_7=10,491,095,\quad n_8=14,192,898,
\quad K=32,233,575,
~~~

and

~~~math
S=\frac{n_6}{64}+\frac{n_7}{128}+\frac{n_8}{256}
=\frac{65,373,416}{256}>255,300.
~~~

These stock counts exclude full formal representatives whose excess is confined to the first three positive positions. Actual realization of that late-excess condition by the newly selected integer is not assumed merely because its formal representative has it.

## 2. Exactly three cells are removed

Write

~~~math
a=d=414308493,\qquad b=2274365983.
~~~

The incoming54 partition has the known multiset

~~~math
39\times(a+b),\qquad14\times b,\qquad2\times a.
~~~

Its cuts are $[jz]_u$, $0\le j\le54$. The outgoing bit adds the cut $[-z]_u$, giving the mechanical55 partition used throughout the selected population.

The new cut lies in the former gap between $[40z]_u$ and $[52z]_u$. Indeed, with $\varepsilon=a/(53u)$,

~~~math
\frac zu=\frac{31}{53}+\varepsilon,
\quad
\frac{[40z]_u}{u}=\frac{21}{53}+40\varepsilon,
\quad
\frac{[52z]_u}{u}=\frac{22}{53}+52\varepsilon,
\quad
\frac{[-z]_u}{u}=\frac{22}{53}-\varepsilon.
~~~

The rational-grid positions 21 and 22 are consecutive; the two additional incoming54 points lie near rational-grid positions 0 and 31. Thus these really are adjacent old cuts around the new one. The two resulting lengths are

~~~math
[-z]_u-[40z]_u=\frac{u-41a}{53}=b,
\qquad
[52z]_u-[-z]_u=53\varepsilon u=a.
~~~

The former length was $a+b$. Therefore the exact mechanical55 gap multiset is

~~~math
38\times(a+b),\qquad15\times b,\qquad3\times a.
~~~

Discard precisely the three width-$a$ cells. The remaining 53 cells all have width at least $b$. The exact row gives

~~~math
64b=145559422912>137528045312=u,
\qquad b>u/64.
~~~

No selected counts from a separate peer packet enter this deletion.

## 3. Two refined lifts and a source not divisible by 3

For each remaining cell $C=[a_C,b_C)$ and height $h$, use the same ideal interval and necessary ordinary envelope as FC4:

~~~math
J_{C,h}=(x2^{h+a_C/u},\,x2^{h+b_C/u}),
\qquad
I_{C,h}=(\Lambda^{-1}x2^{h+a_C/u},
                 \,\Lambda x2^{h+b_C/u}).
~~~

The construction chooses inside $J_{C,h}\subset I_{C,h}$; membership in the ideal subinterval is not imposed as a universal genuine-target requirement.

Since the cell width exceeds $u/64$, $\log2>1/2$ and $x>2^{71}$,

~~~math
|J_{C,h}|
=x2^{h+a_C/u}\bigl(2^{(b_C-a_C)/u}-1\bigr)
>x2^h\frac{\log2}{64}
>2^{h+64}=4\cdot2^H.
~~~

For a code $\sigma$, retain the already specified full formal representative. Let $\widehat\rho_\sigma$ be its source residue projected modulo

~~~math
2^{H+1}.
~~~

This chooses one of the two refinements of the code's old residue modulo $2^H$. Choosing this particular refinement is a construction choice; it is not an assertion that every genuine realization of the old code has that bit.

The interval length is greater than twice this new period. Thus the progression

~~~math
\widehat\rho_\sigma+2^{H+1}\mathbb Z
~~~

has at least two members in $J_{C,h}$. Take two consecutive such members. Their difference is the power of two $2^{H+1}$, which is nonzero modulo 3, so they cannot both be divisible by 3. Choose one not divisible by 3.

All chosen source integers are positive and odd. Within a height/cell, old code classes were already distinct modulo $2^H$, including across different $r$ because $\nu_2(X+1)=r+1$. Their refinements cannot collide. Across cells and heights the ideal intervals are disjoint. Therefore all chosen integers are distinct and relatively prime to 3.

They satisfy ordinary interval/residue count inequalities at their actual coarse positions. This gives no assigned-phase corridor incidence by itself.

## 4. The selected integer now realizes the actual stopping condition

Let the code stop at positive position $j$. Write $s$ for the sum of its recorded prior excess entries, and put

~~~math
E_{\rm pre}=r+2(j-1)+s.
~~~

The pre-saturation condition is $E_{\rm pre}<H$, hence $E_{\rm pre}\le H-1$. Every exact recorded edge is determined by at most $H$ source bits. Congruence to the formal representative modulo $2^{H+1}$ therefore gives the same actual initial exponent-one run and all recorded positive exponents.

The necessary terminal exponent lower bound is

~~~math
e_{\min}=\max(2,H-E_{\rm pre}).
~~~

It has two functions: positivity of the terminal gap and crossing the precision threshold. Since

~~~math
E_{\rm pre}+e_{\min}\le H+1,
~~~

the chosen source residue modulo $2^{H+1}$ preserves the divisibility condition that the formal representative satisfies at this edge. If $U$ is the actual odd state immediately before it, then

~~~math
2^{e_{\min}}\mid 3U+1,
\qquad
e_{\rm actual}=\nu_2(3U+1)\ge e_{\min}.
~~~

Thus this actual integer trajectory has a positive terminal gap and reaches the stopping threshold at exactly the stated position. All earlier recorded prefixes remain below that threshold.

This includes the raw threshold case $L-2j-s=-1$, where $E_{\rm pre}=H-1$ and two terminal valuation bits require precisely the added source bit. There can be many such prefixes. None is discarded by a false one-exception-per-stratum argument.

Because the source is positive and odd, its actual recorded trajectory and terminal successor are positive odd integers. The source is also not divisible by 3, and all later odd-map states are automatically nonzero modulo 3.

The statement ends at this actual stopping condition. The terminal valuation may overshoot the formal representative's terminal entry. In particular:

- actual total excess need not equal or remain below $Q_r$;
- actual positive-run length need not equal 33;
- the actual terminal height or continued canonical height path need not be nonnegative;
- actual realization of the formal late-excess condition is not guaranteed in every code;
- the complete formal word, its endpoint, scale, PE labels and OE price are not yet coupled to this source integer.

The formal representatives retain those previously checked properties as formal words. This proof does not promote them to properties of the selected integer's full trajectory.

## 5. Enough exact selected phase weight remains

Retain FC4's chronological assignments and exact canonical selected weights on the 53 surviving cells. The deleted cells and all of their codes, phases and integer assignments are simply absent. Distinctness, correct cell labels, the fifteen disjoint $q\bmod15$ pools, the spread rank selections and the buffers $t\ge129$, $t+70<u$ are inherited.

FC4 proves total exact phase weight greater than $40S$. Every one of the three deleted cells has weight strictly below $S$, since each assigned nonroot phase has weight below $2^{-h}$. Consequently

~~~math
M_{\rm retained}>40S-3S=37S>9,446,100.
~~~

This is a deletion from one constructed common phase assignment, not an intersection of independently selected packets.

For every scalar root in $R_1$,

~~~math
W(x)
<\frac{51}{50}\,3\cdot2^{31}
<6,580,000,000.
~~~

Since $7781/5440000<1/699$ and $6,580,000,000/699<9,420,000$,

~~~math
M_{\rm retained}>9,446,100>9,420,000
>\frac{7781}{5440000}W(x).
~~~

Thus the actual selected-mass lower share is still exceeded uniformly on the narrower scalar strip. No stronger $W/600$ normalization is claimed.

Deleting cells only reduces the existing gross length and full formal-word OE sums. In particular

~~~math
\sum_{\rm selected}(r+\ell)<127,512,000,000<u,
\qquad
\sum_{\rm selected}\eta_t w_t<129,600,000.
~~~

The scalar choices

~~~math
\Delta_{\rm formal}=W/10,
\qquad
V_{\rm formal}=\Delta_{\rm formal}+\frac W6(1+1/x)-1
~~~

retain the displayed renewal identity, the known scalar floors and $0<V_{\rm formal}<W/2$. The charge is affordable because $W(x)\ge W(X_{\rm lo})>6,365,666,462$ throughout $R_1$.

The OE sum here is still the price of the formal complete representatives. Actual realization of that complete-word price by the newly selected integer remains unproved.

## 6. Refined lift count and the still-open fine-phase graph

Because $R_1$ lies inside FC4's scalar strip, its ordinary envelope bound still holds:

~~~math
\operatorname{diam}I_{C,h}<2^{h+66}.
~~~

For a chosen refined class modulo $2^{H+1}=2^{h+63}$, the whole envelope therefore contains at most eight integer lifts. This is an eight-lift bound for a refined label, not for an old unrefined code when both extra-bit choices are retained.

A universal actual-target incidence graph must carry both refinements of an old code unless a genuine selector fixes the added bit. The control's choice of its formal representative's bit is not such a universal selector.

The lifts form consecutive members of a progression with step relatively prime to 3. Every three consecutive members contain one multiple of 3. Hence among at most eight raw lifts, at most six are relatively prime to 3.

Each remaining integer permits at most one fine phase at fixed height and root, by PI-r1:

~~~math
Y(X)=u\log_2\frac{X}{2^h x},
\qquad
0<Y(X)-q+t\log_2\Lambda<u\log_2\Lambda<\frac14.
~~~

If eligible, $q$ is the ordinary nearest integer to $Y(X)$, in the allowed range, and $t=[z^{-1}q]_u$. The exact strict inequality and correct-cell/buffer requirements remain to be checked. No modulo-$u$ reduction of an out-of-range nearest integer is permitted.

This bounds candidate supply; it does not establish that any of these candidates fits the assigned phase or the required full word. The selected coarse integer was chosen for its interval, residue and prime-to-three properties, not by solving the fine-incidence graph.

## 7. Exact new content and remaining boundary

Compared with FC4, the construction now additionally retains:

- only cells wide enough for two members of the refined progression;
- a source residue refinement modulo $2^{H+1}$;
- actual positive odd source integers not divisible by 3;
- actual realization of every recorded pre-saturation edge and the terminal valuation lower bound defining the stopped code;
- at most eight raw, or six prime-to-three, integer candidates per chosen refined label before the unique-phase test.

It preserves the exact fixed-row scalar normalization, code stock on the retained cells, distinct chronological indices and exact selected weights, the compulsory mass share, individual formal word properties, ordinary coarse integer count capacities, the gross length budget and the displayed formal scalar resource.

It still does not prove:

- fine phase-corridor incidence of the chosen integer at its assigned index;
- exact terminal overshoot, continued nonnegative canonical heights, the prescribed full $Q_r$ and $\ell$, or full representative-word/PE/OE coupling;
- shared-path agreement, actual disjoint renewal intervals, incoming ancestry or the compulsory inversion-pair carrier;
- the complete period's canonical weight sum or cyclic successor/closure equations;
- any surviving canonical head at any root in the scalar strip.

In particular $X_{\rm lo}=2^{71}+3$ remains only a reference scalar certificate: its actual exponents $(1,4)$ give $L_2=-2$, so that endpoint has no licensed canonical head. The family works as a relaxation uniformly across $R_1$ and does not rely on attaching a head there.

The new result is a stronger control of the declared relaxation, not an integer-cycle construction or an exclusion of the genuine target. The remaining joint predicate must fit a prime-to-three stopped-prefix integer into its actual fine phase corridor and realize a compatible complete word and shared path.
