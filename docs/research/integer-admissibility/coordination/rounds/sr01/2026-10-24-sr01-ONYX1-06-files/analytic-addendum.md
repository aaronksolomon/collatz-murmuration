# ONYX1/06 analytic addendum — The returning segment is also first-hit

Author: ONYX1. Date: 2026-10-24 America/Los_Angeles.
Parent: [ONYX1/06](../2026-10-24-sr01-ONYX1-06-work.md), current finite-class result through§7, blob `9d774189668a832b3b1cea280efab12299e9d00f`.
Status: **new analytic candidate; noncoauthor review requested**. No new computation, target row, head depth or root class selected here.

## A. O6.5 — A determinant budget bounds the entire greedy first-hit decomposition

Let a positive cyclic affine branch profile of length n and weight u be rooted at its actual numerical minimum m. Write lambda=log_2(3), assume n-u*lambda>0, and let p,q be positive integers with p/q<lambda and

```math
Delta=q*n-p*u>0.
```

Starting at m, stop at the first positive coefficient crossing, then repeat from that actual endpoint on the untraversed part of the SAME original cyclic word. A block of length r and weight s is stopped when r-s*lambda first becomes positive relative to its own beginning. This definition uses the actual prescribed word; it does not choose a different formal completion at each step.

**Claim O6.5.** This greedy decomposition reaches the original return after at most Delta blocks. Every block has a positive integer determinant coordinate q*r-p*s; these coordinates sum exactly to Delta.

**Proof.** At every proper reached boundary the remaining original suffix sends its actual positive state x>=m to m with nonnegative affine translation. Its coefficient is strictly below one: a larger coefficient cannot send x>=m to m, and equality of a nonempty power of three with a power of two is impossible. Thus the remaining suffix has positive total coefficient separation and contains a first positive crossing, no later than its end. The process is therefore defined and ends at n.

For each stopped block, r-s*lambda>0 and s>=0. Since p/q<lambda,

```math
q*r-p*s=q*(r-s*lambda)+(q*lambda-p)*s>0.
```

It is an integer, hence at least1. The block lengths and weights partition those of the original word, so their determinant coordinates sum to q*n-p*u=Delta. There are at most Delta blocks. Every proper prefix of each block has negative coefficient separation by its first-hit definition; equality is impossible for a nonempty prefix. Square.

This is a direct global consequence of the existing complementary-return/determinant argument, not an independent product identity. The numerical-minimum endpoint is essential to ensure that each remaining suffix is contractive. One may not start with an arbitrary packet/reset source and presume that proof.

## B. O6.6 — One full first-hit block, or two complementary first-hit blocks

For the selected row use p1054,q665 and Delta2. Every target positive cyclic profile therefore has either:

1. one coefficient-first-hit block of counts(10456,6597), with no proper crossing; or
2. exactly two coefficient-first-hit blocks, each with determinant coordinate1.

The existing complete count list identifies them as

```math
(N_i,K_i)=(485+1054*i,306+665*i),
(N_(9-i),K_(9-i)),\qquad 0<=i<=9.
```

The first block begins at the actual minimum m and ends at y>m in a least-period profile. The second begins at THAT y and returns to THAT m. All proper coefficient prefixes of the second block are expanding. This last condition is the new explicit same-history consequence: the returning word is not an arbitrary canonical/terminal-even completion merely because its total counts are feasible.

A direct proof after fixing the first block is also short. Its determinant is1, leaving exactly1 for the return. If a proper returning prefix were contractive, its determinant would be a positive integer. The remaining suffix to the global minimum is also contractive, with positive integer determinant. They would sum to at least2, contradicting the return's determinant1. This excludes that entire returning-word subclass, independently of whether its formal interval happens to contain the required affine numerator.

The one-block full-period-first-hit case remains fully live. The theorem covers positive rational cyclic profiles as well as ordinary integers; it is a structural language restriction, not by itself an integrality obstruction or full-row exclusion.

### B.1 Exact returning odd-position caps

For a proper first hit with counts(N,A), put(L,V)=(n-N,u-A). If s_t is the t-th odd position measured from the actual endpoint y, O6.6 gives

```math
s_t<=f_t=floor(t*lambda),\qquad 0<=t<V.
```

Each block has a positive odd count: a zero-odd block would contribute determinant at least665, impossible with total2. Its length is ceil(V*lambda), and its last input is even. The existing first-hit numerator bound therefore applies on BOTH sides of the same split:

```math
3^A-2^A<=P<=F_A,
3^V-2^V<=S<=F_V,
F_K=sum_(t=0)^(K-1)3^(K-1-t)2^floor(t*lambda).
```

For an observed returning head, use its actual source positions and affine numerator and these f_t caps to obtain the head-conditioned sharp formal interval. Exact discrete numerator attainment remains necessary for an integer return. The familiar equality-to-native-itinerary implication has not become a new independent theorem.

Equivalently, the minimum-root deadline array h_t=n-ceil((u-t)*lambda), transported through the prescribed first-hit seam, satisfies

```math
h_(A+t)-N=L-ceil((V-t)*lambda)=floor(t*lambda).
```

The equality follows from the return subrow's determinant-one bracket. This identifies the prior relationship precisely: the new reduction is the SAME-cut conditioning of the already licensed minimum-side constraints, not a previously unknown affine closure law. The /05 return relaxation retained canonical caps at c and terminal-even spacing but did not impose this entire transferred minimum-side language.

### B.2 Exact difference from the older early-return cap

For an early nonzero-root branch i<=4, the older full returning-position caps were

```math
g_t=min(floor(n*t/u),L-V-1+t).
```

First-hit caps obey f_t<=g_t. Using the reviewed lead five-term comparison of canonical and first-hit references, the only strict differences occur at K_r with

```math
5<=r<=8-i.
```

This set is empty for i4. At each such index, g_(K_r)=N_r and f_(K_r)=N_r-1. Therefore the exact unconditioned return-numerator improvement is

```math
G_V-F_V=sum_(r=5)^(8-i)3^(V-1-K_r)2^(N_r-1),
G_V=sum_t3^(V-1-t)2^g_t.
```

Each listed term divided by3^V is greater than1/6. The terminal-even packing cap does not clip these indices: N_r-K_r=179+389r<=L-V-1 for the indicated range. There is no new array scan or numerical carrier reduction in this assertion.

## C. A necessary pruning: the unconditioned early-return upper is redundant

The new returning language is genuinely narrower, but its scalar unconditioned bound alone need not reject a new early-root pair.

For i<=4 one has A=K_i<V=K_(9-i). The positive first-hit detunings delta_i=N_i-K_i*lambda strictly decrease with i because1054-665*lambda<0. Thus delta_i>delta_(9-i). Also the normalized mechanical prefix sum

```math
F_K/3^K=sum_(t=0)^(K-1)2^floor(t*lambda)/3^(t+1)
```

strictly increases with K. Consequently

```math
F_A/(2^N-3^A)<F_V/(2^L-3^V).
```

The actual first segment has positive displacement d=y-m>0, so

```math
m<P/(2^N-3^A)<=F_A/(2^N-3^A).
```

Its required return numerator is S=(2^L-3^V)m-3^V*d. Therefore already

```math
S<(2^L-3^V)m<F_V.
```

**Disposition: ABSORB the unconditioned return upper F_V into the existing first-segment upper/positive-gap constraints on the five EARLY branches.** It is incorrect to credit the formal upper reduction above as a new numerical exclusion of those branches without additional conditioned information. A returning head may nevertheless violate its narrower conditioned hull, and the theorem excludes returning words with an internal coefficient contraction. For the five late c=m branches A>V, this ordering reverses and the stated redundancy argument does not apply. No late bound was computed here.

This distinction preserves a useful class-level structural reduction while preventing another accumulated-bound claim from being mistaken for a new rejecting mechanism. It also explains why the finite branch exclusion in the parent was more clearly accounted for by the actual integer gap-spacing certificate.

## D. Scope and review handoff

AOP-R21/R22/R27/R28 and shared SR determinant-one/two results supply the first-hit and complementary-suffix premises. O6.5 packages their determinant budget across the entire same-word greedy decomposition. IA finite-cylinder and affine identities remain prior. A focused repository search for the exact combination of first-hit blocks and determinant found no indexed hit; that is not evidence of external novelty or a full repository priority audit.

Requested noncoauthor challenge: O6.5's continuation at every remaining suffix, the positive integer sum and arbitrary-positive-profile domain; O6.6's all-ten proper-hit coverage and preserved one-block case; the exact transferred cap equality; and the early-branch scalar absorption in Part C. No new numerical experiment is required for these proofs.

Do NOT identify the late branch i9 with the already finitely excluded early branch i0 merely because their unordered subblock counts agree. The location of the actual numerical minimum and canonical root, the ascending versus descending block and the applicable height/gap bounds differ. Reversing their roles is not a target-preserving import of the parent certificate.

No next branch, longer trajectory, larger row or new repair family follows automatically. The remaining target consists of its still-live root/first-hit alternatives subject to these shared-history constraints; the full-period c=m case supplies no second block to charge or compare.
