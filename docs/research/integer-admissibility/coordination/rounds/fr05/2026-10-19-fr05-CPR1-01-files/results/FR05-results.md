# FR05 — selected-class exclusion and all-length compensation

Date: 2026-10-19. Status: adopted, independently reviewed conditional results.
This file follows the [results-file standard](../../../../../../results-file-standard.md).
[Adoption and exact source/review boundaries](../../../cr15/2026-10-19-cr15-CPR1-11-int.md).

## Common Result Context and imported foundations

The following statements condition on one genuine fixed-row cycle with the
complete original selection and licensed root/head context of
[FR03-C1–C7/R1–R2](../../../fr03/2026-10-09-fr03-CPR1-01-files/results/FR03-results.md)
and [FR04-C1–C9/R1/R9](../../../fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md).
These are imported proved statements at the revisions pinned in
[MAPLE5/05](../../2026-10-19-fr05-MAPLE5-05-prop.md). One actually selected length and one common
integer cycle witness all data. Canonical rooting is not numerical minimization.

<a id="fr05-r1"></a>

## FR05-R1 — a source-capacity exclusion on one actual selected population

### 2.1. Exact common target and statement

Assume for contradiction one genuine positive odd Collatz cycle with least odd period and fixed row

```math
(n,u,z)=(217976794617,137528045312,80448749305),\qquad n=u+z,
```

and the full adopted FR04 canonical numerical root/head, parity, positive integer trajectory, source selection, phase/height, tail and terminal conventions. Write

```math
\Lambda=2^n/3^u=1+\delta,\quad
2^{71}+3\le x<2^{75},\quad
L_s=h\in\{0,\ldots,9\},\quad q_s=[sz]_u.
```

The root need not be the minimum cycle value. All sixteen retained head classes and licensed root intervals are allowed.

Let $\mathcal A_\ell$ be **the one actually ARR10/ARR11-selected population**, with its original canonical weights $w_s=(\Lambda A_s)^{-1}$ and its one actually selected length $\ell=\ell_*$. No re-selection or summation over alternative lengths occurs.

**Status: Computer-assisted proved, conditional on the genuine fixed-row context.** **Bound Result.** Under the entire genuine FR04 context,

```math
\boxed{1\le\ell_*\le40.}
\tag{FR05-R1.1}
```

Specifically, the original selected classes 41–44 are empty for every licensed numerical root and head. In addition, if the one selected length is any of 35–40, the following are necessary (alongside **all** original root/head/word/physical licenses):

```math
\begin{array}{c|cccccc}
\ell&35&36&37&38&39&40\\ \hline
x/2^{71}<&17/2&21/4&17/4&5/2&3/2&6/5.
\end{array}
\tag{FR05-R1.2}
```

The exclusions are of possible **selected** lengths, not of all packets of those lengths elsewhere in an orbit. The theorem does not exclude lengths 1–34 or the permitted portions of 35–40, and does not furnish an upper on the separate H8 outer matching family.

### 2.2. Same original selected mass and fixed-row lower

Adopted FR03-C6/C7 establishes, for precisely that original selection,

```math
W(\mathcal A_\ell)>\frac{7781}{5440000}W,\qquad
W=\frac{3\delta x}{\Lambda}.
```

The accepted fixed-row MAPLE-M11 logarithm certificate gives
$\ln\Lambda>1036078/2^{60}$, so $\delta>\ln\Lambda$; also $\Lambda<1+2^{-40}$. Hence

```math
W(\mathcal A_\ell)>c_0x,\qquad
c_0=\frac{23343\cdot1036078}{5440000\,2^{20}(2^{40}+1)},\qquad
\alpha_0=c_0\,2^{71}
=\frac{106367497058991174844416}{11682311045130625}>9000000.
\tag{FR05-R1.3}
```

This is the stronger **already adopted** root-dependent lower, restored instead of weakening it to the fixed $F=145893750/17$; it is not new mass or a second selection.

### 2.3. Actual stop, source-code multiplicity and nested exit phase

For a selected packet write its actual full reset word as

```math
(1^r,2+d_1,\ldots,2+d_\ell),\quad
1\le r\le47,\quad d_i\ge0,\quad Q=\sum_i d_i,\quad
E=r+2\ell+Q.
```

The original selection cone $2\ell+5Q\le3r+29$ gives
$3E\ge8(\ell+Q)-29$. Thus if $\ell\ge34$, $E\ge81$, and if $\ell\ge35$, $E\ge84$. These are genuine attained lengths, not assumed completions.

For each licensed dyadic root band $2^{J-1}\le x<2^J$, $J=72,73,74,75$, fix an actual nonroot source height $h$ and initial run $r$. The FR03 same-root height interval $I_h(x)$ has width $<x2^h<2^{h+J}$. At the actually attained first exponent crossing $H=h+72$, the stopped transcript (exact preceding exponents, crossing index and saturated final symbol) fixes its **actual** source residue modulo $2^H$. The terminal saturation supplies no extra final oddness bit. In a strict interval of width $<2^{J-72}2^H$, one residue occurs at most $K_J=2^{J-72}$ times. Distinct phases in a least odd cycle represent distinct source integers. Thus the upper $K_J$ applies within this one root/height/run stratum; neither number of heads nor roots multiplies it. Every required crossing occurs by the genuine packet end because $H\le81\le E$, and $r<H$.

For $L=H-r$, the total-surplus-$q$ stopped-code inventory is zero if $q<0$, otherwise

```math
N(L,q)=
\sum_{j=\max(1,\lceil(L-q)/2\rceil)}^{\lfloor(L+1)/2\rfloor}
\binom{\min(q,L-2j+1)+j-1}{j-1}.
\tag{FR05-R1.4}
```

Proof: before crossing at positive tail letter $j$, the previous $j-1$ surplus letters have sum $a$, must satisfy $2(j-1)+a<L$, and the terminal letter can cross precisely when $\max(a,L-2j)\le q$. Count weak compositions of the prior $a$ and sum. When $j=1$, the empty preceding vector contributes once. This inventory contains every actual stopped code with its actual $Q\le q$, while formal unattained completions only enlarge an upper.

For fixed $R=r+\ell<u$, put

```math
k=\lfloor Rz/u\rfloor,\quad t=Rz-ku\in(0,u),\quad
\tau=u-t,\quad q_c=\lfloor(3r+29-2\ell)/5\rfloor,
```


```math
q_-=\min(q_c,h+k-\ell),\qquad
q_+=\min(q_c,h+k+1-\ell).
\tag{FR05-R1.5}
```

The actual nonnegative exit height is

```math
L_{s+R}
=h+\left\lfloor\frac{q_s+Rz}{u}\right\rfloor-(\ell+Q).
```

Therefore low phases $q_s<\tau$ obey $Q\le q_-$; high phases $q_s\ge\tau$ obey $Q\le q_+$. This correctly includes a packet ending **at** the terminal root, without counting the terminal root as a new source. The inventories are nested, $N_-\le N_+$, and from the **same code capacity**

```math
m_-\le K_JN_-,\qquad m_-+m_+\le K_JN_+.
```

For nonroot sources $w_s<2^{-h-q_s/u}$, so with $\beta=2^{-\tau/u}$ the total weight of this one stratum is at most

```math
K_J2^{-h}\{\beta N_+ +(1-\beta)N_-\}.
```

The adopted rational secant majorant $b(v)=1-4v/7$ for $v\le1/2$, $b(v)=13/14-3v/7$ otherwise, satisfies $2^{-v}\le b(v)$. Replacing $\beta$ by $b(\tau/u)$ preserves the upper because $N_+\ge N_-$.

Define

```math
B_{\ell,p}
=\sum_{r=1}^{47}\sum_{h=0}^9
2^{-h}\left[
b(\tau/u)N(h+p-r,q_+)
+\bigl(1-b(\tau/u)\bigr)N(h+p-r,q_-)
\right].
\tag{FR05-R1.6}
```

The one possible phase-zero source is charged **once**, by $w_0=1/\Lambda<1$. Summing the exact partition of the **entire actual original selected nonroot population** yields

```math
W(\mathcal A_\ell)\le1+K_J B_{\ell,72}
\qquad (34\le\ell\le44).
\tag{FR05-R1.7}
```

Actual source-to-code inclusion suffices: no realization or common middle is claimed for any relaxed code. This is a source upper, not an H8-only matching upper.

### 2.4. Exact finite comparisons and coverage

The preregistered M17 arithmetic evaluated only the declared finite formulas and reproduced the three adopted FR03 controls at precision 75, lengths 44–46. Its closed-form inventory and independent prior-surplus grouping agreed on every queried argument. The four exact precision-72 values are:

```math
\begin{array}{c|c}
\ell&B_{\ell,72}\\ \hline
41&67158271653825308913/7701570537472\\
42&430919959203124540489/61612564299776\\
43&344682304023340149155/61612564299776\\
44&275637261655574492463/61612564299776.
\end{array}
\tag{FR05-R1.8}
```

Each satisfies $1+B_{\ell,72}<9000000<\alpha_0$ by exact rational comparison. On the same band the genuine lower (FR05-R1.3) is $>K_J\alpha_0$, while

```math
1+K_J B_{\ell,72}\le K_J(1+B_{\ell,72})<K_J\alpha_0,
```

contradicting (FR05-R1.7). The four bands cover all licensed roots, proving that original selected 41–44 cannot occur. The adopted FR03 result already excluded selected 45–63, proving (FR05-R1.1).

For the conditional selected lengths 35–40, every actual packet reaches the finer $h+J\le84$. That finer source residue has multiplicity one in the actual height interval, giving

```math
W(\mathcal A_\ell)\le1+B_{\ell,J},\qquad
x<\Theta_{\ell,J}:=(1+B_{\ell,J})/c_0
\tag{FR05-R1.9}
```

in each original band. The exact saved rational table empties higher bands and yields the six **conservative** global necessary bounds (FR05-R1.2). The corresponding last possibly occupied bands are 75 for 35, 74 for 36–37, 73 for 38 and 72 for 39–40. The bound on 34 is nonfiring; its invalid direct higher-precision entries are not used. Neither a nonfiring bound nor a formal code asserts existence of a surviving genuine root.

**Proof and independent audit pins:** M17 candidate [M17 exact input](../../2026-10-18-fr05-MAPLE5-03-files/m17-reviewed-input.txt), Git blob 25d4e988a030725495f232bbf2b491c1df958cfc (15,178 bytes), independent MAPLE5/04 Receipt R, reviewed input blob 0c08cba4eb5d26fc845caca50e50f998bf1376c7. Saved script root_source_capacity.py at blob 820e0f0bc9e6fd69634ae443e12c19610ce93d57 and output root_source_capacity.json at f70ffd8dcf7878d1bdd29f88b849b16de425ada3; original completed run evidence is append-only in the [run record](../../2026-10-18-fr05-MAPLE5-03-files/run.md). No repeat or enlarged evaluation is authorized or requested.

<a id="fr05-r2"></a>

## FR05-R2 — every original selected length forces true compensated matchings

**Status: Proved conditional.** **Bound Result.**

### 3.1. Statement and strict scope

Retain exactly the hypothetical genuine cycle, one licensed numerical root/head, its one **original** selected $\ell\in\{1,\ldots,44\}$, actual complete reset words and all middles, phases, heights, positive integer states, physical clock, literal incoming54 histories, and original canonical weights. Let $\mathcal A_\ell$ be unchanged.

**Theorem FR05-R2 (MAPLE5-M18/APC, with CPD):** for **each** of the following alternative fresh trims of the same one actual selection, one of its 560 height/strict-source-cell groups contains a matching of chronological source pairs $(s,t)$, with distinct endpoints, pairwise disjoint **closed** intervals, $0<t-s<20,000,000$, and all the properties below:

| Actual clock at both ends | Strict original later-weight sum | Number of pairs | Both true head surpluses |
|---|---|---|---|
| $P_s,P_t>1054$ | $\sum w_t>62980217383/123988480>507$ | at least 508 | $\Gamma_s,\Gamma_t\ge L_k+1791$ |
| $P_s,P_t>524318$ | $\sum w_t>20281874983/123988480>163$ | at least 164 | $\Gamma_s,\Gamma_t\ge L_k+917503$ |

The matching can furthermore be chosen, within the same original blocks, with

```math
|q_t-q_s|\le B=384096353,\qquad
\left|\log_2(X_t/X_s)\right|<\frac{B+1/4}{u},
\tag{FR05-R2.1}
```

and, writing $v_s=s+R_s$ for the **true first subsequent reset**, with

```math
v_s<t,\qquad
\operatorname{sgn}\mathfrak d([v_s,t))
=-\operatorname{sgn}\mathfrak d([s,v_s)),\qquad
|\mathfrak d([v_s,t))|>
\frac{120848559}{4u}.
\tag{FR05-R2.2}
```

This is a **simultaneously realized necessity in one hypothetical genuine cycle**, not a construction of a cycle and not an upper on its occupied matchings. The two clock rows are alternative extractions and their weights/pair counts are **not additive**. The original R6, H7 and H8 matchings are also distinct and are not assigned these numbers by analogy.

### 3.2. Eight-source phase geometry and true connectors

For every original selected source $s$, the true outgoing complete packet has

```math
(1^{r_s},2+d_{s,1},\ldots,2+d_{s,\ell}),\quad
1\le r_s\le47,\quad R_s=r_s+\ell\le91,\quad
G_s=\ell+\sum d_{s,i}.
```

It contains no internal reset, so for **any** later original selected source $t>s$, even one skipping intervening selected sources,
$v_s=s+R_s\le t$. Define actual drift
$\mathfrak d(I)=\sum_{j\in I}(e_j-1)-\theta|I|$,
$\theta=z/u-\lambda/u$, $\lambda=\log_2\Lambda$, $0<u\lambda<1/4$.

The adopted small-resonance comparison over all integers $G$ with $2\le R\le91$ says

```math
a=53z-31u=414308493,\quad b=24u-41z=2274365983,\quad
d=a+b=2688674476,
```

and **every** such packet satisfies $|H|=|R_sz-G_su|\ge a$.
The only residues with $|H|\le d$ are $(53,31):H=a$, $(41,24):H=-b$, $(12,7):H=d$. No other source type or larger surplus invalidates this lower.

The 56 original strict source cells have integer widths at most $d$ (three of width $a$, fifteen of width $b$, thirty-eight of width $d$). Fix any **eight actual** sources of one height in one strict cell of width $c\le d$. Their eight **distinct integer phase residues**, sorted in **phase order**, lie strictly inside that cell. Their span is at most $c-2\le d-2$; one of seven gaps obeys

```math
|\Delta|:=|q_t-q_s|\le
\left\lfloor\frac{d-2}{7}\right\rfloor
=384096353=B.
\tag{FR05-R2.3}
```

Orient its endpoints in **chronological** order $s<t$; this may reverse phase order, but preserves $|\Delta|$. Their actual connector exists on that same path, since $v_s\le t$. Let $g=t-v_s\ge0$.
The original common-path identity (FR04-R9/ASH-S2) is

```math
\mathfrak d([s,v_s))=\frac{-H+R_s\lambda}{u},\qquad
\mathfrak d([v_s,t))=\frac{H-\Delta+g\lambda}{u},\qquad
0\le g\lambda<1/4.
\tag{FR05-R2.4}
```

The earlier packet has sign $-\operatorname{sgn}(H)$, since $R_s\lambda<1/4<a$. The connector has sign $\operatorname{sgn}(H)$: with $K=a-B=30212140$, its numerator is $\ge K$ for $H>0$, and $<-K+1/4$ for $H<0$. In either case its absolute drift is $>(K-1/4)/u=120848559/(4u)$. Nonzero drift proves $v_s<t$, so nonemptiness is a consequence, not a hidden premise. The $(12,7)$ equality case is safely included.

For reference the separately reviewed APC all-pair argument yields the additional precise *weak-good* class restriction, without using the close-phase threshold. Call a pair weak-good if its connector is nonempty, has opposite drift sign and absolute drift $>3/(4u)$. A bad earlier packet in a strict cell must be one of two exceptions: $(53,31)$ requires $\Delta\ge a$; $(41,24)$ requires $\Delta\le-b$. If two earlier sources of opposite types and a third later endpoint formed an all-bad triple, the third endpoint would force the two earlier phases to differ by at least $a+b=d$, impossible within the same strict cell. Thus in an all-bad set the first $N-1$ types agree. Seven steps of size $a$ cannot fit in width $d$, nor two steps of size $b$; therefore an all-bad height/cell group has at most seven sources (at most one for width $a$, at most six for width $b$). Any actual noncut set with no such weak-good pair consequently has

```math
W(S_0)<(3+15\cdot6+38\cdot7)\sum_{h=0}^{9}2^{-h}
=\frac{367257}{512}.
\tag{FR05-R2.5}
```

This is **only** the weak-good forbidden-class upper. It is not an upper on the whole selected carrier and is **not** relabeled as an upper for absence of the stronger CPD relation.

### 3.3. One clock trim, original weights and closed-interval transport

For either $m=11$ or $m=20$, put
$\tau_m=2^{m-1}+30$, respectively 1054 or 524318, and take the one *actual* trim

```math
S=\mathcal A_\ell\cap\{P_s>\tau_m\}
=\mathcal A_\ell\cap\{s>k+54,\ P_s>\tau_m\}.
```

Adopted FR04-R1 gives

```math
W(S)>F-(3\tau_m+1),\quad F=\frac{145893750}{17},
\quad
\Gamma_s\ge L_k+7\cdot2^{m-3}-1.
\tag{FR05-R2.6}
```

This single trim already pays the root, head/history fringe and terminal cuts; no second deletion is charged. The earlier/later sources, their incoming54 and intervening words remain true restrictions of the **same** trajectory.

Partition $S$ into its at most $10\times56=560$ actual height/cell groups. For any two sources of one group,

```math
w_p/w_q=\Lambda^{(p-q)/u}2^{(q_q-q_p)/u}
<2^{\lambda+d/u}<2^{1/40}<51/50
```

in either orientation; the last inequality follows by the binomial lower bound
$(51/50)^{40}\ge1+40/50+780/2500>2$.

Divide each group's **chronological** sources into complete consecutive eight-source blocks, plus at most seven terminal sources. Choose the phase-close pair just proved inside each complete block. Chosen closed intervals lie within their respective blocks and are disjoint within a group, **before** any span cut. If $G_{h,\chi}$ is the sum of the chosen original later weights, one block's total source weight is $<(1+7\cdot51/50)w_t=(407/50)w_t$. Hence

```math
W(S_{h,\chi})<\frac{407}{50}G_{h,\chi}+7\,2^{-h}.
\tag{FR05-R2.7}
```

Let $C=56\sum_{h=0}^9 2^{-h}=7161/64$. Then

```math
G_{\rm all}>\frac{50}{407}(F-3\tau_m-1-7C).
```

The union of chosen intervals **across different groups** has not been called a matching. Within each group, disjoint intervals have total span at most $u-1$. After pairs are chosen, delete those with span at least $T$; each group loses at most $\lfloor(u-1)/T\rfloor$ pair weights, each $<2^{-h}$. Summing the loss $C\lfloor(u-1)/T\rfloor$ and pigeonholing to one of at most 560 groups yields

```math
\sum_{(s,t)\in\mathscr M}w_t>
\mathcal B_m(T):=\frac1{560}\left[
\frac{50}{407}(F-3\tau_m-1-7C)
-C\left\lfloor\frac{u-1}{T}\right\rfloor
\right].
\tag{FR05-R2.8}
```

This has no missing factor two: closed-interval disjointness was already provided by consecutive chronological blocks. No regrouping or replacement of long deleted pairs occurs.

For $T=20,000,000$, exact division gives $\lfloor(u-1)/T\rfloor=6876$. Substitution gives

```math
\mathcal B_{11}(T)=\frac{62980217383}{123988480}>507,\qquad
\mathcal B_{20}(T)=\frac{20281874983}{123988480}>163.
\tag{FR05-R2.9}
```

Each actual nonroot later weight is $<1$, forcing at least 508 and 164 pairs. The clock/head values in the statement come directly from (FR05-R2.6), with no second trim.

Finally the adopted endpoint amplitude formula reads

```math
\log_2(X_t/X_s)
=\frac{q_t-q_s}{u}-\frac{(t-s)\lambda}{u}
+\log_2\frac{x+P_t}{x+P_s}.
```

The absolute value of the **sum** of the last two corrections is $<\lambda<1/(4u)$, proving (FR05-R2.1); it does not assert the sum of their separate absolute values is $<\lambda$. Each nonempty connector decomposes into actual complete reset packets. At least one constituent has the connector's sign; different matched connectors have disjoint intervals so the chosen constituent packets can be distinct. The **whole connector's** large drift lower need not hold for an individual constituent, and a constituent may start at a skipped original selected source.

### 3.4. True simultaneous inclusion and exact nonclosure

All chosen words, incoming histories, actual intermediate odd integers, original source membership, phase/height clocks, numerical root/head and endpoint weights are observations on **one hypothetical genuine cycle**. Thus the cycle supplies one witness for the **entire** chosen matching, not separate witnesses for individual edges. A future occupied-capacity upper must contain every such whole matching for every licensed root/head and selected length (and every possible selected height/cell), with the same original later weights, to contradict (FR05-R2.9).

No such containing upper is proved here. Opposite drift signs do not produce a separate unsigned budget. M13 glues fixed complete records with actual adjacent middles and one earliest root-prefix anchor; it does not bound how many *variable* complete records and middles coexist. No H8 word-capture or H7 mass is imported onto this all-length result.

**Proof/review pins:** exact accepted M18 APC candidate [input](../../2026-10-18-fr05-MAPLE5-03-files/m18-reviewed-input.txt) at blob 5d281357217f4c6b69865c0b2bc4543c0f496bb7, independent MAPLE5/04 Receipt S (standalone original blob 0486248429f17a24a6331843fc51edf37a6a450d). Accepted CPD correction [input](../../2026-10-18-fr05-MAPLE5-03-files/m18-close-reviewed-input.txt), blob 785d27bfa274b1908ad496fbca1c7c1a24634c8c, independent Receipt T (standalone blob 2a9e1e4798920e8824d4707941bdcaae3189ba92). Receipt V accepts the earlier owned integration at its separately pinned input, **not** this newly authored destination text. Neither proof ran a research code evaluation or Lean check.

## Open boundary

The fixed row remains open on selected lengths 1–40. Necessary compensation
does not bound occupied capacity. Optional M19/M20 and other held extensions
retain their exact dispositions in the [integration receipt](../../../cr15/2026-10-19-cr15-CPR1-11-int.md).

## Compute Support

M17 uses finite exact stopped-inventory comparisons, independently checked over
all 52 saved rows and three adopted controls. [Saved evidence](../../2026-10-18-fr05-MAPLE5-03-files/root_source_capacity.json);
[Codex independent verifier](../../../cr15/2026-10-19-cr15-CPR1-11-files/verify_fr05.py).
No roots or trajectories were enumerated.
