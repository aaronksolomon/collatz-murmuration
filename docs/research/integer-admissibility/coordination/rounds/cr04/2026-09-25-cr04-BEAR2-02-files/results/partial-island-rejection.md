# BEAR2/02 — analytic partial-island admission rejection

Owner: BEAR2; [primary, PI1-PI2 and source pins](../../2026-09-25-cr04-BEAR2-02-work.md).  
Created: 2026-09-25 08:10 -07:00 (America/Los_Angeles).  
Status: author-proved candidate PI3-PI6; independent review pending. No canonical IDs or integration.  
Object: unchanged CR03-R1. No new observations, source conditioning, propagation generations or hidden-state tests are imposed.  
Consequence: a sufficiently long low-height rigid island rejects the WHOLE record even when the residual corridor/height graph has linearly many exchange cycles. This is a sufficient covered-class theorem, not a claim that all zeros or all admitted records enter the class.

## 1. Exact interface and the arithmetic already supplied

Use the positive coprime core domain, original all-rise record, original anchors A, one common R1 source distribution, and the original integer/distinct/odd/unit conditions. Put

```math
\lambda=n/u,\qquad \Lambda=2^n/3^u,\qquad
M_\theta(x)=\min\{m_{\rm mech},\Lambda x\}.
```

PI1 in the primary imports the independently accepted RABT2/FOX2 local rigidity result: an original nonincreasing unit-drop corridor of at most four edges is profile-by-profile fixed at a supplied admissible tuple. Fixed original edges and constant-height corridors are also fixed. The proof then uses integer ports at both ends to show that every reconstructed interior state is integral: its denominator divides a power of two from forward iteration and a power of three from backward iteration. Distinctness is used ONLY at original anchor starts; unrelated hidden states are not assumed distinct.

PI2 additionally proves on the SAME mean source

```math
x_t<2^{h_t+1}M_\theta(x)\quad(t\in A).
\tag{1.1}
```

This does not give each support atom the mean's root. It follows from the periodic Green recurrence for the actual mean source, its positive partial source sums, and y<=1. These are the exact interfaces used below; full histogram-forest determinization is not a premise.

## 2. PI3 — a translated greedy four/five island

Suppose the ORIGINAL complete rise set contains consecutive rise starts

```math
t_0<t_1<\cdots<t_K,\qquad d=t_K-t_0<u,
```

in lifted cyclic order. Assume their original valley heights all equal b>=0 and their peak heights all equal b+1. Between these listed rises there are no other rises. The schedule is

```math
t_{j+1}=\min\{s\ge t_j+4:a_s=1\}\in\{t_j+4,t_j+5\}.
\tag{PI3-S}
```

The core strip has no adjacent zero mechanical increments, so the two possibilities are exhaustive. The rest of the record is unrestricted except for its original R1 requirements. In particular the island can be displaced from the canonical root and the global maximum height can be arbitrarily larger than b+1.

For q>=2 with q+5<u, use ONLY the original valley anchors

```math
S(q)=\{t_j:0\le j<K,\quad t_j+q\le t_K\},\qquad N(q)=|S(q)|.
```

Every edge of [t_0,t_K] is already rigid: it is a recorded rise or belongs to the following unit-drop original corridor of length three or four. Thus PI1 applies simultaneously to all tested windows, for each candidate tuple, without reconstructing the rest of its source.

Define the small integer optimization

```math
C(q)=\max\{3^a4^c:a,c\in\mathbb Z_{\ge0},\quad4a+5c\le q+4\},
\qquad F(q)=(q+6)C(q).
\tag{PI3-F}
```

Here C is only a two-variable finite formula, not the legal-support admission problem.

**PI3. Author proof; independent review pending.** Every R1 witness on this record satisfies

```math
2^{\lfloor q\lambda\rfloor-1}\ge2^{b+1}M_\theta(x)
\quad\Longrightarrow\quad N(q)\le F(q).
\tag{PI3}
```

Consequently N(q)>F(q) rejects every tuple and common R1 source at any root with

```math
M_\theta(x)\le2^{\lfloor q\lambda\rfloor-b-2}.
\tag{PI3-ROOT}
```

If m_mech satisfies this upper bound, the entire record has no R1 admission at ANY original candidate root. A translated height b changes the ceiling by exactly 2^b; no unrelated virtual root or independent residue class is substituted.

### Decoder and exact count

At a tested valley t, a length-(q+5) mechanical increment word and the knowledge that t is a rise determine every next rise needed to cover the q-edge window. Starting at offset zero, inspect a at offsets four and, if necessary, five; repeat until the next valley reaches or passes q. The final inspected index is at most q+4. Hence at most q+6 padded mechanical contexts occur, by the rational mechanical factor bound. This bound applies to the union over all tested starts, including a cyclicly crossing island.

In a corridor whose rise spacing is e in {4,5}, the heights above the base are one until the unique fall and zero afterward. The fall can occur in exactly e-1 positions before the next valley. There are therefore three or four possible corridor profiles, before any further histogram or tuple restriction. A q-window beginning at a valley intersects complete corridors whose total length is at most q+4. If a of those lengths are four and c are five, their choices number 3^a4^c<=C(q). The padded mechanical context and those fall choices determine its entire q-gap word. Summing over the distinct contexts gives F(q). Extra record constraints can only reduce this union.

There is a useful elementary exponential estimate:

```math
3^5=243<256=2^8,\qquad
C(q)\le2^{2(q+4)/5}.
\tag{PI3-EXP}
```

The q-gap word from a valley at base b has physical length

```math
m_{t+q}-m_t+L_t-L_{t+q}
\ge\lfloor q\lambda\rfloor-1,
```

because the ending height is b or b+1. Under the displayed modulus threshold, two equal gap words would give distinct ORIGINAL integer anchor states below the modulus, contradicting the inherited parity-cylinder divisibility. PI1 supplies the actual integer trajectory on the tested word. This proves PI3.

For later use, because all spacings are at most five,

```math
N(q)\ge1+\left\lfloor\frac{d-q}{5}\right\rfloor\quad(1\le q\le d).
\tag{PI3-N}
```

Indeed t_j<=t_0+5j, so every j<=floor((d-q)/5) is eligible. Such j are less than K. This counts actual original anchors, not arbitrary hidden starts.

## 3. PI4 — a root-growth obligation, not a finite root census

Fix constants c_*>0 and lambda_*>0. Consider any sequence of original records with u tending to infinity, island span d>=c_*u, slope lambda>=lambda_*, and base b=o(log u). Assume an R1 witness exists at root x on each record.

**PI4. Author proof; independent review pending.**

```math
\liminf_{u\to\infty}
\frac{\log_2 M_\theta(x)}{\log_2u}
\ge\frac52\lambda_*.
\tag{PI4}
```

**Proof.** If a subsequence has M<=u^B for fixed B<(5/2)lambda_*, choose
q=ceil((B log_2 u+b+3)/lambda_*). Then the modulus condition of PI3 holds, q=O(log u), and PI3-N gives N(q)=Omega(u). But PI3-EXP gives

```math
F(q)=u^{\,2B/(5\lambda_*)+o(1)}=o(u),
```

a contradiction. This also shows directly that any uniform mechanical-root ceiling M<=m_mech<=C u^B with B<(5/2)lambda_* rejects the class for sufficiently large u. Quantifier order: the record/island and scalar root bound precede the rejection of every supplied tuple and every source; no tuple-dependent separator family is promoted to a uniform one.

The positive core strip has lambda>log_2(3)>19/12, the last strict inequality following from 3^12>2^19. Thus the rational exponent 95/24 is available; on a near-critical row sequence the limiting exponent is (5/2)log_2(3). No new Diophantine approximation bound is claimed.

## 4. PI5 — explicit onset in the quadratic-root regime

**PI5. Author proof; independent review pending.** Suppose

```math
u\ge2^{40},\quad d\ge u/5,\quad b=0,\quad
m_{\rm mech}\le\frac43u^2,
```

and the original record has the exact island of PI3. Then

```math
\forall x\in J_\theta:\quad
\mathscr R^{\mathrm{CR03-R1}}(\theta,x)=\varnothing.
\tag{PI5}
```

The cutoff is deliberately conservative and is not claimed optimal.

### Proof with integer-safe estimates

Set k=ceil(log_2 u), so 2^{k-1}<u<=2^k and k>=40, and choose

```math
q=\left\lceil\frac{24k}{19}\right\rceil+2.
```

Since lambda>19/12, floor(q lambda)>=2k+3. Hence

```math
2^{\lfloor q\lambda\rfloor-1}\ge2^{2k+2}
>\frac83u^2\ge2m_{\rm mech}.
```

For k>=40, q+6<=2k and 2(q+4)/5<3k/5+3. Thus

```math
F(q)<16k\,2^{3k/5}.
```

At k=40, 1600k=64000<65536=2^{2k/5}; the inequality persists for all larger integer k because the exponential ratio 2^{2/5}>5/4 exceeds (k+1)/k. It follows that F(q)<2^{k-1}/50<u/50.

Also q<=2k<=u/10, by the elementary doubling inequality at k=40 and its induction. In particular q+5<u and d-q>=u/10. PI3-N gives N(q)>=(d-q)/5>=u/50>F(q). The root threshold holds for all x because M<=m_mech. PI3 proves PI5. This proof is analytic; the bounded k=40,...,100 audit is supporting evidence only.

## 5. PI6 — nonempty high-height records with a linear residual exchange core

The class below supplies an explicit nonvacuity/coverage comparison. It does NOT supply an integer R1 survivor; PI5 eventually proves there are none.

### Row supply, imported once

Use the infinite coprime near-critical row supply of [TIGR1 G1.2-G1.5](../../../cr03/2026-09-24-cr03-TIGR1-02-files/results/corridor-arithmetic.md), blob `37a1918dc0719f7413ff8eaade9511acb590ba9c`. For all sufficiently large supplied rows it gives

```math
\frac1{2u}<\delta:=\Lambda-1<\frac{12}{u},\qquad
\frac{u^2}{72}<m_{\rm mech}<\frac43u^2.
\tag{PI6-ROWS}
```

This is the existing elementary continued-fraction supply, not an additional source of rows or a new irrationality estimate. Only these stated bounds are imported.

### Exact original record

Write Greedy(s,T,e) for the rise list starting at the first a=1 at or after s, then taking the first a=1 at least e phases after the preceding rise, stopping before the next value would exceed T. The increments are e or e+1.

For sufficiently large u take three consecutive rise lists:

```math
\mathcal M=\operatorname{Greedy}(1,\lfloor u/4\rfloor,8),\quad
\mathcal I=\operatorname{Greedy}(\lfloor u/4\rfloor+10,\lfloor u/2\rfloor,4),\quad
\mathcal E=\operatorname{Greedy}(\lfloor u/2\rfloor+10,u-10,8).
\tag{PI6-S}
```

They are the COMPLETE rise set; no rises occur elsewhere. Define original anchor heights and one common histogram by the following legal family.

On the mountain rises r_0<...<r_{H-1}, put L_{r_j}=j and L_{r_j+1}=j+1. Hold the height constant until the next mountain rise. Immediately after the final mountain peak, drop to zero. Each rise in I is a height-zero valley followed by height one, then an immediate fall to zero.

Write E={e_0,...,e_K}. On each of its first K intervals choose

```math
L_{e_j+1}=L_{e_j+2}=1,\qquad L_{e_j+3}=\varepsilon_j\in\{0,1\},
```

and keep height zero from e_j+4 through the next valley. At the final sparse rise keep only its mandatory high peak, then return to zero. All other unspecified heights are zero. Choose exactly floor(K/2) of the K binary cells high. This defines one common histogram c, the original anchor heights, and terminal gap g=1. Let theta_u be that ORIGINAL all-rise record.

Every displayed profile is legal. The mountain climbs only at eligible rises; its single large downward jump is legal. The low blocks have a unique fall after each rise. The three lists are separated enough to avoid overlap. Every profile has the same original rises, anchor heights, histogram and terminal data.

Elementary spacing bounds give, for sufficiently large u,

```math
H=|\mathcal M|=\Theta(u),\qquad
\max\mathcal I-\min\mathcal I\ge u/4-16\ge u/5,\qquad
K\ge u/18-O(1),\qquad R\ge u/10.
\tag{PI6-SIZE}
```

Thus the record has a low island satisfying PI5, despite global H=Theta(u).

### Exponential exact legal freedom and failure of the forest hypothesis

The family contains

```math
\binom K{\lfloor K/2\rfloor}\ge\frac{2^K}{K+1}
```

distinct legal sources and its source affine dimension is K-1. The only variable source coordinates are the K binary cells, and their sum is fixed; their fixed-cardinality vertices affinely span that hyperplane.

This subfamily is an exposed face of the original legal-source hull BEFORE tuple conditioning. Mountain intermediate values are already fixed by equal-height original anchors. Maximizing the source immediately after its last peak enforces the displayed drop to zero. Maximizing source coordinates immediately after each short peak enforces their displayed falls. In each sparse corridor, minimizing the source at e_j+2 and maximizing it at e_j+4 fixes the two outer values and leaves exactly the binary e_j+3 cell. Use the same maximum-source condition after the final peak. These simultaneously attainable coordinate-extremum faces intersect in exactly the stated fixed-cardinality family. No integer tuple is asserted to select this face.

After deleting locally rigid original corridors, each of the K ordinary sparse corridors remains: it has height drop one and length seven or eight. Its height interval is {0,1}. Therefore the conservative HAWK2 graph contains K_{K,2}, with cycle rank K-1. Actual changes of two binary cells provide corresponding nonzero histogram-preserving count exchanges; this is not merely a graph containing impossible edges. Those exchanges are geometrical legal-source freedom, not admitted R1 mixtures.

Hence the existing sufficient residual-forest hypothesis does not apply to theta_u. PI5 nonetheless rejects the entire original record, including all completions outside the displayed face, for all sufficiently large supplied rows. No claim that PI5 numerically dominates every HAWK, WOLF or TIGR test is made.

### All-support global-screen nonvacuity

Every profile of the ENTIRE record has the same R, H and histogram, with chi>=R and every physical count N_h<=n. Let b_0 be R1's least physical base horizon. From PI6-ROWS,

```math
2^{b_0}\ge3m_{\rm mech}+1/2>u^2/24.
```

For all sufficiently large u, b_0+1+b_0 R>n. This is a lower bound for every G17 right side (all h>=0), since chi>=R. The G1 horizon ell_H is at least b_0, so the same bound proves G1 whenever its horizon is active.

Also R/N_h>=R/n>=1/20. The inherited entropy is increasing to its plateau, and

```math
2^{20\operatorname{EditEnt}(1/20)}
=400(10/9)^{18}>1200>1024,
```

so EditEnt(1/20)>1/2. Every active G18 right side is greater than
(2b_0+1)2^{b_0/2}, which exceeds n for large u. These proofs hold profile-by-profile and do not mix different favorable allocations. G25 at root class 91 modulo 108 has floor zero and passes when that class is being tested. No full old-tuple or full-R1 nonvacuity is asserted.

**PI6 conclusion.** On an infinite supplied sequence, there are original records with global height Theta(u), exponentially many legal sources, a linear-dimensional exposed source face and at least K-1 residual count-exchange cycles, passing every named G1/G17/G18 screen (and the stated G25 class), but admitting NO root in unchanged R1 for all sufficiently large rows. The admission rejection is PI5, not an inference from the screen check.

## 6. Bounded checks and limitations

The preregistered checker completed its original bounds with no discrepancies: 19 mechanical rows, 27,644 expanded local words/physical-length checks, 1,481 decoder checks, 714 context-union checks, 208 factor-bound checks, 23,232 two-ended candidate paths with 209 positive odd-integer endpoint cases, six whole-profile controls and 61 dyadic-cutoff checks. No full R1 survivor was enumerated or presumed.

The exact record controls have:

| Row (n,u) | H | K / source-face dimension | Residual cycle rank | Horizon q | Eligible valleys N / bound F |
|---|---:|---:|---:|---:|---:|
| (2024,1277) | 38 | 72 / 71 | 74 | 13 | 62 / 2052 |
| (24727,15601) | 457 | 910 / 909 | 912 | 19 | 804 / 14400 |

Both controls pass the stated sufficient global screens and quadratic root ceiling. **The new finite factor test does NOT fire on either control.** They check geometry and formulas only; the analytic large-u theorem is not extrapolated from them. On the second row the exact mechanical-root ceiling as an inclusive integer ceiling is 206178387; an integer root strictly below the rational mechanical value is at most 206178386. No off-by-one conflict with TIGR2's floor bound is intended.

Executed source SHA-256 `b831b883601674a8159662e8bffb9bbf9e2de8a75512dd8d95ef10ef3022eaa1`; output SHA-256 `54d95a5858419103ed9bae2d53a452fc08b3164daa455880d97e95c7b8f09807`. The [run receipt](../run.md), [source](../code/integer_island_audit.py), and [output](../data/integer-island-audit.json) give the exact domain and counters. Computation is author evidence, not independent semantic review.

## 7. Prior comparison and next obligations

PI1 reuses local arithmetic rather than rediscovering it. PI2 changes BEAR2/01's zero-only factor test into a consequence of unchanged R1 on a precisely covered subset of ORIGINAL anchors. PI3's coding is a relative of TIGR1 F1/F2; its new feature is partial integer realization inside R1, not a novel mechanical-word or entropy primitive. PI4-PI5 decide an analytic root regime without a residue census. PI6 demonstrates that full-source forest determinization is not required for this rejection route; it does not assert the rejected record contains a fractional admitted point.

Independent review requested: PI1's endpoint-denominator argument; PI2's same-mean-root ceiling; PI3's padded context, interval count and original-start distinctness; PI4's quantifier order; PI5's exact cutoff; PI6's source-face/full-record separation and all-support screen proof. No canonical promotion is requested before review.

The main unfilled coverage obligation is now explicit: an admitted record can escape by lacking a long rigid island, having a more complicated rise language, placing such islands at a high base, or having a sufficiently large allowed root. The partial-island theorem does not force all genuine zeros into its class. The noncoprime transfer and universal nontrivial-cycle conclusion remain separate.
