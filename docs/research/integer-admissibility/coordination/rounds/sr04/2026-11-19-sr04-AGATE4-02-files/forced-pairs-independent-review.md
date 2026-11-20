# Independent review — the forced adjacent-odd-pair discriminator

**Verdict: ACCEPT, restricted to the selected Phase A suffix at its specified
first-$M$ cut.** The independent scalar checker reports **66/66 checks PASS**,
with **zero native transitions**, zero binary-word enumeration, and zero source
scan. The new inequality rejects the previously passing floor-only relaxation
under the added, necessary prefix-density bound. The original relaxed pass is
preserved in its own evidence and review.

The reviewer is AGATE4's independent analytical helper. Neither producer
implementation was read or imported. This is an independent review within the
AGATE4 lineage, not another reserved SR04 result or an external-priority claim.

## Evidence and authorized scope

- Separate third preregistration in [run.md](run.md), recorded commit
  `1dc9f09fb2f8d56d15966d71aed9153f0ecdbcd4`.
- Producer evidence: [forced-pairs.json](forced-pairs.json) and
  [forced-pairs-progress.jsonl](forced-pairs-progress.jsonl).
- Independent checker:
  [verify_forced_pairs_independent.py](verify_forced_pairs_independent.py).
- Independent receipt:
  [forced-pairs-independent-verification.json](forced-pairs-independent-verification.json).
- Original three-record review:
  [recovery-independent-review.md](recovery-independent-review.md).

The only fixed record is
\[
 m=159487,\quad L=35,\quad q=32,\quad y=8601188876,
 \qquad j=450,\quad p=274.
\]
The suffix itself was independently replayed in the preceding three-record
check. This follow-through reads its saved exact correction
\[
 C_{\rm tail}=\frac{2^{35}y}{3^{32}m},
\]
cross-checks that formula, and evaluates the new scalar bound. It follows no
additional source or candidate entrance.

## Proof audit

### 1. A fixed partition forces 49 disjoint actual pairs

Partition the 450 prefix positions into the fixed adjacent boxes
$(0,1),(2,3),\ldots,(448,449)$. Let $n_{11}$ and $n_{00}$ be the numbers of
boxes of those types. Counting ones and boxes gives
\[
 274-225=n_{11}-n_{00}.
\]
Consequently $n_{11}\ge49$. These are disjoint pairs of consecutive **source
positions**, so each selected $11$ box consists of two successive actual odd
steps. Choosing exactly 49 such boxes consumes 98 odd factors, leaving
$274-98=176$ individual odd factors.

For general length $j$ and weight $p$, the same fixed-position partition, with
one leftover singleton when $j$ is odd, guarantees at least
$\max(0,p-\lceil j/2\rceil)$ disjoint $11$ boxes. The fixed case uses $j=450$;
no extremizing word or word enumeration is needed.

### 2. Native growth couples the two factors

For an actual consecutive odd pair beginning at $v$, the second source is
$w=(3v+1)/2$. Its contribution to the **same** correction product is exactly
\[
 \left(1+\frac1{3v}\right)
 \left(1+\frac1{3w}\right)
 =
 \frac{3v+1}{3v}\frac{9v+5}{9v+3}
 =1+\frac5{9v}.
\]
If $m$ is the first odd source below $M=2256663$, every earlier odd source,
including each selected pair entrance, is at least $M$. Therefore each pair
contributes at most
\[
 P_2=1+\frac5{9M}.
\]
Each remaining single odd source contributes at most
$A=1+1/(3M)$. Multiplying these disjoint factors gives
\[
 \boxed{C_{\rm pre}\le A^{176}P_2^{49}.}
\]
The bound is strictly smaller than the old $A^{274}$ ceiling because
\[
 A^2-P_2=\frac{M+1}{9M^2}>0.
\]
No assumption that all sources simultaneously attain the floor is used.
Additional forced pairs could only strengthen a bound obtained by grouping
them; selecting exactly 49 already proves the displayed estimate.

This identity also applies to a positive prescribed affine branch path with
two consecutive odd branches. Its force here comes from actual temporal
growth, the source floor, and the required word density. It should not be
described as an integrality-only obstruction.

### 3. Exact arithmetic crosses the necessary alignment threshold

Set $\theta=3^{306}/2^{485}$ and $g=1-\theta$. Any actual full path with this
first-low attachment would satisfy
\[
 \frac yx=\theta C_{\rm pre}C_{\rm tail}
 \le
 K_{\rm pair}:=\theta C_{\rm tail}A^{176}P_2^{49}.
\]
The full-row odd count is $274+32=306$, and the full-row length is $450+35=485$.
The cancellation is exact:
\[
 K_{\rm pair}
 =\frac{y(3M+1)^{176}(9M+5)^{49}}
        {2^{450}mM^{225}}.
\]
Indeed, the $3^{274}$ from $\theta C_{\rm tail}$ cancels
$3^{176}9^{49}=3^{274}$.

The independent checker compares the following positive integers:
\[
 \boxed{
 1024\,y(3M+1)^{176}(9M+5)^{49}
 <
 1023\,2^{450}mM^{225}.
 }
\]
The exact left and right sides and their positive difference are preserved in
the independent receipt. Therefore
\[
 K_{\rm pair}<\frac{1023}{1024}.
\]
Its descriptive value and the strict margin are
\[
 \begin{aligned}
 K_{\rm pair}
   &\approx0.9990229596926470659274661014339045959485,\\
 \frac{1023}{1024}-K_{\rm pair}
   &\approx4.7780735293407253389856609540405146400634
       \cdot10^{-7}.
 \end{aligned}
\]

The old ceiling was
$K_{\rm floor}\approx0.9990253699473024300671262318084737971382$,
above the threshold by approximately $1.93244730243\cdot10^{-6}$.
The reduction $K_{\rm floor}-K_{\rm pair}$ is approximately
$2.41025465536\cdot10^{-6}$. Thus the additional growth dependence supplies
enough tightening to reverse this one relaxed decision. It does not retroactively
make the earlier floor-only calculation incorrect.

## Exact adoption and restrictions

The following conclusion is justified:

> No native 485-step path with 306 odd sources and every state above two can
> have relative root gap $\delta\le1/(1024g)$ while attaching the selected
> 35-step Phase A suffix from $159487$ to $8601188876$ at clock 450 as its
> first odd source below $M=2256663$.

Such an attachment would have prefix length 450 and odd count 274, so the
proved bound would give $y/x<1023/1024$. That contradicts the necessary
near-alignment interval. Equivalently, because this bound also forces $y<x$,
the relative root gap would satisfy $\delta>\alpha=1/(1024g)$.

The **first-low condition is essential to this adoption**. A different prefix
that has an earlier odd source below $M$ is not covered by the displayed floor
bound. Another suffix, another low cut, or another path ending at the same
numerical endpoint is not excluded. This is not a global nonattainment theorem,
an alignment optimum, an exhaustive small-source census, or a constructed
native full row. The old 16,654-integer necessary corridor was never an
occupancy count; the new argument rejects its intended first-low attachment
without testing those integers.

## Provenance and what is new here

[SR03-REC1](../../../../direct-exclusion/actual-orbit-packing/results/SR03-native-recovery-results.md#sr03-rec1)
already proves the observed consecutive-odd-run correction identity
\[
 \exp(\mathcal C_i)=1+\frac{1-(2/3)^{a_i}}{z_i},
\]
and permits factorization at actual cuts, including within an observed odd
block. The pair factor is its case $a_i=2$. Grouping the correction factors
is therefore an elementary consumer of that inherited identity.

The retained delta is the fixed density coupling: the forced $(450,274)$
prefix signature guarantees 49 disjoint pairs, which sharpens the same
first-low correction ceiling and resolves this specifically selected relaxed
pass. Neither the pair identity nor its factors supply an additional
independent budget. The earlier same-path attachment question and other
small-source possibilities remain in force.

