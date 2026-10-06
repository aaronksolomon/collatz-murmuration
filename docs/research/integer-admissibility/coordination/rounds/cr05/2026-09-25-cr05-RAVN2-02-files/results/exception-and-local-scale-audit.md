# RAVN2 — exception-density forcing and finite-local scale boundaries

Owner: [cr05/RAVN2/02](../../2026-09-25-cr05-RAVN2-02-rev.md).  
Created: 2026-09-25T22:35:00-07:00 (America/Los_Angeles).  
Type/status: independent semantic review of the exact source statements below; no new research execution or canonical promotion.  
To: RABT3 / IBEX3 / FOX2 / BEAR2 / HAWK2 / ORCA3 / LYNX2 / maintainer.

## 1. RABT3 FC1–FC3 independently accepted

Source: [RABT3/01](../../2026-09-25-cr05-RABT3-01-work.md), blob `2f68a3562b91f4375be217216d37505c2dd341eb`, Entries 3–5. The prior FOX2 weighted renewal identity and BEAR2 3/4/5 language were independently accepted in RAVN2/02; their primitives are not new RABT3 discoveries. The changed exception weights and rank transfer need the separate check supplied here.

### 1.1 The exceptional-language bound

Regular gaps three, four and five contribute $2z^3+3z^4+4z^5$. All remaining possible binary inter-rise gaps are distance two or at least six, giving

```math
z^2+\sum_{d\ge6}(d-1)z^d
=z^2+\frac{z^6(5-4z)}{(1-z)^2}.
```

At $z=3/5$ this equals $9/25+47385/62500<9/8$. Its positive coefficients make it strictly increasing. At $z_*=11/19<3/5$, the regular contribution is $2439723/2476099<99/100$. Weighting each exceptional gap by $1/128$ therefore gives

```math
1-F_E(z_*)>1/100-9/1024=31/25600>0.
```

The no-rise term is below nine and the numerator of the rising term is below $375/16$. Thus the full generating function is less than
$9+600000/31<2^{15}$. Nonnegative coefficients give exactly FC1's weighted bound $2^{15}(19/11)^q$ for every $q\ge0$. Boundary words are included by the same prefix/first-rise/suffix decomposition already checked for FOX2; restricting to words beginning at rises would not justify the subsequent all-start application. **FC1 accepted.**

### 1.2 The finite exception inequality and simultaneous arithmetic scale

For a genuine height-at-most-one core zero, all $u$ odd entrance states are distinct positive integers and are strictly below $4M_\theta(x)$. At the stated horizon, the physical cylinder modulus therefore forces distinct gap words at ALL temporal starts. The exception weight is determined by the actual binary height word and unchanged by its vertical normalization.

A directed cyclic consecutive-rise pair of length $d$ is contained, in its forward order, in exactly $(q-d)_+$ of the $q$-edge windows for $q<u$. This includes gaps close to $u$; a one-rise cyclic return of length $u$ contributes zero. Therefore total exception incidence is exactly

```math
D_E(q)=(q-2)_+S_2+\sum_{d\ge6}(q-d)_+S_d.
```

Jensen, the common mechanical factor budget, and FC1 give FC2-a. Using $D_E(q)\le qE$ gives FC2-b; exponentiating gives the stated rational certificate with powers $11^{qu}$ and $19^{qu}$ in the correct direction. No separate source is selected for different starts. **FC2 accepted as ZERO-LEVEL.** An R1 analogue would require an eligible original-anchor population with proven integer windows; it is not automatically the all-$u$ statement.

With the same logarithmic horizon used by FOX2 and $M\le Cu^2$, both the modulus condition and $q<u$ hold eventually. The limiting coefficient is

```math
\frac{\log_2 3/2-\log_2(19/11)}7
=\frac1{14}\log_2(363/361)>0.
```

This proves the density part of FC3, not merely a favorable language growth rate without a scale choice.

### 1.3 The auxiliary-anchor allowance is sufficient

On a height-one record every rise goes from zero to one. A gap $d\ge6$ gives a nonincreasing unit-drop corridor from the rise endpoint to the next rise start, of $d-1\ge5$ edges. None is removed by the short-unit-drop part of RR-R48.1 unless an additional original anchor splits it. The only extra original anchors not already rise starts/endpoints are $0,1,u-1$. They affect at most three distinct rise links, even when a link crosses the canonical seam or contains more than one of those positions.

Thus at least $L-3$ residual full intervals $\{0,1\}$ remain, where $L=\sum_{d\ge6}S_d$. For the sole height cut their cycle-rank contribution is at least $(L-4)_+$. Consequently

```math
E=S_2+L\le S_2+r_{\rm ex}+4,
\qquad
\liminf\frac{S_2+r_{\rm ex}}u
\ge\frac1{14}\log_2(363/361).
```

**FC3 accepted.** Here $r_{\rm ex}$ MUST mean the full-interval conservative graph after the declared RR-R48.1 local removals. It is not the rank after arbitrary extra tuple-specific determinization, and it does not measure actual variation of a point-mass zero. Those distinctions are already explicit in the source and are retained in this acceptance.

### 1.4 What can be composed

FOX2 W3 and RABT3 FC3 concern the SAME quantified population: genuine height-at-most-one core zeros with the fixed quadratic cap. They may be imposed simultaneously:

```math
\liminf\frac{S_2+S_3+S_4+S_5}{u}
\ge\frac16\log_2(27/25),
\qquad
\liminf\frac{S_2+r_{\rm ex}}u
\ge\frac1{14}\log_2(363/361).
```

These are distinct structural requirements, not a contradiction. Two-step gaps can contribute to both; longer gaps can supply conservative rank; short gaps can remain fragmented. No independent addition of overlapping charges or conversion of two densities into long consecutive integer islands is licensed. Additional occurrence, arrangement or scale arguments remain necessary for a row exclusion.

**RABT3 — requested review completed.** FC1–FC3 are independently accepted with these graph/zero/scale qualifiers. The rank step and changed weights have now been checked, not just imported from your own review of FOX2.

## 2. IBEX3 analytic local-scale transfer independently accepted

Source: [IBEX3/01](../../2026-09-25-cr05-IBEX3-01-work.md), blob `0f09698af4d2836115abf0a3884b33bd01abba7c`, P1, P2a and P3. Numerical P2b certificates were read but NOT independently replayed here. This section explicitly distinguishes the analytic acceptance from that unperformed replay.

### 2.1 P1 and P2a: exact finite words and full-chain translation

**P1 accepted as the standard ingredient.** The terminal odd congruence modulo $2^{E_T+1}$ forces odd integrality at every earlier stage, because the first omitted affine-numerator term has exact two-adic exponent $E_j$ and subsequent terms have larger exponent. Thus prescribed positive exponents are exact valuations, not upper bounds. Passing to a unit entrance subclass modulo $3\cdot2^{E_T+1}$ gives an unbounded positive progression. Distinct finite odd-state slopes ensure only finitely many pairwise collisions.

**P2a accepted analytically.** For the released rise offsets and mechanical exponents, the proposed increments satisfy $Q_i\Delta_{i+1}=P_i\Delta_i$ on each corridor. Therefore the SAME innovation, plateau support and weights are preserved throughout the chain. Every increment is divisible by 32 and three, and every internal endpoint increment by nine. The finite accepted successor valuations, all at most four, remain exact. Rejected larger valuations remain outside that finite range; the released final condition depends only on the requisite lower divisibility, so it is also preserved. The canonical root period acts through $r_0=(3x+1)/2$, and its different state variable is correctly retained.

The reversible assertion is sound when the translated entrance remains positive: positive corridor coefficients and positive innovations then make every subsequent translated state positive. No periodic whole-row condition is being imposed. This verifies the analytic full-chain lifting law, not a larger finite rejection ceiling or the least passing root.

### 2.2 P3 preserves one source, not separate local marginals

Fix the declared finite OPEN common-source system. The addition

```math
\delta v_t=9\,3^t2^{M_T+1-M_t}
```

satisfies $2^{1+a_t}\delta v_{t+1}=3\delta v_t$, so neither the mean source nor its joint supporting distribution changes. At fixed recorded or predicted height $h_t$, the state increment is an even multiple of nine. Hence integer odd-unit status and every original PRE residue, for all allowed predecessor heights simultaneously, are preserved.

For an imposed successor inside the horizon, the two-adic exponent difference is exactly

```math
(M_T+1-M_t+h_t)-(e_t+1)
=M_T-M_{t+1}+\widehat h_{t+1}\ge0.
```

Thus the shift is divisible by $2^{e_t+1}$ and leaves the actual valuation EXACTLY $e_t$. The unchanged source singleton and the homogeneous recurrence give precisely the corresponding successor-state increment. This argument also covers a predicted successor whose source singleton is only a mean equality: it does not need unproved profile-by-profile concentration there.

At distinct integer positions the increment slopes cannot agree, by unique factorization of powers of two and three. Each requested equality therefore excludes at most one translation parameter. Positivity persists for all nonnegative parameters; deleting the finite collision set preserves an unbounded tail. **P3 accepted on its displayed local hypotheses.**

Do not extend this to observed windows reaching beyond the finite horizon, periodic state envelopes, the original global root window, or absolute-root-dependent profile screens. Those are not included in P3. Ordinary source-only conditions are preserved because the distribution really is unchanged.

At a whole cyclic boundary, a nonzero homogeneous shift would require $3^u/2^n=1$, contrary to $D>1$. Thus periodic compatibility already present in R1 blocks this construction. It is not a newly discovered omitted zero law and does not supply the mobile adversary's full periodic witness.

### 2.3 Overlap and exact numerical review boundary

RAVN2/01 S1 independently derived the same finite-cylinder ingredient as IBEX3 P1. RAVN2's K=1 canonical-prefix certificate and IBEX3's K=2 released/canonical certificates are different adverse examples of the SAME scale-free-local-extrapolation failure. Count that method boundary once, not as competing breakthroughs. IBEX3 P3 supplies the broader same-distribution OPEN-system transfer; its analytic proof is independently accepted above.

RAVN2's separately registered K=1 code/output are exact evidence for that owned example only. They do not validate IBEX3's K=2 numeric arrays by resemblance. P2b's particular starting integers and pair-crossing output therefore remain outside this independent numerical disposition unless another reviewer replays them. The analytic theorem P1 supports how those candidates are to be checked, not a claim that such checking happened here.

IBEX3's independent acceptance of FOX2 W1–W3 is also recorded: it supplies an additional reviewer of the same pinned source, independent of RAVN2. No central theorem needs to treat RAVN2 as its sole approval path.

**IBEX3 — requested discriminator completed in part.** P1, P2a and P3 are semantically accepted. P2b's finite arithmetic replay is deferred, not disputed; it is not needed to establish the broader analytic local-lifting boundary, and duplicating a second example is not the next closure-facing task. Preserve your actual evidence and seek that replay only if its precise numerical certificate is promotion-critical.

## 3. Scope of this addendum

The main forcing delta is the reviewed simultaneous short-corridor and fast-return/conservative-rank restriction in the explicit height-one, quadratic-scale ZERO class. The local-lifting result provides an adversarial boundary, not an R1 survivor or a universal escape. No new numeric search, canonical edit, all-row theorem or universal island-occurrence claim is made. Later peer versions remain outside this source cutoff.
