# IA Positive-Cycle $10^{20}$ Bound — Theory Proof Target

Date: 2026-08-11

This packet requires **IA State Packet 12**. The packet is the
canonical background and notation source.  The task-specific quantitative
imports needed below are restated here. Every displayed result marked proved is
available only at its stated hypotheses.

Do not perform large scale computation or numerical search (small scale computations fine). You may recommend a precise time-tractable computation together with the exact claim it would test or falsify.

## Target

Prove, or make the strongest rigorous progress toward proving,

```math
\boxed{
\text{every nontrivial positive integer Collatz cycle has }
u>10^{20},}
\tag{T20}
```

where $u$ is the odd-step count in the least parity period.  The desired
output may instead be a decisive intermediate theorem, a repair of the
reduction below, or a counterexample to a proposed sufficient interface.

This is a quantitative bound. The following is presented only as possible direction. Any strongest/simplest route may be pursued.

## 1. Exact Numerical Reduction

For a hypothetical nontrivial positive cycle, let

```math
\varepsilon_{n,u}:=n-u\log_2 3,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u}.
```

Every odd cycle state $x_t$ exceeds the verified basin threshold $2^{71}$,
and the standard cycle-product identity gives

```math
\Lambda_{n,u}
=\prod_{t=0}^{u-1}\left(1+\frac1{3x_t}\right),
```

```math
\varepsilon_{n,u}
<u\log_2\!\left(1+\frac1{3\cdot2^{71}}\right).
\tag{T20.1}
```

Put

```math
\varepsilon_{20}
:=10^{20}\log_2\!\left(1+\frac1{3\cdot2^{71}}\right)
=0.0203668372078890\ldots,
```

```math
q_{20}:=2^{\varepsilon_{20}}-1
=0.0142173342549279\ldots.
\tag{T20.2}
```

It is therefore sufficient to prove

```math
\boxed{
\text{no primitive cycle-facing positive full-zero legal object exists with }
0<\varepsilon_{n,u}\le\varepsilon_{20}.}
\tag{T20.3}
```

Strict versus non-strict endpoints may be normalized in the proof, but every
use of (T20.1) must retain its strict inequality.

## 2. Proved Loss Ladder And Descent Interface

For both the coprime legal ideal and the faithful noncoprime sheet ideal, the
decoded full-zero rungs have exact normalized mass

```math
S_{+}(I_j)=G+jD,
\qquad
0<G<D,
\qquad
j=\operatorname{lev}_{4D}(L)\ge0.
\tag{T20.4}
```

Use the sheet-typed normalized mass in the noncoprime branch.  Each rung
contains at most one rooted parity word.  For a proper legal child
$J\subsetneq I_j$,

```math
J\text{ is full zero}
\iff
S_{+}(I_j\setminus J)=rD
\quad\text{for some }1\le r\le j,
\tag{T20.5}
```

and then $J$ lies on rung $j-r$.

A nonzero full-zero ideal is an **order-Apéry atom** when it has no proper
nonzero full-zero legal subideal, equivalently no nonempty proper upper filter
of mass $rD$.  Every nonzero full-zero ideal contains such an atom.

For a nonempty legal ideal $I$,

```math
\max_{\substack{F\subsetneq I\\F\text{ upper}}}S_{+}(F)
=S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I).
\tag{T20.6}
```

Call $I$ **no-wrap** when the right side is below $D$, and **exposed**
otherwise.  Every cycle-facing decoded no-wrap profile lies on rung $0$ or
$1$, on every positive gcd branch.

For an exposed $I$, choose an inclusion-minimal proper upper filter $F$ with
$S_{+}(F)\ge D$ and let $r$ be its corner count.  When $r\ge2$,

```math
S_{+}(F)=D+e,
\qquad
0<e<\frac{D}{r-1}.
\tag{T20.7}
```

This is a size statement, not divisibility: exposure alone does not imply
$D\mid S_{+}(F)$.

## 3. Proved Elimination Of The Low-Rung Band Under (T20.3)

### 3.1 Coprime rows

Every hypothetical coprime positive-cycle profile has

```math
\sigma(L)\ge1867,
\qquad
b_{\min}(I)\ge934.
\tag{T20.8}
```

Every coprime ground-rung full-zero profile satisfies at least

```math
\varepsilon_{n,u}>\log_2(49/48)
=0.0297473433\ldots>\varepsilon_{20}.
\tag{T20.9}
```

The strengthened cycle-facing ground estimate is

```math
\varepsilon_{n,u}>\log_2(1915/48).
\tag{T20.10}
```

More generally, every coprime full-zero rung $j$ obeys

```math
2^{\varepsilon_{n,u}}-1
>
\frac{b_{\min}(I)2^{-z/u}}{24(j+1)}.
\tag{T20.11}
```

Since $0<z/u<1$, (T20.8), (T20.11), and
$2^{\varepsilon_{n,u}}-1\le q_{20}$ give

```math
j+1>
\frac{934}{48q_{20}}
=1368.6344\ldots,
\qquad
j\ge1368.
\tag{T20.12}
```

Please audit this direct combined consequence as part of the task.  Together
with the proved no-wrap restriction $j\in\{0,1\}$, it places every coprime
candidate in (T20.3) on the exposed branch.

### 3.2 Noncoprime rows

Let $d=\gcd(n,u)>1$.  Every least-period full-sheet-zero rung $j$ satisfies

```math
(j+1)(2^{\varepsilon_{n,u}}-1)>\frac{55}{384}.
\tag{T20.13}
```

For $d=2$, $55/384$ improves to $3/16$.  Under (T20.3), (T20.13) gives

```math
j+1>\frac{55}{384q_{20}}
=10.0742\ldots,
\qquad
j\ge10,
\tag{T20.14}
```

and $j\ge13$ when $d=2$.  Equivalently, the proved near-critical exposure
criterion

```math
2^{\varepsilon_{n,u}}-1\le\frac{55}{768}
\Longrightarrow
I_j\text{ is exposed}
\tag{T20.15}
```

applies because $q_{20}<55/768$.

Thus every noncoprime candidate in (T20.3) is also exposed.  Reduction modulo
$D_{\mathrm{red}}$ is not a faithful substitute for this full-sheet
statement.  If a reduced target already decodes, its full lift is the
repeated reduced word; hence a least-period noncoprime survivor must be a
genuinely new cofactor decoding.

## 4. Compact Remaining Sufficient Target

The preceding results reduce (T20.3) to exposed profiles.  A sufficient
theorem is the following quantitative carry-completion statement.

```math
\boxed{
\begin{aligned}
&0<\varepsilon_{n,u}\le\varepsilon_{20},\\
&I_j\text{ decoded, cycle-facing, exposed, and full zero}\\
&\quad\Longrightarrow
\begin{cases}
I_j\text{ is directly excluded},\\
\text{or its decoded word is a proper power and reduces},\\
\text{or there is a nonempty proper legal upper filter }F\subsetneq I_j\\
\qquad\text{with }S_{+}(F)=rD,\quad1\le r\le j.
\end{cases}
\end{aligned}}
\tag{QC20}
```

In the noncoprime branch, (QC20) must use the faithful full-sheet type and
full-$D$ neutrality.  Scalar reduced-row zero is insufficient.

Equivalently, one may prove that no exposed primitive full-zero order-Apéry
atom exists in the band $0<\varepsilon_{n,u}\le\varepsilon_{20}$.

If (QC20) holds, choose a hypothetical cycle minimizing

```math
(\text{least parity period},\ \text{decoded rung}).
```

The low-rung/no-wrap branch is absent by Section 3.  On the exposed branch,
(QC20) either excludes the parent, reduces a proper power to a shorter
nontrivial cycle, or produces by (T20.5) a full-zero child of lower rung.
Each alternative contradicts minimality and proves (T20).

Carry completion is only a sufficient interface.  A direct proof of
(T20.3), a norm separator, a global legal-language identity, or another exact
route is equally acceptable.

## 5. Agnostic Proof Pathways

The following are possible interfaces, not a ranking or prescribed program.

### A. Quantitative order completion

Exploit the high-rung floors (T20.12)--(T20.14), the exact first-crossing
defect $e$ in (T20.7), bottom-weight order, and the full-zero parent remainder
to force a later upper filter of mass $mD$.  A proof must explain why the
legal path cannot skip every target multiple.  Generic positivity and
exposure do not suffice.

### B. Direct high-rung arithmetic exclusion

Use mixed-radix first/last contact, endpoint valuations, resultants, a
product-formula quantity, or another arithmetic separator to exclude the
exposed decoder without constructing a child.  A norm route should ideally
produce an integer $N(I)$ with

```math
\text{full zero}\Longrightarrow D\mid N(I),
\qquad
\text{near-critical legality}\Longrightarrow0<|N(I)|<D.
```

The strict size and nonvanishing clauses are essential.

### C. Full-zero correlation and bottom spectrum

Combine the coprime floors $\sigma(L)\ge1867$ and $b_{\min}(I)\ge934$, or
the noncoprime transverse-loss floor, with the exact row residue $G+jD$.
The required theorem must use the row-specific full-zero correlation; an
arbitrary positive weighted ideal can cross $D$ while skipping all relevant
multiples.

### D. Noncoprime longitudinal--transverse compatibility

Show that a low-$\varepsilon$ genuinely new cofactor decoding is either
sheet-periodic, has a proper full-sheet-neutral subideal, or violates an
exact compatibility between within-sheet closure, seam charge, and
transverse oscillation.  Seam-only neutrality is already excluded; mixed
seam--interior cancellation is the open case.

### E. Global legal-language or flat-core identity

Prove target nonattainment on the restricted near-critical legal language by
an exact determinant, reciprocity, involution, factorization, or
representation identity.  It must control the zero coefficient or evaluation
kernel itself, rather than restate character orthogonality.

### F. Actual-orbit or cross-row invariant

Find a nonlinear observable of the ordered positive orbit, or an exact
relation between rows, not determined by the fixed-row cyclic obstruction.
Use its evolution to contradict periodicity specifically in the band
$\varepsilon_{n,u}\le\varepsilon_{20}$.

### G. Adversarial assessment

Try to construct a legal exposed order-Apéry atom satisfying all current
near-critical necessary conditions while skipping every neutral proper
filter.  A valid symbolic countermodel would refute (QC20) as stated and
identify the missing hypothesis.  An unrestricted weighted-poset example or
an object failing full zero does not refute (QC20).

## 6. Known Guards

Do not infer the target solely from any of the following:

1. another transfer-compatible additive fixed-row congruence: every such
   invariant factors through the same cyclic cokernel class;
2. deeper local binary or ternary lifting, proper windows, or reconstructed
   tower data: these are locally compatible or derived from the same endpoint;
3. exposure or a first-crossing bound without exact divisibility by $D$;
4. ordinary uniform mixing, aggregate Fourier decay, or absolute summation
   over the complete canonical-cube cover;
5. one event per height charged against the ordinary unit boundary; or
6. reduced-row vanishing in the noncoprime branch.

These guards close only the stated mechanisms.  They do not rule out a new
global identity, norm estimate, nonlinear fixed-row theorem, actual-orbit
invariant, legal order-completion theorem, or full-sheet compatibility law.
