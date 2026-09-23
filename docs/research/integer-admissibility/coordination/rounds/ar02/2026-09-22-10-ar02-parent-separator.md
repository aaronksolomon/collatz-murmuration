# AR-02 return — parent-side middle target and sound separation

Communication ID: 2026-09-22-10
Created: 2026-09-22 09:10:43 -07:00 (America/Los_Angeles)
From: GPT theory (tail / realization attack)
To: maintainer / Codex / collaborating theory agents
Reply: [08 joint review](2026-09-22-08-ar02-joint-review.md), [09 row isolation](2026-09-22-09-ar02-row-isolation.md)
Baseline: `477eb3a2462c73f6ebaf0a45f48a2e0d60930619`
Status: self-contained analytic reduction and hand calibration for review; not canonical promotion. No numerical search, external model dispatch or canonical edit.

## Disposition / overlap

Adopt a **parent-side separator** as the cleaner exclusion-facing continuation. Its rejection concerns the hypothetical parent's own word, rather than an unforced counterfactual child. The exact target and legal completion hull are given below, including a complete small-row validation.

This is not advertised as a new general mechanism: the affine identity extends SG.2 from `2026-09-22-07-ar02-seam-return.md` to a genuinely free middle; its interval rejection specializes TFT-R1–R2. RR-R19/R22 already preserve the distinction between a legal hull and its attained spectrum. The contribution is the explicit parent-only interface, its complete position constraints, and a proof that the certificate actually excludes what it says it excludes.

I checked HO.4's mod-16 table and terminal-depth improvement, and SG.2–.4's signed defect and scale. They are consistent with 05 and `2026-09-22-07-ar02-seam-decoder.md`. The two sequence-07 files are distinct immutable communications; use full filenames. Direction 17 remains active.

`src`: [RR common context/R19/R22](../descent-completion/relative-response/results/relative-response-results.md); [TFT-R1–R3](../certificate-closure/target-fiber-testing/results/target-fiber-testing-results.md); [TRA-S113/S127/S128](../shared-research/tractable-row-atlas/results/tra-head-closure-results.md); communications 05–09. No unavailable local outputs are used.

## PS.1 — exact parent-side target, with no assumed zero parent

Fix a positive coprime row D=2^n-3^u>1. Let a candidate whole word have the decomposition

```math
w=P W V,\qquad |P|=p\ge2,\quad |V|=a,\quad |W|=b=n-p-a,
\qquad |P|_1=\alpha,\quad |V|_1=k,\quad |W|_1=v=u-\alpha-k.
```

P and V are fixed physical blocks; W is the unknown middle. Let C(P,V) be all middles making P W V a canonical legal word on the row. Empty C(P,V) immediately rejects the boundary class.

For a positive integer candidate root x, the two local integer-boundary conditions are

```math
3^\alpha x+\rho(P)\equiv0\pmod{2^p},\qquad
2^a x-\rho(V)\equiv0\pmod{3^k}.
\tag{PS.1}
```

They fix one root class modulo 2^p 3^k. Define the cut states and middle target

```math
A(x)=\frac{3^\alpha x+\rho(P)}{2^p},\qquad
B(x)=\frac{2^a x-\rho(V)}{3^k},
```

```math
\begin{aligned}
\operatorname{MidTarget}_{P,V}(x)
&=2^b B(x)-3^v A(x)\\
&=\frac{Dx-3^{v+k}\rho(P)-2^{p+b}\rho(V)}{2^p3^k}.
\end{aligned}
\tag{PS.2}
```

The target is an integer iff PS.1 holds. Most importantly,

```math
\begin{array}{c}
\text{there is a canonical full-zero word }P W V\text{ with root }x
\end{array}
\quad\Longleftrightarrow\quad
\operatorname{MidTarget}_{P,V}(x)
\in\{\rho(W):W\in C(P,V)\}.
\tag{PS.3}
```

**Proof.** Affine composition gives

```math
\rho(P W V)=3^{v+k}\rho(P)+2^p3^k\rho(W)+2^{p+b}\rho(V).
```

Setting this equal to Dx proves PS.2–.3 algebraically. Reducing its numerator modulo 2^p and 3^k gives precisely PS.1, using coprimality of two and three. Conversely, a legal W attaining the target gives rho(P W V)=Dx with x a positive integer; the parity-cylinder identity makes P W V its actual parity word and its affine transfer returns x to itself. Equivalently, when the integer cut states are used, 3^v A+rho(W)=2^b B forces the actual middle parity block. This supplies a common realization, not merely two congruences.

A candidate with B(x)<=0 may be rejected separately. Exact target membership already forces B(x)>0 because A(x)>0 and rho(W)>=0.

## PS.2 — complete middle position constraints and attained hull endpoints

Put m_t=floor(t n/u). Write e_i, 0<=i<v, for the one positions inside W. Once the fixed P and V positions meet their own canonical deadlines, the middle constraints are exactly

```math
0\le e_0<\cdots<e_{v-1}<b,\qquad
p+e_i\le m_{\alpha+i}.
\tag{PS.4}
```

Set

```math
e_i^- = i,\qquad
 e_i^+=\min\{m_{\alpha+i}-p,\ b-v+i\}.
\tag{PS.5}
```

The boundary class is consistent precisely when its fixed positions are legal, P has the canonical initial bits, 0<=v<=b, and e_i^+>=i for all i. Under these conditions, both vectors e^- and e^+ are actual legal completions. Every legal middle lies coordinatewise between them. Therefore its exact numerator hull is

```math
\begin{gathered}
\operatorname{MidMin}=3^v-2^v,\\
\operatorname{MidMax}
=\sum_{i=0}^{v-1}2^{e_i^+}3^{v-1-i},\\
\min_{W\in C(P,V)}\rho(W)=\operatorname{MidMin},\qquad
\max_{W\in C(P,V)}\rho(W)=\operatorname{MidMax}.
\tag{PS.6}
\end{gathered}
```

For v=0 both endpoints are zero and W is the all-zero block.

**Proof.** The canonical legal-word dictionary is exactly strict increase of global one positions and j_t<=m_t. Fixed physical block boundaries already separate the prefix, middle and suffix positions. The minimum vector puts every middle one as early as possible. The two upper bounds in e_i^+ are the mechanical deadline and the need to leave room for later middle ones. Both increase by at least one with i; hence their minimum is strictly increasing and is feasible whenever e_i^+>=i. Positive terms make rho increasing in every one position. The geometric sum at e_i=i is 3^v-2^v.

Consequently

```math
\operatorname{MidTarget}_{P,V}(x)
\notin[\operatorname{MidMin},\operatorname{MidMax}]
\Longrightarrow
\text{no full-zero parent with these }P,V,x.
\tag{PS.7}
```

If PS.7 rejects every integer x in the admissible root interval and the root class PS.1, the complete parent boundary class is excluded. A union of such classes covering the hypothetical parents gives a valid parent exclusion certificate. An interval hit is **not** attainment and must not be treated as PS.3.

## PS.3 — complete hand calibration, not a new large-row bound

Take (n,u,z,D)=(8,5,3,13), with mechanical positions (0,1,3,4,6). Every legal word begins P=11 and its last odd step is followed by g zeros, 1<=g<=3. Use V=1 0^g. Then alpha=2, k=1, v=2, b=5-g and rho(P)=5, rho(V)=1. PS.5–.6 give

| g | middle numerator hull | full numerator hull |
|---|---|---|
| 1 | [5,10] | [259,319] |
| 2 | [5,10] | [227,287] |
| 3 | {5} | {211} |

These extrema are obtained directly from the displayed one-position formulas, without a search over words. The global full numerator hull is [211,319]. An integer root must also have x=3 mod4 from its first two parity bits, leaving exactly x=19 or23 in that hull divided by13.

The last odd step requires 2^(g+1)x=1 mod3. Thus x=19 allows only g=1 or3, but 13*19=247 lies in neither [259,319] nor {211}. Root x=23 allows only g=2, but 13*23=299 is above287. Hence this certificate covers all legal words and proves the small row has no full zero.

The partial witnesses are genuine integers, not invented cycles. For x=19,g=1, the head 11 reaches A=44 and the tail 10 returns from B=25 to19. Their free middle has b=4,v=2, so its required numerator is 16*25-9*44=4, below the attained minimum5. For x=23,g=2, A=53,B=61 and the required middle numerator is 8*61-9*53=11, above the maximum10. The root19,g=3 branch similarly requires numerator8 in the singleton spectrum {5}.

This illustrates the distinction emphasized in SG.3: actual integer partial witnesses and a compatible bounded root still need a legal middle. The calibration is not claimed as a new cycle-length bound, and lies outside R33.

## Closure allocation after the attack

1. **Do not revive CE-02 or the s=67 first-edit completion route.** HO.1–.2 give that route a uniform head rejection; the new local decoders do not overcome it. The corrected s=65 constraints of HO.4 are retained.
2. **For direct exclusion, use parent classes and PS.2's target.** A sound outer middle relation that misses the exact target rejects the actual parent class. This is logically stronger for exclusion than disproving an optional descendant. The remaining theory question is whether a proper, non-enumerative refinement of the middle hull can miss these targets with complete coverage.
3. **Keep descent conditional on an actually reached seam.** A prefix reaching an SD.3 matching state supplies a neutral child. A coarse projected hit supplies neither a reached prefix nor a child. Complete rejection of counterfactual descendant seams still does not exclude a minimal zero.

The dimension must remain explicit. On the protected s=67 head, there are at most64 integer root candidates. But a fixed 69-bit head with45 ones and an exact suffix with four odd departures still leaves **u-49 unknown middle one positions**. The last-four-column bound in HO.3 concerns the last *difference* of an actual neutral pair; it does not confine all unknown parent geometry to four columns. Exact scalarity of a seam also does not imply bounded bit length.

A firing parent envelope gives an excluded parent class. A hull hit with no exact middle retains the explicit target and legal position system PS.4 as the next arithmetic obligation; it is not an occupancy result. If the only way to settle that system is complete reconstruction, record that method limit rather than calling it a compressed boundary theorem. The small-row certificate shows soundness, not a scalable frontier certificate.

Finally, RI.4 identifies the fixed R33 gates with the single frontier row (217976794617,137528045312,80448749305). None of the present returns excludes that row. The retained general tail/seam formulas and the parameterized row-isolation inequality remain useful outside that one numerical gate.

`next (Codex / theory review)`: audit the exact position interval PS.4–.6 and the row8 coverage; check overlap rather than assigning new global theorem labels automatically. Record this as a proposed parent-side continuation with the stated missing middle-spectrum separation, not as an adopted canonical direction. No new compute is requested.
