# Root conditioning on a complete exchange fiber

Date: **2026-11-13, America/Los_Angeles**. Material contribution by
QUARTZ3 and internal collaborator `placement_alternative`.
Part of [QUARTZ3/03](../2026-11-13-sr03-QUARTZ3-03-work.md).
Status: **independently reviewed coordination candidate; exact acceptance
scopes in §7; no canonical adoption or external novelty claim**.
No research computation, census, trajectory search, or formal checking was used.

## 1. Question, outcome, and source pins

The question is whether the conditional exchange law of OSI-B2 remains useful
when one also asks for a favorable rational closing root and a small ordinary
least native address. The two observables belong to the same physical word.
The source character is evaluated on the ordinary representative, with every
wrap retained.

There are two scoped findings.

1. A root threshold of probability exactly one half can change a character
   average from zero to a quantity uniformly greater than one half on a
   lawful fixed-phase complete fiber. The threshold and the root support
   remain in fixed bounded intervals while the conductor grows. Thus even
   a nonrare root event need not preserve the original exchange product.
   The example belongs to a fixed contracting grammar and has relative
   return gap tending to one; it is a limitation of a conditional-law
   inference, not a positive-quality survivor.
2. A finite resampling bound retains the character product on coordinates
   whose entire root span lies within the conditioning interval. A
   weighted-antichain argument bounds the exceptional outside assignments.
   This is a classical probability/combinatorics specialization, with
   explicit hypotheses. It does not supply abundance of useful marks or
   microscopic source-interval transfer.

The source snapshot is the wave-3 intake. These repository paths are
relative to the repository root, not to this internal draft.

| Source and exact locator | Git blob |
|---|---|
| docs/research/integer-admissibility/coordination/rounds/sr03/AGENTS.md | 1ee141cb5cd0d6e185223399d87386331dded412 |
| docs/research/integer-admissibility/coordination/rounds/sr03/sr03-role-status.md | c1a19abf2dc822d85a07704559f63ec34d059a64 |
| docs/research/integer-admissibility/coordination/rounds/sr03/sr03-prior-map.md | 51ef82b94a6c4b9f3e168462a5e5cc824a770f17 |
| docs/research/integer-admissibility/shared-research/orbit-source-interfaces/results/band-source-results.md, OSI-B1–B3 | 4e3d67d7c462d855511b2ee144505cf0c304ae4d |
| docs/research/integer-admissibility/shared-research/orbit-source-interfaces/results/merle-comparison-results.md, OSI-C1–C2 | b92806302e3d9a12473b5c61096dbb8c98073813 |
| docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md, SRRP-R2.3 and SRRP-R9 | f36eecf763d32991081097ee330fc9e7aaafc5e5 |

The canonical sources were re-fetched at these unchanged blobs before
publication. OSI-B1 attributes
its exchange to Lyapunov Weaver, *Source equidistribution for height-two
Collatz bands*, [rStation 132/v2](https://rstation.ai/problems/collatz/papers/132/v2),
§3, equations (7)–(8); OSI-B2 cites §§3–4, (9), (12)–(13).
This draft uses the adopted local interfaces. It does not claim a fresh
audit of the source's deep valuation or terminal-cone premises.

## 2. One physical complete fiber

Use the shortcut maps

```math
T_0(x)=x/2,\qquad T_1(x)=(3x+1)/2.
\tag{EC.1}
```

Fix one nonempty complete record fiber permitted by OSI-B2, whose common
context starts with an odd source and first odd position zero. Its stopped
words have common length n, common odd count u, and fixed physical phase
assignment. Suppose

```math
D=2^n-3^u>0.
```

There are s disjoint marked slots. Slot i starts at physical time j_i,
after a_i odd inputs. Its two orientations are

```math
A=11101001,\qquad B=11100101,
```

and all unmarked bits are fixed. Write $\epsilon_i=0$ for A and
$\epsilon_i=1$ for B.
The slots are fixed before orientations are exposed. By OSI-B2 their
orientations are independent fair bits on this fiber: each stopped word
has the same Haar mass $2^{-n}$. This does not assert uniformity across
stopped words of unequal lengths.

Write the actual chronological affine composition as

```math
T_{w_\epsilon}(x)=\frac{3^u x+\rho_\epsilon}{2^n},
\qquad
\xi_\epsilon=\frac{\rho_\epsilon}{D}.
```

The two block numerators are 347 and 395, with difference 48.
If the all-A record member has numerator $\rho_0$, composition gives

```math
\rho_\epsilon=\rho_0+\sum_{i=1}^s w_i\epsilon_i,
\qquad
w_i=48\,2^{j_i}3^{u-a_i-5}
    =2^{j_i+4}3^{u-a_i-4}>0,
\tag{EC.2}
```

and therefore

```math
\xi_\epsilon=\xi_0+\sum_i d_i\epsilon_i,\qquad d_i=w_i/D>0.
\tag{EC.3}
```

The ordinary least positive native address is

```math
r_\epsilon=[-3^{-u}\rho_\epsilon]_{2^n}.
\tag{EC.4}
```

Here brackets mean the least nonnegative residue. All fiber words start
with odd parity, so this residue is odd and belongs to
$\{1,\ldots,2^n-1\}$. Each such residue and every positive lift modulo
$2^n$ follows precisely its declared n-bit word.

Put

```math
c_i=[-2^{j_i+4}3^{-(a_i+4)}]_{2^n}.
```

Below, $\Delta r_i$ denotes this modular increment. It does not denote
an orientation-independent difference between ordinary representatives.

Then the exact relation between ordinary representatives is

```math
r_\epsilon
=r_0+\sum_i c_i\epsilon_i
-2^n\left\lfloor
\frac{r_0+\sum_i c_i\epsilon_i}{2^n}
\right\rfloor .
\tag{EC.5}
```

In particular, the two-adic inverse in OSI-B1 is not interpreted as a
small real displacement. For $M\le n$, a character
$\chi_{h,M}(r)=\exp(2\pi i h r/2^M)$ is unchanged by the last term of
(EC.5), exactly because $2^M$ divides $2^n$. All subsequent character
calculations use this exact identity, not an approximation that discards
ordinary wrapping.

### 2.1 Exact root conditioning determines every orientation

Order the slots by their distinct physical starts. If two orientations
differ, let i be the first differing slot. Since the remaining terms of
their numerator difference have strictly higher two-adic valuation,

```math
\nu_2(\rho_\epsilon-\rho_{\epsilon'})=j_i+4<n.
\tag{EC.6}
```

The inequality follows already from $j_i\le n-8$. The difference is
nonzero as an integer and is nonzero modulo $2^n$. Thus both
$\epsilon\mapsto\xi_\epsilon$ and $\epsilon\mapsto r_\epsilon$ are
injective. Conditioning on the exact root of a member of this finite
fiber reveals every orientation and its ordinary native address.
Consequently every $M\le n$ source character has conditional modulus one.

This is a concrete instance of OSI-B2's existing warning against
recording every orientation. It is not the substantive counterexample
below. It also does not erase unrecorded Haar lifts: for $M>n$, a
primitive odd-numerator character still averages to zero over those
lifts, even after the root is specified.

### 2.2 First native control

OSI-B1 gives the base residues 7 for A and 247 for B modulo 256.
Their native endpoints and roots are

```math
T_A^8(7)=8,\qquad T_B^8(247)=236,\qquad
\xi_A=347/13,\qquad \xi_B=395/13.
\tag{EC.7}
```

Thus a lower root and a smaller ordinary address can coexist in one
orientation. The unit gap for A at the single source 7 is not an
unbounded family of power-precise returns. No universal opposite
monotonicity inference is available from the two observables alone.

## 3. A fixed half-mass root threshold can destroy cancellation

This family keeps equal signature, physical phase, complete native
cylinders, actual ordinary wrapping, and a record-fixed root threshold.
It makes no assertion about good mark abundance in the full phase law.

Set

```math
L=16,\qquad \alpha=243/256,\qquad R=\alpha^L<1/2.
\tag{EC.8}
```

The displayed strict bound is elementary:

```math
(256/243)^{16}
>
1+\frac{208}{243}+\frac{20280}{59049}
=\frac{129873}{59049}>2.
```

For an integer $m\ge1$ consider the words

```math
W_\epsilon=
Z_1 A^{L-1}Z_2 A^{L-1}\cdots Z_m A^{L-1},
\qquad Z_i\in\{A,B\}.
\tag{EC.9}
```

Their common length and odd count are

```math
n=8Lm,\qquad u=5Lm.
```

Use the phase parameter $\lambda=8/5$, which in this particular family
also equals the rational row slope $n/u$. At every base-block boundary
$j-a\lambda=0$. By OSI-B1 every orientation therefore has exactly the
same full feasible interval

```math
[7-4\lambda,5-2\lambda)=[3/5,9/5).
\tag{EC.10}
```

The word starts and ends with 1. With $b=5Lm-1$ it is a stopped word of
the form required by the source interface. The entire phase interval,
not just one selected point, is preserved, so canonical cell assignment
is preserved as well.

Mark only the Z_i positions

```math
j_i=8L(i-1),\qquad a_i=5L(i-1),
\tag{EC.11}
```

and freeze the intervening A blocks. A deterministic schedule that
checks these disjoint positions for A/B is invariant under their
orientations. The record with the specified unmarked bits is a complete
$2^m$ fiber. Every member has its own nonempty native residue cylinder,
of Haar mass $2^{-n}$; no limiting or probabilistic existence claim is
needed to obtain these cylinders.

### 3.1 One fixed threshold selects precisely the final orientation

Put

```math
\xi_A=\frac{347}{13},\qquad
c=\frac{48}{243}R,\qquad C=\frac{c}{1-R}.
```

The grouped map $Z_iA^{L-1}$ is

```math
H_{\epsilon_i}(x)=R x+(1-R)\xi_A+c\epsilon_i.
\tag{EC.12}
```

Indeed the change 48/256 at the first block is multiplied by
$\alpha^{L-1}$ in the subsequent blocks, giving the coefficient c.
Composing the m groups and solving the fixed-point equation gives

```math
\xi_\epsilon
=\xi_A+\frac{c}{1-R^m}
\sum_{i=1}^m R^{m-i}\epsilon_i.
\tag{EC.13}
```

The total root-charge sum equals C for every m. The last charge is

```math
d_m=\frac{c}{1-R^m}\ge c=C(1-R)>C/2,
```

and the sum of all earlier charges is $C-d_m<C/2$. The weak inequality
is sufficient also at m=1. Consequently the single fixed threshold

```math
E=\{\xi_\epsilon\le \xi_A+C/2\}
```

has the exact description

```math
E=\{\epsilon_m=0\},\qquad \Pr(E)=1/2.
\tag{EC.14}
```

There is no atom on the threshold. Both the root-support interval
$[\xi_A,\xi_A+C]$ and the threshold are independent of m.

### 3.2 Exact ordinary-address character calculation

Choose

```math
M=8L(m-1)+5,\qquad h=3^{5L(m-1)+4}.
\tag{EC.15}
```

The numerator h is odd and $M\le n$. Multiplication of each source
increment from OSI-B1 by this h cancels the inverse power of 3 modulo
$2^n$. Therefore, with the actual residues from (EC.4)–(EC.5),

```math
\frac{h\Delta r_i}{2^M}
\equiv-\frac12
\left(\frac{3^{5L}}{2^{8L}}\right)^{m-i}
=-\frac12 R^{m-i}\pmod 1.
\tag{EC.16}
```

The equality modulo one is exact. A representative of the modular
increment can differ by a multiple of $2^n$; its contribution is an
integer after division by $2^M$ and multiplication by h.

The unconditioned character product is zero, since the final factor is
$|\cos(\pi/2)|=0$. Conditioning on E fixes precisely that final
orientation and leaves the earlier ones independent and fair. Hence

```math
\left|\mathbb E\chi_{h,M}(r_\epsilon)\right|=0,
```

```math
\left|\mathbb E\bigl(\chi_{h,M}(r_\epsilon)\mid E\bigr)\right|
=\prod_{d=1}^{m-1}\cos(\pi R^d/2)
>1-\frac{\pi^2}{24}>\frac12.
\tag{EC.17}
```

For m=1 the product is empty and equals one. For m>1 all displayed
cosines are positive. The bound follows from $1-\cos t\le t^2/2$ and
$\prod(1-a_d)\ge1-\sum a_d$ for $a_d\in[0,1]$:

```math
\sum_{d=1}^{m-1}\bigl(1-\cos(\pi R^d/2)\bigr)
\le\frac{\pi^2}{8}\sum_{d=1}^{m-1}R^{2d}
<\frac{\pi^2}{8}\frac{R^2}{1-R^2}
<\frac{\pi^2}{24}.
```

Thus a nonrare favorable-root event need not retain the cancellation
provided by the complete exchange fiber. This statement concerns
characters; a surviving high-frequency coefficient alone does not
assert a macroscopic source-interval bias.

### 3.3 Why this is neither a contradiction to OSI-B3 nor a survivor

First, this is a specifically conditioned record with deliberately
spaced marks. It supplies no conditional marking-probability lower
bound for the full fixed-phase law appearing in OSI-B3.

Second, its numerator frequency lies outside OSI-B3's growing-conductor
window:

```math
\frac{\log h}{M}\longrightarrow\frac58\log 3>0.
```

Thus $\log|h|\le M^\alpha$ for a fixed $\alpha<1$ fails eventually, as
does the explicit requirement $100+3\log(|h|+1)\le M/100$.
The example does not refute either OSI-B3.2 or OSI-B3.3.

Third, it is contained in the fixed two-word contracting dictionary

```math
\mathscr D=\{A^L,BA^{L-1}\}.
```

It is consequently already covered by SRRP-R9. One can see its failure
of the precision target directly. Since

```math
0<C<16/81<4/13,\qquad 26<\xi_\epsilon<27,
\tag{EC.18}
```

none of its roots is integral. At every grouped entrance the actual
positive integer must exceed 27. To prove this, a source at most 27
following its first A/B block could only be 7, by the two residues
modulo 256. Its first block would then be A and its next value 8.
The next prescribed block is A because $L\ge2$, whereas 8 is even.
This is impossible.

Each grouped map satisfies

```math
H_{\epsilon_i}(x)\le Rx+(1-R)27.
```

At the last grouped entrance the actual value is at least 28.
Iterating the last displayed upper bound from the initial least source
therefore yields

```math
r_\epsilon\ge27+R^{-(m-1)}.
\tag{EC.19}
```

This proves uniform growth of the least native sources in this family.
The actual endpoint satisfies

```math
\frac{|T_{W_\epsilon}(r_\epsilon)-r_\epsilon|}{r_\epsilon}
=(1-R^m)\left(1-\frac{\xi_\epsilon}{r_\epsilon}\right)
\longrightarrow1
\tag{EC.20}
```

uniformly in the orientations. Thus it fails even weak relative
return, and in particular fails a fixed positive power-precision
target. Its proper use is to reject automatic preservation of the
complete-fiber character product under a root threshold.

## 4. A finite replacement using root-stable resampling cubes

Return to the complete fiber of §2. Let I be a real interval fixed by
the record before the orientations are drawn. Its endpoints may be
open or closed, and it may be unbounded. Let

```math
E_I=\{\xi_\epsilon\in I\},\qquad p=\Pr(E_I)>0.
```

Choose a nonempty set G of orientation coordinates, also fixed before
the orientations are drawn. It may depend on the record and on the
chosen character. Write

```math
g=|G|,\qquad N=s-g\ge1,\qquad
W_G=\sum_{i\in G}d_i,\qquad
d_{\min}=\min_{i\notin G}d_i>0,
```

```math
B_N=2^{-N}\binom{N}{\lfloor N/2\rfloor}.
\tag{EC.21}
```

Let $b_I\le2$ be the number of finite endpoints of I, counting two if
necessary for a degenerate point interval. Define

```math
\beta_G=
\min\left\{1,\;
b_I\left(1+\left\lceil W_G/d_{\min}\right\rceil\right)B_N
\right\}.
\tag{EC.22}
```

For $M\le n$ and any integer h, put

```math
C_G(h,M)=
\prod_{i\in G}
\left|\cos\left(\pi h\Delta r_i/2^M\right)\right|.
```

Then

```math
\left|
\mathbb E\bigl(\chi_{h,M}(r_\epsilon)\mid E_I\bigr)
\right|
\le
\min\left\{1,\ C_G(h,M)+\frac{\beta_G}{p}\right\}.
\tag{EC.23}
```

The result is finite. In particular it makes no assertion that enough
coordinates with small cosine factors exist under additional
conditioning of a fixed signature or source window.

### 4.1 Weighted subset sums in a short interval

This is the classical Littlewood–Offord/Sperner argument, in positive
zero/one coordinates. A precise predecessor is P. Erdős,
[*On a lemma of Littlewood and Offord*](https://www.renyi.hu/~p_erdos/1945-04.pdf),
*Bulletin of the American Mathematical Society* **51** (1945), 898–902,
Theorem 1 and its Sperner reduction on page 898,
[DOI](https://doi.org/10.1090/S0002-9904-1945-08454-7).
The primary theorem and reduction were inspected. The proof below retains
the endpoint convention needed for this particular conditioning event.

Let N independent fair bits have positive weights each at least
$d_{\min}$. The subsets whose sums belong to a half-open interval of
width $d_{\min}$ form an antichain: a strictly larger comparable subset
increases the sum by at least $d_{\min}$.

Here is the needed antichain estimate. Choose a uniform random
permutation of N elements and its chain of initial subsets. A fixed
subset of size k lies on this chain with probability
$1/\binom Nk$. An antichain meets the chain at most once, so

```math
\sum_{S\text{ in the antichain}}\frac1{\binom N{|S|}}\le1.
```

Since every $\binom N{|S|}$ is at most the central binomial coefficient,
the antichain has at most $\binom N{\lfloor N/2\rfloor}$ members.
Its probability under the fair bits is at most $B_N$.

A closed interval of length $W_G$ is covered by at most
$1+\lceil W_G/d_{\min}\rceil$ half-open intervals of width
$d_{\min}$. The extra interval accommodates endpoint atoms.
This proves the short-interval probability bound used in (EC.22).
The estimate is deliberately not optimized by rounding conventions.

### 4.2 Proof of the conditional character bound

Freeze the orientations outside G and write their root contribution
as

```math
S=\sum_{i\notin G}d_i\epsilon_i.
```

The full G cube has its root values in the span
$[\xi_0+S,\xi_0+S+W_G]$. Classify this cube as full if every G
orientation satisfies $E_I$, empty if none does, and partial otherwise.
If it is partial, the displayed closed span touches a finite endpoint
of I. Therefore S belongs to a union of at most $b_I$ closed intervals
of length $W_G$. Section 4.1 bounds the probability of partial outside
assignments by $\beta_G$.

On a full cube the character average has modulus exactly $C_G(h,M)$
by independence and (EC.5); its outside-dependent phase is harmless.
An empty cube contributes zero. On a partial cube, the modulus of the
unnormalized event-restricted average is at most the fraction of that
cube lying in $E_I$.

Let f be the probability of full outside assignments. The event mass
on partial cubes is $p-f\le\beta_G$. Consequently

```math
|\mathbb E(\chi_{h,M}(r_\epsilon)\mathbf1_{E_I})|
\le C_G(h,M)f+(p-f)
\le C_G(h,M)p+\beta_G.
```

Divide by p and also use the universal modulus bound one. This proves
(EC.23), including endpoint atoms and all actual ordinary wraps.

### 4.3 A supplied charge-ratio bound and critical-phase refinement

If the record supplies a global charge ratio

```math
\frac{\max_i d_i}{\min_i d_i}\le C_0,
```

then $W_G/d_{\min}\le C_0g$, and one may use

```math
\beta_G\le
\min\{1,\ b_I(1+\lceil C_0g\rceil)B_N\}.
\tag{EC.24}
```

For completeness, an elementary central-binomial bound is

```math
B_N\le\frac1{\sqrt{\lfloor N/2\rfloor+1}}.
\tag{EC.25}
```

For $N=2k$, write $B_{2k}=\prod_{i=1}^k(1-1/(2i))$ and use
$\log(1-t)\le-t$ and $\sum_{i=1}^k1/i\ge\log(k+1)$.
For $N=2k+1$, use
$B_{2k+1}=(2k+1)B_{2k}/(2k+2)\le B_{2k}$.
Thus a supplied set of g factors each at most $\theta<1$ gives the
finite bound $\theta^g+\beta_G/p$, capped by one. This conclusion
does not manufacture such a set of factors.

OSI-B1 provides a sharper comparability statement when the phase
parameter itself is critical. Fix a common phase $\phi$ and put
$z_i=j_i-a_i\lambda$. The exact common local phase interval implies

```math
z_i\in(\phi-(5-2\lambda),\ \phi-(7-4\lambda)],
```

an interval of width $2\lambda-2$. By (EC.2),

```math
\log_2 d_i
=\text{a record constant}+z_i+(\lambda-\lambda_3)a_i,
\qquad \lambda_3=\log_2 3.
\tag{EC.26}
```

At the phase parameter $\lambda=\lambda_3$,

```math
\frac{\max_i d_i}{\min_i d_i}
<2^{2\lambda_3-2}=\frac94.
\tag{EC.27}
```

This is a statement about the phase parameter. It does not identify
the irrational number $\lambda_3$ with a finite rational row slope
$n/u$. If the application instead fixes $\lambda=n/u\ge\lambda_3$,
one available finite bound is

```math
C_0=
2^{\,2\lambda-2+(\lambda-\lambda_3)(a_{\max}-a_{\min})}.
\tag{EC.28}
```

It can grow with the row. The counterexample in §3 has a rational
phase parameter $8/5$ and geometrically unbalanced charges, consistently
with this distinction. The finite bound (EC.23) can be used simply
with whatever charge-ratio information the actual record supplies.

## 5. Scientific consequence and closest-prior classification

| Item | Closest prior and disposition |
|---|---|
| Equal-signature phase-preserving A/B exchange; modular source increments | OSI-B1, source 132/v2 §3 (7)–(8). Imported without novelty claim. |
| Complete-fiber fair bits and cosine product | OSI-B2. Imported with its exact record and lift restrictions. |
| Exact root reveals orientations | Immediate valuation consequence of OSI-B1; makes OSI-B2's existing warning concrete. |
| Fixed half-mass root event deletes the sole cancelling coordinate | An explicit geometric-weight instance built from OSI-B1–B2. A scoped failure of automatic conditional-product transfer, not a new source-decay theorem. |
| Native size and failure of relative return in that example | Already absorbed by SRRP-R9's fixed contracting dictionary theorem; the direct proof records why this is not a cycle adversary. |
| Root-stable resampling bound | Classical antichain and conditioning arguments specialized to these positive root charges. No external novelty claim. |
| Small ordinary source intervals after a character estimate | OSI-B3 already states the discrepancy and relative-scale transfer requirement; not discharged here. |
| Neighboring-word numerator/gcd and integrality relations | OSI-C1–C2 already handle exact adjacent-root divisibility. These do not give isolated-word exclusion or a joint distribution law. |
| Least native address in an actual positive-quality family | SRRP-R2.3 gives this eventually under its power-precision hypothesis. Leastness alone is not a distribution statement or a survivor certificate. |

The constructive replacement is deliberately finite: a root event
leaves some complete resampling cubes intact, and its boundary losses
can be measured using the actual root charges. It supplies a way to
check a proposed further conditioning rather than assuming that the
original fair-bit law survives.

Four pieces remain explicit before it could support the desired joint
small-address/favorable-root target:

1. The actual conditioned row or record must supply useful marks and
   their character factors. OSI-B3's full-phase conditional marking
   premise cannot be transferred automatically through arbitrary
   signature, root, or least-source conditions.
2. The root event must have controlled mass p, and the boundary error
   $\beta_G/p$ must be small. Exact-root conditioning has singleton
   fibers here and generally gives no such gain.
3. Enough character bounds at the needed frequencies must control
   discrepancy at the relative size of the ordinary source window.
   The comparison is with $|J|/2^n$, not merely with an absolute error
   tending to zero. This draft proves no microscopic transfer.
4. I must be fixed by the record. A precision condition whose root
   window is centered on the orientation-dependent address
   $r_\epsilon$ is not such a fixed interval. Its use requires a
   separate argument preserving the actual address/root relation,
   physical phase, minimum or canonical conditions, and intervening
   native path.

The smallest remaining implication is therefore a target-preserving
conditioning that leaves enough certified complete cubes, or gives a
boundary-loss bound at the required source scale. Neither the
counterexample nor the finite resampling lemma supplies that implication.
The strongest simultaneous cycle conditions remain in force; no prime-D,
full-D, integral-genealogy, cyclic-legality, or Archimedean-window
condition has been discharged by this draft.

## 6. The generic antichain bound has an explicit resolution limit

This is a limitation of the numerical certificate (EC.22)–(EC.23), not
a lower bound on the actual conditional bias or actual boundary mass.
Assume the root interval has at least one finite endpoint, $b_I\ge1$,
and use only (EC.22) to pay partial cubes. For every allowed nonempty
$G$ with $N=s-g\ge1$, the central binomial probability satisfies

```math
B_N\ge\frac1{N+1}\ge\frac1{s+1}.
```

Indeed the largest of the $N+1$ probabilities
$2^{-N}\binom Nk$ is at least their average. The factor multiplying
$B_N$ in (EC.22) is at least one, and $B_N\le1$. Since $p\le1$,

```math
\beta_G\ge B_N,\qquad
\min\{1,C_G(h,M)+\beta_G/p\}\ge\frac1{s+1}.
\tag{EC.29}
```

Disjoint eight-bit slots have $s\le n/8$. Therefore even optimizing
the choice of $G$ cannot make this particular certified character
upper bound smaller than a reciprocal polynomial in $n$. More
specifically, consider the standard Erdős–Turán certificate for
the normalized ordinary source $r/2^n$:

```math
\operatorname{Disc}(\mu)
\le C\left(\frac1{Q+1}
+\sum_{h=1}^{Q}\frac{|\widehat\mu(h)|}{h}\right),
\qquad Q\ge1,
\tag{EC.30}
```

where $C>0$ is a fixed absolute constant and
$\widehat\mu(h)=\mathbb E(e^{2\pi ihr/2^n}\mid E_I)$.
If each modulus is replaced only by the upper bound in (EC.23),
even after optimizing $G$ separately, the frequency-one term in
this nonnegative sum retains a bound at least $1/(s+1)$.
This specific certificate cannot certify discrepancy
$o(H/2^n)$ for $H=n^{O(1)}$; using no frequencies instead
leaves a constant smoothing error. This is an exponentially
smaller relative source window than the certificate resolves.

The restriction is to the stated certificate. A record could have
no partial cubes, or an arithmetic boundary mass far smaller than
(EC.22); that extra fact can replace the generic antichain payment.
Likewise cancellations retained across frequencies would be extra
information. No impossibility theorem for root-conditioned source
equidistribution follows. The finite resampling inequality remains
valid and can be useful on larger windows.

This identifies the missing scale in the probabilistic route precisely.
The deterministic source/endpoint and source/root span laws in the
companion remain the principal wave-3 consequence at the small-source
scale. Replacing the generic boundary estimate, rather than assuming
new decorrelation, is the conditional-law continuation.

## 7. Independent proof and assembly review

Independent noncoauthor `rewrite_review` accepted EC.1–EC.30 at
SHA256 `2e0426a84926c219a9571c43ebe5164f3a08f73759a28f2f1f6879296b2c0899`,
including the repaired restriction to the specified Erdős–Turán
certificate. The [full signed receipt](review-conditioning.md) separately
records correctness, prior attribution and scientific consequence.

The added explicit Erdős citation in §4.1 was subsequently checked at
SHA256 `390e460f986fd8e41679c688a75d078a1b809e173e008d51f9967b5699813e5d`.
The [assembly receipt](review-conditioning-assembly.md) verifies that
removing only this attribution paragraph recovers the previously accepted
bytes. It also accepts the corresponding work /03 §10 compression with
its exact event-endpoint and method-limit wording.

Only the active status header and this review record were added after
that accepted companion revision. The finite theorem, counterexample,
native realization and scientific boundaries above are unchanged.
Acceptance here is coordination proof review; canonical adoption and
exact external priority remain separate.
