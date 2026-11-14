# Joint six-transition image capacity for L6 and E5

Date: **2026-11-13, America/Los_Angeles**.
Author: JASPER3's scoped analytical helper, circle_challenge.
Status: **new research contribution; independent review required**.
This is not an independent review of the terminal lemma to which this author
contributed. No research code, new enumeration, deeper connector, or remote
edit was used. The prior proofs and reviews remain unchanged.

Sources: [parent §§2,6](../2026-11-13-sr03-JASPER3-02-work.md),
[terminal interval lemma](terminal_capacity_contribution.md), and
[profile certificate §§2–4](profile_capacity_certificate.md).
The last two local source files were read at SHA256
4321df52d981bb2adfadaf6d03f920ddaf932af02c7f7804a52633c9b0321b78 and
001a04414c5de49768cdca8ad769847741c325f24835bc7970d5a73bdecf9d60,
respectively. Adopted SRBC's native geometry is used through the parent's
specified source, blob 9c3d650e8454f42145fe9bde22e4ec238c443243.

## Finding

Disjoint actual occurrences do not justify counting the real image union once:
the overlap carries two different native image classes. Retaining that
multiplicity and the actual
image lengths nevertheless gives the stronger candidate

$$
\boxed{
L_6+E_5<
\frac{6005m-8507}{18432\cdot3^6}+18
}\qquad(m>319/13).
\tag{SI.1}
$$

The merged family has ten word cells. Four final images lie below the terminal
cut, four above it, and two straddle it. The existing sharp interval errors
therefore sum to 18. This is a geometric refinement of the same native
capacity, not an additional correction budget.

At the current profile packet's derived cap $m\le893735$, (SI.1), with the
small-$m$ case handled below, gives $L_6+E_5\le417$. Together with that packet's
$E_4\le827$, $E_6\le105$ and exact $\mathcal G_3$ identity, the proposed
consequence is $h\ge1312$. Both this new bound and its consequence require
independent review; no canonical feedback beyond that cap is attempted here.

## 1. One cycle, equal horizons, and the exact two-step geometry

Keep the parent's actual least positive integer cycle, its minimum $m>1$,
and $I=[m,2m)$. Write

$$
a=\frac{4m-1}{3},\quad
d=\frac{16m-7}{9},\quad b=\frac{16m-5}{9},
$$

$$
r=\frac{9m+5}{8},\quad c=\frac{6m+1}{4},\quad
v_H=\frac{3m+1}{2},\quad
\ell=\frac{18m+7}{16},\quad p=\frac{18m+5}{16}.
$$

The first two transitions of an $L_6$ window use $F_m^2$; those of an $E_5$
window use $\Psi_m$. Each then has exactly four further low transitions.
For $E_5$ the counted initial state is the last low state before the singleton
high; its counted terminal is the fifth low state after that high.
Thus its terminal occurrence cannot also terminate an all-low six-transition
window. Initial occurrences are likewise disjoint on the actual cycle.

The $(1,2)$ branch of $F_m^2$, on $[m,a)$, and that of $\Psi_m$, on $[a,b)$,
have the identical affine map $(9v+5)/8$. They join at $a$ without a gap,
with the same odd-terminal native class and source-unit predicate. Merge them.
The resulting four prefix families are:

| Two-step word | Initial interval | Two-step image | Odd-terminal native source | Image phase |
|---|---|---|---|---|
| $(1,2)$, merged | $[m,b)$ | $[r,2m)$ | $v=11+16t$ | $z=13+18t$ |
| $(2,1)$ | $[a,d)$ | $[v_H,2m)$ | $v=9+16t$ | $z=11+18t$ |
| $(2,2)$ | $[d,2m)$ | $[m,\ell)$ | $v=1+32t$ | $z=1+18t$ |
| $(1,3)$ | $[b,2m)$ | $[m,p)$ | $v=19+32t$ | $z=11+18t$ |

These congruences include the extra last-oddness bit. For example the last row
comes from $9v+5\equiv16\pmod{32}$, hence $v\equiv19\pmod{32}$.
The source condition $3\nmid v$ remains imposed on each full word; it is not
replaced by the weaker endpoint condition $3\nmid z$.

Before the remaining four steps, put

$$
U=F_m^2(I)\cup\Psi_m(I),\qquad
D=F_m^2(I)\cap\Psi_m(I).
$$

Directly from the half-open images,

$$
U=I\setminus[\ell,r),\qquad
D=[m,p)\cup[v_H,2m).
\tag{SI.2}
$$

The overlap has length $5m/8-3/16$, so it is not a negligible seam error.
The image multiplicity is exactly one on $U\setminus D$ and two on $D$.
Injectivity of $F_m^4$ preserves this multiplicity on the final images.

### Why disjoint occurrences do not justify one-copy image capacity

On the lower overlap, the $(2,2)$ and $(1,3)$ native images have residues
$1$ and $2$ modulo nine. On the upper overlap, the $(2,1)$ and $(1,2)$ images
have residues $2$ and $4$ modulo nine. Consider a common four-step word cell,
with map

$$
w=\frac{81z+\rho}{2^A}.
$$

If its two final native progressions had the same residue modulo $3^6=729$,
then $81(z_1-z_2)\equiv0\pmod{729}$, forcing $z_1\equiv z_2\pmod9$.
This contradicts the stated phases. Since final points are odd, their
progressions of step $2\cdot3^6$ are also distinct. The physical overlap can
therefore accommodate both classes without any equal-state collision.
Counting the union only once would discard valid native slots.

## 2. The remaining four steps, without a search

Set

$$
\alpha=\frac{32m-23}{27},\qquad
\beta=\frac{128m-119}{81}.
$$

For $m>319/13$, the relevant endpoints have the strict order

$$
m<p<\ell<r<\alpha<a<c<v_H<\beta<d<2m.
\tag{SI.3}
$$

Substitution into the two affine branches of $F_m$ gives this complete
four-step table:

| Input cell for $z$ | Four-step word | $F_m^4(z)$ |
|---|---|---|
| $[m,\alpha)$ | $1212$ | $(81z+85)/64$ |
| $[\alpha,a)$ | $1221$ | $(81z+101)/64$ |
| $[a,\beta)$ | $2121$ | $(81z+119)/64$ |
| $[\beta,d)$ | $2122$ | $(81z+119)/128$ |
| $[d,2m)$ | $2212$ | $(81z+143)/128$ |

The four prefix-image intervals in §1 meet respectively 5, 3, 1 and 1 of
these cells. Thus there are exactly ten composite six-transition word cells.
The physical low/high distinction inside the merged $(1,2)$ source interval
does not require an extra native cylinder or rounding charge.

For a concise check of the final lengths, injectivity and (SI.2) give the
final multiplicity as $\mathbf1_{F_m^4(U)}+\mathbf1_{F_m^4(D)}$.
The latter set consists of four disjoint intervals:

$$
F_m^4(D)=
\left[m,\frac{18m+7}{16}\right)
\ \cup\
\left[\frac{9m+5}{8},\frac{162m+143}{128}\right)
$$

$$
\hspace{8mm}\cup\
\left[\frac{81m+85}{64},\frac{1458m+1765}{1024}\right)
\ \cup\
\left[\frac{243m+319}{128},2m\right).
\tag{SI.4}
$$

The third interval straddles the terminal cut $a$; the first two are below
it and the fourth above. Their lengths on each side are

$$
|F_m^4(D)\cap[m,a)|=\frac m3-\frac{281}{384},
$$

$$
|F_m^4(D)\cap[a,2m)|=\frac{295m}{1536}-\frac{1337}{3072}.
\tag{SI.5}
$$

For $F_m^4(I)$ the two gaps below $a$ have lengths $3/16$ and $27/128$;
the two above have lengths $1/4$ and $9/32$. The removed source gap
$[\ell,r)$ lies in the first four-step cell. Its image is above $a$ and has
length $243/1024$. Hence

$$
|F_m^4(U)\cap[m,a)|=\frac m3-\frac{281}{384},
$$

$$
|F_m^4(U)\cap[a,2m)|=\frac{2m}{3}-\frac{1337}{3072}.
\tag{SI.6}
$$

Equations (SI.5)–(SI.6) give the exact final lengths **with multiplicity**:

| Terminal part | Total length with multiplicity |
|---|---|
| $[m,a)$ | $2m/3-281/192$ |
| $[a,2m)$ | $(1319m-1337)/1536$ |

In particular, nearly the entire lower terminal part is double-covered.
The improvement comes from the actual upper images, not from pretending
the two histories share a single native progression.

## 3. Native counting and all rounding charges

Every composite word has six odd transitions. Its odd-terminal native
entrances have modulus $2^{E+1}$ and its terminal progression has step
$2\cdot3^6$, independent of that word's $E$. Requiring the same source to
be prime to three removes one progression-index class modulo three.
The terminal state is low and its next actual odd successor is at least $m$.
Thus the parent's exact terminal filter applies on that very progression.

Below $a$, its allowed index density is $1/3$ and interval excess is
strictly less than $4/3$. Above $a$, density is $1/2$ and excess is strictly
less than 2. A cell crossing $a$ has total excess strictly less than $7/3$,
using the shared arithmetic phase across its two parts. These are the
already supplied interval lemmas, not independently optimized source and
endpoint witnesses.

The ten cells split as follows:

| Prefix | Final cells wholly below $a$ | Wholly above $a$ | Crossing $a$ |
|---|---:|---:|---:|
| $(1,2)$ | 2 | 3 | 0 |
| $(2,1)$ | 2 | 1 | 0 |
| $(2,2)$ | 0 | 0 | 1 |
| $(1,3)$ | 0 | 0 | 1 |
| Total | 4 | 4 | 2 |

The length contribution is therefore exactly

$$
\frac{2m/3-281/192}{6\cdot3^6}
+\frac{(1319m-1337)/1536}{4\cdot3^6}
=\frac{6005m-8507}{18432\cdot3^6}.
$$

The total error is strictly less than

$$
4\cdot\frac43+4\cdot2+2\cdot\frac73=18.
$$

Summing gives (SI.1). Counting overlapping real intervals separately here is
deliberate and justified by the actual families. No global disjointness across
the two histories was inserted. Within a family, the inherited injectivity
and half-open cells preserve the original counting argument.

## 4. Fixed-cap consequence and remaining scope

At $M=893735$, the leading fraction in (SI.1) is

$$
\frac{6005M-8507}{18432\cdot729}
=399+\frac{5535896}{13436928}<400.
$$

Thus (SI.1) gives $L_6+E_5<418$, hence $L_6+E_5\le417$.
For the remaining case $1<m\le319/13<25$, the previously established separate
capacities already give $L_6\le14$ and $E_5\le12$, so the same uniform
417 bound holds. No convergence basin or additional minimum-height premise
is needed to cover that case.

Using the current profile packet's other two integer capacities gives

$$
\mathcal G_3=L_6+E_4+E_5+E_6
\le417+827+105=1349.
$$

Its exact identity $\mathcal G_3=6597-4h+3R+K_3$, with $R,K_3\ge0$, then yields

$$
h\ge\frac{6597-1349}{4}=1312.
$$

The displayed relaxed $h=1274$ profile has $L_6+E_5=286+284=570$ and fails
this new common-image constraint. This does not contradict its certified
optimality for the previous capacity-total projection; that projection
omitted the joint image geometry.

The strongest prior is the existing six-step native progression and terminal
filter, together with the exact incoming connector. The new delta is their
joint geometric use: merge the identical $(1,2)$ branch, retain the
multiplicity-two overlap, and use the actual four-step image lengths before
rounding. This supplies no native realization or universal connector theorem.
The next required action is independent review of this fixed-depth table and
its counting assembly; no automatic deeper connector or computation is
proposed.

## 5. Direct canonical feedback from the adopted cap

This successor calibration is by parent JASPER3. It depends on (SI.1) and
the already accepted all-length identity (PC.2), and requires separate
independent review of this assembly. Put
$S=L_6+E_5$ and $J(m)=(6005m-8507)/(18432\cdot3^6)+18$.
The small-m separate bound S<=26 covers every case below SI.1's threshold.
For each of the following large M, therefore, m<=M uniformly implies
S<=ceil(J(M))-1.

Starting directly from adopted m<=c<=915263 gives:

| Common cap M | S=L_6+E_5 | E_4 | E_6 | G_3 upper bound | Implied h |
|---:|---:|---:|---:|---:|---:|
| 915263 | 427 | 847 | 107 | 1381 | >=1304 |
| 892019 | 416 | 826 | 104 | 1346 | >=1313 |
| 891503 | 416 | 825 | 104 | 1345 | >=1313 |

For the S column, the exact remainders after its stated integer part are,
in order, 442256/13436928, 8668244/13436928 and 5569664/13436928.
At M=892019, H_4=826+701/8748 and H_6=104+76517/78732.
At M=891503, H_4=825+5321/8748 and H_6=104+72389/78732.
Thus every separate strict integer rounding is checkable.

As already established in PC.4's clean-rank argument, for c>=890000
the adopted m>=c-936 implies clean high ranks at most 33:
the rational cross-product margin is 15431233. Select k=H-33 high slots
whose ranks exceed 33, and use the SAME adopted numerator resource

```math
c<960484-604A_{33}(k),\qquad
A_R(k)=\frac{k}{12}+\frac{7k(k+2R+1)}{243\cdot6597}.
```

The needed exact charge margins are

```math
604A_{33}(1271)-68458=\frac{1423623}{1603071}>0,
\qquad
604A_{33}(1280)-68974=\frac{50286}{1603071}>0.
\tag{SI.7}
```

Thus h>=1304 gives c<892026, hence c<=892019 by the adopted native
congruence c=7 or 11 modulo 12. The next capacity row gives h>=1313,
then c<891510 and hence c<=891503. The branch c<890000 already satisfies
both resulting caps. The final row is stable at h>=1313.
Each step replaces the same numerator bound; none is added to another.

The resulting candidate is

```math
\boxed{h\ge1313,\qquad m\le c\le891503.}
\tag{SI.8}
```

This proof starts from adopted SRBC, the terminal/prefix lemmas and the
fixed six-transition joint image table. It uses neither the /01 episode
catalogue nor the finite optimization as a premise. It also needs no
additional small-minimum exclusion.

If h=1313, the last capacity row and PC.2 give

```math
3R+K_3\le0.
```

Hence R=K_3=0. Every high block has length one or two, every low episode
has length at least three, and every episode immediately following a
double-high block has length at least six. In addition the three separate
integer bounds must all be attained:

```math
L_6+E_5=416,\qquad E_4=825,\qquad E_6=104.
\tag{SI.9}
```

These are necessary conditions on the same cycle, not a native construction.

## 6. A common profile survives the strengthened projection

The prior 1274 profile fails (SI.1), so it is not a survivor of the refined
conjunction. The following DIFFERENT, explicit profile passes the 35 old
capacity rows plus this one new joint row at M=891503. No optimizer was
rerun: this is an analytical construction.

Use the same [a,b;ell] notation, with high length 1+b after every edge.
The table gives one profile with R=0:

| a | b | ell | Number |
|---:|---:|---:|---:|
| 0 | 0 | 3 | 88 |
| 0 | 0 | 4 | 542 |
| 0 | 0 | 5 | 178 |
| 0 | 0 | 6 | 104 |
| 0 | 1 | 5 | 1 |
| 1 | 0 | 6 | 1 |
| 1 | 1 | 6 | 132 |
| 1 | 1 | 7 | 1 |
| 1 | 1 | 8 | 66 |

An explicit cyclic edge order is

```math
[0,0;3]^{88}[0,0;4]^{542}[0,0;5]^{178}[0,0;6]^{104}
[0,1;5][1,1;6]^{132}[1,1;7][1,1;8]^{66}[1,0;6].
\tag{SI.10}
```

It returns to its starting flag. The counts are q=1113, B=200, h=1313;
the low lengths sum to 5284, so u=6597. All incoming-double-high episodes
have length at least six and every low length is at least three.
Thus R=K_3=0, with maximum low length eight.

Its nonzero observables are

| Family | Values in increasing index order |
|---|---|
| L_1,...,L_7 | 4171,3058,1945,920,437,133,66 |
| W_1,...,W_6 | 3971,2858,1745,720,238,66 |
| E_1,...,E_6 | 913,913,913,825,283,104 |

All later registered counts are zero, and L_6+E_5=133+283=416.
At M=891503 the L_6,L_7 integer capacities are 286,106; the E_4,E_5,E_6
capacities are 825,284,104; and the W_5,W_6 capacities are 524,200.
The same conservative lower bounds used in the earlier profile certificate
cover the other nonzero counts, since M>890000. Thus all 36 inequalities,
including q>=1 and the new joint row, hold on this one cyclic word.

The inequality in §5 and this witness show that **1313 is the exact minimum
of the strengthened fixed-M profile projection**, also without a length cap.
This assertion concerns exactly the displayed capacity inequalities.
No native states, native cylinder phases, shortcut timing or canonical rank
placement have been assigned.

### 6.1 A narrowly stated scalar compatibility check

The profile also passes those same capacity inequalities at the smaller
declared minimum parameter m_0=890843. It has the scalar root parameter
c_0=891047, so c_0-m_0=204 is positive, divisible by four and at most 936,
and c_0 is 11 modulo 12. Both parameters are odd and prime to three.
This checks the displayed gap/congruence predicates; it is not a claim
that an early proper split, its full multiplicative condition, or an actual
canonical orbit has been realized.

The tight capacity checks at this declared m_0 are

```math
J(m_0)=416+\frac{1606364}{13436928},\quad
H_4(m_0)=825+\frac{41}{8748},\quad
H_5(m_0)=283+\frac{23369}{26244},\quad
H_6(m_0)=104+\frac{67109}{78732}.
\tag{SI.11}
```

The other counts have the large margins already shown; in particular
T_6=H_5+2 and T_7=H_6+2.
This uses one declared minimum for all capacities.

Unlike the withdrawn earlier c=m=M proposal, test the clean-rank bound
at THESE two parameters. The displayed rational estimate gives

```math
s<\frac{6597\cdot81\cdot2407}{56\cdot890843}<26,\qquad
26\cdot56\cdot890843-6597\cdot81\cdot2407=10870109>0.
```

Thus its licensed cutoff is 25, and h=1313 prices k=1288 ranks above 25.
The associated root inequality is not violated by c_0, because

```math
960484-604A_{25}(1288)-891047
=\frac{94672715}{1603071}>0.
\tag{SI.12}
```

This is survival of the **specific displayed capacity and clean-rank/root
inequalities**, not full conditional canonical compatibility. It does not
construct ranks or the canonical numerator, satisfy an unlisted condition,
or provide ordinary integer closure. It shows why repeating only these
scalar tests on the same selected profile supplies no further contradiction.
Native phase/ordering compatibility and stronger same-path inequalities
remain legitimate next questions.

## 7. Disposition of this fixed-depth continuation

The new capacity improves the previous total-only projection and rejects
its minimizing profile. The replacement profile then attains the refined
projection's boundary. The overlap counterexample remains essential:
one-copy union packing would be false, while counting actual multiplicity
and actual image lengths yields a valid gain. The surviving profile is an
explicit boundary of this selected projection, not a method-wide limitation.

All new claims in §§5–6 require independent review separate from this
companion's material authors. No new computation, deeper connector or
automatic expansion accompanied this analytical successor.
