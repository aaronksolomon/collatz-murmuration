# CTF Rooted Cell-Edit Block Decoder Proof Audit

Date: 2026-07-28

Status: complete formal audit; the exact block decoder is proved under the
imported fixed-clock and accepted-cell-edit hypotheses, while empirical block
reuse, compression, and cross-row grammar stability remain open

## Purpose and boundary

This audit derives an exact hierarchical decoder for the physical-root image
of one accepted normalized unit cell edit. Starting only from the source
canonical rooted gap word, its stored inverse phase, the fixed mechanical row,
and the edit phase and sign, it reconstructs:

1. the normalized target gap word;
2. the target centered-walk root shift;
3. the target canonical rooted gap word and inverse phase;
4. the target rooted levels and complete top indicator; and
5. the bounded associative block summaries used by that reconstruction.

The derivation proves a constant-dimensional composition interface and exact
time, memory, and causal-dependence bounds. It does not prove that summaries
are empirically reused, that their encoding compresses the transition
population, that the decoder is a flat return motif, or that its block law is
stable across rows. Those are separate Entry 11 grammar gates.

The decoder is a source-to-target construction, not a target verifier. Target
levels, target source parity, target response, target identifiers, and target
return fields are forbidden inputs to the structural stages below.

## Imported hypotheses and conventions

Fix a coprime row

```math
n=u+z,
\qquad
\gcd(u,z)=1,
```

with lower-mechanical reference clock

```math
a_t^{\mathrm{ref}}
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
t\in\mathbb Z/u\mathbb Z.
```

The downstream first-return application additionally lies on the
positive-denominator branch

```math
D:=2^n-3^u>0,
```

but the rooted block decoder itself uses only the coprime mechanical-clock
hypotheses.

For a cyclic vector $x$, use the CTF-R8 convention

```math
(\mathcal R_sx)_t:=x_{t+s}.
\tag{B.1}
```

This audit imports CTF-R8a:

1. for a normalized legal fixed-clock profile $L$, its gap word is

   ```math
   \gamma_t
   :=
   a_t^{\mathrm{ref}}+L_t-L_{t+1};
   ```

2. its centered walk has a unique maximizer $s_*$ on
   $0\le s_*<u$;
3. its canonical rooted gap word is
   $\boldsymbol\gamma^{\mathrm{root}}
   =\mathcal R_{s_*}\boldsymbol\gamma$;
4. its stored inverse phase is $p=-s_*\pmod u$; and
5. a rooted gap word and inverse phase reconstruct the normalized
   presentation exactly.

Fix one source canonical rooted gap word

```math
\bar{\boldsymbol\gamma}
:=
\boldsymbol\gamma^{\mathrm{root}}
```

and its stored inverse phase $p_0$. By CTF-R8a and (B.1), the source
normalized gap presentation is

```math
\boxed{
\boldsymbol\gamma
=
\mathcal R_{p_0}\bar{\boldsymbol\gamma},
\qquad
\gamma_t=\bar\gamma_{t+p_0}.}
\tag{B.2}
```

Now fix a directed accepted normalized cell edge

```math
L'
=
L+\sigma\mathbf1_{\{j\}},
\qquad
\sigma\in\{-1,+1\},
\qquad
j\in\mathbb Z/u\mathbb Z.
\tag{B.3}
```

“Accepted” means that both $L$ and $L'$ are normalized legal fixed-clock
profiles. In particular, this audit does not use the formulas below to
silently turn a rejected edit into a legal target.

All cyclic indices in indicator formulas are modulo $u$. Prefix indices
$0,\ldots,u$ use the displayed linear cut and are not reduced modulo $u$.

## Audit Claim 1: the edit is a two-point gap update

Let $\boldsymbol\gamma'$ be the gap word of $L'$. Substitution of (B.3) into
the gap definition gives

```math
\begin{aligned}
\gamma'_t
&=
a_t^{\mathrm{ref}}
+L_t+\sigma\mathbf1_{\{t=j\}}
-L_{t+1}-\sigma\mathbf1_{\{t+1=j\}}\\
&=
\gamma_t
+\sigma
\left(
\mathbf1_{\{t=j\}}
-
\mathbf1_{\{t=j-1\}}
\right).
\end{aligned}
```

Therefore

```math
\boxed{
\gamma'_t
=
\gamma_t
+\sigma
\left(
\mathbf1_{\{t=j\}}
-
\mathbf1_{\{t=j-1\}}
\right).}
\tag{B.4}
```

The two changes cancel, so

```math
\sum_t\gamma'_t
=
\sum_t\gamma_t
=z.
\tag{B.5}
```

The accepted-edge hypothesis supplies $\gamma'_t\ge0$. Conversely, the gap
word alone reconstructs a unique normalized fixed-clock profile. Put

```math
d_t^{\mathrm{norm}}
:=
a_t^{\mathrm{ref}}-\gamma'_t,
\qquad
P_0^{\mathrm{norm}}:=0,
\qquad
P_k^{\mathrm{norm}}
:=
\sum_{t=0}^{k-1}d_t^{\mathrm{norm}}.
```

Then

```math
\boxed{
L'_k
=
P_k^{\mathrm{norm}}
-
\min_{0\le r<u}P_r^{\mathrm{norm}}.}
\tag{B.6}
```

Indeed, the gap recurrence gives
$P_k^{\mathrm{norm}}=L'_k-L'_0$. Minimum-zero normalization proves
(B.6). Thus (B.4) contains the complete normalized target geometry, although
using (B.6) as a generic endpoint analyzer remains a baseline operation
rather than motif evidence.

In source-root coordinates, (B.2) places the two modified leaves at

```math
\boxed{
j+p_0
\quad\text{and}\quad
j-1+p_0
\pmod u.}
\tag{B.7}
```

Their changes are respectively $+\sigma$ and $-\sigma$. This fixes the
orientation required by a source-rooted segment-tree implementation.

## Audit Claim 2: the centered walk changes at one projective vertex

For the source and target normalized gap words, define

```math
C_k
:=
u\sum_{t=0}^{k-1}\gamma_t-kz,
\qquad
C'_k
:=
u\sum_{t=0}^{k-1}\gamma'_t-kz,
\qquad
0\le k\le u.
\tag{B.8}
```

Because both gap words have weight $z$,

```math
C_0=C_u=C'_0=C'_u=0.
\tag{B.9}
```

Suppose first that $1\le j<u$. A prefix contains the negative update at
$j-1$ but not the positive update at $j$ exactly when its endpoint is
$k=j$. Hence

```math
\boxed{
C'_k
=
C_k-u\sigma\mathbf1_{\{k=j\}},
\qquad
0\le k<u,
\qquad
1\le j<u.}
\tag{B.10}
```

For the wrap case $j=0$, (B.4) adds $\sigma$ at gap index $0$ and subtracts
$\sigma$ at gap index $u-1$. Therefore

```math
\boxed{
C'_0=0,
\qquad
C'_k=C_k+u\sigma
\quad(1\le k<u).}
\tag{B.11}
```

Subtracting the same constant $u\sigma$ from every value in (B.11) does not
change its maximizer. In that additive gauge, only the cyclic vertex $0$ has
changed, from $C_0=0$ to $-u\sigma$. Thus every unit cell edit is a one-vertex
update of the projective centered walk, including the wrap case.

The target root is the unique maximizer

```math
\boxed{
s'
:=
\operatorname*{arg\,max}_{0\le k<u}C'_k.}
\tag{B.12}
```

For completeness, if $0\le i<j<u$ and $C'_i=C'_j$, then

```math
u\sum_{t=i}^{j-1}\gamma'_t
=(j-i)z.
```

Coprimality forces $u\mid j-i$, contradicting $0<j-i<u$. Thus the values
$C'_0,\ldots,C'_{u-1}$ are pairwise distinct. If an implementation includes
the endpoint $k=u$, the only forced duplicate is $C'_u=C'_0$; choosing the
earliest maximizing prefix returns $0$, not the duplicate endpoint $u$.

## Audit Claim 3: one associative prefix-extrema monoid is sufficient

For any finite integer word

```math
w=(q_0,\ldots,q_{\ell-1}),
```

define prefixes

```math
P_0(w):=0,
\qquad
P_k(w):=\sum_{t=0}^{k-1}q_t
\quad(1\le k\le\ell).
```

Its prefix-extrema summary is

```math
\mathcal E(w)
:=
\left(
\ell,\
\operatorname{Tot}(w),\
\operatorname{Lo}(w),\
\operatorname{Hi}(w),\
\operatorname{ArgHi}(w)
\right),
\tag{B.13}
```

where

```math
\begin{aligned}
\operatorname{Tot}(w)
&:=P_\ell(w),\\
\operatorname{Lo}(w)
&:=\min_{0\le k\le\ell}P_k(w),\\
\operatorname{Hi}(w)
&:=\max_{0\le k\le\ell}P_k(w),\\
\operatorname{ArgHi}(w)
&:=
\min\left\{
k:P_k(w)=\operatorname{Hi}(w)
\right\}.
\end{aligned}
\tag{B.14}
```

For summaries

```math
E_1=(\ell_1,T_1,m_1,M_1,r_1),
\qquad
E_2=(\ell_2,T_2,m_2,M_2,r_2),
```

define

```math
E_1\otimes E_2
:=
\left(
\ell_1+\ell_2,\
T_1+T_2,\
\min\{m_1,T_1+m_2\},\
\max\{M_1,T_1+M_2\},\
r
\right),
\tag{B.15}
```

with

```math
r
:=
\begin{cases}
r_1,&M_1\ge T_1+M_2,\\
\ell_1+r_2,&M_1<T_1+M_2.
\end{cases}
\tag{B.16}
```

Then

```math
\boxed{
\mathcal E(w_1w_2)
=
\mathcal E(w_1)\otimes\mathcal E(w_2).}
\tag{B.17}
```

To prove (B.17), prefixes of $w_1w_2$ are either prefixes of $w_1$ or
$T_1$ plus prefixes of $w_2$. This gives the total, minimum, and maximum
formulas in (B.15). If the two candidate maxima tie, the left occurrence is
earlier. When $r_1=\ell_1$ and $r_2=0$, both descriptions name the same
concatenation boundary, so the left convention remains exact.

Equation (B.17) also proves associativity: both
$(E_1\otimes E_2)\otimes E_3$ and
$E_1\otimes(E_2\otimes E_3)$ equal
$\mathcal E(w_1w_2w_3)$. The empty-word identity is

```math
(0,0,0,0,0).
\tag{B.18}
```

This is the smallest natural joint prefix-extrema interface needed here,
up to externally supplied block lengths:

1. $\operatorname{Tot}$ translates right-block extrema under composition;
2. $\operatorname{Hi}$ finds the centered root and later the rooted height;
3. $\operatorname{ArgHi}$ locates the centered root;
4. $\operatorname{Lo}$ supplies minimum-zero normalized reconstruction; and
5. $\ell$ transports a right-block offset into concatenated coordinates.

If block lengths are maintained by the tree rather than encoded in the
summary, $\ell$ may be external. If normalized-level reconstruction is
excluded, $\operatorname{Lo}$ may be dropped. No absolute minimality among
all possible encodings is claimed without a separate lower-bound theorem.

## Audit Claim 4: the monoid reconstructs the target root with exact phase

Apply $\mathcal E$ to the centered-increment word

```math
x'_t:=u\gamma'_t-z.
\tag{B.19}
```

Its prefixes are exactly the $C'_k$ in (B.8). Therefore

```math
s'
=
\operatorname{ArgHi}(x'_0,\ldots,x'_{u-1}),
\tag{B.20}
```

with the earliest-endpoint convention already proved in Claim 2.

If a block tree is stored in source-root order, (B.2) means that the
normalized word is the cyclic concatenation

```math
[p_0,u)\,[0,p_0).
\tag{B.21}
```

The update (B.7) changes the corresponding centered-increment leaves by
$+u\sigma$ and $-u\sigma$. Composing the two range summaries in the order
(B.21) returns $s'$ in normalized coordinates, not in source-root
coordinates.

The target rooted gap word is consequently

```math
\boxed{
\bar{\boldsymbol\gamma}'
:=
\mathcal R_{s'}\boldsymbol\gamma'.}
\tag{B.22}
```

Its first gap occupies source-root coordinate

```math
p_0+s'\pmod u.
\tag{B.23}
```

By CTF-R8a, the inverse phase that reconstructs the target normalized
presentation from (B.22) is

```math
\boxed{
p'=-s'\pmod u.}
\tag{B.24}
```

Equations (B.21)--(B.24) distinguish three quantities that must not be
conflated:

1. $p_0$, the source-root-to-source-normalized inverse phase;
2. $s'$, the target-normalized-to-target-root shift; and
3. $p_0+s'$, the target-root start in source-root storage coordinates.

This proves the wrap and orientation rules required by an
occurrence-preserving rooted implementation.

## Audit Claim 5: a second monoid pass reconstructs rooted levels and tops

Write the target rooted gap word as

```math
\beta_t:=\bar\gamma'_t=\gamma'_{t+s'}
```

and define the rooted level increments

```math
d_t^{\mathrm{root}}
:=
a_t^{\mathrm{ref}}-\beta_t.
\tag{B.25}
```

Since the lower-mechanical clock satisfies

```math
\sum_{r=0}^{t-1}a_r^{\mathrm{ref}}
=
\left\lfloor\frac{tz}{u}\right\rfloor,
```

CTF-R8a's rooted profile is

```math
\boxed{
L_t^{\prime,\mathrm{root}}
=
\sum_{r=0}^{t-1}d_r^{\mathrm{root}}
=
\left\lfloor\frac{tz}{u}\right\rfloor
-
\sum_{r=0}^{t-1}\beta_r.}
\tag{B.26}
```

CTF-R8a proves these prefixes are nonnegative. Both the clock and gap word
have weight $z$, so their full sum is zero. Therefore a second application
of $\mathcal E$ gives

```math
\operatorname{Lo}(d^{\mathrm{root}})=0,
\qquad
\operatorname{Tot}(d^{\mathrm{root}})=0,
\qquad
H^{\prime,\mathrm{root}}
=
\operatorname{Hi}(d^{\mathrm{root}}).
\tag{B.27}
```

The complete top indicator is

```math
\boxed{
e_t^{\prime,\mathrm{root}}
=
\mathbf1_{\left\{
\sum_{r=0}^{t-1}d_r^{\mathrm{root}}
=
H^{\prime,\mathrm{root}}
\right\}},
\qquad
0\le t<u.}
\tag{B.28}
```

Unlike the root shift, the rooted top can occur at multiple phases. No
tie-breaking may discard those phases. The bounded summary supplies the
common maximum value, and a second traversal emits every maximizing prefix.
Storing all maximizing offsets inside each block summary would have
unbounded interface size.

There is an equivalent centered-walk form. Extend $C'$ periodically by
$C'_{k+u}:=C'_k$ and put

```math
r_t:=tz-u\left\lfloor\frac{tz}{u}\right\rfloor.
```

From (B.8) and $\beta_r=\gamma'_{s'+r}$,

```math
C'_{s'+t}-C'_{s'}
=
u\sum_{r=0}^{t-1}\beta_r-tz.
```

Combining this with (B.26) gives

```math
\boxed{
uL_t^{\prime,\mathrm{root}}
=
C'_{s'}-C'_{s'+t}-r_t.}
\tag{B.29}
```

Hence

```math
\boxed{
e_t^{\prime,\mathrm{root}}=1
\iff
C'_{s'+t}+r_t
=
\min_{0\le q<u}
\left(C'_{s'+q}+r_q\right).}
\tag{B.30}
```

Equations (B.28) and (B.30) prove explicitly why physical rooted tops are
not obtained by rotating the normalized top indicator. The mechanical-clock
residue $r_t$ and the new global root $s'$ both enter.

If $H^{\prime,\mathrm{root}}=0$, every phase is a level-zero maximum, but
the CTF top-entrance return layer is N/A. The decoder may retain the all-one
level-maximum mask as geometry, while every return, peel, refinement,
closure, and congruence field remains explicitly height-zero N/A.

## Information-flow boundary

The structural decoder proved above has exactly these admissible inputs:

```text
row context:
    (u, z, a_ref)
source context:
    canonical rooted gap word, stored inverse phase
operation parameters:
    edited normalized phase, sign
```

Its structural output is

```text
target normalized gap and levels
target centered root shift
target rooted gap and inverse phase
target rooted levels, height, and complete top indicator
```

The following may not be read while constructing those outputs:

- target levels or target height from an existing endpoint record;
- target source, source parity, or response-derived source;
- target top mask, boundaries, native arcs, or refinement rows;
- target root, normalized, transition, or occurrence identifiers; and
- a lookup table keyed by any target digest or target delta.

This prohibition is mathematically necessary. For a legal dyadic endpoint,
CTF-R6 gives

```math
e'=[v']_2.
```

Thus access to target source parity would make top reconstruction
tautological. Access to target response also leaks the source through the
fixed bridge equation.

An implementation should enforce a stage barrier:

1. compute and hash the structural outputs using only the admitted inputs;
2. freeze the predicted rooted top indicator;
3. only then join separately derived endpoint source and response data to
   the universal CTF-R10 kernels; and
4. compare the fully reconstructed semantic return layer with the stored
   target only for scoring.

After the barrier, the proved target indicator, target source and response
core, fixed bridge operator, and source return history are sufficient for
CTF-R10's peeled source, native arcs, common refinement, weighted
reconstruction, dense and peeled contractions, top correction, and full-lap
holonomies. CTF-R10 does not supply (B.22), (B.26), or (B.28).

Canonical object keys, self-loop status, and an endpoint-pair parallel key
can be derived after both endpoint objects are reconstructed. Numeric
database IDs, occurrence ordinals, and the multiplicity of a parallel class
are enumeration metadata and are not proved outputs of this block decoder.

## Exact complexity and causal dependence

### Streaming decoder

A direct decoder makes one pass to reconstruct the normalized gap and find
$s'$, then one cyclic pass to emit (B.26) and (B.28). It uses

```math
O(u)
\quad\text{time},
\qquad
O(1)
\quad\text{auxiliary arithmetic memory},
\tag{B.31}
```

apart from the required target output. A materialized rooted level vector or
top mask itself costs $O(u)$ storage.

### Shared block tree

A balanced tree of $\mathcal E$ summaries has $O(u)$ build time and storage.
The two leaf updates in (B.7) and recomposition of their ancestor paths use

```math
O(\log u)
\quad\text{time}.
```

A persistent implementation creates $O(\log u)$ new nodes. The two range
summaries in (B.21) and their ordered composition recover $s'$ in
$O(\log u)$ time.

The rooted-level pass remains $O(u)$. The new root shift realigns the target
gap word against the fixed reference clock, so source summaries of
$a_t^{\mathrm{ref}}-\bar\gamma_t$ do not generally remain valid after
rotation. A logarithmic top query for every possible $s'$ would require one
of:

1. summaries parameterized by mechanical-clock phase;
2. a proved finite phase transducer; or
3. a stronger row-substitution law.

The naive phase-parameterized interface has $O(u)$ states and is not a
row-independent bounded interface.

Since an explicit top mask has $u$ bits, any decoder that emits that mask has
an $\Omega(u)$ output-time lower bound. If only sparse top positions are
requested, a summary tree can prune blocks below the global maximum, but
that is a different output contract.

For a legal weight-$z$ gap word, centered prefixes satisfy
$|C_k|\le uz$. The level-prefix summaries are bounded by the same safe
scale. Each integer field therefore requires

```math
O(\log(uz+1))
```

bits, while the number of fields in $\mathcal E$ is constant.

### Causal width

The input edit changes two adjacent gaps and one projective centered vertex,
but the decoder is row-global. Determining whether that vertex is the new
maximum requires comparison with every other block maximum. Once $s'$
changes, the fixed-clock realignment may change the rooted height and return
boundaries across the whole row.

Accordingly, the exact rooted decoder has:

```math
\text{cyclic input-window width}=u,
\qquad
\text{width-to-row ratio}=1.
\tag{B.32}
```

Its causal radius is the full cyclic-row radius. The $O(\log u)$ dynamic
root-query time is a data-structure complexity statement, not evidence of
local causal dependence.

## Disposition

The formal block-decoder package passes:

1. the gap edit is exactly the oriented two-point update (B.4);
2. the centered walk has the exact wrap rules (B.10)--(B.11);
3. the target root is the unique earliest maximum (B.12);
4. $\mathcal E$ is an exact constant-dimensional associative monoid;
5. the source inverse phase and target root shift compose with the exact
   orientation (B.21)--(B.24);
6. the rooted levels and every top phase are reconstructed by
   (B.26)--(B.30); and
7. the information-flow, complexity, and row-global causal boundaries are
   explicit.

This establishes a proved hierarchical recomputation baseline. It satisfies
the structural half of Entry 11's hierarchical-pivot condition: repeated
blocks have a lossless bounded composition interface with a declared
complexity law.

It does **not** yet establish an empirical hierarchical grammar. The
following remain open and must not be inferred from the proof:

1. repeated summary reuse across the rooted transition population;
2. a lossless total encoding smaller than the raw canonical return-history
   baseline after all dictionaries, caches, parameters, and residuals are
   charged;
3. residual-family compression rather than one source tree per occurrence;
4. stability under larger-row prefixes or mechanical-word substitution;
5. a bounded phase-transducer interface that avoids the $O(u)$ second pass;
6. a nontrivial return-history motif beyond the already known unit-edit,
   CTF-R8a, and CTF-R10 kernels; and
7. an absolute minimality theorem for the five-field interface.

Until those gates are passed, the correct label is **proved rooted
prefix-extrema block decoder / hierarchical baseline**, not flat motif,
validated grammar, or canonical mechanism.
