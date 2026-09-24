# Same-rise exchanges and a growing local-propagation boundary

Date: 2026-09-24. Status: candidate analytic proofs; independent review and canonical promotion pending. This staging file follows the [results standard](../../../../../../results-file-standard.md). Section labels are contribution-local, not allocated canonical theorem IDs. [Primary ledger](../../2026-09-24-cr03-CFOX1-01-work.md).

Shared comparator: **CR03-R0**, [RABT1/01 Entry 2](../../2026-09-24-cr03-RABT1-01-work.md), freeze commit `32d5e452228f845071ddcc066934bcf8dd2f1ed1`, receipt blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`. No shared revision changes here. Later propagation tests below are explicitly named augmentations, not silently imposed R1 clauses.

**Boundary first:** all constructed families have H=1 and R=2. They survive the literal saturated/local seed but are eventually excluded by OLD DX-R1.2 plus DX-R18.7. They are NOT frontier survivors, zeros, or evidence against a comparator imposing those whole-profile gates. The new comparison is same-rise common-source feasibility and its quantified local-propagation boundary; no new cycle-length bound is claimed.

## Prior-result map

| Claim | Strongest prior | Relationship | Supplied delta / retained limitation | Disposition |
|---|---|---|---|---|
| Full same-rise common witness | RR-R40–R42; exact CR03-R0 | strengthening of model-specific construction | Same COMPLETE rise record, exact hull and original neighbor clauses; old differing-peak control insufficient | Candidate Sections 1–2 |
| Three-source prefix cancellation | GC Green linearity / affine parity formula | corollary algebra / new constructive use | Preserve an internal rise anchor while varying the root | Mechanism, not new affine theory |
| Extra backward step empties one record/root | DX-R24; exact corridor/histogram geometry | corollary / matched stronger-model comparison | Height demand fixes both fall locations; excludes every source, not just one mixture | Candidate Section 3 |
| Growing local-band survival | RR-R42 fixed seam quantifiers; Section 1 | strengthening in a declared local-information model | Same-rise construction with radius proportional to log u, explicit CRT/width rates | Candidate Section 4; fixed R remains |
| Narrow support-moment absorption | RABT1 allocation A / TIGR1 M3 | duplicate/implication | Our legal support already satisfies all one-generation filtered heights | Credit both lanes; no new claim |
| Eventual low-rise exclusion | DX-R1.2 + DX-R18.7 | duplicate/corollary | None | Absorb, Section 5 |
| High-rise or all-global-gate survivor | CR03 target / canonical factor bounds | unresolved | Growing R and simultaneous global constraints, not a larger fixed-R fixture | Not established |

This is a repository-relative comparison. No external novelty certification is asserted.

## Common context

Import the FULL frozen comparator, its candidate set J_theta, scalar gates, all terminal strata and its separate R=0 branch. Here we restrict the construction to g=H=1, R=2 in the positive coprime domain, with

```math
\lambda_3<n/u<8/5,\quad \delta=D/3^u,\quad
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,
\quad\omega_t=2^{m_t}3^{u-1-t},\quad
v=\operatorname{Green}(y),\quad2^{1+a_t}v_{t+1}-3v_t=y_t.
```

All indices are cyclic. Useful inherited weight bounds, directly from the floor formula, are

```math
\frac{3^u}{6}<\omega_t<\frac{2^n}{3},\qquad
m_{\mathrm{mech}}>\frac{u}{6\delta}.
\tag{CF03-W}
```

Every hull generator below is a genuine legal bridge with the SAME recorded histogram, rises, anchors and factors. The common ROOT is imposed on their convex source combination. We do not require each generating bridge separately to have that integer root: that would replace the frozen hull-then-root model by a different object.

## 1. A full saturated common witness

### 1.1 Exact legal carrier

For u>=16 define five bridges, indexed by d in {4,5,6,7,8}:

```math
L^{[d]}_t=\mathbf1_{[2,d)}(t)+\mathbf1_{[9,u+3-d)}(t).
\tag{CF03-L}
```

Their common record has

```math
g=H=1,\quad R=2,\quad(c_0,c_1)=(8,u-8),\quad
O=\{1,8\},\quad A=\{0,1,2,8,9,u-1\},\quad
(\ell,K,M)=(2,7,2),\quad W_1=W_8=11.
\tag{CF03-REC}
```

The slope strip gives a_1=a_8=1, so both rises are legal; all other changes are nonpositive. The anchored heights are 0,0,1,0,1,0 in the displayed order. The 11 next-odd caps follow from the same legal bridges.

Conversely any completion of this record is height one, has those two rises, and hence has two plateau-ending positions d,e. Its histogram gives d+e=u+3. The first fall occurs no later than8, while the terminal zero requires e<=u-1, hence d>=4. These are exactly the five bridges above. The nonempty hidden corridors have lengths5 and u-11. The record is nonreconstructing, but has only FIVE legal completions; no large-entropy claim is made.

### 1.2 Cancel a prefix moment before moving the root

Put z_k=2^{-L^[5+k]}, r_k=Green(z_k)_0 for k=0,1,2, and

```math
z_*=(4z_0+3z_2)/7,\qquad r_*=\operatorname{Green}(z_*)_0.
```

Relative to z_1, the first two changed coordinates are at5,6 with differences2/7,-3/14. Since omega_6=(4/3)omega_5, they have zero weighted prefix sum. Unrolling the normalized Green recurrence shows that the response at phase8, and subsequent phases before the tail changes, has EXACTLY the same affine dependence on v_0 as for z_1.

The other two differences are at u-4,u-3 with values3/14,-2/7. The terminal mechanical positions give

```math
\omega_{u-4}=27\,2^{n-7},\qquad\omega_{u-3}=9\,2^{n-5},
\qquad
r_*=r_1-\frac{9\,2^n}{256D}.
\tag{CF03-ROOT-WIDTH}
```

Thus we retain a root interval of width 9(1+delta)/(256delta) without losing the second rise's anchored affine response. This is why a third legal source is used rather than a generic two-vertex interpolation.

### 1.3 Prepare compatible integer arcs

The first15 physical bits of L^[6] and the common four-bit suffix are

```text
P = 111101100101111
V = 1010
```

Their cylinder arithmetic gives ent(P)=19311 modulo32768. The conditions

```math
x\equiv19311\pmod{32768},\qquad x\equiv1\pmod{27}
\quad\Longleftrightarrow\quad
x\equiv478063\pmod Q,\qquad Q=884736
\tag{CF03-CRT}
```

make the prefix actual and give an integral unit suffix entry (16x-7)/9. The suffix endpoint equation forces all its intermediate parities/integrality, by the inherited parity-cylinder identity. Actual forward iteration preserves being prime to three.

For completeness, every physical state of VP is an affine function A_i x+B_i. Its distinct physical times have distinct slopes: a nonempty intervening block has multiplier 3^q/2^b !=1. Therefore all these finitely many states are positive and pairwise distinct above the explicit threshold

```math
1+\max\left(0,\max_i\frac{-B_i}{A_i},
\max_{i\ne j}\frac{|B_i-B_j|}{|A_i-A_j|}\right).
\tag{CF03-THRESH}
```

The delivered exact checker gives maximum ratio259/13 and an integer sufficient threshold21 for this fixed VP. This finite calculation is independently reproducible; alternatively the displayed rational expression defines the threshold without a numerical premise.

**Bound Result. Candidate analytic theorem.** Suppose the core/slope conditions and u>=16 hold, and

```math
0<\delta\le\frac9{512Q}.
\tag{CF03-GATE}
```

The first x in the CRT class strictly above r_* lies below r_1. Define

```math
x=478063+Q\left(\left\lfloor\frac{r_*-478063}{Q}\right\rfloor+1\right),
\quad \tau=\frac{x-r_*}{r_1-r_*},\quad
 y=(1-\tau)z_*+\tau z_1.
\tag{CF03-MIX}
```

Then y is a witness of EVERY CR03-R0 clause at the record (CF03-REC) and this SAME root x.

**Proof, clause by clause.**

1. The interval width exceeds2Q, so 0<tau<1. The three supporting legal sources have positive weights and the same complete record. Thus y belongs to the exact legal-source hull, not an image of fractional corridor counts. The Green root is exactly x. Its root lies between actual legal g=1 roots, so satisfies the PS hull. CRT gives x=3 mod4 and x=1 mod3, the required pins.
2. All source coordinates lie between1/2 and1. Consequently r_*>m_mech/2>u/(12delta), above the finite trajectory threshold under (CF03-GATE). The same source gives anchored states equal to the actual P states at physical times0,1,2,12,13 and the V state (4x-1)/3. The prefix-moment cancellation proves the internal phase8 match, rather than presuming separate seam witnesses. All six states are positive odd units and distinct.
3. The actual two-step segments at rises1,8 are11. Their endpoints are two distinct positions in VP. OddNext of all six anchors also lands at six distinct positions in VP. Hence all imposed injections and their licensed transport/inventory/repair consequences hold on this tuple.
4. Every original predecessor coordinate is fixed on the three sources and agrees with the prepared finite integer arcs. Thus its genuine height passes the exact geometric PRE set and the source cut. The only NEW successor positions are3,10, both with height1 on every supporting source. Their actual valuations force precisely those heights and the common response gives their correct states. The same legal profiles witness the joint mechanical, variation and residual-histogram screens. In fact all supporting profiles obey the neighbor restrictions: no interior-mean/support ambiguity is exploited.
5. Let sigma=u-8. Each occupied height-one position causes a loss omega_t/2>3^u/12. Thus m_mech-x>sigma/(12delta)>=2/(9delta); this is RR-CAR.10. The metadata 1<=R=2<=sigma and H<=R<=z-1 hold. Since ell_0>=4, the low-height gate has c_0=8<2ell_0+1 even before its entropy factor. All observed prefixes coincide, so every selected distinct-prefix subset has N=1 and its gate holds.

These checks exhaust the frozen receipt, including original-anchor tests not just O. Upper continued-fraction approximants provide infinitely many rows satisfying (CF03-GATE). This is model nonvacuity, NOT existence of a zero.

No exact Demand=Budget equality is claimed. The internal phase8 state need not be constant over the ENTIRE continuous root slice. The valid conclusion is Demand<=Rep_O(y)<=Budget, so no sound bounds on those unchanged quantities can reject this feasible witness.

## 2. Exact finite replay and scope

The [executed source](../code/same_rise_check.py) and [compact receipt](../data/receipt.json) give

```math
(n,u)=(301994,190537),\quad x=355125545839,
\quad (x_0,x_1,x_2,x_8,x_9,x_{u-1})=
(355125545839,532688318759,799032478139,
568842457583,853263686375,473500727785).
```

The actual observed endpoints are1198548717209 and1279895529563. All190537 cyclic common Green equations were checked, independently of the short direct trajectory used for the anchors. Original predecessor supports and one-generation source/histogram/rise checks all passed.

**The sufficient gate (CF03-GATE) is FALSE on this numerical row.** Nevertheless the one prescribed rounded root lies strictly inside the interval, and every exact clause passes independently. The interval width is approximately544994.762, smaller than Q; a particular AP point may lie inside a shorter interval. No theorem-domain claim is inferred from this finite success. The other three preregistered rows passed the template checks but their one prescribed CRT root missed the interval. No root search or larger panel followed.

Four rows completed,397022 full-row Horner/Green iterations, zero discrepancies,56.783591805 CPU seconds and96164 KiB peak RSS. These are author self-check outcomes, not independent review. Hashes identify the delivered code; the source construction and equalities, not hashes, establish the mathematical checks.

## 3. One extra backward step rejects the WHOLE record/root fiber

**Bound Result. Candidate sound-refinement comparison.** At any root in (CF03-CRT), add one predecessor source-support test at the next backward state before the terminal anchor. This refinement rejects every CR03-R0 source at the root chosen in (CF03-MIX), not only the displayed mixture.

**Proof.** The terminal state Y=(4x-1)/3 is1 modulo9. At its predecessor u-2, exponent2+h with h in {0,1} permits only h=0 in DX-R24. Hence original R0 already forces y_(u-2)=1. In the height-one exact hull, a coordinate at its maximum forces every positive-weight supporting profile to have height0 there; d=4 disappears.

The same Green recurrence now determines the integer predecessor state Z=(16x-7)/9, which is1 modulo3. At u-3 the exponent is1+h. Height0 makes (2Z-1)/3 nonintegral. Height1 is the only possible height; if its unit test also fails, reject immediately. Otherwise the extra source clause forces y_(u-3)=1/2. As another extreme value, it forces height1 in every supported profile. The two terminal heights and the shared histogram leave exactly d=5.

But the unique remaining profile has root r_0 and

```math
r_*-r_0=\frac{27(1+\delta)/256-64/729}{\delta}>0,
\qquad x>r_*.
\tag{CF03-COLLAPSE}
```

It therefore cannot represent a source at x. This proves full-fiber emptiness. The extra inverse arithmetic is inherited DX-R24, not a new modular theorem. The new comparison is its collapse of the SAME legal allocation and root slice. DX-R25's coarser last-peak floor at root class55 is only1 and does not itself express this collapse. No shared R1 is silently introduced.

## 4. Padding permits a growing local-band survivor

The failure above does not imply that any fixed number of neighbor rounds suffices for every same-rise record. The following is a different family, proved analytically and NOT added to the numerical panel.

### 4.1 Exact padded geometry and moment direction

Choose an integer s>=0, set f=s+5 and e=u-s-5, and let p be the least t>=2s+10 with a_t=1. Since a has no consecutive zeros, p is2s+10 or2s+11. Assume u is sufficiently larger than s, for example u>=8s+40. For k=0,1,2 put

```math
L^{(k)}_t=\mathbf1_{[2,f+k)}(t)+\mathbf1_{[p+1,e-k)}(t).
\tag{CF03-PAD}
```

These share the complete original all-rise record

```math
O=\{1,p\},\quad A=\{0,1,2,p,p+1,u-1\},\quad
R=2,\quad g=H=1,\quad(c_0,c_1)=(p+3,u-p-3).
\tag{CF03-PAD-REC}
```

The full unaugmented record has p-2 legal completions: their first and second fall positions d,e' satisfy d+e'=u and3<=d<=p. Its hidden corridor lengths are p-3 and u-p-3. The three profiles above are distinct members, not different records.

Let z_k be their sources. Define

```math
r=\omega_{f+1}/\omega_f\in\{2/3,4/3\},\quad
q=\omega_{e-1}/\omega_{e-2}\in\{2/3,4/3\},\quad
\alpha=r/(1+r),\quad z_* =\alpha z_0+(1-\alpha)z_2.
```

The changes at f,f+1 relative to z_1 are alpha/2 and-(1-alpha)/2, so their prefix moment cancels. At e-2,e-1 the changes are (1-alpha)/2 and-alpha/2. Therefore

```math
\operatorname{Green}(z_*)_0-\operatorname{Green}(z_1)_0
=\frac{\omega_{e-2}}{2D}\frac{1-rq}{1+r}.
\tag{CF03-PAD-GAP}
```

The product rq is4/9,8/9 or16/9, never1. The absolute coefficient multiplying omega_(e-2)/D is1/6,1/30 or1/42. By (CF03-W), the nonzero root interval has width Delta satisfying

```math
\frac1{252\delta}<\Delta<\frac{1+\delta}{18\delta}.
\tag{CF03-PAD-WIDTH}
```

This bound does not assume fixed local mechanical digits as s grows.

### 4.2 Precisely specified additional local information

The original frozen record remains (CF03-PAD-REC). For the stronger comparison define

```math
A_s=\{0,\ldots,s+2\}\cup\{p-s,\ldots,p+1+s\}
       \cup\{u-1-s,\ldots,u-1\},\qquad |A_s|=4s+6.
\tag{CF03-BAND}
```

This is the radius-s neighborhood, in cyclic ODD-PHASE distance, of the six original anchors. Augment the record by reading the common heights and common physical length-two factors at these starts from the three displayed legal profiles. They also agree at every immediate predecessor and successor of A_s; the fall windows are outside these bands. A 11 observation's induced next odd anchor is included as needed, with that addition counted. No extra hidden observation is declared free.

For precision the compared augmentation requires: the exact legal-source hull of this augmented carrier; positive odd unit/distinct states at A_s and any observation-induced extra anchors; actual recorded two-step segments at A_s with distinct endpoints; OddNext injectivity there; and the same PRE and successor source/joint-inventory clauses applied at every base in A_s. Immediate extra positions are checked, but are NOT automatically bases for another generation. The original R0 conditions still apply.

Denote this additional requirement by Phi_s. It is a specified local-band/observation augmentation, NOT an issued CR03-R1, not a claim that every zero in the original record has the chosen additional data, and not a theorem about every possible adaptive rule. A genuine zero matching an augmented record supplies all these constraints. The construction below satisfies even joint support conditioning at the tested neighbor positions. Thus it also passes the weaker repeated local tests confined to those supplied arcs, without asserting unlimited propagation.

### 4.3 Integer arcs, CRT size and thresholds

Let j=p+s+3. Take the center source's prefix through its odd bit at phase j, of physical length B=m_j; its height there is1. Take its suffix starting at phase u-k, where k=s+3 and all these suffix heights are0; its length is a=ceil(kn/u). These arcs include every tested predecessor, successor and observed endpoint. The bounds are

```math
B\le6s+28,\quad a\le2s+6,\quad N:=B+a\le8s+34.
\tag{CF03-LENGTH}
```

Fix the prefix entrance class modulo2^B. The suffix endpoint equation fixes x modulo3^k; choose one of its two lifts modulo3^(k+1) whose initial suffix state is a unit. CRT gives a single progression of modulus

```math
Q_s=2^B3^{k+1}<2^{8s+36}.
\tag{CF03-MODULUS}
```

This root-selection congruence is a constructive sufficient condition, not a replacement of J_theta or an assumption of independent residues at all anchors. Prefix and suffix moduli are coprime; the multiple head-anchor conditions are realized through ONE actual prefix.

All states in the concatenation are affine in x. A sufficient positivity/distinctness threshold X_* satisfies

```math
X_*<2^{5N+4}\le2^{40s+174}.
\tag{CF03-THRESH-RATE}
```

Here is a direct coarse proof. The initial suffix slope and translation are2^a/3^k and-rho(V)/3^k, with translation magnitude<2^a. After at most N steps, each translation has magnitude<2^(a+N+1). All slope denominators divide3^k 2^N, and distinct slopes differ by at least its reciprocal. Thus every crossing ratio is less than3^k 2^(a+2N+2)<2^(5N+2), using k<=a<=N and log_2(3)<2. The same coarse bound covers positivity thresholds; allowing2^(5N+4) covers the added constants.

If Delta>Q_s and the lower endpoint exceeds X_*, take the first progression member strictly above the lower endpoint and interpolate z_* with z_1 to this root. It lies strictly inside. Prefix cancellation makes the middle anchor band follow the prepared center prefix; the initial band follows it directly; the final band follows the prepared suffix backwards from the SAME root. All integer, segment and injection constraints therefore hold. All three supporting sources have the same added heights/factors and genuine tested neighbors. Consequently the exact augmented hull and every support-conditioned predecessor/successor and joint histogram/rise screen hold on ONE mixture.

The original scalar gates hold as before: sigma=u-p-3 is large, each occupied source lowers the numerator by more than3^u/12, and c_0=p+3 is small enough for the low-height gate. With the augmented observations, the distinct length-one/two odd-start prefixes have at most two types, so even the corresponding extra selected-prefix incidence tests are immediate. The original all-rise objective is not altered.

### 4.4 An explicit growing-depth rate

**Bound Result. Candidate analytic theorem.** Along all sufficiently far upper continued-fraction approximants n/u to lambda_3, for every

```math
0\le s\le\left\lfloor\frac{\log_2u}{100}\right\rfloor,
```

the padded construction has a source at one integer x in the ORIGINAL J_theta satisfying both CR03-R0 and the explicitly declared Phi_s.

**Proof.** Upper convergents give0<n-u lambda_3<1/u, hence0<delta<1/u. The latter follows from2^t-1<=t for0<=t<=1. Thus Delta>u/252, while Q_s<2^36 u^0.08. Their ratio grows. Every source value is at least1/2, so each endpoint root exceeds m_mech/2>u/(12delta)>u^2/12. This eventually exceeds2^174 u^0.4, the bound for X_*. The row and disjoint-band conditions hold uniformly over the displayed s range. Also c_0<=2s+14, whereas ell_0>2log_2u-log_2(3), so c_0<2ell_0+1 eventually. The remaining gates were checked above. These estimates are uniform over the displayed range, not fixed-s followed by an unspecified larger row. The CRT point and source mixture now supply all clauses.

The constant1/100 is deliberately loose, not an optimal rate. Original observation count stays R=2; the explicitly added local information and tested-neighbor count are O(log u). The original carrier has O(log u) completions and one corridor of length Theta(u). Four coordinates remain fractional, outside the tested bands. This is still a LOW-RISE method boundary, not survival of the global factor comparator.

## 5. Old global obstruction and a precise limit of the CRT guarantee

**Absorbed global exclusion.** For H=1,R=2 define

```math
d_*=\min\{d:2^d\ge6m_{\mathrm{mech}}+1/2\}.
```

The already-proved [DX-R1.2](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md) forces n<=5d_*-1 for a zero. DX-R18.7 bounds m_mech polynomially in n, so d_*=O(log n), and this inequality fails on all sufficiently large rows. The finite replay witness has d_*=42, so the old inequality would require301994<=209. The entire displayed record is globally zero-free by an inherited test, even though its CR03-R0 relation is nonempty. This is an explicit omitted-comparator boundary, not a new bound.

**Bound Result. Method-specific rate ceiling.** The same inherited denominator estimate gives

```math
\frac{1+\delta}{\delta}=\frac{2^n}{D}<1000n^{13.3},\qquad
\Delta<\frac{1000}{18}n^{13.3}.
```

Consequently a proof using ONLY the sufficient interval guarantee Delta>Q_s must have

```math
B+(k+1)\log_2 3
<13.3\log_2n+\log_2(1000/18).
\tag{CF03-CRT-CEILING}
```

This bounds the precision affordable by THIS one-progression interval argument. It is not proof of emptiness when Q_s>=Delta: the exact finite witness demonstrates the contrary. It is not a lower bound on all analytic methods, nor permission to multiply dependent anchor moduli. A construction preparing one genuinely long common prefix containing a growing rise population must confront this inequality or use another mechanism. Fixed-R padding does not solve the high-R task.

**Exact remaining debt:** build a common survivor with growing rise demand that also satisfies the applicable old global factor restrictions, or prove a uniform incompatibility on that stronger class. Our three-source prefix-moment cancellation supplies one correlated degree of freedom, not a theorem that arbitrarily many anchor conditions can be met.

## 6. Collaboration and evidence boundary

Read [RABT1 corridor allocation A/B](../../2026-09-24-cr03-RABT1-01-files/results/corridor-allocation.md) and [TIGR1 M1–M3](../../2026-09-24-cr03-TIGR1-01-files/results/support-moments.md), the latter blob `d76861e647bcc90d34a8dbef496362b8eb3160a6`. Their shared narrow-corridor support-concentration mechanism is consistent with this construction: its supported profiles already satisfy all local filtered heights. Hence it also satisfies TIGR1's common supported source-mean lift and every associated moment inequality. It is NOT a counterexample to possible nonredundant wide-corridor moment forcing.

[TED1/03](../../2026-09-24-cr03-TED1-03-task.md) requests exactly this distinction and a rate-aware successor rather than another fixed-R census. Sections4–5 supply a bounded analytic propagation extension and its inherited high-R obstruction; no new compute was requested or run for it. Wider source-moment lifting remains TIGR1/RABT1's separate target, not claimed solved here.

The numerical check is confined to the four preregistered rows and Section1's fixed template. Section4's growing construction and its rate estimates are ANALYTIC ONLY and require independent proof review. No universal coverage, neutral child, noncoprime transfer, prime-D supply, all-method lower bound or strategy change is asserted. The all-g selecting theorem is inherited; these controls occupy only g=1 and do not change the mechanical R=0 branch.
