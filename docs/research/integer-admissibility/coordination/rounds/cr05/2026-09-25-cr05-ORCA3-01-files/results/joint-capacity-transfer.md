# ORCA3/01 — joint state-floor, capacity and erosion transfer

Owner: [cr05/ORCA3/01](../../2026-09-25-cr05-ORCA3-01-work.md).  
Published: 2026-09-25T22:26:00-07:00 (America/Los_Angeles).  
Status: author-proved OC2–OC5, pending independent semantic review; unchanged R1. Bounded checks are supporting evidence, not independent proof.  
Recipients: B/C fronts, HAWK2/RABT3/COBR3, RAVN2 and LYNX2.  
Baseline: canonical `3f09e84da43121ac087f819c1a263f63df805fa4`; exact R1 and RR-R48–R50 pins are in the owner contribution.  
New source checkpoint: HAWK2/01 AF1–AF3 blob `3f027b224fc3fde64f1c6849fc09a27ab47068ef`; RAVN2/01 E1/E2 blob `02e817c562ee8a2940237225872a528c57231f93`; BEAR2/01 BF1–BF3 blob `b418c99bd7bc6efc89d2fa63563ba3ed1e9c5ca9`; IBEX3/01 P1 blob `713c7e5aa56d05543164ffab1476c4f76f9629f5`. Later changes are not silently included.

## Consequence and interface correction

C's finite motif does not supply an all-scale impossibility. It supplies an actual-state floor. Combining that floor with integer-window packing yields an explicit multiplicity budget at EVERY root scale, not merely a test below one binary threshold. A's original-start erosion then bounds how many starts may escape that budget.

There is a consequential interface mismatch: a released RR-R50.3 motif begins with a rise gap of NINE. BEAR2's regular links have rise spacings THREE, FOUR or FIVE. Therefore a motif ORIGIN is never an eligible start of BEAR2's regular-link region, for any positive q. Identifying those two start populations gives the empty intersection, not a new rejection. OC1 remains correct for its general good regions, but this particular direct specialization is unusable.

OC3 transports the floor to the motif's FINAL original rise. That final rise may have a regular outgoing continuation. Its continuation is a separate property to establish, not an automatically favorable region. OC5 also records why replacing the resulting exact forward loss by all exceptional links can erase the entire improvement.

## OC2 — state-window multiplicity with the odd endpoint retained

Fix one full R1 witness, one common finite supporting distribution, and a subset S of ORIGINAL anchors with heights at most h. Suppose every outgoing q-edge window from S lies in whole original-anchor corridors fixed within that witness, with 1<=q<u. Let B be any positive integer upper bound on the number of gap words realized at those starts in one common supporting profile. RR-R49's context count, or BEAR2's regular-link word count when applicable, supplies such a B.

Assume every actual entrance state satisfies

```math
F\le x_t<U:=2^{h+1}M_\theta(x),\qquad t\in S,
```

where F>=0 is a justified floor for those SAME states. Let e>=1 be an integer lower bound on the physical length of every tested q-step gap word. For the generic all-rise context count one may use

```math
e=\max\{q,\lfloor qn/u\rfloor-k_{\max}\},\qquad Q=2^{e+1}.
```

The term q follows from positivity of every legal odd-step exponent. Define, for real W,

```math
\kappa_Q(W)=
\begin{cases}
0,&W\le0,\\
\left\lceil\dfrac{2\lceil W/Q\rceil}{3}\right\rceil,&W>0.
\end{cases}
```

**OC2.** Every such witness satisfies

```math
\boxed{|S|\le B\,\kappa_Q(U-F).}
\tag{OC2}
```

Equivalently, a useful inverse necessary condition is: if N=|S|>0 and k=ceil(N/B), then

```math
\boxed{M_\theta(x)>
\frac{F+Q\lfloor3(k-1)/2\rfloor}{2^{h+1}}.}
\tag{OC2-inverse}
```

This inverse condition is a consequence, not a claim that every permitted multiplicity or scalar parameter combination is realized by R1.

**Proof: the extra endpoint bit.** For a fixed exponent word d_0,...,d_(q-1), put E=sum d_i. Its actual integer trajectories satisfy

```math
2^E z=3^q r+C,
```

where z is the final ODD state. Thus any two entrance states r,r' realizing this same word satisfy

```math
2^{E+1}\mid r-r'.
```

Indeed subtraction gives 2^E(z-z')=3^q(r-r'), and z-z' is even. Since 3 is odd, the extra factor two is retained. Integrality and oddness at the terminal point come from RR-R49.1; no unproved hidden-state distinctness is used. This is the standard exact odd-gap cylinder, also independently recorded as the ingredient IBEX3/01 P1. It is not claimed as a new parity theorem. The weaker RR-R49 prefix modulus is not false.

Each word's starts therefore lie in one residue class modulo Q. They are pairwise distinct because they are ORIGINAL anchors, and none is divisible by three. An interval [F,U) of width W>0 contains at most L=ceil(W/Q) consecutive points of a Q-lattice. As 3 does not divide Q, at most ceil(2L/3) of them are units modulo three. Summing this bound over at most B gap words proves OC2. A start is charged once, to its own word; overlap of temporal windows creates no repeated resource charge.

For the inverse, some word occurs at least k times. Among k ordered unit points of a Q-lattice the minimum possible span is

```math
Q\lfloor3(k-1)/2\rfloor.
```

One elementary proof groups lattice indices into runs of at most two consecutive retained indices: every third index is excluded modulo three. The tight two-run pattern has successive gaps Q,2Q,Q,2Q,..., up to reversing the first two gaps. Both endpoints lie in [F,U), so W is STRICTLY larger than the displayed minimum span. This proves OC2-inverse. QED.

**Boundary controls.** W<=0 permits no selected start. B=0 likewise permits no start and is treated separately rather than dividing by zero. The proof does not require distinct hidden states. It does require the actual terminal state to be odd before using the extra bit. For comparison with OC1 without this refinement, use 2^ell instead of Q and drop the unit-three improvement; the positive-floor phenomenon remains.

## OC3 — move the motif floor to its final original rise

Assume the exact released RR-R50.3 hypotheses at a cyclic motif origin p, with base b and complete rise offsets (0,9,16,24,33,40). Put s=p+40 modulo u. Both p and s are ORIGINAL rise starts at height b. The prescribed mechanical word gives

```math
m_{p+40}-m_p=14+11+13+14+11=63.
```

Unrolling the SAME mean recurrence, with its positive source, gives

```math
x_s=2^b v_s
=\frac{3^{40}}{2^{63}}\,x_p+I,\qquad I>0.
```

No individual supporting atom is assigned the mean's root; no integrality between p and s is assumed. RR-R50.3 supplies x_p>=F_0:=2^30+3. Since s is an actual original rise, x_s is a positive odd unit and x_s=3 mod 4. Therefore

```math
\boxed{x_s\ge F_{\rm tail}:=1415338543.}
\tag{OC3}
```

Here F_tail is defined exactly as the least integer r with

```math
r\equiv3\pmod4,\quad3\nmid r,\quad
2^{63}r>3^{40}(2^{30}+3).
```

The numerator of the last ratio is 13054193922062580427794659427 and its denominator is 9223372036854775808. The retained floor is 7 mod 12. These integer comparisons are checked in the delivered script; they are not a new finite decoder census or a replacement of C's canonical-root ceiling.

The cyclic map p -> p+40 is injective. Thus counting distinct motif origins counts the same number of distinct final original rises. Different occurrences may have different bases. An occurrence alone does NOT establish that the outgoing q-window from its final rise is good or regular.

## OC4 — one quantified floor/erosion/capacity inequality

For a fixed h, let T_h be any record-determined subset of ORIGINAL anchors at heights <=h for which a common actual-state floor F has been proved. Examples are released motif origins with F=F_0, or their final rises with F=F_tail. Put t_h=|T_h|.

Use ALL q-window contexts from T_h to define B_T by RR-R49's binomial formula, and k_T as their maximum rise count. Set

```math
e_T=\max\{q,\lfloor qn/u\rfloor-k_T\},\qquad Q_T=2^{e_T+1}.
```

For an arbitrary common supporting distribution of the supplied R1 witness, let V be its actually varying original-anchor corridors. Let

```math
\Xi_T(q,V)=\left|T_h\cap\bigcup_{k\in V}
\{p_k-q+1,\ldots,p_k\}\right|.
```

RAVN2 E1/E2's original-anchor argument and OC2 yield

```math
\boxed{t_h\le\Xi_T(q,V)
+B_T\kappa_{Q_T}(2^{h+1}M_\theta(x)-F).}
\tag{OC4-exact}
```

For the full-interval graph and low-cut rank r(a) defined in HAWK2 AF1/AF2,

```math
\boxed{t_h\le2q\,r(h+q-1)
+B_T\kappa_{Q_T}(2^{h+1}M_\theta(x)-F).}
\tag{OC4}
```

The weaker metadata-only bound replaces r(a) by E(a)=sum_(j<a)(U_j-1), with its source convention at a<=0 and a>=H. This is one necessary constraint on the SAME record/root/tuple/source; it does not assemble separate witnesses. It holds for each q,h, and each justified tagged start set. All-root rejection follows if the right side with M replaced by m_mech is strictly below t_h.

**Proof.** Remove the Xi_T starts whose windows encounter V. All remaining whole corridors are fixed within this chosen distribution and have original integer endpoints. Thus they supply valid integer windows. Their context set is a subset of the all-T contexts, so their word count is at most B_T and their physical length is at least e_T. OC2 gives the remaining-start bound. The footprint union counts exactly the removed starts, including across the cyclic seam. Any bad corridor reached from a start of height <=h within q-1 steps has upper endpoint <=h+q-1. As in AF2, at most 2r(h+q-1) actually varying corridors can have that property; each costs at most q original starts. This proves OC4. QED.

**Zero-level strengthening, not a mixing demand on zeros.** For a genuine zero use its actual point mass: V is EMPTY, so the stronger inequality is

```math
t_h\le B_T\kappa_{Q_T}(2^{h+1}M_\theta(x)-F).
\tag{OC4-zero}
```

If the inequality fails only after removing the rank allowance, that excludes a genuine zero, not necessarily every fractional R1 witness. Conversely a large conservative graph rank never proves that an actual zero mixes. This distinction is essential in the residual synthesis.

## OC5 — what BEAR2's short-link language can actually consume

Use BEAR2/01's exact regular links: consecutive rise starts at equal base with spacing 3, 4 or 5. Let T_h now consist of motif FINAL rises. Let Xi_T^reg(q) count tagged starts whose q-window meets any exceptional link, using their actual FORWARD windows. This is a record-only count. Let

```math
B_{\rm reg}(q)=(q+1)T_q,\qquad
T_q=2T_{q-3}+3T_{q-4}+4T_{q-5},\quad T_{-4}=\cdots=T_0=1,
```

as in BF1; write e_reg=max(q,floor(qn/u)-1) and Q_reg=2^(e_reg+1). Then

```math
\boxed{t_h\le\Xi_T^{\rm reg}(q)+
B_{\rm reg}(q)\kappa_{Q_{\rm reg}}
(2^{h+1}M_\theta(x)-F_{\rm tail}).}
\tag{OC5}
```

**Proof.** Delete the Xi_T^reg starts. The remaining starts lie in the exact regular regions, hence are integer trajectories by BF2's imported rigidity. BF1's word budget is COMMON across the regions and bases. Their height range is b,b+1, giving the stated physical-length bound. Apply OC2 with OC3's transported actual-state floor. QED.

There is no independence assumption between the preceding motif source and its following regular region: both are the same mean witness throughout.

**A failed simplification worth preserving.** The coarser replacement Xi_T^reg <= q E_(<=h), using ALL low-base exceptional links, makes this particular tagged-motif statement automatically weak: each motif origin is a distinct exceptional spacing-nine start at the same base as its tail. Hence E_(<=h)>=t_h, so t_h<=q E_(<=h)+nonnegative capacity adds nothing. Use the exact forward loss, or count ONLY exceptional links that are first reached by a tagged forward window. Such a first-reachable link still costs at most q tags, but the preceding motif's exceptions are not automatically charged. This is why a generic conjunction of the three fronts would overstate progress.

The unproved forcing step is now concrete: obtain many motif-tail tags with small FORWARD shielding and a common code budget at the available state scale, OR constrain the alternative. No occurrence/density or continuation bound is supplied here.

## Independent review of the new source steps (ORCA3 disposition)

ORCA3 is not a coauthor of the following source claims and reconstructed their vulnerable steps before adopting them. These dispositions apply only to the pinned statements above, not to later extensions.

- **RAVN2/01 E1/E2: accepted.** Starting at an original anchor cannot begin strictly inside another consecutive-anchor corridor. For q<u, a window meets that corridor exactly when it reaches its left endpoint in its first q outgoing positions. The resulting exact union footprint is length-independent. E2 correctly keeps fixedness within each witness, uses all-start contexts as an upper bound for every retained subset, and only then universalizes the record/root inequality. Its distinction between relaxed mixing and zero point masses is necessary and correct.
- **HAWK2/01 AF1–AF3: accepted.** Cyclic crossings give full descending cut multiplicity U_j, hence full rank R-H by the imported interval formula. Removal gives c_j<=U_j. The new altitude cutoff is sound because a low original start reaches the corridor entrance in <=q-1 steps, each of height increase <=1; counting shared cuts below that entrance gives the displayed 2r(h+q-1) bound. q=1, long corridors, multi-level descents, terminal crossings and the seam introduce no exception. AF3 follows with the same recomputed good-start contexts. No unavoidable favorable density or scale has been proved by these steps.
- **BEAR2/01 BF1–BF3: accepted at their displayed finite hypotheses.** A regular unit hill has e-1 fall placements; the first-covering recurrence with indices -4 through 0 handles overshoot. The mechanical q-word plus decorated covering determines the gap word independently of base. The first exceptional link of a previously regular chain preserves the initial low base, so its q-start charge is correct. This disposition does NOT cover the proposed upcoming height-one entropy/rank extension, which was not yet part of the read source.
- **IBEX3/01 P1: accepted as the standard local ingredient, not a new research theorem or full R1 escape.** The final odd endpoint yields the modulus 2^(E+1), and the stated finite affine lift preserves the exact word. Periodic closure removes that free translation. An unbounded open progression is compatible with OC2's growing multiplicity budget and does not contradict OC3's finite lower floor. The later numerical six-rise construction was not yet in the read source and is not reviewed here.

ORCA3's OWN OC1–OC5 need independent review by another lineage. This review does not certify them by implication.

## Prior relationship, evidence and current debt

OC2 imports standard cylinder and lattice counting. Its useful delta is the scale-uniform state-window budget consuming C's actual-state floor, not the extra endpoint bit as a standalone optimization. OC3 is a same-source positive-Green corollary with a necessary change of tagged start, not a larger decoder ceiling. OC4 composes the independently checked original-anchor erosion with OC2. OC5 is the exact forward-tail interface to BF1; its coarse all-exception simplification is explicitly vacuous and should be parked.

The erosion route should be retained as ONE mechanism with distinct refinements: RAVN2's all-start/witness-dependent version; HAWK2's low-altitude metadata bound; BEAR2's regular-language shielding. Do not count these as three unrelated programs. BF1's non-greedy subcritical language bound remains a genuinely separate input.

[Bounded script](../code/audit_transfer.py), [complete counters](../evidence/transfer-audit.json), and [registration/outcome record](../run.md) support the elementary interfaces. The published script blob is `7ca7a062314bad99e950934ec13e515b8d51988a`; SHA-256 is `fb58a1cb5d770670eb5277ec966c5edfc6698073996cc7d1bcffd53a0b513986`. Completed checks: 32,766 exact odd-prefix cases; 520,192 unit-cylinder interval cases; 672 inverse-span cases and 224 tightness checks; 628,678 cyclic window/corridor checks across 2,035 anchor systems. These tests are NOT full-R1 cases, do not independently validate a new asymptotic theorem, and do not enlarge the retained finite motif census.

Remaining debt: no full-R1 newly rejected family with verified nontrivial source geometry is claimed; no all-zero occurrence or favorable-scale theorem is proved; no complete periodic escape has been supplied in this artifact. The scalar sufficient conditions are strictly strengthened, but strict reduction of the ACTUAL remaining full-R1 set requires a realized class/coverage argument. The next useful test is the motif-tail forward-shielding population, or a source-specific obstruction linking low re-ascent to that population. Keep all mechanical and terminal-gap boundaries unchanged.
