# OTTER12 review — weighted addresses and the actual difference forcing

## Receipt, sources, and conclusion

- Identity scope: internal support for the same OTTER12 contribution and
  token. No additional identity claim or remote write.
- Resumed intake head supplied by root:
  4c23b23588bdcd9c3affcfdcb9c9e55e8b5fb165.
- Resumed contract supplied by root:
  9cbdb2d11806b09c14c30570273ecb4c02e453ac.
- Directly read: otter-peer-maple4.md, FS1–FS4; otter-peer-oak7.md,
  M19–M21; otter-peer-maple3.md, DG/RP; otter-peer-maple2.md, RV/MT.
- MAPLE04 author cutoff: cf75a86b52cea8251fffe94fd8ce20441a5f2c1f.
- OAK07 author cutoff: e54207533a2ac0cf3580a56011ca022bc0b010cc.
- Retained prior: OTTER PT/CT1, IBEX12/06 I13–I14, and the earlier
  OTTER independent audits of the renewal residue, harmonic capacity,
  and selected-event delay.
- Method: analytic source review and derivation. No scans, numerical
  execution, new source-head search, remote publication, or new identity.

**Result.** The inspected MAPLE and OAK steps are accepted conditional on
their explicitly retained fixed-FR premises. Their useful synthesis is
more specific than another support floor:

1. Almost all closure-weighted pairs in OAK's one fixed packet have
   their first backward nonzero MAPLE forcing within 39 actual steps.
   The same pairs have their next $r+1$ forcing positions equal to zero.
2. A small pair selected from that very packet also has this profile;
   there is no merge of independently selected endpoints or offsets.
   Its first forcing exponent also obeys an exact local dyadic-attachment
   identity, recorded in DA5 below.
3. A bounded-delay map takes the fixed packet to actual IBEX $S_3$
   sources with controlled state size and canonical mass. Its original
   39-step incoming addresses are ancestry labels, not automatically the
   39-step addresses of the selected images.
4. If the winning renewal length is $r\ge2$, a one-step refinement
   does preserve a shallow address theorem: a fixed-height $S_3$
   packet carries more than $W/48000$ and has more than $2^{11}$
   distinct 40-step incoming factors.

These are necessary common-witness constraints. No head-conditioned
eligibility deficit, collective capacity contradiction, or row exclusion
is proved.

## DA1. Domain and prior-chain boundaries

All fixed-row conclusions retain one genuine FR02 cycle on


```math

(n,u,z)=(217976794617,137528045312,80448749305),
\quad \gcd(z,u)=1,
\quad \Lambda=2^n/3^u=1+\delta.

```


Its actual odd states have least period $u$, its root is $x$, and its
canonical heights are $L_t\ge0$. The actual exponents satisfy


```math

2^{e_t}X_{t+1}=3X_t+1,\qquad
g_t=e_t-1=a_t+L_t-L_{t+1}.

```


MAPLE MT, at its full fixed-FR corridor premises, identifies $x$ with
the numerical minimum and proves


```math

L_t=\left\lfloor\log_2(X_t/x)\right\rfloor,\qquad
x=W_0<W_1<\cdots<W_{u-1}<2x,

```


where $q=[zt]_u$ and $W_q=2^{-L_t}X_t$. This identification is not
imported to arbitrary CR12 rows.

Write the canonical closure weights as $\omega_t$, with


```math

W:=\sum_t\omega_t=\frac{3\delta x}{\Lambda},
\qquad
\omega_t\le\frac{x}{X_t}\le\Lambda\omega_t,
\qquad \omega_t<2^{-L_t}.
\tag{DA1}

```


These are the canonical weights, not the logarithmic closure weights
used in root's separate generic $S_3$-mass theorem.

The numeric FS4 corollary remains conditional on the certified
$\delta x>21218888209/10$, the stated $\Lambda$ bound, and the
fixed row. The OAK M20 packet remains conditional on FIR02/06's
same-cycle low-reset mass $W_{\mathrm{reset},\le9}/W>0.1559$, as well
as the displayed scalar bounds. This audit checks their downstream use;
it does not re-certify the entire FIR/CEDAR/FR01 chain.

The exhaustion $r\le84$ at $L\le9$ can be checked at these same
premises. The exact renewal residue implies
$2^{r+1}\le X_t+1$, whereas MT and $x<2^{75}$ give
$X_t<2^{85}$. Thus an integral such state has $r\le84$.
No prior mass packet from OAK06 is needed to derive M20 once these
inputs and the low-reset mass are retained.

## DA2. MAPLE FS1–FS4 audit

### The height lift and forcing support

Define the octave lift


```math

\mathcal H(q)=L_{t([q]_u)}-\lfloor q/u\rfloor,\qquad
\kappa_q=2^{-\mathcal H(q)}.

```


Then


```math

\mathcal H(q+u)=\mathcal H(q)-1,\qquad
e(q)=1+\mathcal H(q)-\mathcal H(q+z).
\tag{DA2}

```


For $0<d<u$, let


```math

b_d(q)=\mathcal H(q+d)-\mathcal H(q),\qquad
F_d=\{q\bmod u:b_d(q)\ne0\}.

```


The letter $b_d$ here is MAPLE's $a_d$, renamed to avoid confusion
with the mechanical bit $a_t$. Its support is exactly that of
$\kappa_{q+d}-\kappa_q$, and therefore exactly that of the genuine DG
primitive forcing $A_q^{(d)}$.

For an incoming exponent factor $I_k(q)$ of length $k$,


```math

e(q+d)-e(q)=b_d(q)-b_d(q+z)

```


implies


```math

I_k(q+d)\ne I_k(q)
\ \Longrightarrow\
q\in U_{k,d}:=\bigcup_{j=0}^{k}(F_d+jz).
\tag{DA3}

```


This implication and its indexing are correct.

### Why no uncut component is missing

Let $g=\gcd(d,u)$, $\ell=u/g$, and $s=d/g$. On every orbit of
the permutation $q\mapsto q+d$,


```math

\sum_{j=0}^{\ell-1}b_d(q+jd)
=\mathcal H(q+su)-\mathcal H(q)=-s\ne0.

```


Consequently every component meets $F_d$, and therefore $U_{k,d}$.
Cutting the component edges indexed by $U_{k,d}$ leaves precisely one
path per cut, with constant incoming factor on each path. Thus


```math

p_{\mathbf g}(k)\le |U_{k,d}|\le(k+1)|F_d|
\tag{DA4}

```


has no missing $+1$ or $+\gcd(d,u)$ term.

### The integer attachment step

A fixed actual incoming word gives


```math

2^{E_\gamma}X_t=3^kX_{t-k}+C_\gamma

```


and hence a single residue for $X_t\bmod3^k$, including when the
segment crosses the canonical root. Distinct positive integer states
below $3^k$ cannot share that word. Least period is needed when
converting phases into distinct numerical states.

This proves both the count inequality and the stronger incidence
statement in FS3: every uncut constant-word path contains at most one
selected bounded state. This is the incoming integrality gate. It is
not justified merely by positivity or a freely assigned forcing word.

### FS4 constants

At $L\le9$, $X_t<2^{85}<3^{54}$; the latter follows from
$3^{48}>2^{76}$ and $3^6>2^9$. Thus $N_9\le55|F_d|$.
The strict weight bounds give


```math

W<N_9+(u-N_9)/1024,
\qquad
|F_d|>\frac{1024W-u}{55\cdot1023}.

```


The source's conservative substitution checks:


```math

W>6365666462,\quad
u/1024=134304731.75,\quad
N_9\ge6231361731,

```


and


```math

55\cdot113297486=6231361730.

```


Therefore $|F_d|\ge113297487$ for every $0<d<u$, conditional on the
displayed certified scalar premises. Root inclusion and the removal
of the one automatic adjacent angular seam are handled correctly.

This remains a support bound over all heights. It does not locate
the support in the low packet or bound its signed magnitude or
canonical weight.

## DA3. OAK M19–M21 audit

### The mod-3 harmonic sieve

Actual incoming integrality gives $3\nmid X_t$. Together with the
exact renewal residue


```math

X_t\equiv2^{r+1}-1\pmod{2^{r+2}},
\tag{DA5}

```


the permitted integer set is two residue classes modulo
$3\cdot2^{r+2}$. Applying the decreasing reciprocal estimate to
both progressions in the displayed corridor gives exactly


```math

\frac{W_{h,r}}{W}
<
\frac{2\Lambda2^{-h}}{W}
+\frac{2\Lambda\log(2\Lambda^2)}
{9\delta\,2^{r+2}}.
\tag{DA6}

```


The factor two counts the two allowed classes, while the factor three
in their spacing accounts for the sieve. There is no extra independent
mass resource.

The congruence properties themselves also have rational analogues for
cycles whose common denominator is a unit modulo six. The integer
capacity improvement uses spacing of actual integral state values;
it must not be described as a residue property absent from every
rational control.

### The short-renewal packet

At the supplied scalar bounds, the coefficient


```math

B=\frac{2\Lambda\log(2\Lambda^2)}{9\delta}
<\frac{12019}{73500}2^{40}<1.798\cdot10^{11}

```


is valid. Summing the endpoint terms over ten heights and 42 lengths
gives less than $3\cdot10^{-8}$. The geometric tail starts at
$2^{-45}$, so its infinite sum is $2^{-44}$, yielding a total
tail less than $0.10220503$. Thus the retained low-reset mass gives


```math

\frac1W\sum_{h=0}^{9}\sum_{r=1}^{42}W_{h,r}>0.05369.

```


There are 840 cells after fixing the mechanical bit. Since
$840/16000=0.0525<0.05369$, one genuine packet


```math

P=R_{h,r,a},\qquad
0\le h\le9,\quad1\le r\le42,\quad a\in\{0,1\}

```


satisfies


```math

W_P>W/16000,\qquad |P|>375000\,2^h.
\tag{DA7}

```


No assumption about which $h,r,a$ wins is licensed.

### The shallow address cap

Fixing an incoming 39-step word and (DA5) confines a packet member to
one residue class modulo $2^{r+2}3^{39}$. The same reciprocal
estimate gives the source's single-word bound


```math

\frac{W_\gamma}{W}
<
\frac{\Lambda2^{-h}}{W}
+\frac{\Lambda\log(2\Lambda^2)}
{3\delta\,2^{r+2}3^{39}}.

```


The endpoint is below $2^{-32}$. Also
$2.7\cdot10^{11}<2^{38}$, $r\ge1$, and $3^{39}>2^{61}$
give a second term below $2^{-26}$. Therefore, putting


```math

\alpha:=65\cdot2^{-32},

```


every incoming address has $W_\gamma<\alpha W$.
Together with (DA7), this implies more than $2^{12}$ distinct
39-step pasts, because $65\cdot16000<2^{20}$.
The arithmetic, strictness, and address/renewal CRT step check.

## DA4. Weighted same-pair forcing localization

This is the main synthesis beyond the existing unweighted support floor.
Normalize the actual packet's weights by


```math

\mu_t=\omega_t/W_P\quad(t\in P),\qquad
\mu(\gamma)=\sum_{\substack{t\in P\\I_{39}(t)=\gamma}}\mu_t.

```


OAK's cap and packet mass imply


```math

\max_\gamma\mu(\gamma)
<16000\alpha<2^{-12}.

```


Consequently the deterministic product-weight sum on pairs with
different incoming addresses obeys


```math

\sum_{\substack{s,t\in P\\I_{39}(s)\ne I_{39}(t)}}\mu_s\mu_t
=1-\sum_\gamma\mu(\gamma)^2
>1-2^{-12}.
\tag{DA8}

```


Product weights are only notation for this quadratic sum over the one
actual packet. No random genealogy or independence assumption is made.
This is not an additional additive closure budget.

Take any pair counted in (DA8), and sort its angular ranks as
$q<q+d<u$. This sorts the same pair; it does not select new endpoints.
Both canonical heights equal $h$, so


```math

b_d(q)=0.

```


Let $p\in\{0,\ldots,38\}$ be the exact length of their common backward
exponent block. Applying (DA2) successively backward gives


```math

b_d(q-jz)=0\quad(0\le j\le p),

```


and, at the first unequal incoming exponents,


```math

b_d(q-(p+1)z)
=e(q+d-(p+1)z)-e(q-(p+1)z)\ne0.
\tag{DA9}

```


Therefore the *first backward nonzero forcing* in this same DG
difference system lies exactly $p+1\le39$ steps behind the packet
pair. This improves the generic union-of-translates statement by
using the equal-height anchor, and it identifies the first nonzero
position, not merely some support elsewhere in the system.

If the displayed exponent difference is $\Delta e$, the primitive
forcing at that position is exactly


```math

A_*=-\operatorname{sgn}(\Delta e)(2^{|\Delta e|}-1).
\tag{DA10}

```


This follows by factoring the smaller of the two dyadic endpoint
powers, using the oddness of the actual endpoint states.

The same two packet members have exactly $r$ forward exponent-one
steps. Hence matching their actual future exponents gives


```math

b_d(q+jz)=0\quad(0\le j\le r).
\tag{DA11}

```


These are $r+1$ zero-forcing positions, including the one at the
common run exit. In DG's primitive recurrence each such position has
$B=0$ and multiplies the primitive positive odd difference by three.
The shared exit exponent itself need not be equal.

Thus more than $1-2^{-12}$ of the packet's ordered pair weight has
the following joint profile: bounded equal-height endpoints, a first
backward nonzero forcing within 39 steps, and $r+1$ following zero
forcing positions. Equivalently use weight $2\mu_s\mu_t$ on each
angular-sorted unordered pair.

One may additionally pigeonhole $p=0,\ldots,38$, obtaining one
depth with more than $(1-2^{-12})/39$ of the ordered pair weight.
This selection does not prescribe a large $p$, and it must not be
silently identified with the small pair selected in DA6 below.

The internal identity_check helper independently checked (DA8)–(DA11)
from the stated FS relation and address premises. Its check was
conditional algebraic review; the source audit is the present receipt.

## DA5. PT/CT1 divisibility on those same pairs

Let $G=\gcd_t((X_t+1)/2)$, the odd shifted-lattice factor from the
accepted OTTER SL/CT1 statements. All state differences are divisible
by $2G$.

For a pair in DA4 with common past length $p$ and total shared
exponent $E$,


```math

X_t-X_s=3^p2^{-E}(U-V)

```


for their actual ancestral states. Therefore
$3^pG\mid X_t-X_s$. Their same *exact* renewal length supplies
the common residue (DA5), and so


```math

2^{r+2}3^pG\mid X_t-X_s.
\tag{DA12}

```


Only knowing at least $r$ forward ones would not justify the
$2^{r+2}$ modulus; the exact common renewal residue is retained.

At the equal-height pair,


```math

C_q=\frac{X_t-X_s}{2^{v_2(X_t-X_s)}}

```


is the DG primitive difference. Since the remaining factor is odd,


```math

3^pG\mid C_q.
\tag{DA13}

```


This is the actual PT/CT1 genealogy, not a repeated endpoint charge.
No nonabsorbed root/minimum mismatch or additional special dyadic
factor is imported. In particular $p=0$ and $G=1$ remain possible
at the stated level, and no lower bound on $p$ is proved.

The height or magnitude of the past forcing in (DA9) is not bounded
by the low height of the present endpoints. Matching a short past
can lead to large actual ancestors. The weight in (DA8) is attached
to the packet endpoints; it is not automatically the canonical
weight at the past forcing position.

### Exact exponent required at the first forcing

The original dyadic atoms retain one further local condition that a
free primitive walk can lose. Let $b,c$ be the unequal actual
outgoing exponents at the first backward nonzero forcing. Its
successor pair has equal lifted dyadic atoms, followed by the $p$
shared actual exponents of total $E$.

Let $K$ be the smaller dyadic atom at that forcing position. The
other atom is $2^{|b-c|}K$, and equality at the successor makes the
common successor atom exactly


```math

K\,2^{\max(b,c)-1}.

```


At the unequal-atom pair, oddness of the two actual states gives
$v_*=\log_2K$. DG's definition of $B_*$ then gives
$v_{\mathrm{next}}=\log_2K+B_*-1$. Dividing the successor
normalized difference by its common atom shows that the physical
successor state difference has dyadic valuation $B_*-\max(b,c)$.
The $p$ subsequent shared branches subtract exactly $E$ from
this valuation. Therefore, for the present packet difference,


```math

\boxed{
B_*=\max(b,c)+E+v_2(\Delta X).
}
\tag{DA13a}

```


In particular the exact renewal residue forces


```math

\boxed{
B_*\ge\max(b,c)+E+r+2
\ge |b-c|+E+r+3
\ge p+r+4.
}
\tag{DA13b}

```


This is a finite local attachment condition at the already selected
first forcing. It does not require reconstruction of the whole height
field. The use of lifted atoms makes the argument valid across a
canonical seam; the physical incoming branches are the actual ones.

For the original reset packet there is a further one-unit improvement:


```math

B_*\ge p+r+5.
\tag{DA13c}

```


If $p=0$, both unequal incoming exponents are at least two, so
$\max(b,c)\ge3$. If $p\ge1$, the common past block includes
the immediate incoming reset exponent, so $E\ge p+1$.
The generic (DA13b) remains the appropriate statement when a
selected image is an interior run state rather than a reset.

The identity_check helper independently counterchecked (DA13a)
and its lift/seam interpretation. The reset qualification above
was identified by root while reviewing the local control repair.

For example, a free $(B,A)=(1,-1)$ self-loop at primitive value one
cannot immediately precede the equal-height packet pair: it violates
(DA13b) for every $r\ge1$. Such a loop remains a valid auxiliary
primitive equation, but it does not realize this original dyadic
attachment. Consequently a free-walk control that omits (DA13a)
must not be claimed as a control for the augmented profile.

## DA6. A small pair with the same localized forcing profile

Let $N=|P|$. The equal-height packet, sorted in angular order, has
actual state span strictly less than $2^h x$. Thus some consecutive,
nonwrapping packet pair has


```math

0<\Delta X<\frac{2^h x}{N-1}.

```


Since $N>375000\,2^h$ and that lower bound is integral,
$N-1\ge375000\,2^h$. Consequently this exact selected pair satisfies


```math

\Delta X<\frac{x}{375000}<2^{57}<3^{39}.
\tag{DA14}

```


It cannot share a 39-step incoming word: actual incoming integrality
would make its positive difference divisible by $3^{39}$.
Hence this very pair has the DA4 profile. This step resolves a
potential mismatch between selecting a small pair and selecting
different incoming addresses.

The common renewal residue strengthens the primitive bound to


```math

\boxed{
C_q<\frac{x}{375000\,2^{r+2}}<2^{55-r}.
}
\tag{DA15}

```


Combining with CT1 on the same pair gives


```math

3^pG\le C_q<
\frac{x}{375000\,2^{r+2}},
\qquad 0\le p\le38.
\tag{DA16}

```


Its actual offset $d$ also satisfies MAPLE FS4's
$|F_d|\ge113297487$, because that theorem holds for *every* offset.
The pair is not asserted to have $d=1$, to belong to the separately
chosen $p$-rich weighted class, or to realize a separately selected
large valuation.

The older untyped MAPLE bound $C<2^{48}$ is stronger uniformly than
the worst $r=1$ instance of (DA15). The value here is the common
renewal/address/forcing profile. At $r=7$ the clean power-of-two
bound matches the older display; at $r\ge8$ it improves that display.
The packet theorem does not force $r\ge8$.

The internal identity_check helper independently checked this
same-pair specialization, including the integer $N-1$ bound and
the distinction from a separately chosen weighted depth class.

This is not a contradiction for one freely forced auxiliary walk.
MAPLE's RP control already illustrates why a small primitive value and
some zero steps do not recover the common original height field.
The new restriction concerns a weighted family of actual pairs in that
one field; no realizability theorem for arbitrary local profiles is
claimed.

## DA7. Bounded-delay transfer to the actual IBEX selected set

Let


```math

S_3=\{t:d_t^{(3)}=1,\ e_t=1\},\qquad
\widehat H_t=
\lfloor3\log_2X_t\rfloor-\lfloor3\log_2x\rfloor.

```


IBEX gives a $1110/11110$ third-shell tiling and


```math

\widehat H_{t+1}-\widehat H_t=1+d_t^{(3)}-3g_t.
\tag{DA17}

```


Map each phase to the first $S_3$ source at or after it. On an
unselected prefix, a zero bit raises height by at most one, while a
one bit lowers it by at least one. Zeros are separated by at least
three ones. For an initial integer height $H$, this gives


```math

\text{delay}\le2H+2,\qquad
\widehat H_{\rm image}\le H+1.
\tag{DA18}

```


For completeness, a length-$\ell$ prefix has at most
$\lceil\ell/4\rceil$ zeros. If $H=2k$, taking
$\ell=4k+3$ makes an all-unselected endpoint height at most $-1$.
If $H=2k+1$, $\ell=4k+4$ does the same. The first zero is the only
one that can produce a new maximum above $H$.

Let $T_1(X)=(3X+1)/2$, $T_2(X)=(3X+1)/4$. On unselected
one bits the actual map is at most $T_2$, and on zero bits at most
$T_1$. The exact block estimate


```math

T_2^3(T_1(X))=\frac{81X+101}{128}\le X
\quad(X\ge33)

```


proves the stronger state envelope


```math

X_{\rm image}\le(3X_{\rm source}+1)/2.
\tag{DA19}

```


For the fixed-FR packet $L=h$, MT gives
$\widehat H\le3h+3$. Therefore its image $J\subset S_3$ obeys


```math

\text{delay}\le D_h:=6h+8\le62,\qquad
L_{\rm image}\le h+1\le10.
\tag{DA20}

```


The latter follows directly from (DA19) and the literal-height
identification. The generic third-shell height bound alone must not
be called a canonical height theorem outside this FR domain.

Every image has at most $D_h+1$ preimages. Since the original
packet consists of reset starts separated by at least $r+1$ steps,
the sharper fiber cap is


```math

M_{h,r}:=\left\lfloor\frac{D_h}{r+1}\right\rfloor+1.

```


Thus


```math

|J|\ge N/M_{h,r}>
\frac{375000\,2^h}{M_{h,r}}.
\tag{DA21}

```


This is a transfer of the same packet, not an intersection estimate
between independently chosen large populations.

### Canonical mass of the image

Put $m=\min X_t=x$, $p_0=(3+1/m)/4\le25/33$. On $k$
unselected steps,


```math

\frac{X_{\rm image}}{X_{\rm source}}
\le p_0^k2^{\lceil k/4\rceil}.

```


The sum over a complete first-hit basin is therefore controlled by


```math

C_{\rm hit}(p_0)
=\sum_{k\ge0}p_0^k2^{\lceil k/4\rceil}
=\frac{1+2p_0+2p_0^2+2p_0^3}{1-2p_0^4}
\le C_{\rm hit}:=\frac{5375271}{404671}.
\tag{DA22}

```


The basins partition the actual cycle, with the selected source itself
at delay zero. Applying (DA1) to each basin gives


```math

\sum_{\substack{t\in P\\f(t)=s}}\omega_t
\le C_{\rm hit}\frac{x}{X_s}
\le\Lambda C_{\rm hit}\omega_s.

```


Hence


```math

\boxed{
\sum_{s\in J}\omega_s>
\frac{W}{16000\,\Lambda C_{\rm hit}}.
}
\tag{DA23}

```


The internal identity_check helper and this auditor independently
counterchecked the delay and basin constants during the resumed
root mass analysis. Canonical weight comparison here handles any
seam crossing without pretending that canonical weights are periodic
under an uncorrected local multiplication rule.

The original $(h,r,a)$ mark and 39-step past remain actual ancestry
labels attached at a bounded distance behind the selected image.
They do not become its own current renewal mark or incoming 39-word.
Several such marked ancestors can map to one selected source.
In particular, (DA23) is not by itself a new 39-step address-diversity
theorem for $J$.

## DA8. A shallow selected packet when the winning renewal has length at least two

There is a useful sharper branch if OAK's winning $r$ satisfies
$r\ge2$. Split $P$ by its third-shell bit.

- A member with $d_t^{(3)}=1$ already belongs to $S_3$.
- A member with $d_t^{(3)}=0$ has $d_{t+1}^{(3)}=1$, and its
  second exponent is still one. Thus its successor belongs to $S_3$.

One of these two branches has original canonical mass greater than
$W/32000$. On that branch the delay $j\in\{0,1\}$ is fixed, so
the map is injective. The selected images have fixed height


```math

h'=h\quad(j=0),\qquad h'=h+a\quad(j=1),

```


and exact remaining exponent-one run length $r'=r-j\ge1$.
The second branch consists of interior run states rather than reset
starts; its remaining-run residue is retained, but the reset
predicate must not be carried over.

For $j=1$, an exponent-one transition has
$\omega_{t+1}=(2/3)\omega_t$. It is not the canonical seam, whose
outgoing exponent is at least two. The selected image packet $P'$
therefore has


```math

W_{P'}>\frac{W}{48000}.
\tag{DA24}

```


For fixed $j$, one incoming 40-word at an image determines the
original incoming 39-word: delete the appended exponent one when
$j=1$, or take the last 39 letters when $j=0$. Thus each image
40-word has mass less than $(2/3)^j\alpha W$, while the image's
total mass is $(2/3)^j$ times the selected original branch mass.
The common factor cancels, giving


```math

\boxed{
\#\{I_{40}(s):s\in P'\}>2^{11}.
}
\tag{DA25}

```


Equivalently, every address has less than $2^{-11}$ of the
normalized image-packet mass. DA4 consequently applies to this
actual $S_3$ packet with depth 40 and remaining run length $r'$.
The mechanical bit at a shifted image is not asserted to equal the
original fixed bit; the fixed source bit determines $h'$.

This branch is not unconditional: OAK allows its winning packet to
have $r=1$. If $r=1$ and a majority of its mass lies at third-shell
zero bits, the one-step image has exponent at least two, so the
shallow one-step transfer fails. DA7 still supplies the bounded-delay
ancestry-marked image, but it does not preserve a 39- or 40-step
current address theorem. No argument here excludes that hard case.

If a majority of an $r=1$ packet is already at $d_t^{(3)}=1$,
the zero-delay branch itself yields the corresponding shallow
selected packet; the unresolved branch is stated precisely above.

## DA9. Strongest-prior disposition and remaining discriminator

TRA-S136 supplies the incoming factor-injection mechanism. MAPLE04
correctly adds its all-offset forcing-support transfer. OAK07 supplies
the fixed short-renewal weighted packet and its shallow address cap.
The pairwise divisibility is the already accepted OTTER CT1 ancestry
transport. Their counts and masses are consequences of the same
actual cycle and cannot be added as independent resources.

The additional conclusions in this receipt are:

- the weighted first-past-forcing localization (DA8–DA11);
- the exact first-forcing exponent requirement (DA13a–DA13b);
- the compatible small-pair choice (DA14–DA16);
- the same-packet bounded-delay $S_3$ image with explicit label loss
  (DA20–DA23);
- and, on the stated branch, a shallow weighted $S_3$ address packet
  (DA24–DA25).

Root's separate generic logarithmic-mass localization for $S_3$ is
stronger as a global mass statement and uses different weights.
It does not identify its large packet with this fixed-FR renewal
packet, and its mass is not added to (DA23).

The exact remaining question is whether this weighted family of
short-past first-forcing events, each satisfying (DA13a) and followed
by its forced zero block, can satisfy a common head/root-conditioned
height assignment and the original integral incoming attachment.
The present theorems do not cap the heights or magnitudes at those
forcing positions and do not transfer the endpoint closure weights
to them as canonical forcing weights. A closing inequality would
need that additional same-pair information or a quantified
eligibility deficit. The immediate focused discriminator is to
retain (DA13a), rather than testing an auxiliary walk that has
discarded the dyadic atoms it expresses.

That local discriminator was then tested analytically in
[local-attachment-control-repair.md](local-attachment-control-repair.md). The original short-loop
control fails the attachment, as recorded separately in
[signed-forcing-control-audit.md](signed-forcing-control-audit.md). The repaired
control contains an actual finite pair germ with both reset labels,
the correct dyadic atoms, and the exact entry condition, and can
still be closed as a free auxiliary walk with the fixed row totals.
Its complete saved proof received an independent noncoauthor audit.
Thus the finite local gate is a valid partial, while the remaining
obstruction is the simultaneous common field and original state
assignment for the compulsory weighted family.

Merely recounting the support, treating independently selected
offsets as the same one, assuming a large common-past length,
or replacing the remaining address-transfer problem by a decoder
that reconstructs the full state would not supply the missing step.

This bounded review and synthesis are complete; no broader head
search or computational branch was opened.
