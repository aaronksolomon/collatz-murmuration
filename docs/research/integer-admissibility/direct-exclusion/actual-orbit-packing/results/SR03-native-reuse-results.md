# SR03 — Chronological native divisor reuse

2026-11-18. Canonical integration of independently reviewed SR03 statements.
This file follows the [Research Results File Standard](../../../../results-file-standard.md).
Finite native paths and separately scoped least cycles; no required return hypothesis for the basic inventory law.
Source-preserving equation tags are retained; theorem IDs below are canonical.
[Adoption, independent reviews and dispositions](../../../coordination/rounds/sr03/2026-11-18-sr03-CPR1-10-int.md).

## Common Result Context

Take **one actual** positive integer shortcut trajectory, and write its consecutive *odd* values as $z_0,\ldots,z_{N-1}$ with
```math
2^{e_i}z_{i+1}=3z_i+1,\qquad e_i=\nu_2(3z_i+1)\ge1\quad(0\le i<N-1).
\tag{RU.1}
```
Assume these values are distinct; for a hypothetical nontrivial least cycle use distinct cyclic indices instead. An odd-transition index $i$ is not a shortcut-time index. Its actual duration is $e_i$; the same intervening shortcut steps are always retained.

Put
```math
c_i=\ln3+(e_i-1)\ln2,\qquad
C=\sum_{i=0}^{N-2}c_i.
\tag{RU.2}
```
The inherited exact telescoping identity is
```math
C=(N-1)\ln(9/2)+\ln(z_0/z_{N-1})
+\sum_{i=0}^{N-2}\ln\!\left(1+\frac1{3z_i}\right).
\tag{RU.3}
```
The logarithmic ratio in (RU.3) is **not discarded** on arbitrary suffixes. It is nonpositive only if the endpoint is at least the entrance. $C$ is the OSI pair-divisor/odd-transition cost; it is **not** a fresh copy of SRRP's small logarithmic correction on a near-return.

<a id="sr03-ru1"></a>
## SR03-RU1 — Finite chronological valuation reuse

**Status: Proved.** **Bound Result.**

For integers $1\le L<N$, $L\le t<N$, define, using those very actual preceding odd values,
```math
D_{t,L}=\operatorname{lcm}(z_{t-L},\ldots,z_{t-1}),\quad
A_{t,L}=\gcd(z_t,D_{t,L}),\quad
I_{t,L}=\frac{z_t}{A_{t,L}},\quad
B_L=\frac{L(L+1)}2-1.
\tag{RU.4}
```
The factors $A_{t,L}$ retain valuation levels no higher than the greatest level seen among the preceding $L$ states. A higher exponent of an *old* prime contributes to $I_{t,L}$; **innovation is not the number of new primes**.

**Finite theorem.**
```math
\boxed{\sum_{t=L}^{N-1}\ln A_{t,L}\le B_L C.}
\tag{RU.5}
```
If every tested $z_t\ge Z>1$ and $0<\eta\le1$, then
```math
\boxed{
\#\{L\le t<N:I_{t,L}\le z_t^{1-\eta}\}
\le\frac{B_L C}{\eta\ln Z}.}
\tag{RU.6}
```

**Derivation.** The exact native affine return identity between distinct odd indices $i<t$ has numerator $\rho_{i,t}$ satisfying
$\gcd(z_i,z_t)\mid\rho_{i,t}$ and
$\ln\gcd(z_i,z_t)\le\sum_{h=i}^{t-1}c_h$, by adopted OSI-M1. For $t=i+1$ the gcd is exactly one, since the native odd equation has constant term one. Primewise,
```math
A_{t,L}=\operatorname{lcm}_{t-L\le i<t}\gcd(z_t,z_i)
\mid\operatorname{lcm}_{t-L\le i<t}\rho_{i,t}.
```
Bound this lcm by the product of distances $d=2,\ldots,L$, then apply the pair cost. An edge appears in at most $d$ intervals at distance $d$. Their sum is $\sum_{d=2}^L d=B_L$, proving (RU.5). Each state counted in (RU.6) has $\ln A_{t,L}\ge\eta\ln z_t\ge\eta\ln Z$. This proof pays all intervening edges even if a later application samples sparsely.

### 3.1 Actual first-crossing recovery consumer

Let an actual odd subpath begin at $m<X^\theta$, where $0<\theta<1<X$, and later attain an odd state at least $X$. Let $j$ be its **first** such odd index. Define
```math
K=\left\lfloor\frac{\ln((X+1)/(X^\theta+1))}{\ln(3/2)}\right\rfloor.
\tag{RU.7}
```
For $K\ge1$, every odd transition has
$z_{i+1}+1\le(3/2)(z_i+1)$; hence $j>K$. The *actual* terminal window $y_i=z_{j-K+i}$, $0\le i\le K$, has
```math
X^\theta\le y_i,\qquad y_0<X\le y_K<\frac{3X+1}{2}.
\tag{RU.8}
```
It is distinct: a repetition before the first crossing would trap the deterministic future below $X$. Its cost satisfies
```math
C_K=K\ln(9/2)+\ln(y_0/y_K)
+\sum_{i<K}\ln(1+1/(3y_i))
\le K\!\left(\ln(9/2)+\frac1{3X^\theta}\right).
\tag{RU.9}
```
Consequently for $1\le L\le K$,
```math
\boxed{
\#\{L\le t\le K:I_{t,L}\le y_t^{1-\eta}\}
\le
\frac{B_L K}{\eta\theta\ln X}
\left(\ln(9/2)+\frac1{3X^\theta}\right)
=O_{\theta,\eta}(L^2).}
\tag{RU.10}
```
Here $I_{t,L}$ is formed *inside this same $y$-window*, not on an independently optimized nearby path. Because
$K\sim(1-\theta)\ln X/\ln(3/2)$, if $L=o(\sqrt{\ln X})$, the proportion of tested positions with a fixed positive fraction of their logarithmic height inherited from the recent inventory tends to zero:
```math
\frac{\ln I_{t,L}}{\ln y_t}\to1
\quad\text{in proportion over }L\le t\le K.
\tag{RU.11}
```
This conclusion is a valuation-capped behavior, not a new-prime theorem. The proof does not establish optimality of $L\asymp\sqrt{\ln X}$ on **first-crossing** windows.

**Legitimate precision attachment.** For a *supplied* family
$x\to\infty$, $T^n(x)=Y$, $|Y-x|\le x^{1-\varepsilon}$ with fixed $\varepsilon>0$, and $n=x^{o(1)}$, adopted SRRP-R4 gives a genuinely visited odd input $m=x^{o(1)}$ before $Y$. The last odd source before $Y$ is at least $(2Y-1)/3$, so the actual same recovery eventually crosses $X=x/2$. Then (RU.7)–(RU.11) apply with *that same* source, recovered odd states and original selected endpoint. For a finite or polynomial-time ONYX gate, the extra $m<X^\theta$ inequality must be checked: source localization alone does not supply it. **TOPAZ's canonical one-bit-margin cut is a different stopping time**. The $x/2$-first-crossing window may straddle or follow that cut; no pre-cut or shared-middle inclusion is claimed without additional ordering.

### 3.2 Hypothetical least-cycle consumer

On an actual least positive odd cycle with $N$ distinct odd states and true odd minimum $m>1$, form (RU.4) cyclically with $1\le L<N$. The same charge covers each actual edge $d$ times for lag $d$. Exact cyclic telescoping gives
```math
C_{\rm cyc}
=N\ln(9/2)+\sum_i\ln(1+1/(3z_i))
\le N\ln\!\left(\frac{9+3/m}{2}\right).
```
Thus
```math
\boxed{
\frac1N\#\{t:I_{t,L}\le z_t^{1-\eta}\}
\le\frac{B_L}{\eta\ln m}
\ln\!\left(\frac{9+3/m}{2}\right).}
\tag{RU.12}
```
This is a necessary fact about that **one** hypothetical cycle; it neither supplies a cycle nor excludes the moderate row, and it has no independent canonical-rank correction. The cycle minimum may not be reset to the entrance of an arbitrary open recovery window.

<a id="sr03-ru2"></a>
## SR03-RU2 — Sharp cost and reused-support refinement

**Status: Proved.** **Bound Result.**

Define
```math
E_{\rm div}=\sum_{i=0}^{N-2}(e_i-1)\ln2,\quad
D_L^\ast=\frac{L(L-1)}2,\quad
S_L=\sum_{d=2}^L\ln(3^d-2^d),
\tag{RU.13}
```
with $D_1^\ast=S_1=0$. Since the exact return numerator over $d$ odd transitions does not depend on the **last** division exponent, its positive summands give
```math
\rho_{i,i+d}\le(3^d-2^d)
2^{\sum_{h=i}^{i+d-2}(e_h-1)}.
```
The same overlap count now charges an excess edge at most $d-1$ times, proving
```math
\boxed{
\sum_{t=L}^{N-1}\ln A_{t,L}
\le(N-L)S_L+D_L^\ast E_{\rm div}.}
\tag{RU.14}
```
This **refines the decomposition of the same OSI cost**; it is not a second charge beside RU1.

### 4.1 Native CRT sharpness, with the omitted target condition

In the following construction write $x_i=z_i$ for the same actual odd states.
Fix $L\ge2$. Take $2L$ odd states with exponent word of length
$2L-1$: all exponents are one except $e_{L-1}=E\ge2$.
For the cross-central pair
$i=L-a$, $j=L+b$, where $a,b\ge1$ and $a+b\le L$, direct affine
composition gives the return numerator

```math
P_{a,b}(E)
=2^{a+E-1}(3^b-2^b)+3^b(3^a-2^a)
=\alpha_{a,b}2^{E-1}+\beta_{a,b},
\tag{A3.W3.36}
```

with $\alpha_{a,b}=2^a(3^b-2^b)$ and
$\beta_{a,b}=3^b(3^a-2^a)$. It is odd and prime to three.
There are exactly $D_L^\ast$ such pairs.

Their coefficient ratios are distinct, because

```math
v_2(\beta_{a,b}/\alpha_{a,b})=-a,\qquad
v_3(\beta_{a,b}/\alpha_{a,b})=b.
\tag{A3.W3.37}
```

For two different pairs, their nonzero determinant
$\alpha_{a,b}\beta_{c,d}-\alpha_{c,d}\beta_{a,b}$
is independent of $E$ and is divisible by every common divisor of
$P_{a,b}(E)$ and $P_{c,d}(E)$.
Let $\mathcal B_L$ consist of 2, 3 and all prime divisors of these
finitely many nonzero determinants.

Choose a fixed $E_0\ge2$. For each $p\in\mathcal B_L\setminus\{2,3\}$
and each pair, retain the exact finite valuation of $P_{a,b}(E_0)$.
Choose a positive arithmetic-progression step $T_L$ divisible by the
orders of 2 modulo each required
$p^{\,v_p(P_{a,b}(E_0))+1}$.
For $E=E_0+kT_L$, every one of those valuations is unchanged.
Delete from $P_{a,b}(E)$ its full $\mathcal B_L$ part, defining the
positive integer $Q_{a,b}(E)$. These integers are pairwise coprime,
prime to six, and

```math
\ln Q_{a,b}(E)=(E-1)\ln2+O_L(1)
\quad\hbox{as }E\longrightarrow\infty
\hbox{ in this progression}.
\tag{A3.W3.38}
```

Here the fixed choices $E_0,T_L$ and their constants depend only on
the fixed $L$. No estimate for the distribution of prime factors
is used.

The prescribed exact exponent word, including its final odd state,
has its usual unique native residue class modulo
$2^{S+1}$, where $S=E+2L-2$ is the shortcut duration.
Explicitly, if $\rho_{0,2L-1}$ is its full affine numerator, require
$3^{2L-1}x_0+\rho_{0,2L-1}\equiv2^S\pmod{2^{S+1}}$.
Splitting this identity at an intermediate index $i$ leaves an odd
tail numerator and gives the prefix numerator valuation exactly
$s_i=\sum_{h<i}e_h$. Thus every intermediate quotient is odd and
the exponents are exact, rather than merely lower bounds.
For each pair prescribe
$x_{L-a}\equiv0\pmod{Q_{a,b}}$.
The prefix affine identity has leading coefficient $3^{L-a}$,
invertible modulo $Q_{a,b}$, so this is one congruence on $x_0$.
All these odd moduli are pairwise coprime and coprime to $2^{S+1}$.
CRT therefore supplies arbitrarily large positive native starts
satisfying every condition simultaneously.

For such a start, (A3.W3.36) also gives
$x_{L+b}\equiv0\pmod{Q_{a,b}}$.
Distinctness can be imposed without losing existence: every actual
state is an affine function of $x_0$ with leading coefficient
$3^i/2^{s_i}$. Two such coefficients at different indices are
unequal by unique factorization. Each possible state equality
therefore excludes at most one start. Avoid finitely many starts
within the unbounded CRT progression.

Since $a+b\le L$, every pair lies in the relevant lookback window.
For fixed destination $L+b$, its different $Q_{a,b}$ divide
$A_{L+b,L}$ in product. Hence

```math
\sum_{t=L}^{2L-1}\ln A_{t,L}
\ge D_L^\ast(E-1)\ln2+O_L(1),\qquad
C=(2L-1)\ln3+(E-1)\ln2.
\tag{A3.W3.39}
```

Together with (RU.14), this proves

```math
\frac{\sum_{t=L}^{2L-1}\ln A_{t,L}}{C}
\longrightarrow D_L^\ast.
\tag{A3.W3.40}
```

Thus the excess-cost coefficient $D_L^\ast$ is asymptotically sharp for
fixed $L$, and no unrestricted bound $f(L)C$ can have
$f(L)=o(L^2)$. This is a method limitation proved for a specified
class of actual finite native paths.

The shortcut word is $1^L0^{E-1}1^{L-1}$. Choose the CRT lift
large enough that $x_0\ge2^S$; then the entire path lies in the
SRRP-R2 controlled time/start regime. For fixed $L$ and large $E$,
its endpoint is smaller than its entrance, since its affine
multiplier is $3^{2L-1}/2^{E+2L-2}$ and the start may be taken
arbitrarily large. This is NOT a first-crossing recovery window.
The construction proves neither sharpness of
$L=o(\sqrt{\ln X})$ on recoveries nor a surviving cycle/precision
adversary. Its full formula, progression and CRT specification
are retained for reproducible later illustration; none was executed.


### 4.2 Prime support of reused factors, block by block

Partition destinations $t=L,\ldots,N-1$ into the fixed consecutive blocks $[L,2L-1],[2L,3L-1],\ldots$, truncating only the final block at $N-1$. For $B=[b,c]$, retain its expanded **actual** window $W_B=(z_{b-L},\ldots,z_c)$ and its full cost $C(W_B)$. Freeze, for that block,
```math
P_B=\bigcup_{t\in B}\operatorname{supp}_{\rm prime}(A_{t,L}),
\qquad R_B=|P_B|.
\tag{RU.17}
```
It is the **support of prime powers actually reused**, not the prime support of every state, rank of a group generated by the lcm, or a freely changing pool at each sample. It may vary between blocks; every block's expanded cost is paid.

Fix $p\in P_B$. Order its positive reused valuations across the block as $a_{(1)}\ge\cdots\ge a_{(s)}>0$. At the $j$th level at least $j$ destinations have $p^{a_{(j)}}$; the earliest such destination has a preceding occurrence of that prime power in its own lookback. The expanded window therefore contains at least $j+1$ occurrences, separated by $j$ disjoint positive actual intervals. Each interval pays at least $a_{(j)}\ln p$ under OSI-M1. Hence $j a_{(j)}\ln p\le C(W_B)$, and summing the harmonic levels gives
```math
\boxed{
\sum_{t\in B}\ln A_{t,L}
\le R_B H_{\lceil |B|/2\rceil}C(W_B),\quad
H_s=\sum_{j=1}^{s}\frac1j.}
\tag{RU.18}
```
The divisor $2$ in the harmonic index follows from consecutive odd states being coprime. If $R_B\le R$ for every block, each actual edge lies in at most two expanded windows, so
```math
\boxed{\sum_{t=L}^{N-1}\ln A_{t,L}
\le2R H_{\lceil L/2\rceil}C.}
\tag{RU.19}
```
Take the **smaller** bound among RU1, (RU.14) and (RU.19), not their sum. In the RU1 first-crossing window this replaces $B_L$ by $2R H_{\lceil L/2\rceil}$ in the exception bound. If $L\le\gamma K$ with a fixed $0<\gamma<1$, and $R\ln(L+1)=o(\ln X)$, then the exceptional fraction still vanishes, even for $L$ proportional to $\ln X$. The separate $L\le\gamma K$ condition prevents interpreting a vanishing count on an almost empty tested set as a density law.

**No structural theorem here bounds $R_B$ on an arbitrary precise-return recovery.** This remains an explicit extra measured premise.


## Open boundary

RU1 forces large recent valuation innovations on its actual first-crossing
window. It does not force the opposing frequency of small innovations needed
for a contradiction. RU2 requires a bound on actually reused prime support for
its harmonic improvement; none is supplied for arbitrary precise returns.
Unrestricted descending CRT sharpness does not prove first-crossing optimality.
The optional center/coset interface remains source-only, with its supplied-group
and distinctness hypotheses.

## Source and review map

Derived from [2026-11-16-sr03-AGATE3-04-prop.md](../../../coordination/rounds/sr03/2026-11-16-sr03-AGATE3-04-prop.md), with exact source
pins, independent delta review and integration changes recorded in the adoption
receipt above. Historical proposals and reviews remain frozen. No external
priority claim or generic cycle exclusion is asserted.

Imported foundations: [OSI-M1](../../../shared-research/orbit-source-interfaces/results/prime-return-results.md#osi-m1--actual-return-divisibility-and-the-boundary-occurrence) and [SRRP-R4](SR02-return-precision-results.md).
