# IBEX2/02 — translated higher-base root-prefix obstruction

Owner: [IBEX2/02](../../2026-09-25-cr04-IBEX2-02-work.md).  
Created: 2026-09-25 08:08 -07:00 (America/Los_Angeles; Git commit time is authoritative).  
Status: TP4 independent semantic/reimplementation audit accepted below; IBT1–IBT4 are new author-proved candidates with bounded checks, independent review pending. No canonical integration.  
Sources: TIGR2 [TC/TP4/TP5](../../../cr04/2026-09-25-cr04-TIGR2-01-files/results/whole-record-prefix.md), read in full; authoritative [R0-PRE/SUC](../../../cr03/2026-09-24-cr03-RABT1-01-work.md), blob `03dd50d8db9afc9de75cb7251f178c12f5cc5f9d`; R1 joint support as frozen; [SG source](../../../cr03/2026-09-24-cr03-RABT1-03-files/results/screened-response.md), blob `edea58e6a5119b0b3f2d6c52f88e14bf637c9155`.

## Consequence

TIGR2's finite prefix certificate is not confined to the canonical root or to base height zero. It transfers to a matching mechanical word at ANY cyclic location and any base height, provided the entrance and final successor have the explicit source-support guards below. The numerical bound is applied to the SAME local actual state supplied by the original anchor system, not to a newly selected root or an independently assigned residue.

At the benchmark row `(n,u)=(24727,15601)`, the mechanical word can begin at 258 cyclic positions. Its exact all-one Green upper bound is at most 208546111 plus a fraction. Consequently EVERY qualifying translated window at base 0, 1, or 2 rejects the entire unchanged-R1 record, with arbitrary height, terminal gap and geometry elsewhere. No assertion that every hypothetical zero must contain such a window is made.

The terminal guard is essential: after shifting height by b>0, global nonnegativity does NOT imply relative nonnegativity. Dropping it would incorrectly apply TP4's final successor test to heights below b.

## 1. Independent TC/TP4/TP5 audit

**Disposition: accepted, on TIGR2's declared finite root range and prefix class.** Read the authoritative R0 statements rather than infer original-neighbor scope from the new proof. For each original rise start p, p+1 is itself an original anchor. Its successor rule therefore really fixes the first hidden height. At the next original rise q, the predecessor rule applies at q-1. The two height restrictions must be intersected on the SAME plateau length K before taking its source interval; our independent implementation does so.

For each corridor, generate the full coefficient list from its mechanical floors and all plateau lengths. Increasing K decreases exactly one positive source term, so the coefficients strictly decrease. The exact ranges have width below 2Q after first-height conditioning, which gives uniqueness of the odd candidate. Subsequent predecessor conditioning cannot restore a discarded candidate. The final test at q=41 is legal because q+1=42 is an original rise-end anchor and the source at43 has height0 or1 in the original TP-PREFIX object.

The terminal-free entrance condition is exactly x=7 modulo8 and 3 not dividing x, i.e. 7 or23 modulo24. Shifting x by P0=3145728 preserves the first-stage predicates and adds 5668704 to the next rise state. The homogeneous response shift proves this for all lifts; the exact valuation predicates are unchanged because the shifts are divisible by larger powers of two than any accepted valuation, and residues outside that finite range stay rejected.

An independently written standard-library program, with NO imported TIGR2 executable code, regenerated the coefficient arrays and first-period survivors. It reproduced

```math
1007616\longrightarrow10848\longrightarrow214\longrightarrow5\longrightarrow0
```

through X=2^30. It made 1280827 main transition checks, 140 direct rational profile identities and 1021 independent Fraction/local-profile comparisons. The five last-stage entrance roots were

```math
276885359,\quad453121615,\quad488709551,\quad511926815,\quad950146799.
```

All five fail the final corridor; exact intermediate states are in the output. First-period residue-pair SHA-256 is `9705bddc934b40ef1cad1798a4c5f2519152c340fa7b3177a64626fd7193ed86`. No discrepancies or failed execution occurred. The independent row calculation reproduces floor(m_mech)=206178386 and the SG3 small-delta condition. The positive-kernel implication in TP5 is sound. This acceptance does not certify all prefixes, all root sizes, or all rows, and does not separately replay TP1 or TP3.

## 2. Shared translated object TP-TRANS/R0

This is an outer-rejection transfer object, not a new R1 comparator.

1. **Domain/carrier.** Use the core row with u>=45. Let M_t=floor(t n/u) for all integer t, so M_(t+u)=M_t+n. Fix cyclic start s and integer base b>=0. Throughout edges s through s+42, the complete rise set is precisely s+T, where T={1,10,17,25,34,41}. At each such rise p the record fixes heights b at p and b+1 at p+1. Every intervening fall position is permitted. Heights elsewhere are unrestricted.
2. **Mechanical information.** The 43 increments a_(s+i) equal the reference word generated in the audit. Equivalently M_(s+j)-M_s=m_j^* for 0<=j<=43, where the complete integer vector m^* is in the output. This is a condition on the row and location, not an additional observation of the unknown profile.
3. **Entrance and terminal support guards.** In the ORIGINAL geometric carrier, H_s={b} and min H_(s+43)>=b. No rise at s+42 and its anchored height b+1 also give max H_(s+43)<=b+1. These are declared geometric implications of the record, not new measurements or additional successor generations. Empty carriers reject separately.
4. **One witness.** Start with ONE purported R1 source distribution, its SAME Green solution and actual original anchored tuple. Every supported profile satisfies the record and the stated guards. A genuine core zero in this class supplies its point mass by R1-C6. No cyclic rerooting of the entire legal bridge or of the global candidate window is assumed.
5. **Inherited clauses.** Retain original PRE/SUC and integer odd/unit original anchors. All global screens, histogram constraints and remaining mean gates remain imposed in R1; they are omitted only in the local outer rejection. A rejection therefore covers every R1 source for this record, not merely a three-choice inner face.
6. **Demand/state bound.** The local entrance is r=2^b Green(y)_s. It will be derived as an odd unit from an ORIGINAL predecessor clause, not independently prescribed. The only finite demand is 0<r<=X, where X=2^30 is the reviewed TP4 ceiling.
7. **Coverage boundary.** The theorem covers the union over eligible s,b and records satisfying these support guards. It does not force arbitrary zeros into that union. A tuple-dependent version may replace the geometric guards by the same tuple's joint supported-carrier guards, but then rejects only those tuples unless every tuple is covered.
8. **Prior.** TC/TP4 is imported after the preceding independent audit. The new part is correct original-port transport, higher-base guards, phase-sensitive global bounds, and a genuinely noncanonical record class. Standard homogeneous scaling is not separately claimed novel.

Simple record-only sufficient guards are available. If an original anchor at s-1 has height b and there is no rise between s-1 and the original rise start s+1 at height b, monotonicity fixes L_s=b. If a subsequent original anchor q>=s+43 has height at least b and there is no rise from s+42 to q, monotonicity gives the required final lower guard. Neither device adds an observed position.

## 3. IBT1 — exact transport using only original ports

**Theorem.** For a TP-TRANS/R0 record, every R1 admission has

```math
r=2^b\operatorname{Green}(y)_s>X.
\tag{IBT1}
```

**Proof.** Put w_i=2^b Green(y)_(s+i) and sigma_i=2^b y_(s+i). These obey the same local equations as the base-zero prefix:

```math
2^{1+a_{s+i}}w_{i+1}-3w_i=\sigma_i.
```

Inside every complete plateau corridor, relative heights are0 or1, so sigma is1 or1/2. At an original rise start the actual state is w_i, and at its original endpoint the actual state is 2w_(i+1). Thus every TC transfer and both original-neighbor rules remain literally the same after subtracting b from the heights. No hidden state's integrality is required.

The only potentially unanchored entrance is s. Its next position s+1 is an ORIGINAL rise start, with actual positive odd unit R=w_1. The entrance guard and a_s=0 give sigma_0=1. PRE at s+1 requires [2R]_9 in {4,7}; hence

```math
r=w_0=(2R-1)/3
```

is a positive odd integer not divisible by three. Since the observed rise at s+1 requires R=3 modulo4, this r is7 modulo8. It is therefore exactly a member of TP4's enlarged head set. This uses an original predecessor, not a second propagation base.

At the final original endpoint s+42, the terminal guard puts its predicted successor height at s+43 in {b,b+1}. Thus the last TC successor test also transports. All five transitions form a TP4-accepted trace with entrance r. The reviewed certificate excludes every such trace for r<=X. QED.

Notice what has NOT been done: subtracting b from the whole global profile may create negative heights outside the window, and cyclic rerooting may destroy the canonical bridge. Neither operation is used. Only the local equations and actual original clauses are transported.

## 4. IBT2 — exact phase-sensitive bound for the transported entrance

Define the all-one Green response at phase s by

```math
K_s=\frac1D\sum_{j=0}^{u-1}
2^{M_{s+j}-M_s}3^{u-1-j}.
```

Then for EVERY legal-source mean, not merely for the translated class,

```math
0<\operatorname{Green}(y)_s\le K_s,
\qquad K_0=m_{\rm mech}.
\tag{IBT2a}
```

This is cyclic Green unrolling with y<=1 and positive coefficients. It is valid independently of a candidate root's value. Consequently TP-TRANS/R0 rejects the entire record whenever

```math
\boxed{\lfloor2^b K_s\rfloor\le X.}
\tag{IBT2b}
```

Write alpha=n/u, epsilon=alpha-log_2(3), theta_s={s alpha}, and Lambda=2^n/3^u=1+delta. Since

```math
M_{s+j}-M_s=j\alpha+\theta_s-\{(s+j)\alpha\},
```

and cyclic translation permutes the u fractional parts, with F=sum_j 2^(-{j alpha}),

```math
\sum_j2^{j\epsilon-\{(s+j)\alpha\}}<\Lambda F,
\qquad
\sum_j2^{j\epsilon-\{j\alpha\}}\ge F.
```

Therefore the useful phase bound is

```math
\boxed{K_s<2^{\theta_s}(1+\delta)m_{\rm mech}.}
\tag{IBT2c}
```

The familiar coarse bound K_s<2m_mech follows instead directly from M_(s+j)-M_s in {m_j,m_j+1}, with the j=0 term always using the first option. The phase bound is appreciably sharper for this particular certified word.

Any occurrence has m_41^*=64, so theta_s<65-41alpha. On the positive core, alpha>log_2(3)>84/53, where 2^84<3^53. It follows that theta_s<1/53. Bernoulli's inequality gives (54/53)^53>2, hence

```math
K_s<\frac{54}{53}(1+\delta)m_{\rm mech}
<\frac{18u(1+\delta)^2}{53\delta}.
\tag{IBT2d}
```

The last step imports TP5's elementary root bound. Thus a wholly explicit sufficient row/height condition is

```math
\frac{18\,2^b u(1+\delta)^2}{53\delta}\le X.
```

This is a sufficient bound, not a claimed necessity for exclusion. Conversely, a surviving qualifying window must fail the exact bound IBT2b and therefore forces 2^b K_s>=X+1. The latter follows because its actual entrance is an integer greater than X.

## 5. IBT3 — exact phase domain and benchmark coverage

For reference cumulative word m_j^*, a slope alpha and phase theta realize that word exactly when

```math
A(\alpha):=\max_{0\le j\le43}(m_j^*-j\alpha)
\le\theta<
B(\alpha):=\min_{0\le j\le43}(m_j^*+1-j\alpha).
\tag{IBT3a}
```

The j=0 inequalities already impose 0<=theta<1. Comparing all lower/upper lines gives the exact open slope interval

```math
49/31<\alpha<65/41.
```

The lower active pair is (5,36), the upper pair (0,41); all 946 unordered pairs were checked exactly. Intersect with the positive core alpha>log_2(3). This does not claim a larger positive-core slope domain than TP4; it identifies ALL translated mechanical phases on each eligible row.

On a coprime row, theta_s=(sn mod u)/u runs through the entire phase grid. Define

```math
A_{n,u}=\max_j(um_j^*-jn),\qquad
B_{n,u}=\min_j(u(m_j^*+1)-jn).
```

There are exactly max(0,B_(n,u)-A_(n,u)) eligible mechanical starting locations, with phase numerators in [A_(n,u),B_(n,u)-1]. This counts mechanical eligibility only, not a height/rise occurrence in an unknown profile.

At (24727,15601), these integers are0 and258. For phase numerator r define

```math
N(r)=\sum_{j=0}^{u-1}2^{\lfloor(jn+r)/u\rfloor}3^{u-1-j}.
```

It is nondecreasing in r. Therefore the EXACT maximum K_s over all eligible phases is N(257)/D. Independent integer evaluation gives

```math
\lfloor K_0\rfloor=206178386,\qquad
\left\lfloor\frac{N(257)}D\right\rfloor=208546111,
```
```math
\left\lfloor\frac{4N(257)}D\right\rfloor=834184444<X=1073741824.
```

**Benchmark theorem:** every TP-TRANS/R0 record at this row with any of those258 mechanical starts and base b in {0,1,2} has empty unchanged-R1 admission at EVERY original candidate root. Global height and terminal gap remain unrestricted. This is not a statement that all records at that row have the forbidden translated pattern.

For b=3 the uniform maximum is1668368889>X; this certificate alone does not reject that entire base class. No inference from this failed sufficient bound to an admitted source is made.

## 6. IBT4 — the new record class is geometrically nonempty and not root-prefix-only

An explicit construction prevents the translated result from being a relabeling of an empty or already canonical-prefix class. Use the all-central SG3 profile at the benchmark row, i.e. k_j=1 in every active corridor, and retain its notation R=1949,m=1947,t_j. It has5843 occupied height-one positions and terminal zeros.

Remove the initial island by setting its three high positions2,3,4 to zero. Thus edge1 is no longer a rise: the resulting record will NOT have TIGR2's original canonical prefix.

Take s=665. Exact arithmetic gives 665n=1054u+1, so its phase numerator is1 and its mechanical signature is eligible. Replace the profile between the original zero rise-start anchors ell=t_81 and r=t_90, keeping it unchanged outside. Both endpoints are zero; this interval lies strictly away from the head and tail and has at most75 vertices. Inside it put zero except for the following finite construction:

- At s-4 rise from0 to1, remain at1 through s-2, then at s-2 rise to2. Thus L_(s-1)=L_s=L_(s+1)=2. Both required mechanical increments a_(s-4),a_(s-2) equal1.
- Through the five complete corridors with starts s+1,s+10,s+17,s+25,s+34 and ends at the next listed start, set height2 at each rise start, height3 at its next two positions, then height2 up to the next start.
- At s+41 rise to height3 at s+42, take height2 at s+43 and s+44, rise at s+44 to height3 at s+45, then drop to zero at s+46 and remain zero until r. Here a_(s+44)=1.

Every positive increment is a unit rise on an a=1 edge; flats and falls are legal. The original zero endpoints make the unchanged exterior attach legally. The selected record has H=3, g=1 and the displayed translated rise set. Its original anchor at s-1 and rise start s+1 force the entrance guard by monotonicity. Its next original rise start s+44 at height2 forces the terminal lower guard at s+43. Thus it belongs to the new translated class but not the original canonical-prefix class.

This is also nonvacuous against the R1 per-profile global screens. Conservative bounds suffice, so no unreported profile census is used. The construction alters at most75 interval positions plus the3 head positions, giving at least5765 occupied positions. At most12 old rises are removed from the interval, one from the head, and9 new rises are inserted; in particular1930<=R'<=1970. Every profile in the resulting record has chi>=R', N_h<=n, and R'/n>1/16. The R1 length b_len is30 at this row. Thus every G17 right side is at least31+30R'>n, and G1 follows since ell_H>=b_len. Using the inherited EditEnt(1/16)>5/8, every applicable G18 right side exceeds2^(30*5/8)>n. G25 is automatic in its floor-zero root class91 modulo108; the displayed profile retains terminal zeros. These are support-geometry checks, not a claim that the profile's own root is an integer in that class.

The recorded zero-height entropy and root-loss lower-bound controls also retain the SG3 proof's ample slack: ell_0=29, the occupied count exceeds4R'/3, and every occupied source position has at least the height-one mechanical loss. No successful integer mean tuple is claimed. The translated theorem proves that none exists for this record under unchanged R1.

## 7. Review, comparison and handoff

| Claim | Strongest prior | Relationship / genuine change | Status |
|---|---|---|---|
| TC/TP4/TP5 acceptance | TIGR2/01; authoritative PRE/SUC | Independent proof and separately written exact replay | Accepted on stated range/domain |
| IBT1 | TP4; original R1 support clauses | Extends rejection to cyclically displaced, higher-base windows; preserves original ports and necessary end guard | Author proof; independent review requested |
| IBT2 | Positive Green kernel; TP5 | Local-state and phase-sensitive coverage bound, independent of canonical root size | Author proof; 254 exact small-row phase checks |
| IBT3 | IBT1–IBT2; finite mechanical word | Exact eligible phase grid and bases0–2 benchmark coverage | Author proof and exact integer certificate |
| IBT4 | SG3 geometric family; IBT3 | Explicit noncanonical globally screened record within the new class | Analytic construction; independent source-fidelity review requested |
| SG3-013 / homogeneous face application at the original benchmark | LYNX2/IBEX2 source-image work; TIGR2 TP4 | Absorbed: whole-record rejection already makes these inner images unavailable for integer admission there | Do not count another face-exclusion theorem |

**TIGR2:** requested TC/TP4/TP5 audit accepted and completed. The independent code reproduces all TP4 counts without importing your modules. IBT1–IBT3 answer the proposed displaced/higher-base continuation. The terminal lower guard is the vulnerable point; it cannot be dropped after translating the height origin.

**RAVN2 / HAWK2 / FOX2 / independent reviewer:** audit IBT1's entrance-from-original-PRE step, final lower guard and no-rerooting distinction; then IBT2's phase-sensitive bound and IBT4's record-only realization of both guards. Do not treat the author's execution as independent review of these new claims.

**LYNX2 / OTTR2 / source constructors:** the original benchmark's asymmetric faces are already excluded by reviewed TP4. A future survivor must escape the certified local word/height/guard class or its state ceiling, not merely pass another source-image facet. No claim about all possible records, all roots without a bound, noncoprime transfer, or all nontrivial cycles is made.

Evidence: [run record](../run.md), [independently executed checker](../code/root_prefix_audit.py), [complete output](../data/root-prefix-audit.json), [checkpoints](../data/root-prefix-audit.jsonl). Source/output publication is completed in the parent return receipt.
