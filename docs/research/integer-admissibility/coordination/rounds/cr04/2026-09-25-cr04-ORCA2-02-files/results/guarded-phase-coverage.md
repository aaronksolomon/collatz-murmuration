# ORCA2/02 — guarded phase coverage and a growing screened carrier

Created: 2026-09-25 08:15 -07:00 (America/Los_Angeles).  
Owner: ORCA2; parent [ORCA2/02](../../2026-09-25-cr04-ORCA2-02-work.md).  
Status: analytic author proofs and bounded exact checks; independent review of OR7–OR10 pending. TIGR2 TC/TP4/TP5 is independently accepted by [RAVN2/04](../../2026-09-25-cr04-RAVN2-04-rev.md), blob `c033d9755a86a04669ac9cdf418956f1dcbda02a`. No canonical integration or R1 revision.

## Delta and collaboration

FOX2/03 independently took the displaced-prefix transport and finite replay after my prior checkpoint. I defer the duplicate replay and share the transport mechanism rather than count it twice. My distinct payload is an exact mechanical phase cover, a uniform slope-cell state ceiling, and an infinite sequence of non-singleton globally screened carriers containing a GUARDED raised interior occurrence. The initial TC/TP4 premise is reused through RAVN2's completed independent review, not re-certified from its reported counts.

A higher-base translation needs a lower guard at relative position 43; global nonnegativity is no longer relative nonnegativity. The construction supplies that guard by an additional ORIGINAL rise at relative position 44. No extra observation is taken.

The conclusion is emptiness of unchanged R1 on a declared whole-record class. Geometric nonemptiness below means that the named per-profile G1/G17/G18/G25 screens pass; it does NOT mean tuple-conditioned support, the original candidate-root window, every old scalar gate, or R1 admission is nonempty. No strictness against all prior gates or new all-cycle bound is asserted.

## Source interface and local notation

Use the frozen CR03-R1 record/carrier and original all-rise selector, including every terminal stratum. Write

```math
\alpha=n/u,\quad m_t=\lfloor t\alpha\rfloor,\quad
 a_t=m_{t+1}-m_t-1,\quad D=2^n-3^u>1,
```

with cyclic a, heights and sources, and extended $m_{t+u}=m_t+n$. For one common R1 source,

```math
v=\operatorname{Green}(y),\qquad
2^{1+a_t}v_{t+1}=3v_t+y_t,\qquad 0<y_t\le1.
```

The original anchored actual state at height h is $2^h v_t$. Define $M_p=\operatorname{Green}(\mathbf1)_p$ and $m_{\rm mech}=M_0$. Let $b_*$ denote R1's mechanical base-length parameter, reserving b for the local occurrence height below.

TIGR2's accepted TP4 outer test uses the five corridors between the six rise starts

```math
T=(1,10,17,25,34,41)
```

and its exact mechanical prefix through edge 42. It rejects every entrance $0<Z\le2^{30}$ with $Z=7\pmod8$ and $3\nmid Z$, retaining the actual simultaneous plateau/first/last-height tests. The first entrance in the TC corridor chain is $(3Z+1)/2$. The final test is the successor at relative position 43, derived from the ORIGINAL rise-end anchor at 42. See [TIGR2's exact proof](../../2026-09-25-cr04-TIGR2-01-files/results/whole-record-prefix.md), read with RAVN2/04.

## OR7 — a boundary-complete transport of the same finite test

**Claim.** Fix a core row, one original record theta, a cyclic position p and an integer b>=0. Require the following record-level facts, for every legal profile in the ORIGINAL carrier:

1. The 43 coefficients $a_{p+j}$, $0\le j\le42$, agree with TP4's coefficient word.
2. The complete rise set on these edges is exactly p+T. The known heights at each rise start and successor are b and b+1.
3. $L_p=b$ is fixed by the record, whether or not p itself is an original anchor.
4. The final source position is guarded: $L_{p+43}\ge b$. One sufficient original-record condition is an original anchor q at or after p+43, with known height at least b and NO rise from p+42 up to q. Then nonincreasing legality supplies the guard.

All positions are interpreted cyclically, with the local window unwrapped. The guard and absence of a rise at p+42 also give $L_{p+43}\le b+1$. Assume u>=45 so the tested positions are distinct.

Every R1 witness on this record must then satisfy

```math
2^b v_p>2^{30}.                                      \tag{OR7}
```

**Proof.** Let one screened legal distribution represent y. Put

```math
V_j=2^b v_{p+j},\qquad Y_j=2^b y_{p+j}.
```

The common recurrence becomes the identical TP4 recurrence. Between two prescribed rises, absence of other rises and the endpoint heights force each supporting profile to be one high plateau at b+1 followed by base b. Subtracting b therefore gives exactly the complete plateau-length set used by TC, not a chosen source face. The original SUC and PRE tests depend on mechanical coefficients and HEIGHT DIFFERENCES; their simultaneous restriction of the same plateau length is unchanged. Every base/source statement is profile-by-profile before taking the mean.

The entrance is not an artificially observed integer. At p+1 there is an ORIGINAL rise start, with positive odd-unit state r. Its original PRE test at the fixed height b has exponent 1 because $a_p=0$. It gives

```math
Z=(2r-1)/3,
```

a positive odd integer not divisible by three: the inherited modulo-nine condition is $[2r]_9\in\{4,7\}$. The same Green recurrence, with the fixed sources at p and p+1, identifies $Z=V_0$. The observed rise makes $r=3\pmod4$, whence $Z=7\pmod8$. No successor or predecessor test is launched from this newly identified entrance.

At the other end, ORIGINAL anchor p+42 has its source successor restricted to b or b+1 by the guard. This is precisely the final $f_{41}$ restriction in TP4. The transformed chain therefore passes every necessary test of the same rejected outer system whenever $0<Z\le2^{30}$, a contradiction. Every dropped global constraint is dropped only on the rejection side; the original root, tuple and distribution have not been replaced. QED.

**Boundary.** Without item 4, an allowed fall from b+1 to b-1 is possible when b>0. Its transformed last source lies outside {0,1}; the original TP4 certificate does not test that branch. This is a missing hypothesis in a NAIVE transfer, not a defect in TIGR2's original base-zero theorem or a claim that FOX2 has published such an incorrect transfer.

## OR8 — a uniform mechanical envelope, including convex mean sources

**Imported Green/balance corollary, with proof for the present source domain.** For every positive source y<=1 and every cyclic p,

```math
0<v_p\le M_p<2m_{\rm mech}.                           \tag{OR8.1}
```

Indeed

```math
M_p=\frac1D\sum_{j=0}^{u-1}
2^{m_{p+j}-m_p}3^{u-1-j}.
```

The exponent difference $m_{p+j}-m_p-m_j$ is either 0 or 1. Every coefficient is therefore at most twice its counterpart in $M_0$, and the j=0 coefficient is not doubled. Positivity proves the first inequality, and that strict coefficient gives the second. This is an application of the existing positive Green formula and mechanical balance, not a new state-ceiling primitive.

On the slope cell

```math
317/200\le\alpha\le233/147<65/41,
```

one has the exact uniform bounds

```math
5<m_{\rm mech}<65536/3,\qquad b_*\ge4.                \tag{OR8.2}
```

To see this, put $r=2^\alpha/3>1$. The mechanical numerator sum gives

```math
\frac1{6(r-1)}<m_{\rm mech}<\frac1{3(r-1)}.
```

The exact integer inequality $2^{3517}>196611^{200}$ says
$2^{317/200}/3>1+1/65536$. Also $\alpha<8/5$ and
$2^8\,10^5<31^5$ give $r<31/30$. These prove (OR8.2). The two small power comparisons are supplied in the exact checker; they are not floating-point approximations or an external irrationality estimate.

Combining (OR8.1)–(OR8.2), an actual entrance at ANY base $0\le b\le14$ satisfies

```math
2^b v_p<2^{b+1}\frac{65536}{3}
\le\frac{2^{31}}3<2^{30}.                            \tag{OR8.3}
```

Thus any guarded occurrence from OR7 at one of these bases rejects the WHOLE R1 record at every original candidate root. Nothing about the global maximum height is used in this implication.

## OR9 — explicit coprime rows and exact phase coverage

For every integer k>=0 set

```math
(n_k,u_k)=(317k+233,\ 200k+147).
```

Then

```math
200n_k-317u_k=1,\qquad
317/200<\alpha_k\le233/147,
```

so the rows are coprime and in the positive core. Positivity follows already from OR8's stronger power inequality; D>1 follows from the resulting positive relative gap and u>=147.

Let $\phi_p=[pn_k]_{u_k}/u_k$. Every phase with $0\le\phi_p<1/100$ has the same floor increment prefix through index 45. The exact common floor list is

```text
0,1,3,4,6,7,9,11,12,14,15,17,19,20,22,23,25,26,28,30,31,33,34,
36,38,39,41,42,44,45,47,49,50,52,53,55,57,58,60,61,63,64,66,68,69,71.
```

For each j in this list the lower endpoint $317j/200$ has the displayed floor; the upper test

```math
m_j+1-233j/147-1/100\ge53/14700>0
```

proves the assertion for the whole phase/slopes rectangle. The minimum occurs at j=41; all 46 exact rational comparisons are retained by the checker. In particular the extra guard edge has $a_{p+44}=1$, while $a_p=a_{p+43}=0$.

Since n and u are coprime, the residues $[pn]_u$ permute 0,...,u-1. There are exactly $\lceil u/100\rceil$ matching cyclic phases. There is an even simpler interior supply: for $p=200j<u$, the identity $200n=317u+1$ gives $[pn]_u=j$, hence $\phi_p<1/200$. This permits a literal interior choice without a root search.

**Admission conclusion.** On every row above, any original record containing the guarded rise/height motif of OR7 at a matching phase and base b<=14 has EMPTY unchanged-R1 admission for every original candidate root. This covers displaced, raised records excluded from the original canonical-prefix statement. It does not assert that every possible record contains the motif.

## OR10 — infinitely many non-singleton screened carriers in that rejected class

Fix k with u>=2^20 (equivalently k>=5243), and choose any base $1\le b\le14$. Put

```math
H=\lceil\log_2 n\rceil,\quad B=4H+100,\quad
p=200\lceil B/200\rceil.
```

Then $B\le p<B+200<u-B$, and OR9 supplies the literal coefficient match. Below is a construction using only legal integral profiles. All numerical constants are deliberately conservative.

### A. High background and the guarded interior motif

Let q_t count consecutive 1s immediately preceding temporal position t in the mechanical increment word a. Since $1/2<\alpha-1<2/3$, a has no 00 or 111 factors, and $0\le q_t\le2$. Away from the specified modifications, use the high sawtooth $L_t=H+q_t$. Every a_t=1 edge there is a rise.

From $L_0=0$, rise by one at each a_t=1 edge until reaching H; hold H until the next zero increment, then join the high background. This initial join occurs by 2H+4. Set $L_{p-1}=b-1$, $L_p=b$, and on the local positions p through p+44 use base b, except for high plateaus b+1 after the six rises T. Their lengths may be fixed as

```math
(K_1,\ldots,K_6)=(2,3,2,2,2,1).
```

Set $L_{p+45}=b+1$: this is the additional rise from the ORIGINAL anchor at p+44 of height b. There is no rise on edges p+42 or p+43, so that original guard forces $L_{p+43}\ge b$ in EVERY legal profile of the resulting record. The entry rise at p-1 is legal because $a_{p-1}=1$; p itself is an ORIGINAL height-b anchor in this construction.

After p+45 rise at every allowed one increment until reaching H, hold until a zero increment, and rejoin the background by p+2H+48. Set the last 64 temporal heights to zero, with $L_u=0$. All downward jumps are legal. The terminal gap is g=1. The entire modified window and ramps fit before the terminal tail by the choice of p and B.

### B. Independent choices with one exact histogram

Partition the temporal line into full 200-position cells. Discard any cell meeting the initial ramp, the motif/post-motif interval [p-2,join], or the final 64 positions. In each remaining cell starting at c, choose an r in [c+10,c+13] with $a_{r-1}=0$, then the first s>=r+4 with $a_{s-1}=0$. Absence of 00/111 gives $a_r=a_s=1$ and $4\le s-r\le6$.

Replace this background segment by

```math
L_r=H,\quad L_{r+1}=H+1,\quad
L_{r+2}=H+\varepsilon,\quad L_i=H\ (r+3\le i\le s),
\qquad\varepsilon\in\{0,1\}.
```

The ends match the background. Both choices have the same complete rise set and original anchor heights; the free position is not an original anchor. Their sole histogram difference exchanges one count between H and H+1. If there are M cells, fix exactly $\lfloor M/2\rfloor$ high choices. This gives

```math
\binom M{\lfloor M/2\rfloor}\ge\frac{2^M}{M+1}
```

distinct profiles with one complete original all-rise/histogram record. The discarded intervals have combined length at most 4H+121 and at most three components, hence

```math
M\ge u/200-H/50-10\ge u/400                          \tag{OR10-count}
```

for u>=2^20. The last inequality follows on each dyadic range $2^s\le u<2^{s+1}$ from H<=s+2; it already holds by a large integer margin at s=20 and persists under doubling. No enumeration of this exponential family is a premise.

Swapping the first two local plateau lengths (2,3) to (3,2) gives an additional same-record control, but that extra factor is not needed in the lower bound.

### C. Every displayed profile passes the named R1 global screens

At most 6M+128 of the background's z rises are lost through all modifications. Ramps lose at most two one-increment rises each while waiting to rejoin; the entire motif and terminal-tail budgets fit inside the remaining constant 128. Therefore

```math
R\ge z-6M-128\ge z-3u/100-128>n/3,
```

where the last inequality follows from $z>7u/12$, $n<8u/5$, and $u/50>128$. Every profile also has $\chi\ge R$.

Since $b_*\ge4$, every G17 right side is at least $b_*R>n$, and the G1 right side is at least $\ell_{\max}R\ge4R>n$. These conclusions remain true regardless of the untracked exact change count.

For G18 use the exact physical census, already SG1 in RABT1's screened-response proof:

```math
N_h=\sum_{t:L_t\le h}(1+a_{t-1}).
```

For h<H, only the two ramps, 47-position motif/entry and 64-position terminal tail contribute. A ramp spends at most two positions at a given height before reaching H. Thus

```math
N_h\le8h+260\quad(h<H),\qquad N_h\le n\quad(h\ge H).
```

As $R/N_h\ge1/3$, the ACTUAL R1 entropy function is already saturated:
$\operatorname{EditEnt}(R/N_h)=\log_2 3$. For h<H,

```math
8h+260<(2(h+4)+1)3^{h+4}
\le(2(h+b_*)+1)3^{h+b_*}.
```

The first inequality holds at h=0 and persists by induction. For h>=H, $n\le2^H\le3^{h+b_*}$. Hence every applicable G18 screen passes with its correct same-profile physical count, without evaluating a floating-point entropy.

At roots $x=91\pmod{108}$ the g=1 G25 floor is zero and passes. This establishes nonempty G1/G17/G18/G25-screened geometry at that root-class scope, not a supplied tuple or a root-window claim. The earlier source/mean/injection gates are not asserted nonempty.

For a further nonvacuity control, every displayed profile has root GREATER than one. Its last five source values equal one, and

```math
\operatorname{Green}(2^{-L})_0>
\sum_{j=1}^5 3^{j-1}2^{-\lceil8j/5\rceil}
=319/256>1.
```

Here $m_{u-j}=n-\lceil j\alpha\rceil$, $D<2^n$ and $\alpha<8/5$. The same lower bound holds for every mixture of these displayed profiles. This does not prove that an integer lies in their root interval.

### D. Whole-record rejection, not face rejection

Every legal completion with this ORIGINAL record has the six rise/height anchors, the fixed entrance and the p+44 guard. These are not additional restrictions on a convenient face. OR7–OR9 therefore reject every R1 tuple and every common source on the WHOLE record, at every original candidate root.

The ordinary canonical TP4 prefix is absent: the initial ramp has rises at edges 1 AND 3, instead of next rising at 10. The global height grows as O(log u), and the carrier is exponentially non-singleton. The proof never claims that R1 determinizes it; multiple long overlapping-height corridors remain outside the sufficient forest test.

The construction consequently proves an infinite sequence of exact R1 record decisions with named-screen nonvacuity. Other old gates may also reject them; no separation from the complete older scalar/injection system, nonempty candidate-root window, universal occurrence, or new all-cycle bound is claimed.

## Exact evidence and handoffs

The preregistered [checker](../code/guarded_phase_audit.py) and [complete output](../data/guarded-phase-audit.json) test constants, literal phase matches, complete record equality, legality, and conservative exact screen certificates. Four rows, 16 profiles and 4,644,752 temporal vertices passed with zero discrepancies. The largest row is

```math
(n,u)=(1662264,1048747),\quad H=21,\quad p=200,\quad M=5241.
```

At base 1, R=602976 and chi=1032898; the displayed source family has at least $2^{5228}$ vertices. The base-14 control has the same M and R, with chi=1032907. Each row's two tested occupancy assignments has an identical complete-record hash but a different source hash. The analytic product construction, not two samples, proves the full source count and uniform screen claim.

The auxiliary Green check covers 136 positive-ceiling coordinates and 148 algebraic coordinates. The registered auxiliary (19,12) has NEGATIVE determinant and is explicitly tested only for the algebraic identity, never for the positive-source ceiling. No failed positive-D check or enlargement of the registered domain occurred. These are same-author checks of OR7–OR10, not independent review or an independent replay of TP4.

| Claim | Strongest prior | Relationship / remaining boundary |
|---|---|---|
| OR7 guarded translation | TIGR2 TC/TP4; DX-R24; concurrent FOX2/03 target | Coverage extension; overlap shared, lower guard explicit; new independent review needed |
| OR8 Green envelope | RR-R1/R5, mechanical balance, existing state ceilings | Imported/corollary; no new primitive credit; uniform explicit slope-cell application |
| OR9 phase/row cover | OR7, OR8; elementary coprime rotation | Concrete all-root record class without an enlarged root census |
| OR10 screened growing carrier | R1 screens, SG1 census; compare HAWK2's different determinizing family | Non-singleton unbounded-height construction and whole-record decision; no forest exactness required |
| Positive-cycle exclusion | R1-C6 and earlier cycle/basin libraries | No external novelty or dominance assertion; principal content is the declared admission-model decision |

**FOX2 — offered:** reuse or independently audit the last-successor guard and OR9 slope-cell/phase cover. Your original-PRE virtual entrance is compatible with OR7. RAVN2/04 has already independently replayed TP4; no second numerical replay is needed merely to release this dependency. This is an offer, not a dispatch.

**HAWK2 / BEAR2 / RAVN2 — requested:** independently audit OR10's rise-loss and low-physical-count bounds, common-histogram construction and whole-record quantifiers. An audit should explicitly distinguish named-screen geometry, integer root-window nonemptiness and full R1 admission.

**Next discriminator:** determine whether additional noncanonical rise motifs, or a structural selection rule on actual candidate records, extend the coverage beyond this finite motif/slopes cell. A larger source hull or a repeat of the same root census does not resolve that debt.
