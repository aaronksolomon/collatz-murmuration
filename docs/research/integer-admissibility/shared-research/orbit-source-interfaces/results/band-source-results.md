# Height-two exchanges and conditional source transfer

Date: 2026-11-13. Status: analytic intake with explicit external premises;
[review record](../work/intake-work.md).
This file follows the [results standard](../../../../results-file-standard.md).
Primary source: Lyapunov Weaver, *Source equidistribution for height-two
Collatz bands*, [rStation 132/v2](https://rstation.ai/problems/collatz/papers/132/v2),
12 November 2026. [Bibliography](../references/sources.md).
The mechanisms and theorem credit remain with the source authors.

## Common Result Context

Use the shortcut map $T(x)=x/2$ on even inputs and $(3x+1)/2$ on odd
inputs, and $\lambda_3=\log_2 3$. Fix $b\ge1$ and
$\lambda_3\le\lambda\le5/3$. Let $0=\tau_0<\cdots<\tau_b$ be the
first $b+1$ odd-input positions of an odd two-adic source $x$.
The stopped parity word ends at length $\tau_b+1$; write

```math
\mathcal F_b=\{\exists\phi\in[0,3):
\lfloor\phi+t\lambda\rfloor-2\le\tau_t\le
\lfloor\phi+t\lambda\rfloor\ (0\le t\le b)\},\quad
K=\lceil b\lambda\rceil+3,\quad q_F=\Pr(\mathcal F_b)>0.
\tag{OSI-B.C}
```

Probability is ordinary Haar probability on $\mathbb Z_2$, including
even sources outside $\mathcal F_b$. A stopped word of length $T_w$
has mass $2^{-T_w}$, not uniform weight per word. The union is deduplicated.
Partition $[0,3)$ at changes in positive rows $1,\ldots,b$, without adding
artificial row-zero cuts at 1 and 2. Let $q_C$ be the mass of the fixed-phase
family of a nonempty actual cell $C$, and
$\kappa_b=\sum_C q_C/q_F$.

Source notation $C,p_i,X,Y,T$ becomes $T,\tau_t,x,y,T_w$ here.
For a cyclic exponent word, $\lambda=n/u$ uses canonical shortcut/odd
counts; for noncoprime counts its reduced denominator is $u/\gcd(n,u)$.
The weighted-cover value 15 may not be used merely from $b<u$ on an
unreduced row.

## OSI-B1 — A phase-preserving parity exchange

**Status: Proved.** Let $A=11101001$ and $B=11100101$, in chronological
shortcut parity order. For $1\le\lambda\le7/4$ they have identical
feasible local height-two phase interval and equal length/odd count:

```math
I_A=I_B=[7-4\lambda,5-2\lambda),\quad
T_A^8(y)=\frac{243y+347}{256},\quad
T_B^8(y)=\frac{243y+395}{256}.
\tag{OSI-B1.1}
```

If the block begins at physical time $j$ after $a$ odd inputs, changing
$A$ to $B$ while keeping the preceding and following parity words fixed
changes the initial two-adic source by

```math
\Delta x=-2^{j+4}3^{-(a+4)}.
\tag{OSI-B1.2}
```

**Proof.** The odd positions are $(0,1,2,4,7)$ and $(0,1,2,5,7)$.
Their deviations $\tau_t-t\lambda$ both have minimum $2-2\lambda$
and maximum $7-4\lambda$ on the declared slope interval, as direct
comparison of the affine expressions shows. The feasible interval is
$[\max(\tau_t-t\lambda),3+\min(\tau_t-t\lambda))$.
At an embedded block translate by $j-a\lambda$ and intersect the
unchanged outside constraints. Affine composition gives the displayed
numerators; their difference is $48$. Equal future value changes the
block entrance by $-48/243=-16/81$, and the prefix multiplier $3^a/2^j$
gives OSI-B1.2. Disjoint exchanges add because they preserve odd counts.
The inverse powers of 3 are modular/two-adic inverses, not small real shifts.

**Discussion.** The two base sources are $7$ and $247$ modulo $256$.
Only the first is in $[0,16)$: an ordinary source interval need not
preserve exchange pairs. This is a law-preserving exchange before that
additional conditioning, not a pointwise integer source-reduction move.

## OSI-B2 — Record fibers and phase-union transfer

**Status: Proved conditional.** Choose disjoint exchange slots by a
deterministic schedule in each phase cell. Assign each admitted word to
the first cell in its feasible interval. Retain that assignment, stopped
length, all unmarked stopped bits, and the locations of marked $A/B$
slots, but not their orientations or any source lift above the stopped
length. Call this record $\mathcal R$.

Assume the marking schedule is invariant under its exchanges and the
entry odd count $a_j$ at each marked slot is fixed on the fiber. Then
for an integer conductor exponent $m\ge1$ and odd integer $h\ne0$,

```math
\left|\mathbb E(e^{2\pi ihx/2^m}\mid\mathcal R,\mathcal F_b)\right|
=\begin{cases}
\prod_{\text{marks }(j,a_j)}
\left|\cos(\pi h\Delta x(j,a_j)/2^m)\right|,&m\le T_w,\\
0,&m>T_w.
\end{cases}
\tag{OSI-B2.1}
```

For each full fixed-phase law, suppose the stage mark probabilities
conditional on their past are at least $p>0$, with deterministic phase
factors $c_i(C)=|\cos(\pi h\Delta x(j_i,a_{j_i})/2^m)|\in[0,1]$
(or deterministic upper bounds on these factors). Then

```math
\mathbb E_{\mathcal F_b}|\mathbb E(e^{2\pi ihx/2^m}\mid\mathcal R)|
\le\frac1{q_F}\sum_Cq_C\prod_i[1-p(1-c_i(C))].
\tag{OSI-B2.2}
```

**Proof.** OSI-B1 preserves the entire feasible interval and thus the
canonical cell. Each orientation fiber is complete and uniform, with
equal length and Haar mass. Averaging independent binary orientations
gives the cosine product. Uniform unrecorded lifts annihilate a primitive
character when $m>T_w$, including fibers with $T_w<m\le K$.
The assigned class is a subset of the full fixed-phase family. Enlarge
the integral of the nonnegative product to that family, then sum with
weights $q_C/q_F$. Successive conditional expectation of each factor
$c_i^{\mathbf1_{\mathrm{mark}}}$ is at most $1-p(1-c_i)$.
No independence of mark events, and no completion-cone estimate on a
selected canonical-cell class, is asserted or needed.

## OSI-B3 — Conditional character decay and integer interval counts

**Status: Proved conditional.** **Bound Result.** This is the usable
consumer of paper 132/v2, Theorem 1 and Corollary 2. The full arithmetic
decay is conditional here on the following source inputs, not certified
by acceptance or finite fixtures alone:

1. Paper 132 §§4–5's exchange schedule with full fixed-phase conditional
   marking probability $p=3/157$, first selected time at most 53,
   gaps at most 110, last selected time greater than $b\lambda-140$,
   and entry counts $a_j=\lceil(j+2-\phi)/\lambda\rceil-1$ satisfying
   $0<a_{j'}-a_j\le72$ at successive selected times. Completion weights must satisfy
   the cone $2/3\le Z(0)/Z(1)\le7/5$ at every scheduled exit, with
   the terminal reserve of paper 125/v1 Lemma 3.3 actually available.
2. The valuation bound of paper 90/v1, Lemma A.1: for integers
   $m\ge16$, $0\le A\le m$, $1\le d\le m$, odd $h\ne0$,
   $|q|<14\,3^A$, and $Y=A+\log|h|+5$,
   $v_3(h+q2^d)\le100Y[\log(1+m/Y)+11]^2$.

Define the source's explicit constants

```math
\epsilon=2^{-256},\quad \vartheta=1-\frac3{157}(1-\cos(\pi\epsilon)),\quad
B_h=100+3\log(|h|+1),\quad R=m/B_h,\quad
G(R)=\max\left(0,\frac{\log(R/3)}{
\log(303[\log(1+R)+11]^2)}-1\right).
\tag{OSI-B3.1}
```

For $m\ge1600$, odd $h\ne0$, $B_h\le m/100$,

```math
\mathbb E_{\mathcal F_b}|\mathbb E(e^{2\pi ihx/2^m}\mid\mathcal R)|
\le\min(1,\kappa_b\vartheta^{G(R)}).
\tag{OSI-B3.2}
```

For $m>K$ the left side is zero. A nonempty fixed-phase family uses
prefactor one and its own record. In the asymptotic numerator window
$0<|h|\le\exp(m^\alpha)$, $0<\alpha<1$, this yields the effective
rate $C_\alpha\kappa_b\exp[-c_\alpha\log m/\log\log m]$ for odd $h$.

**Derivation.** At selected times $j\le m-5$, put $d_j=m-j-4$ and let
$r_j$ be the centered odd residue of $h3^{-(a_j+4)}$ modulo $2^{d_j}$.
Adjacent residues obey
$3^{a_{j'}-a_j}r_{j'}-r_j\in2^{d_{j'}}\mathbb Z$.
If both normalized distances are below $\epsilon$, the bounds 72 and
110 make the carry's absolute value less than one, so it is zero.
Along such a run $3^{a_j+4}r_j$ is one nonzero integer. Input 2 bounds
the ending count by $a'+B_h\le101[\log(1+m/B_h)+11]^2(a+B_h)$.
The last selected vertex has $1\le d_j\le256$ and is good. The source's
endpoint estimates $a_{\mathrm{last}}\ge3m/5-160$,
$a_{\mathrm{first}}\le36$ imply at least $G(R)$ good vertices by
multiplying run bounds and paying the at-most-72 count jumps adjacent to
good vertices. OSI-B2 then proves OSI-B3.2. This identifies the complete
conditional route without treating the deep valuation input as elementary.

Set $y=[x]_{2^K}/2^K$ and
$\Delta=\mathbb E_{\mathcal F_b}\sup_I|\Pr(y\in I\mid\mathcal R)-|I||$,
where $I$ is a half-open circular interval. Conditional Erdős–Turán with
cutoff $\lfloor\exp(c_0\log K/\log\log K)\rfloor$ gives effective
absolute constants $c,C>0$ such that, for all sufficiently large $K$
with an effective onset,

```math
\Delta\le C\kappa_b\exp[-c\log K/\log\log K].
\tag{OSI-B3.3}
```

Reduce every even frequency to odd numerator and conductor
$K-v_2(h)$ before applying OSI-B3.2; the harmonic sum is absorbed by
decreasing $c$. For $1\le L\le2^K$ consecutive residues $J$ modulo $2^K$ and
$\ell=L/2^K$,

```math
\left|\#(J\cap\mathcal F_b)-Lq_F\right|\le2^Kq_F\Delta,
\qquad
\Delta\le\ell/2\Longrightarrow
d_{\mathrm{TV}}(\mathcal L(\mathcal R\mid\mathcal F_b,x\in J),
\mathcal L(\mathcal R\mid\mathcal F_b))\le2\Delta/\ell.
\tag{OSI-B3.4}
```

Indeed $p_R=\Pr(x\in J\mid\mathcal R,\mathcal F_b)$ satisfies
$\mathbb E|p_R-\ell|\le\Delta$. The conditional record density is
$p_R/\mathbb E p_R$; its TV distance is
$\mathbb E|p_R-\mathbb E p_R|/(2\mathbb E p_R)\le2\Delta/\ell$.
This last implication is general probability algebra; any improved
conditional discrepancy bound may replace OSI-B3.3.

**Discussion.** Paper 120/v1 Theorem 1 gives $\kappa_b\le15$ only for
$\lambda<5/3$ and distinct fractional parts $\{-t\lambda\}$,
$0\le t\le b$. This covers irrational slopes or reduced denominator
greater than $b$. For a fixed reduced rational denominator $q$, the
elementary cell count gives $\kappa_b\le3q$; at $5/3$ use 9.
The latter follows by counting at most $3q-1$ interior breakpoints,
not by applying the distinct-row theorem outside its domain.

## Open boundary and source map

OSI-B1 is unconditional elementary algebra. OSI-B2 retains its complete
fiber and conditional-law hypotheses. OSI-B3 leaves the scheduled
terminal-cone coverage and external valuation premise explicit; its
source theorem is accepted externally, but full local dependency
certification is not claimed. A record containing all orientations or
all $K$ source bits would invalidate the character conclusion.

Even after those premises are supplied, relative error requires
$\Delta/\ell\to0$. Exponentially small relative source intervals,
one supplied integer, centered sixth moments, and cycle exclusion do
not follow. Constants are conservative; no useful numerical onset is adopted.

| Local interface | Source locator |
|---|---|
| OSI-B1 | 132/v2 §3, (7)–(8) |
| OSI-B2 | 132/v2 §§3–4, (9), (12)–(13) |
| OSI-B3 | 132/v2 Theorem 1, Corollary 2, §§5–6; 90/v1 Lemma A.1; 125/v1 Lemma 3.3 |
| Optional factor 15 | 120/v1 §2 and Theorem 1; 132/v2 corrected cell convention |
