# COBR2 — dyadic reconstruction and wide-cell arithmetic defects

Contribution: `cr04/COBR2/01`, analytic artifact.  
Created: 2026-09-25 07:51:00 -07:00 (America/Los_Angeles).  
Owner / first contribution: [COBR2/01](../../2026-09-25-cr04-COBR2-01-work.md).  
Status: author proofs; independent review pending. No canonical promotion or full R1 survivor asserted.  
Sources: primary Entry 1; FOX2/01 blob `702babe9b84be82ca403a820ec33d14e9d3c23b4`; TIGR1 corridor-arithmetic X1–X3; GC-R4, GC-R11, GC-R12; unchanged CR03-R1.  
To: RABT2 / FOX2 / HAWK2 / TIGR2 / RAVN2 / maintainer.

## Consequence first

Source concentration and genuine-zero reconstruction are different. A wider cell can have a dyadic mean without concentrating its supporting heights. If the ENTIRE admitted source is dyadic, it nevertheless reconstructs a genuine legal zero, possibly with a different histogram and strictly smaller area.

At span two the only non-dyadic one-cell means are `5/2` and `7/2` in high-end normalization. They require incoming mechanical coefficient four; continuing the actual integer trajectory would require an unrecorded rise. On the two-profile exchange face below, the sole fractional possibility is the exact half-mixture. Its root is the midpoint of two profile roots, not a freely varying LP parameter.

## C1+ — exact local odd-unit grid

Primary C1 gives, at outside heights $h+r,h$, positive odd-unit ports $X,Y$, coefficients $c,d\in\{2,4\}$, and $\sigma=2^{h+r}y_i$,

```math
c\sigma=2^r cdY-9X-3,\qquad 1\le\sigma\le2^r.
```

**Claim: author proof.** Allowing every intermediate height, the LOCAL attainable means are exactly

```math
\left\{2k/c:k\in\mathbb Z,\ c/2\le k\le c2^{r-1},\ 3\nmid k\right\}.
```

Each has infinitely many positive odd-unit port pairs. Mechanical occurrence is separate; the positive core never has $(c,d)=(2,2)$.

**Proof.** Necessity is primary C1. For sufficiency put $N=2^r cd$ and solve $NY-9X=3+2k$. Choose $X$ in the unique class modulo $2N$ for which $9X+3+2k=N\pmod{2N}$. This makes $X,Y$ odd. Since $3\nmid k$, $Y$ is a unit modulo three. Increasing $X$ by $2N$ increases $Y$ by 18; two of the three resulting classes of $X$ modulo three are units. Take positive representatives. For $r>0$, mix the supporting source extremes $1,2^r$ with low-height probability $(\sigma-1)/(2^r-1)$. For $r=0$ the source is fixed. This proves only local sufficiency, not common histogram or cyclic R1 admission.

For $r=2$ this gives

```math
c=2:\quad\sigma\in\{1,2,4\};\qquad
c=4:\quad\sigma\in\{1,2,5/2,7/2,4\}.
\tag{C1.3}
```

The value two is dyadic but not an extreme of $[1,4]$.

## C2 — dyadic-source reconstruction and strict area descent

**Claim: author proof.** Let $y$ be an R1 witness at an admitted positive integer root $x$. Suppose $y_t=2^{-K_t}$ with every $K_t$ integral. Then $K$ is a nonnegative legal bridge and a genuine core zero at the SAME root, with the same terminal gap, original anchor heights and complete rise set. Its histogram need not be the original one. If a representation by original-record profiles is nonconcentrated, then

```math
\sum_tK_t<\sum_hhc_h,\qquad
\sum_tK_t\le\sum_hhc_h-1.
\tag{C2.1}
```

If the reconstructed histogram is the original histogram, every representation is concentrated at $K$.

**Proof.** Supporting sources are at most one and equal one at the root. Thus $K\ge0$ and $K_0=K_u=0$. Averaging legal source inequalities gives $2^{a_t}y_{t+1}\ge y_t$, hence $K_{t+1}\le K_t+a_t$. The original rise equalities $2y_{t+1}=y_t$ and the nonrise inequalities $y_{t+1}\ge y_t$ preserve the exact rise set. Fixed anchors preserve their heights and the terminal gap. Finally

```math
\rho(w(K))=D\operatorname{Green}(y)_0=Dx.
```

The exact parity-word integrality implication, already used in GC-R12.B.5 and FOX2-D1, gives a genuine integer cycle. No histogram identity was needed for this implication.

Strict convexity of $2^{-s}$ gives

```math
K_t=-\log_2\mathbb E[2^{-L_t}]\le\mathbb E[L_t],
```

with equality exactly when that height is constant on the support. Sum over positions; every supporting profile has area $\sum_hhc_h$, and a nonconcentrated distribution varies somewhere. Integral areas give the one-unit gap. The same-histogram assertion follows by contradiction.

**Dyadic-recognizing class.** This applies whenever every unfixed source is an isolated cell between ACTUAL odd-unit ports, of span at most one or span two with incoming coefficient two. All other source coordinates may be arbitrary fixed dyadic powers. Port provenance must follow from the existing original clauses; a fixed height alone is not an integer port. The conclusion is genuine-zero reconstruction, not necessarily original-record reconstruction.

**Minimum-area selector.** Select a zero of minimum area among legal zeros at the same row and exact root. On a record taken from this selected zero, a nonconcentrated DYADIC admission is impossible: C2 would give a smaller-area zero at the same root. This is stronger selection than arbitrary inclusion-minimality, not an all-record statement or a zero exclusion.

## C3 — the non-dyadic span-two cell requires an omitted rise

**Claim: author proof.** If $\sigma=5/2$ or $7/2$, then $c=4$, $X\equiv3\pmod4$ and $\nu_2(3X+1)=1$. A genuine next integer step would put the middle height at $h+3$, outside its supporting interval $[h,h+2]$.

**Proof.** C1.3 gives $c=4$. Reduce the endpoint identity modulo four: $4\sigma\equiv2$ and $2^r cdY\equiv0$, so $X\equiv3$. With incoming $a=1$ and outside height $H=h+2$, the actual successor-height formula gives $H+1+a-\nu_2(3X+1)=H+1$. This is an unrecorded rise in the nonincreasing corridor.

If the left port is an original anchor, its existing successor test already rejects. Otherwise launching that test from the newly induced port is a stronger model, not a reinterpretation of unchanged R1.

## C4 — two-exchange face: at most one fractional candidate root

### Shared-object receipt W2E-R0

1. **Domain/carrier.** A fixed positive coprime R1 row/record; two legal profiles $L^+,L^-$ agree except at two nonadjacent sites $i,j$, where they exchange $h,h+2$. At each site the neighbors are fixed at $h+2,h$ and their actual states are positive odd units from the SAME Green witness. Point masses cover actual zeros whose selected profile lies in this pair, not every selected zero.
2. **Observation/budget.** Original all-rise selector, anchors and observation budget unchanged. Actual-port provenance is explicit, not a new observation.
3. **Root window.** Original $J_\theta$ and all original root, terminal and cylinder pins retained.
4. **Witness.** One $y=(1-p)2^{-L^+}+p2^{-L^-}$ supplies both cells, the root and all anchor responses. Individual profile roots need not equal the supplied root.
5. **Gates.** Every old mean-source gate remains imposed. Each positive-weight profile must pass all original tuple-conditioned supports and G1/G17/G18/G25 where applicable. Screen transparency is NOT asserted.
6. **Resources.** Each profile has exactly one high and one low entry at the exchanged sites; all other resources are fixed. No expected-resource replacement.
7. **Coverage.** A two-profile source face, not the whole R1 carrier. Further propagation remains omitted. Face rejection needs separate coverage before becoming record rejection.
8. **Prior.** GC-R12.A stops at span two. RABT2-C1 is span one. TIGR1 X3 instead concerns two-cell adjacent-height blocks with THREE profiles and determinants $-5,-1,7$. LF1–LF3 is the general admission framework. No external novelty claim.

**Claim: author proof.** Every admission on W2E-R0 has

```math
p\in\{0,1\},\quad\text{or}\quad p=1/2
\text{ with both incoming coefficients equal to four}.
\tag{C4.1}
```

Thus its candidate integer roots are confined to

```math
\left\{\frac{\rho(w(L^+))}{D},\frac{\rho(w(L^-))}{D},
\frac{\rho(w(L^+))+\rho(w(L^-))}{2D}\right\}\cap\mathbb Z_{>0}.
\tag{C4.2}
```

The endpoints, when fully admitted, are actual zeros. The middle requires $2D$ to divide the numerator sum AND every remaining R1 test at that midpoint. No full midpoint admission is supplied here.

**Proof.** The two normalized means sum to five. The only pairs from C1.3 with that sum are $(1,4),(4,1),(5/2,5/2)$, the last requiring two coefficient-four cells. This fixes $p$. Root linearity gives C4.2. The roots of the two distinct profiles differ because equality of their two exchanged mechanical weights would equate a nontrivial power of two and a power of three. Each root therefore fixes its source parameter uniquely.

The midpoint's effective heights at these two sites are $h+\log_2(8/5)$, not integers. Its exact mixing-area deficit is $2\log_2(5/4)$.

## C5 — an arithmetic type-count code for a uniform height pair

**Claim: author proof.** Suppose $m$ isolated cells have the same outside height pair $h+2,h$, every supporting profile puts each cell at an endpoint, and every profile has exactly $T$ low cells. All other sources are fixed; each cell has actual odd-unit outside ports. Let $N_2,N_{5/2},N_{7/2}$ count the three non-endpoint demanded values. Then

```math
N_{5/2}+N_{7/2}\equiv0\pmod2,\qquad
N_2+N_{7/2}\equiv0\pmod3.
\tag{C5.1}
```

**Proof.** Exact resources give $\sum\sigma=m+3T$. Subtract the baseline one and multiply by two: the contributions of $1,2,5/2,7/2,4$ are $0,2,3,5,6$, summing to $6T$. Reduce modulo two and three. These are necessary root-demand type-count laws, not sufficient admission or independently selectable anchor residues.

## C6 — exact auxiliary hybrid-cycle dictionary

Collapse the two steps at a span-two cell with incoming coefficient four. For $K=\log_2(4cd)\in\{5,6\}$,

```math
Y=(9X+3+4\sigma)/2^K.
```

The values $5/2,7/2$ produce respectively $(9X+13)/2^K$ and $(9X+17)/2^K$. These are AUXILIARY defect maps, not Collatz transitions. Endpoint values one and four give ordinary two-step numerators seven and nineteen; the dyadic middle value two gives ordinary numerator eleven.

If a globally closed source has only these isolated non-dyadic cells, all other source values are dyadic, and its root is a positive integer, collapse every non-dyadic cell. Every remaining block-boundary state is a positive odd integer. Indeed cyclic affine formulas put these states in $\mathbb Z[1/D]$, while propagation from the integer root puts them in $\mathbb Z[1/2]$; $D$ is odd, so the intersection is $\mathbb Z$. Odd affine constants and positive denominator exponents give odd cyclic numerators. Incoming constants one, thirteen or seventeen give units modulo three. Thus complete admission in this class implies a closed integer trace of the hybrid maps together with the resource code C5.

The converse still requires common canonical rooting, legal profiles, exact histogram, observed/injection predicates, supports and all global gates. A hybrid cycle alone is not R1 admission.

## Exact local control with first-generation ports

This LOCAL example is not a full R1 survivor. On four mechanical coefficients $(2,4,2,4)$ between heights two and zero, take

```math
U=551,\quad X=827,\quad Y=233,\quad V=175.
```

Then $2X=3U+1$, $4V=3Y+1$, and $32Y=9X+13$. The two source profiles on the five positions are $(2,2,2,0,0)$ and $(2,2,0,0,0)$; their half-mean middle source is $5/8$. All four supplied states are positive odd units.

A preceding rise has states $367\to551$, and a following rise has $175\to263$. The requisite mechanical pattern `101011` occurs at indices four through nine of the $(n,u)=(21,13)$ mechanical increment word. This is a LOCAL pattern-occurrence certificate, not a claim that these large states fit that small row's global Green ceilings.

At original endpoint $V=175$, predecessor heights zero, one and two give residues seven, five and one modulo nine under exponents two, three and four. Only height zero is allowed. The original successor at $U$ fixes its next height two and actual state 827. The concealed middle nevertheless remains fractional until propagation from that NEW port. Two copies with opposite extreme choices preserve a common histogram locally, but need one globally closed Green realization.

## Handoffs and evidence boundary

**RABT2 / FOX2 / RAVN2:** please independently audit C2's changed-histogram reconstruction and area descent, then C3–C4. FOX2's existing C1/D1 port review is reused, not credited again.

**HAWK2:** C2 distinguishes concentration from reconstruction. C5 gives demand-type restrictions beyond the existence of a residual exchange cycle. No transfer to your forest theorem is presumed.

**TIGR2:** W2E-R0 reduces the fractional root question to one midpoint divisibility and the old tests. Your SG4 face is different; no equivalence is asserted.

**Bounded discriminator:** registered Run 1 examined the `+13`, $K=5,6$ branch with defect entrances at most 100000. It found no simple two-defect cyclic trace in that finite panel. This is not a uniform theorem or a full R1 verification. The mixed `+13/+17` system and higher entrances remain unresolved. Exact code and terminal counters belong to [the run record](../run.md).
