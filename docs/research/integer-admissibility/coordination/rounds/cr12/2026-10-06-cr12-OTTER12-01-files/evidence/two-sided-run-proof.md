# OTTER12 — independently audited two-sided cyclic run propagation

## Status and provenance

Root supplied the two-sided refinement after the PUMA12/06 changed-source
audit. This private noncoauthor helper independently checked the backward
inequality, cyclic endpoints, exact geometric sums, strictness, and onset
arithmetic. **Accepted as a conditional analytic bound** under the exact
domain below. No numerical execution, research scan, or remote write was
used in this receipt.

PUMA12/06 is the prior source for the one-sided propagation and exact
maximal-run shells. It was read at
`main@587841f51a82d4246abd8830dcafcf65350bf2b6`, blob
`d2214a8e88b928175fa6412b72d681a9fab16a80`, local
`otter-peer-puma6.md`. Its literal index-zero height inequality is repaired
in `otter12-puma-run-independent-audit.md`.

The state-ceiling foundation is TRA-S135, in
`docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md`,
blob `d08d6c0501acbdd5aec8fb136771edced1faca82` at that pinned main,
local `otter-tra-source.md`. It imports CC-R11's determinant lower bound.

The new step is propagation toward the zero-height anchor in **both**
cyclic directions. This sharpens the one-sided run floor by about a factor
of two in its leading logarithmic term; it is one refinement of the same
run constraint, not an independent resource to add to PUMA's floor.

## TR1. Domain, notation, and exact premises

Let $X_t$ be a nontrivial least-period positive odd integer cycle with


```math
2^{e_t}X_{t+1}=3X_t+1,\qquad e_t\in\{1,2\}.
```


Write its maximal cyclic runs as
$1^{B_i}2^{C_i}$, $i\in\mathbb Z/r\mathbb Z$, where
$B_i,C_i\ge1$. Both symbols occur, and every state exceeds 1.
Let $n=u+z$, so $0<z<u$, and use the canonical TRA profile


```math
e_t-1=a_t+L_t-L_{t+1},\qquad a_t\in\{0,1\},
\qquad L_t\ge0,\quad L_0=L_u=0.
```


Let $\lambda_i$ be the height at the start of the one-run and
$\mu_i$ the height at the start of its following two-run. The canonical
cut is a zero-height one-run start: $a_0=0$ forces $e_0=1$,
while $a_{u-1}=1$ forces $e_{u-1}=2$. Thus the runs can be indexed
with $\lambda_0=\lambda_r=0$ using the same canonical scale.

Assume the TRA-S135 ceiling


```math
0<X_t<2^{L_t+1}M,\qquad
M<\frac{1000}{3}u n^{13.3},
\qquad K=\log_2(M+1)>0.
```


The audited maximal-run shells and their strict Archimedean consequences
are


```math
v_2(X_{1\text{-start}}+1)=B_i+1,
\qquad v_2(X_{2\text{-start}}-1)=2C_i+1,
```



```math
B_i<\lambda_i+K,
\qquad C_i<\frac{\mu_i+K}{2}.
\tag{TR1}
```


This is the point where positive integrality is used beyond the rational
TRA ceiling: the positive integer $X\pm1$ is at least the power of two
that divides it. The receipt does not assert these real-valued bounds for
rational cycles with a nontrivial denominator.

## TR2. Forward propagation and the common run cap

Across the one-run,


```math
0\le\mu_i-\lambda_i=\sum_{1\text{-run}}a_t\le B_i.
```


Consequently


```math
\mu_i<2\lambda_i+K.
```


Across the two-run, the height cannot increase, so


```math
\boxed{\lambda_{i+1}<2\lambda_i+K.}
\tag{TR2a}
```


Using the strict two-run cap in TR1 also gives


```math
\boxed{B_i<\lambda_i+K,\qquad C_i<\lambda_i+K.}
\tag{TR2b}
```


These are the accepted one-sided PUMA steps.

## TR3. New backward propagation

Across the two-run,


```math
\lambda_{i+1}
=\mu_i+\sum_{2\text{-run}}a_t-C_i
\ge\mu_i-C_i.
```


By TR1,


```math
\lambda_{i+1}
>\mu_i-\frac{\mu_i+K}{2}
=\frac{\mu_i-K}{2}.
```


Thus $\mu_i<2\lambda_{i+1}+K$. Since the height did not decrease
on the one-run, $\lambda_i\le\mu_i$, and hence


```math
\boxed{\lambda_i<2\lambda_{i+1}+K.}
\tag{TR3}
```


Every inequality is valid also for the last pair, with
$\lambda_r=\lambda_0=0$. There is no change of root, profile, or
state scale between the two directions.

## TR4. Height controlled by circular distance to the zero anchor

Forward induction from $\lambda_0=0$ gives
$\lambda_i<(2^i-1)K$ for $1\le i<r$.
Backward induction from $\lambda_r=0$ gives
$\lambda_i<(2^{r-i}-1)K$ for the same indices. Therefore


```math
\boxed{
\lambda_i<\bigl(2^{\min(i,r-i)}-1\bigr)K
\quad(1\le i<r),\qquad \lambda_0=0.
}
\tag{TR4a}
```


Writing $d_i=\min(i,r-i)$, TR2b yields, for every
$0\le i<r$,


```math
\boxed{B_i<2^{d_i}K,\qquad C_i<2^{d_i}K.}
\tag{TR4b}
```


Strictness at $i=0$ follows directly from $B_0,C_0<K$; it does
not use the false inequality $\lambda_0<0$. If $r=1$, TR4a has
no interior indices and TR4b still holds, so that endpoint is covered.

## TR5. Exact parity-dependent cyclic geometric sums

Let


```math
S_r=\sum_{i=0}^{r-1}2^{\min(i,r-i)}.
```


If $r=2k$, $k\ge1$, there is one distance-zero index, two of
each distance $1,\ldots,k-1$, and one distance-$k$ index. If
$r=2k+1$, $k\ge0$, there is one distance-zero index and two of
each distance $1,\ldots,k$. Hence


```math
\boxed{
S_{2k}=3\cdot2^k-3,\qquad
S_{2k+1}=4\cdot2^k-3.
}
\tag{TR5a}
```


Summing the strict run caps gives the exact necessary condition


```math
\boxed{u<2K S_r.}
\tag{TR5b}
```


For even $r$, $S_r=3(2^{r/2}-1)$. For odd $r$,
$4<3\sqrt2$ implies
$S_r<3(2^{r/2}-1)$. Thus, uniformly,


```math
u<6K(2^{r/2}-1),
\qquad
\boxed{r>2\log_2\left(1+\frac{u}{6K}\right).}
\tag{TR5c}
```


TR5b retains a slightly stronger parity-sensitive bound than the smooth
form TR5c.

## TR6. Explicit onset consequence: at least nineteen runs per symbol

The already audited TRA constant gives


```math
K<A(u):=14.3\log_2u+23.
```


Therefore


```math
\boxed{
r>2\log_2\left(1+\frac{u}{6A(u)}\right).
}
\tag{TR6a}
```


For $u\ge10^6$, the ratio $u/A(u)$ is strictly increasing:


```math
\left(\frac{u}{A(u)}\right)'
=\frac{A(u)-14.3/\ln2}{A(u)^2}>0.
```


At $u=10^6$, $\log_2u<20$, so $A(u)<309$. If
$r\le18$, then TR5c requires


```math
u<6K(2^9-1)=3066K<3066A(u),
```


while the onset satisfies


```math
3066A(10^6)<3066\cdot309=947394<10^6.
```


Monotonicity preserves $u/A(u)>3066$ throughout the onset domain,
a contradiction. Thus


```math
\boxed{r\ge19\quad\text{for every }u\ge10^6.}
\tag{TR6b}
```


Equivalently, the binary exponent word has at least **thirty-eight
maximal alternating exponent-value runs**. The arithmetic here is an exact
analytic certificate, not a scan or numerical experiment.

## TR7. Prior comparison and hard remaining boundary

At the shared onset, CRF-R65 gives $r\ge7$, and repaired PUMA12/06
gives $r\ge11$. TR6b strengthens these uniform onset floors to
$r\ge19$. CRF-R65's other row-specific remainder caps are not
claimed to be dominated or replaced.

The derivation is gcd-free because its imported ceiling is TRA-S135 and
its remaining ingredients are canonical binary heights and positive
integer run-start shells. It is still a necessary restriction on binary
integer targets. It supplies no all-alphabet exclusion, no existence of
binary survivors above the floor, and no independent finite-window
genealogy or collision-capacity theorem. It should not be added as a
separate count to the earlier one-sided floor.

**Independent audit result:** the root-proposed refinement and the
$r\ge19$ consequence are accepted under the stated imported
TRA-S135/CC-R11 premises. This completes the bounded changed-source
extension; no new run-contraction branch was opened.

## TR8. Final row-slope refinement and its added floor premise

Root subsequently supplied one further concrete refinement, using the
exact mechanical slope rather than only $a_t\in\{0,1\}$. The same
private helper independently checked it. TR1–TR7 remain valid on their
broader stated domain; the present stronger uniform constants additionally
use


```math
s:=z/u\in(1/2,3/5).
\tag{TR8a}
```


The lower bound follows from $D>0$:
$2^{1+s}>3>2^{3/2}$. The upper bound is licensed on the retained
basin-floor domain $X_t>2^{71}$. Multiplying the actual cycle equations
and cancelling the state product gives


```math
2^n=\prod_{t=0}^{u-1}(3+1/X_t),
\qquad
2^{n/u}<3+2^{-71}<2^{8/5},
```


and therefore $s<3/5$. This exact product/floor deduction was
source-checked in the proof of CRF-R64, local `otter-crf-run-source.md`,
blob `3ce4c2dabca92c2ed8474883ec6ad8fe804b20c7` at the pinned main above.
It does not require that proof's nonactive-sign assumption: the displayed
product and floor alone suffice. The independently licensed basin floor
is imported here; it is not established by this receipt.

For any consecutive block of length $q$, including a block crossing
the cyclic cut, the exact mechanical increments obey


```math
\sum_{j=0}^{q-1}a_{t+j}
=\lfloor(t+q)s\rfloor-\lfloor ts\rfloor,
\qquad
sq-1<\sum_{j=0}^{q-1}a_{t+j}<sq+1.
\tag{TR8b}
```


The periodic extension is legitimate because $us=z$ is an integer.
The strict error bound is the difference of two fractional parts, so it
does not introduce an endpoint equality problem.

## TR9. Two affine growth factors with product two

On the one-run, TR8b and the already accepted strict run cap give


```math
\mu_i<\lambda_i+sB_i+1
<(1+s)\lambda_i+sK+1.
```


Since $\lambda_{i+1}\le\mu_i$, this is a forward recurrence with
factor $a:=1+s$.

On the two-run, TR8b gives


```math
\lambda_{i+1}>\mu_i-(1-s)C_i-1,
```


so using $C_i<(\mu_i+K)/2$ and $1-s>0$ yields


```math
\mu_i
<\lambda_{i+1}+(1-s)\frac{\mu_i+K}{2}+1,
```


or


```math
\lambda_i\le\mu_i
<\frac{2}{1+s}\lambda_{i+1}
+\frac{(1-s)K+2}{1+s}.
```


Thus, setting $b:=2/(1+s)$, the exact affine recurrences are


```math
\boxed{
\lambda_{i+1}<a\lambda_i+sK+1,
\qquad
\lambda_i<b\lambda_{i+1}+
\frac{(1-s)K+2}{1+s},\qquad ab=2.
}
\tag{TR9a}
```


Use a common positive offset, denoted $C_*$ to distinguish it from the
two-run lengths $C_i$:


```math
C_*:=K+\frac{2}{1-s}.
```


Because $s>1/2$,
$C_*>K+1/s$. The forward affine constant is at most
$(a-1)C_*$, and the backward one equals $(b-1)C_*$. Therefore


```math
\lambda_{i+1}+C_*<a(\lambda_i+C_*),
\qquad
\lambda_i+C_*<b(\lambda_{i+1}+C_*).
\tag{TR9b}
```


Both recurrences use the same anchored profile and hold around its entire
cycle.

## TR10. Asymmetric geometric envelope and exact row bound

Induction from $\lambda_0=\lambda_r=0$ in the two directions gives


```math
\boxed{
\lambda_i+C_*\le C_*\min(a^i,b^{r-i})
\quad(0\le i\le r).
}
\tag{TR10a}
```


The inequality is strict for interior indices and is equality at the
anchors. Since $K<C_*$, the run caps give, including at $i=0$,


```math
B_i,C_i<\lambda_i+K<\lambda_i+C_*
\le C_*\min(a^i,b^{r-i}).
\tag{TR10b}
```


Set


```math
\eta=\log_2a\in(0,1),\qquad
\tau=\frac{r\log b}{\log2}=r(1-\eta),
\qquad H=a^\tau=b^{r-\tau}
=2^{r\eta(1-\eta)}.
```


For integer $i\le\tau$, the smaller term is $a^i$; for
$i>\tau$, it is $b^{r-i}$. The sum of the first geometric part
is strictly less than $aH/(a-1)$. The second part, which can be empty,
is strictly less than $bH/(b-1)$. These estimates hold whether or not
$\tau$ is an integer: with $p=\lfloor\tau\rfloor$, the first
part ends at $a^p\le H$, and the second starts at
$b^{r-p-1}<H$.

Consequently, defining


```math
F(s):=\frac{a}{a-1}+\frac{b}{b-1}
=1+\frac1s+\frac{2}{1-s},
```


we obtain the row-dependent bound


```math
\boxed{u<2C_*F(s)\,2^{r\eta(1-\eta)}.}
\tag{TR10c}
```


Equivalently,


```math
\boxed{
r>\frac{\log_2\!\bigl(u/(2C_*F(s))\bigr)}
{\eta(1-\eta)}.
}
\tag{TR10d}
```


The geometric argument covers $r=1$ as well; the single-index sum and
an empty second part cause no exception.

## TR11. Uniform bound and analytic thirty-one-run certificate

On the additional slope domain $1/2<s<3/5$,


```math
C_*<K+5,\qquad
F(s)=1+1/s+2/(1-s)<3+5=8,
\qquad \eta(1-\eta)\le1/4.
```


Therefore TR10c implies


```math
\boxed{
u<16(K+5)2^{r/4},\qquad
r>4\log_2\left(\frac{u}{16(K+5)}\right).
}
\tag{TR11a}
```


Since $K+5<\widetilde A(u):=14.3\log_2u+28$, also


```math
\boxed{
r>4\log_2\left(
\frac{u}{16(14.3\log_2u+28)}\right).
}
\tag{TR11b}
```


The ratio $u/\widetilde A(u)$ is increasing for $u\ge10^6$,
by the same derivative test as TR6. At the onset,
$\widetilde A(10^6)<314$. If $r\le30$, TR11a would give


```math
u<16\widetilde A(u)2^{7.5}
<16\cdot182\,\widetilde A(u).
```


The comparison $2^{7.5}<182$ is exact, since
$2^{15}=32768<33124=182^2$. But


```math
16\cdot182\,\widetilde A(10^6)
<16\cdot182\cdot314
=914368<10^6,
```


and the increasing ratio preserves the contradiction for every
$u\ge10^6$. Hence, on the licensed-floor domain,


```math
\boxed{r\ge31,\qquad
\text{at least sixty-two maximal alternating exponent-value runs}.}
\tag{TR11c}
```


No numerical execution was used. The asymptotic form of TR11b is


```math
r>4\log_2u-4\log_2\log_2u-O(1),
```


so the uniform lower bound has leading logarithmic coefficient four.
The exact row-dependent TR10c can be retained when its parameters are
available.

## TR12. Final acceptance and premise separation

The coarse two-sided $r\ge19$ result remains accepted under
TRA-S135/CC-R11, positive binary integrality, and $u\ge10^6$.
The stronger $r\ge31$ result additionally uses the licensed retained
basin floor, or directly the slope condition $s<3/5$. It is accepted
with that premise explicit. The proof never invokes CRF-R64's nonactive
sign branch, TRA-S140 capacity, or a coprimality restriction.

Credit remains with PUMA12/06 for the run-start shells and one-sided
height propagation. Root's added backward propagation and then exact
mechanical-slope propagation yield the new sharper consequences audited
here. They refine the same necessary binary run constraint and do not
create independent additive resources. The general-alphabet integer
closure problem and the finite-window capacity predicate remain open.

This final concrete refinement completes the requested private analytic
receipt; no further run-contraction or research branch was opened.
