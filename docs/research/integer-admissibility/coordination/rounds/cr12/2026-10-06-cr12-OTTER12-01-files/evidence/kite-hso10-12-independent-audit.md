# OTTER12 independent changed-source audit: KITE HSO10--12

Private noncoauthor analytic review for the already claimed OTTER12 identity.
No identity claim, remote write, computation, or broad new research branch.

## 1. Sources and disposition

The three source files were received at main
`116a5b79d3e461643a4fa149777c1e5f324a262f`:

| Local source | Author's stated development cutoff |
|---|---|
| `otter-peer-kite7.md`, KITE12/07, HSO10 | `88cb591fc3f71f0c8a1f59ae8a0e777189560470` |
| `otter-peer-kite8.md`, KITE12/08, HSO11 | `cf4edaae473a515a8a461db707f72e77e2f3dab2` |
| `otter-peer-kite9.md`, KITE12/09, HSO12 | `354d9581698c9a57030d046f033b279278134d61` |

Comparison sources: accepted OTTER SL, MR15, AU and PT in
`otter-milestone4.md`; `otter12-pair-transport-generalization.md`; the
previous independent HSO9 receipt; and the licensed TRA canonical window.

| Claim | Disposition |
|---|---|
| HSO10A unavoidable ternary residual and small run floors | Accepted |
| HSO10B maximal absorption construction and nearcritical subsequence | Accepted at row/exponent-word scope |
| HSO10B as a control retaining coprime, prime, or fixed-row target conditions | Not supplied; those conditions must not be inferred |
| HSO11A canonical first-gap bound | Accepted |
| HSO11B explicit maximum of the two mismatch ceilings | Accepted with nonabsorption and state-floor premises retained |
| HSO11 asymptotic notation | Retain the nonzero `c_K` correction to the leading coefficient; decimals are approximate |
| HSO12A exact unequal-run valuation and equal-run lower bound | Accepted |
| HSO12B explicit equal-run nonabsorbed ceiling | Accepted |
| HSO12C displayed `v3(d)>=p+1` for even a | Accepted but weaker than the existing SL/PT consequence |
| HSO12C statement that shared past helps only after `p+1` exceeds inherited ternary depth | Corrected: every positive shared depth adds a factor `3^p` to G |

No generic same-cycle exclusion follows. On the fixed FR target, MR15
already identifies the canonical root with the numerical minimum, so the
HSO11/12 root-mismatch branches are empty there.

## 2. HSO10: residual modulus and exact row-level sharpness

For one actual target set


```math
a=\gcd_t(e_t-1)\ge1,\quad Q=2^a-1,\quad
C=\gcd(D,Q),\quad R=Q/C,\quad \nu=v_3(Q).
```


Since `3` does not divide D, the entire ternary part of Q remains in R.
Thus `R>=3^nu`. The valuation is


```math
\nu=
\begin{cases}
0,&a\text{ odd},\\
1+v_3(a),&a\text{ even}.
\end{cases}
```


For even a this follows by applying the elementary lifting identity to
`4^(a/2)-1`; `v3(a/2)=v3(a)`. For odd a, Q is one modulo three.

With `r=B+1` and `alpha=log_2(3/2)`, the accepted HSO9 dichotomy now gives


```math
r\alpha\ge a\quad\text{or}\quad
3^\nu<\frac{4r}{9}(3/2)^r+2^{-r}.
\tag{K1}
```


The small constants are correct: `A(2)=9/4<3` and `A(3)=37/8<9`.
The first rules out `B=1` when a is even; together they rule out `B<=2`
when `6|a`. Thus HSO10.5--.6 are accepted without nonabsorption or
primality premises.

For the control construction, fix a, put `Q_*=Q/3^nu`, and let
`T=ord_(Q_*)(3/2)`, with `T=1` when `Q_*=1`. For arbitrarily large
multiples u of T, take


```math
k=\left\lfloor\frac{\alpha u}{a}\right\rfloor+1,
\qquad z=ak,\qquad n=u+z.
```


For sufficiently large u, `alpha u<z<u`, so D is positive and the row is
in the intended slope range. Since `a|z` and `T|u`,


```math
2^n\equiv2^u\equiv3^u\pmod{Q_*}.
```


Therefore `Q_*|D`. As D has no factor three,


```math
\boxed{\gcd(D,Q)=Q_*,\qquad R=3^\nu.}
\tag{K2}
```


A word with k consecutive gaps a and `u-k` consecutive gaps zero has
the prescribed row and exact alphabet gcd a. Both blocks are nonempty.
It is primitive: a nontrivial cyclic repetition would repeat its single
transition from the nonzero block to the zero block, which is impossible.

Also `0<z-alpha u<a`, so the slopes approach the critical slope.
Irrationality of `alpha T/a` and density of its multiples modulo one permit
a subsequence with its fractional part tending to one from below. Along
that subsequence `z-alpha u` tends to zero from above and `Lambda` tends
to one from above. This proves the claimed strengthening at its stated
scope.

### Essential row-class qualification

The construction does not preserve `gcd(u,z)=1`, determinant primality,
a fixed row, or actual integer-state genealogy. For example, at `a=3`,
`Q_*=7` and `ord_7(3/2)=6`; the construction has `6|u` and `3|z`, so
`3|gcd(u,z)`. The control consequently cannot establish a boundary for
coprime-only row arithmetic. It also does not preserve the MR15 condition
`u log_2 Lambda<1`; merely taking `Lambda` to one is not that condition.

HSO10B correctly rules out an unqualified improvement of the absorption
bound across its row/exponent-word class. The instruction to stop all
further manipulation of `(D,u,z,a)` must be read at that class: restricted
row predicates can still matter. This is a scope restriction, not a defect
in the construction.

Relative to SL's earlier modular control, K2 realizes the maximal
non-ternary absorption in the determinants themselves along a family of
rows. It does not promote either control to an integer-cycle survivor.

## 3. HSO11: nonabsorbed root mismatch

Retain one actual cycle and assume `a>=2`, `gcd(D,Q)=1`, hence `G=Q`.
Let the canonical root be `x=X_0`, and suppose its numerical minimum
satisfies `m<x`. Let `B_0,B_m` be the forward one-run lengths to their
first non-one exponent, and set


```math
r_0=B_0+1,\quad r_m=B_m+1,\quad
r=\min(r_0,r_m),\quad H=\log_2(u/3)+1.
```


The FALCON corridor used here is consistent with the common target and
can be recovered from the licensed canonical envelope. Canonical legality
gives `E_t<=floor(tn/u)`, so a nonroot phase obeys
`X_t>x/Lambda`. With `x<=M=rho(0)/D`,


```math
0<d:=x-m<x(1-\Lambda^{-1})
\le\frac{\rho(0)}{2^n}<\frac u3.
\tag{K3}
```


For the last bound, each mechanical-numerator summand divided by `2^n`
is at most `(1/3)Lambda^(-(1-j/u))<1/3`.

Both run starts have `2^r|X+1`, while SL gives `Q|d`. Since Q is odd,
`2^rQ|d`. As `Q>2^(a-1)`,


```math
\boxed{a+r<H.}
\tag{K4}
```


The canonical prefix through its first non-one exponent contains gap
mass at least a, so legality gives `a<=floor(r_0 s)`, where `s=z/u`.
For the imported state floor `K_0=2^71`, closure yields


```math
s< s_K:=\alpha+c_K,
\qquad c_K=\log_2\!\left(1+\frac1{3K_0}\right).
```


Strictness follows because the nontrivial distinct states cannot all
equal the floor; here they are odd and the displayed floor is even.
Consequently `r_0>a/s_K`, proving HSO11A.

If `r=r_0`, (K4) yields `a<s_K H/(1+s_K)`. If `r=r_m`, HSO9 gives
`a<alpha r+log_2(8r/9)`. Since `r<H-a<H`, this implies


```math
a<\frac{\alpha H+\log_2(8H/9)}{1+\alpha}.
```


Thus the exact combined inequality is accepted:


```math
\boxed{
a<\max\left\{
\frac{s_K}{1+s_K}H,
\frac{\alpha H+\log_2(8H/9)}{1+\alpha}
\right\}.}
\tag{K5}
```


All logarithm arguments are positive: (K4) already forces `H>a+r>=4`.
Both arguments and their strict inequalities use the same mismatch pair.

The exact coefficient `s_K/(1+s_K)` differs positively from
`alpha/(1+alpha)` by
`c_K/((1+alpha)(1+alpha+c_K))`. Although `0<c_K<2^-72`, this fixed
nonzero coefficient multiplies `log u`; it cannot be discarded into
`O(log log u)` in an all-row asymptotic. The source's expression retaining
`O(2^-72)` in the coefficient is sound. Keep (K5), or retain that
correction explicitly, and label `0.3691` approximate.

This strengthens the inspected FALCON corridor by supplying a lower bound
for whichever distinguished run is shorter. It remains conditional on
nonabsorption. Prime D alone is not a replacement for `gcd(D,Q)=1`;
the previously required `Q<D` step must still be established.

## 4. HSO12A/B: equal-run genealogy and its integer capacity

For any two distinct phases, the accepted PT/PUMA/FALCON decoder says


```math
v_2(X_i-X_j)=E_F+\min(b,c),
\tag{K6}
```


where `E_F` is the exponent weight of their common forward prefix and
`b!=c` are the first differing exponents. Least period ensures an eventual
mismatch. Every exponent is one modulo a.

If `B_0=B_m=B` and the two exit exponents differ immediately, both are
at least `a+1`, so (K6) gives `v2(d)>=B+a+1`. If they agree, the common
prefix already has weight at least `B+a+1`, and the eventual terminal
minimum adds at least one. Thus


```math
\boxed{B_0=B_m=B\Longrightarrow v_2(d)\ge B+a+1.}
\tag{K7}
```


If the runs are unequal, the first mismatch is one versus a larger
exponent, giving exactly `v2(d)=min(B_0,B_m)+1`. These accept HSO12A.
They refine the already accepted dyadic decoder; they are not new
valuation identities.

Under `a>=2`, nonabsorption and equal runs, combine (K7) with odd `G=Q`
and (K3):


```math
2^{B+a+1}Q\le d<u/3.
```


For `r=B+1`, this gives `r+2a<H`. Substitute `r<H-2a<H` into the
accepted HSO9 inequality to obtain


```math
\boxed{a<\frac{\alpha H+\log_2(8H/9)}{1+2\alpha}.}
\tag{K8}
```


All constants and strict signs in HSO12B are correct. Its exact leading
coefficient is `alpha/(1+2alpha)`; use “approximately 0.270” for the
short decimal, not an asserted exact decimal expansion. The capacity
assumes both equal distinguished runs and nonabsorption and cannot be
applied to the unequal-run or maximally absorbed controls.

## 5. HSO12C correction: the inherited lattice is transported too

When a is even, every exponent is odd. If the distinguished states share
p exact backward exponents before an incoming mismatch, both mismatch
exponents remain odd. Their incoming states therefore agree modulo three;
transporting through the p common branches proves the source's weaker
bound `v3(d)>=p+1`.

There is a stronger consequence of the already accepted SL/PT inputs.
SL gives `G|Q` and `Q/G|D`. Since `3` does not divide D,


```math
v_3(G)=v_3(Q)=\nu=1+v_3(a).
\tag{K9}
```


Let U,V be the actual pair before those p common backward edges, and let
E be the common exponent sum. Exact common-branch subtraction gives


```math
d=\frac{3^p}{2^E}|U-V|.
```


The earlier pair belongs to the same integer cycle, so `2G` divides
`|U-V|`. Removing a power of two preserves the odd divisor G.
Consequently


```math
\boxed{3^pG\mid d,\qquad v_3(d)\ge\nu+p.}
\tag{K10}
```


This proves that every positive shared depth p adds a ternary factor
`3^p` beyond the inherited G. The source's assertion that useful new
ternary depth appears only once `p+1` exceeds nu overlooks the baseline
on the earlier pair and should be corrected.

On the equal-run, nonabsorbed mismatch branch, the dyadic and odd factors
combine in the same capacity:


```math
\boxed{
2^{B+a+1}3^p(2^a-1)\le d<u/3.}
\tag{K11}
```


Equivalently,


```math
\boxed{r+2a+p\log_2 3<H.}
\tag{K12}
```


This is the parent's proposed correction independently checked. It
refines a single integer difference bound; the factor already in G is
not counted twice. No theorem here forces `p>0` or equal distinguished
runs.

AU specifies when this ternary lower bound is exact. If distinct alphabet
symbols have pairwise distinct quotients `(e-1)/a` modulo three, then
every mismatch has `v3(c-b)=nu-1`, below the current difference baseline.
AU resets its successor difference valuation to nu, so p subsequent
common exponents give exactly `v3(d)=nu+p`. Without that nonresonance
condition, the transported residual may be larger. PT transports the
same residual through the same pair genealogy; it supplies no additional
net energy.

## 6. Actionable surviving interface and stop

HSO10 retains its precise row-level maximal-absorption boundary. HSO11
and HSO12 supply conditional integer capacities for a distinguished
root-mismatch pair. The corrected SL/PT transport makes any forced
positive common backward depth more valuable than the source states.

The missing transfer is still a same-witness selector: force equality of
the two distinguished one-runs, positive shared exact backward depth,
or a suitably bounded collection of paired neighborhood types. An
independently licensed factor-injection or transition-consistency result
could provide that selector. Current scalar height/support information
does not establish it, and the algebra above must not be presented as
doing so.

For the fixed FR target, MR15 already gives `x=m`, so (K3)--(K12) have
no positive mismatch pair to which they apply. These improvements belong
to the remaining all-row mismatch branches. They neither reopen that FR
branch nor contradict its zero-inversion conclusion.

**Audit state: complete. Core claims accepted with the row-class and
asymptotic qualifications above; HSO12C's useful-depth statement corrected
by the exact same-pair lattice transport (K10)--(K12).**
