# OTTER12 independent peer-transfer and mechanical-denominator audit

Private internal support for the already claimed OTTER12 identity. No identity
claim, remote write, new numerical scan, or computational research experiment
was performed by this reviewer. This receipt records source-local analytic
acceptance. It is not canonical integration or an exhaustive novelty verdict.

## 1. Source pins and exact review scope

The initial peer intake was read at main
`026a502c84da788a8e02e910b5c39d809e12919b`:

- `otter-peer-ibex2.md`, IBEX12/02, blob
  `e2aff0158be2d54401af66daffa3ba0b6e85a903`.
- `otter-peer-kite3.md`, KITE12/03, blob
  `075aa734deccae8ae6d390bbfeafa4f3033cd00c`.
- `otter-peer-oak3.md`, OAK12/03, blob
  `9eee30fdbc78a7277fe2f2e9e4ee8decc7a68ba6`.

The latest candidate context was read at main
`f5b692663f1b22023ba5de0f646145611b1eb164`:

- `otter-peer-ibex4.md`, IBEX12/04, blob
  `65129e0acb1b462e0ebb99907cef6e9b27657d42`.
- `otter-peer-kite4.md`, KITE12/04, blob
  `7245ca59a9725566bc0572ac961b0f18eca47e35`.

OTTER sources are `otter-milestone2.md` and
`otter12-oak-ls-comparison.md`. The strongest ordering prior inspected is
`cross-row-structure-results.md`, blob
`00abffb8376c2c05519a6572628f63df29a11d6a`, especially XRS-C.1--C.4 and
XRS-R12. The mechanical comparison also uses the RWZ source-local search
reported in the MD author's note, blob
`697a98dcd882bb78991d0fd5e1029f5b414854f8`; this receipt does not promote
that author's search into an independent exhaustive RWZ novelty audit.

| Claim | Disposition | Exact qualification |
|---|---|---|
| IBEX I1 centered identity and I2 shifted-cut count | Accepted | Same-cycle identities, not additional divisibility gates |
| IBEX I3 finite-grid population | Accepted | Requires its displayed stability inequality; half-open endpoint convention retained |
| I2 at the numerical-minimum cut equals OTTER MR normalization | Accepted | Exactly `c=b-1`; no independent budget |
| KITE HSO5 proper temporal arc from an actual MR inversion | Accepted | Conditional on an inversion; no disjointness or new inversion count |
| Coprime `u epsilon<1` implies canonical minimum, `h=L`, rank rotation, and `I=0` | Accepted | Nonconstant legal height is allowed |
| That conclusion on FR02 | Accepted transfer | Imports the licensed fixed-row small-drift premise; no new floating-point verification |
| MD1--MD5 full mechanical denominator, ordering and endpoint | Accepted | Coprime primitive row; repeated rows require primitive reduction |
| MD7 integral octave exclusion | Accepted | Actual positive odd-integer least-period cycle; does not exclude varying-height `I=0` |
| Latest IBEX I9--I11 and KITE HSO6 | Context intake only | No conflicting implication found; not a complete independent audit of these newer packages |
| Appendix's ambient integer-slot capacity | Author-derived here | Separate from the accepted peer claims; not independently accepted |

## 2. Common target and notation

Keep one actual positive odd-integer cycle of least odd period `u` throughout:


```math
2^{e_t}X_{t+1}=3X_t+1,
\qquad n=\sum_{t<u}e_t=u+z,
\qquad D=2^n-3^u>0.
```


Write


```math
\lambda=\log_2 3,\quad \beta=\lambda-1,\quad
\varepsilon=n-u\lambda=\log_2\Lambda,
\quad \delta_t=\log_2\!\left(1+\frac1{3X_t}\right)>0.
```


Thus `sum delta_t=epsilon`. At a canonical legal root, let
`E_t=floor(tn/u)-L_t`, `L_t>=0`, `L_0=L_u=0`. Reserve
`m=min_t X_t` for the actual minimum and use `k` for the finite-grid size;
this avoids the two different meanings of `m` in the source packages.

## 3. Finite-shell count and the exact MR overlap

For any real phase `theta`, put


```math
Q_\theta(x)=\lfloor\log_2x-\theta\rfloor,
\qquad
c_\theta(x)=Q_\theta(3x+1)-Q_\theta(x)-1.
```


For a nontrivial cycle every state is greater than one, so
`3<(3x+1)/x<4` and `c_theta` is zero or one. Taking the shell height of
the actual recurrence gives


```math
Q_\theta(X_{t+1})-Q_\theta(X_t)
=c_\theta(X_t)-(e_t-1).
```


The telescoping sum proves exactly `sum_t c_theta(X_t)=z` for each fixed
cut. This is the circle walk with start `a={log_2 x}` and length
`ell=beta+delta(x)`, counted on the half-open arc `(a,a+ell]` modulo one.
That convention matters at a cut endpoint.

For grid size `k>=2`, set `q_k=floor(k beta)`, `r_k={k beta}`. If


```math
r_k+k\delta(m)<1,
```


then the number of crossed grid cuts is


```math
N_k(x)=\sum_{j=0}^{k-1}c_{j/k}(x)
=q_k+
\mathbf1\!\left[
\{k\log_2x\}\ge1-r_k-k\delta(x)
\right].
```


Indeed the sum counts the integers in
`(k log_2 x,k log_2 x+k ell]`, hence equals the difference of the two
floors. Summing the displayed expression over the same cycle gives


```math
P_k:=\#\{x:N_k(x)=q_k+1\}
=kz-q_ku
=kn-\lfloor k\lambda\rfloor u
=r_ku+k\varepsilon.
\tag{A1}
```


This accepts I3, including its inclusive threshold. The stability
inequality is necessary to identify a two-valued count. The examples at
`k=12,53,665` are exact specializations once their stated stability inputs
are imported; this review did not run a new numerical verification of them.

Now take the actual-minimum cut `theta_*={log_2 m}`. Then


```math
h(X)=Q_{\theta_*}(X)-Q_{\theta_*}(m)
=\lfloor\log_2(X/m)\rfloor.
```


The OTTER normalizations are


```math
M(X)=X/2^{h(X)},\quad
A(X)=(3X+1)/2^{h(X)},\quad
b(X)=e(X)+h(TX)-h(X).
```


Since `c_theta=e-1+h(TX)-h(X)`,


```math
\boxed{c_{\theta_*}(X)=b(X)-1.}
\tag{A2}
```


Thus I2 at this cut is exactly the MR binary shell normalization, including
its population `z`. It is not an independent charge against MR. General
shifted cuts satisfy the coboundary identity above; the full MR ordered
permutation theorem should not simply be exported to an arbitrary shell
base without rechecking its image interval hypotheses. A finite collection
of cuts supplies useful marked state populations, but a capacity theorem
must concern those same marked states.

## 4. KITE HSO5 is a valid conditional proper-arc transfer

Let an actual MR inversion pair be


```math
Y=2^dX+\Delta,\qquad d\ge3,\quad\Delta>0.
```


Take its unique forward proper temporal arc `X=X_s` to `Y=X_{s+r}`,
`1<=r<u`, with exponent sum `F`. The exact product along that arc is


```math
\log_2(Y/X)=r\lambda-F+\sum_{j=s}^{s+r-1}\delta_j>d.
```


The complementary arc is nonempty and all corrections are positive, so
the proper-arc sum is strictly below `epsilon`. Consequently


```math
F-r\lambda<\varepsilon-d.
\tag{A3}
```


If all actual states exceed `K`, then


```math
F-r\lambda<-d+\frac{r}{3K\ln2},
\qquad
r\left(\beta+\frac1{3K\ln2}\right)>d,
\tag{A4}
```


where the second inequality uses `F>=r`. These accept HSO5 exactly as
stated. Many inversion pairs may reuse a temporal arc, so the inequalities
cannot be summed over all inversions without a separate bounded-overlap
or charging theorem. They do not themselves produce a positive inversion
population on a coprime row.

## 5. Accepted small-drift transfer: every FR target has zero MR inversions

Assume a coprime nontrivial legal row and


```math
\boxed{u\varepsilon<1.}
\tag{A5}
```


Define


```math
D_t=\sum_{i<t}\delta_i,
\qquad H_t=D_t-t\varepsilon/u,
\qquad q_t=[zt]_u.
```


IBEX I1, equivalently the centered form of the actual logarithmic product,
gives


```math
\log_2(X_t/X_0)=L_t+q_t/u+H_t.
\tag{A6}
```


For `0<t<u`, positivity gives `|H_t|<epsilon`. Coprimality means
`1<=q_t<=u-1`, so (A5) implies


```math
0<q_t/u+H_t<1.
```


Since `L_t>=0`, the canonical root is the unique numerical minimum:


```math
\boxed{m=X_0,\qquad h(X_t)=L_t.}
\tag{A7}
```


For any `0<=s<t<u`, the proper-arc correction satisfies


```math
-\varepsilon
<H_t-H_s
=(D_t-D_s)-(t-s)\varepsilon/u
<\varepsilon.
```


Two distinct residues differ by at least `1/u`, which dominates this
correction. Therefore the mantissas `X_t/2^{L_t}` are strictly ordered by
the residue `q_t`. Their actual successor permutation in increasing
mantissa rank is exactly `pi=R_z`. OTTER's accepted factorization
`pi=R_z sigma` now yields


```math
\boxed{\sigma=\mathrm{id},\qquad I=0.}
\tag{A8}
```


No constant-height assumption was made. In particular, nonconstant `L`,
large support, and large temporal change do not prevent (A8).

The licensed FR02 inequality `u log_2 Lambda<1/4` is stronger than (A5),
so this transfer applies to every genuine FR target. Alternatively, from
the imported fixed-row data `u=137528045312` and `Lambda-1<2^-40`, one
may check the sufficient inequality entirely with elementary bounds:


```math
u<2^{37}+2^{27},\qquad\ln2>2/3,\qquad
\log_2\Lambda<\frac{\Lambda-1}{\ln2}
```


give `u epsilon<3/16+3/16384<1/4`. The multiplier enclosure itself remains
an imported result, not a new experiment in this audit.

### Strongest-prior disposition: XRS-R12 absorbs the ordering

This is not a new general scaled-ordering theorem. For `u>=2`, let


```math
u_{\rm low}=[n^{-1}]_u\in\{1,\ldots,u-1\},\qquad
n_{\rm low}=\frac{nu_{\rm low}-1}{u},
```


and take the complementary positive parent coordinates. The parents have
determinant one, and


```math
\varepsilon_{\rm low}
=\frac{u_{\rm low}\varepsilon-1}{u}<0,
\qquad
\varepsilon_{\rm up}=\varepsilon-\varepsilon_{\rm low}>0.
```


Thus the positive coprime legal child satisfies XRS-C.1--C.4. XRS-R12
already proves, without a height bound,


```math
\widetilde X_0<\widetilde X_1<\cdots<\widetilde X_{u-1}
<2\widetilde X_0,
\qquad
\widetilde X_r=2^{\operatorname{ht}(L)-L_{t(r)}}X_{t(r)}.
```


Canceling the common `2^ht(L)` gives (A7) and the same mantissa ordering.
The explicit transfer into the new MR factorization and consequent route
pruning are useful; the underlying ordering is prior-absorbed. Indeed the
Farey argument only needs `u_low epsilon<1`, a weaker condition than (A5).

### Consequence for the peer synthesis

In the FR corner, HSO5 has an empty MR-inversion population. IBEX shell
populations still occur, but none may be charged to positive MR inversion
demand using the currently licensed identities. A genuinely new integral
theorem forcing an inversion would contradict (A8) and could be an
exclusion; no such theorem follows from the current finite-shell count.

IBEX04 I11.3 gives `c_t=a_t^mech+kappa_{t+1}-kappa_t` with
`kappa_t=floor(q_t/u+H_t)`. The proof above has `kappa_t=0` at every phase,
including the root. Thus on this stratum the shell word itself is exactly
mechanical while the actual exponent word may retain a nonconstant height
coboundary. This is consistent with I9's 10/110 tiling and I10's sparse
events; it does not turn either into an inversion demand. KITE04's
isolated-well limitation and use of LS are likewise consistent. The
generic canonical-root/minimum-mismatch branch is absent on (A5).

## 6. Accepted mechanical denominator lemma and octave consequence

This is a noncoauthor check of MD1--MD5 and MD7 in
`otter12-oak-ls-comparison.md`.

For `gcd(n,u)=1`, `D=2^n-3^u>0`, write


```math
B_j=\lfloor jn/u\rfloor,\quad q_j=[jn]_u,\quad
w_j=3^{u-1-j}2^{B_j},\quad \rho_0=\sum_{j=0}^{u-1}w_j.
```


The lower mechanical exponent word is `e_j=B_{j+1}-B_j`. Extend
`B_{j+u}=B_j+n`. The floor identity for a rotation at temporal phase `t`
is


```math
B_{t+j}-B_t=B_j+\left\lfloor\frac{q_t+q_j}{u}\right\rfloor.
```


Its rotated numerator, indexed by `q=q_t`, is therefore


```math
\rho(q)=\rho_0+\sum_{j:q_j\ge u-q}w_j.
\tag{A9}
```


For `0<=q<=u-2`, exactly one residue enters when `q` increases to `q+1`.
Hence consecutive numerators differ by a single positive 2,3 monomial
`w_j`; its residue is `u-q-1`, so `j!=0`. The recurrence


```math
2^{e_t}\rho_{t+1}=3\rho_t+D
```


and `gcd(D,6)=1` make `gcd(rho_t,D)` common to all phases. That common
divisor divides a consecutive difference, which is coprime to `D`.
Therefore


```math
\boxed{\gcd(\rho_0,D)=1.}
\tag{A10}
```


For `u=1`, `rho_0=1` gives the same conclusion. Thus every state has
reduced denominator exactly `D`. For `u>1`, (A9) is strictly increasing
in `q`, so the rational cycle has distinct states and least period `u`.
At `q=u-1`, the only missing summand is `w_0=3^{u-1}`, giving the exact
endpoint


```math
\boxed{X_{\max}=\frac{2\rho_0-3^{u-1}}D
=2X_{\min}-\frac1{3(\Lambda-1)}<2X_{\min}.}
\tag{A11}
```


These prove MD1--MD5 at the displayed scope. On a noncoprime repeated
mechanical row, reduce first to `(n',u')`; the denominator conclusion is
`2^{n'}-3^{u'}`, not the unreduced determinant. The fixed-row OAK
mechanical witness is therefore definitely nonintegral, with full reduced
denominator `D`. Its explicitly rational accommodation role remains
valid. It already violates the applicable positive-support/change target
requirements discussed in TRA-S137/S138, so it must not be described as
a survivor of the full inherited integer-target baseline.

For MD7, suppose an actual odd-integer least-period cycle lies entirely in
`[m,2m)`. Then all MR heights vanish; odd integer spacing gives
`X<=2m-1`, so MR's image interval is valid. The map `A(X)=3X+1` preserves
order, hence `sigma=id` and `pi=R_z`. Least period forces coprimality. The
actual exponents equal the binary normalization: exponent two occupies
the last `z` increasing ranks, so, starting at the minimum,


```math
e_t=1+\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor
=\left\lfloor\frac{(t+1)n}{u}\right\rfloor
-\left\lfloor\frac{tn}{u}\right\rfloor.
```


Thus the itinerary is lower mechanical. Integrality and (A10) force
`D=1`. For `n>=3`, the equation `3^u+1=2^n` is impossible modulo eight,
since its left side is two or four modulo eight. The only positive case
is `n=2,u=1`, the fixed point one. Consequently every nontrivial actual
integer cycle obeys


```math
\boxed{X_{\max}\ge2m+1.}
\tag{A12}
```


The use of height zero is essential: (A12) does not exclude general
zero-inversion cycles with varying heights. The exact monomial-difference
and full-denominator statements are accepted mathematically; their global
novelty remains subject to the parent's strongest-prior check. TRA-S135
already supplies the weaker mechanical interval bound.

## 7. Disposition and concrete missing implication

The accepted synthesis removes a proposed route on a named hard corner:
every genuine FR target must lie in the MR zero-inversion stratum, with
canonical height equal to actual dyadic height and a mechanical shell
word. The latest IBEX and KITE packages do not conflict with this fact.
Their shell counts, sparse-event geometry, local wells, and conditional
arc inequalities do not yet attach the compulsory events to a class with
insufficient integer capacity.

The missing implication is a theorem on the same witness which assigns a
positive forced population of an I3/I10 event to a previously licensed
bounded class: for example, a specified canonical height band together
with a residue, genealogy, or common-content condition. The theorem must
prove that the class capacity is strictly below its demand, or prove an
integer consequence incompatible with (A8). Neither adding equivalent
shell totals nor reusing overlapping inversion arcs supplies this step.

This review is complete. No further exploratory branch is opened here.

## Appendix. Ambient one-grid integer-slot capacity

**Status: author-derived by this reviewer; not independently accepted.**
This calculation is separate from the reviewed peer claims. It does not
construct a cycle, satisfy a joint collection of selectors, or establish
that any listed candidate integer is an actual phase state.

Retain one grid size `k>=2`, `r=r_k`, and its stability condition. In tile
`j=floor(k log_2 x)`, put `U_j=2^{(j+1)/k}`. The event in (A1) is exactly


```math
x\ge 2^{-r/k}U_j-\frac13,
\qquad 2^{j/k}\le x<U_j.
\tag{A13}
```


This follows by rewriting its threshold as
`k log_2(x+1/3)>=j+1-r`. At least one complete event band


```math
J_j=\left[2^{-r/k}U_j-\frac13,U_j\right)
```


lies in `[m,2m)`. To see existence, choose a grid endpoint `U_j` in


```math
\left[2^{r/k}(m+1/3),2m\right].
```


The logarithmic length of this interval is
`1-r/k-delta(m)>1-1/k>=1/k`, so it contains a grid endpoint. Its lower
band endpoint is at least `m`. Stability at that endpoint implies it is
strictly above the tile's lower endpoint; thus no tile clipping is needed.
The band width satisfies


```math
|J_j|=(1-2^{-r/k})U_j+\frac13
\ge(2^{r/k}-1)m
\ge\frac{(\ln2)rm}{k}.
```


In any real half-open interval of width `W`, the total count of integers
congruent to one or five modulo six is at least `W/3-2`. Thus this single
band has ambient odd three-unit capacity


```math
C_j\ge\frac{(\ln2)rm}{3k}-2.
\tag{A14}
```


Under the FR inputs `m>=2^71`, `u<2^38`, `u epsilon<1/4`, and one of
`k=12,53,665`, the integer population `P=ru+k epsilon` is positive and
`ru>P-1/4>=3P/4`. Since `ln2>1/2`, (A14) gives


```math
C_j>\frac{2^{33}}{8k}P-2>10^6P.
\tag{A15}
```


All of these candidates have numerical-minimum dyadic height zero and
therefore no internal MR inversions. For a nontrivial actual integer
cycle, (A12) puts this minimum octave inside its total numerical range.
This only demonstrates surplus ambient slots for one grid event under
oddness, three-unit status, and ordinary state spacing. A typed,
phase-restricted capacity may be much smaller. Cross-shell compatibility,
ordinary recurrence, cycle closure, and joint selector compatibility have
not been supplied. Therefore (A15) supports the precise selector boundary
above, not a positive integer-cycle control or an impossibility theorem
for all future shell arguments.
