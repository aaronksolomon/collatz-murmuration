# Internal noncoauthor audit — three MR/SL sharpenings

Disposition: **Accepted**, at the hypotheses stated below. No repair required.
No numerical research execution, new research route, identity claim, or remote
write. The auditor did not coauthor these three sharpenings; its earlier
contribution of the SL input is separate from this audit of the deductions.

Inspected source SHA-256 pins:

- `otter-milestone1.md`: `8c50448995793e55a88e4a851e416bb3f0075ca3d3be6d052a1f93383a18c73f`.
- `otter12-mr-audit.md`: `4ed4f87a61afb8eed539adcd1d49d90b21797241dbab17705520f7c06cc9f6d5`.
- `otter12-independent-sl-mr-audit.md`: `e76638a8cfd8b9dceeb1fe299214bd6a276f02989bb295fbc3ec3d4a23db91d5`.

## 1. Bounded-16m matching and multiplicity bound — accepted

Use the actual least-period positive integer cycle, $m=\min S$, and
$M_{\max}=\max S<16m$. The MR height range is then $0\le h\le3$.
Its exact inversion condition therefore forces


```math
h(X)=0,\quad h(Y)=3,\quad d=3,\quad Y=8X+1.
```


Both partner maps are unique and the height classes are disjoint, so the
inversion graph is a matching. Its components are intervals, hence every
nontrivial component is two adjacent mantissa ranks and sigma is a product
of those disjoint adjacent transpositions.

All cycle states are three-units. Requiring both X and 8X+1 to be three-units
forces $X=2\pmod3$, hence $X=5\pmod6$. If k is the number of inversion
pairs and $a_0$ is the least integer at least m in this residue class, their
largest distinct source is at least $a_0+6(k-1)$. The exact forced successors
$T(Y)=6X+1$, $T^2(Y)=9X+2$ give


```math
\boxed{M_{\max}\ge9a_0+54(k-1)+2.}
```


This is conditional on k at least one; no attainability or generic positive
inversion count is asserted.

## 2. Exactly two matching pairs on a coprime row — accepted

Assume $\gcd(u,z)=1$ and sigma consists of exactly two disjoint adjacent
transpositions $(a,a+1)$, $(b,b+1)$, with their four ranks distinct.
This matching hypothesis is supplied by part 1 when that bound is in force;
an arbitrary permutation with inversion number two need not have this form.
Take $q=[z^{-1}]_u\in\{1,\ldots,u-1\}$ and
$r=[(b-a)q]_u$. Then


```math
\boxed{
R_z\sigma\text{ is one cycle}
\iff
\text{exactly one of }r,[r+q]_u\text{ belongs to }(0,q).
}
```


Conjugating ranks by $j\mapsto[(j-a)q]_u$ turns the rotation into R1
and the two transpositions into $(0,q)$, $(r,[r+q]_u)$.
Right multiplication of R1 by $(0,q)$ splits it into the cycles with
vertex sets $\{1,\ldots,q\}$ and $\{0,q+1,\ldots,u-1\}$.
The second transposition joins them exactly when its endpoints lie in
different sets; otherwise it splits one of them and leaves three cycles.
The four endpoints are distinct, so r and its partner never equal 0 or q.
This proves precisely the strict-interval criterion stated above.

## 3. Shifted-lattice successor sharpening — accepted

Assume $a=\gcd_i(e_i-1)\ge2$ and $G=2^a-1=:Q$. The latter is the
actual nonabsorption/lattice hypothesis; it is not supplied by prime D alone
without the previously stated Q<D or coprimality argument.

Every state is $-1\pmod{2Q}$. For an MR inversion
$Y=2^dX+\Delta$, one therefore has


```math
\Delta\equiv2^d-1\pmod{2Q},\qquad
0<3\Delta+1<2^d.
```


For d at most a, the least positive residue already exceeds the inversion
bound. At d=a+1, only Delta=1 could occur, but that forces e(Y)=2, violating
e(Y)=1 modulo a. The same valuation excludes Delta=1 at every inversion.
Thus $d\ge a+2$, $\Delta\ge3$.

At d=a+2, the residue is 3 modulo 2Q and the upper bound is
$\Delta<(4Q+3)/3$; hence Delta=3 uniquely. The exact outgoing exponent is
one, giving


```math
\boxed{T(Y)=3\cdot2^{a+1}X+5.}
```


For $d\ge a+3$, instead


```math
Y\ge2^{a+3}m+3>3\cdot2^{a+1}m+5,
```


because the difference is $2^{a+1}m-2>0$. Thus any inversion entails


```math
\boxed{M_{\max}\ge3\cdot2^{a+1}m+5.}
```


The equality-height calculation is conditional, with no existence assertion.
Applying the bound without a specified inversion additionally requires the
accepted forcing premise, such as $\gcd(u,z)>1$. The cases a=1, absorbed
G<Q, and coprime zero-inversion rows remain outside that forcing claim.

