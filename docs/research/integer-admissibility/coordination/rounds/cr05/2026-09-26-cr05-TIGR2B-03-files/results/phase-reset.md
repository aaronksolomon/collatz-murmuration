# Root-driven resets, mechanical rapid-return chains, and the BF7 alternative

Owner: [TIGR2B/03](../../2026-09-26-cr05-TIGR2B-03-work.md).  
Date: 2026-09-26, America/Los_Angeles.  
Status: author analytic proofs; independent review pending. No canonical result IDs or new R1 comparator.  
Imports: frozen CR03-R1; original PRE/SUC; RR-R49.1 two-ended integrality and same-source envelope; [LYNX2 LA1–LA3](../../2026-09-25-cr05-LYNX2-01-files/results/periodic-height-one-obstruction.md), independently accepted in [this audit](return-audit.md); [BEAR2 BF7](../../2026-09-25-cr05-BEAR2-02-work.md), under the independent acceptance reused by FLDR1/01.  
Prior/parallel boundary: FOX2/04, blob `5d1e0510ceb582c713d999d76b06b64270a6a518`, independently proposes the same elementary rapid-return recurrence. Credit/consolidate that shared arithmetic mechanism once. The specific additional work here is the reset selector, exact phase census and BF7 composition below. Mechanical balance, a geometric series and parity arithmetic are standard ingredients, not historical novelty claims.

## 1. TBR1 — an immediate fall resets the root-driven first-rise selector

**R1-level claim, arbitrary global height.** Let p be an ORIGINAL rise from height zero to one. Suppose p+2<=u-1 and the ORIGINAL rise-end successor condition fixes height zero at p+2 in every supporting profile. Write r=x_p. Then the actual integer valley state is

```math
Z=\frac{9r+5}{2^{3+a_{p+1}}}.
\tag{TBR1.1}
```

If another rise occurs before the terminal anchor, its location and actual state are uniquely determined by starting the LA1 first-mismatch scan at the known valley (p+2,Z). Before the first mismatch every exponent is 1+a_t. A first excess exponent rejects such a continuation; a first smaller exponent must be a=1 and e=1 and locates the next rise. If no mismatch occurs before the terminal, no further rise is possible there, and the actual terminal pin still has to be met.

**Proof.** The actual state at the original rise end is (3r+1)/2. The original SUC rule at that end, together with its predicted height zero, gives the exact exponent 2+a_(p+1) and hence TBR1.1. This is an already licensed derived integer state, not an independently asserted hidden port. After height zero and before the next recorded rise, nonnegativity and absence of rises force every profile to remain zero. The segment has a proved integer left state and an original integer right state. The same two-ended denominator argument as RR-R49.1 applies, so this fixed source segment is the actual odd trajectory. The LA1 argument now repeats verbatim on that segment. QED.

This is deduction from existing clauses, not a second generation of imposed observations. It must not be restarted at an arbitrary positive-height mixed cell: nonincreasing heights there could fall further. The zero-height premise is what makes the unknown next rise identifiable.

**Return-graph consequence.** In H1-RETURN/R0, a node with f_p(r)=0 has at most one later rise successor. Its outgoing choice of q is not a free geometric parameter, even when the intervening zero plateau is long. Such nodes can be contracted into deterministic reset paths while preserving all same-root terminal conditions. A rejected reset does not delete alternatives beginning at an earlier mixed node. The independent (65,41) graph checked this exact equality of outgoing sets at all 16 reachable reset nodes.

## 2. TBR2 — exact mechanical locations of rapid-return chains

Put alpha=n/u, beta=alpha-1=z/u, with the positive coprime core. In this section assume alpha<5/3. Thus

```math
4/7<\log_2(3)-1<\beta<2/3.
```

The first strict inequality follows from 3^7>2^11. The mechanical increment word has no 00 and no 111: a factor of length d contains floor(d beta) or ceil(d beta) ones. A spacing-two pair of equal-base rises therefore has mechanical factor 101, not 111.

Define the MECHANICAL possibility graph on the z cyclic phases with a_p=1, putting a directed edge p -> p+2 when a_(p+2)=1. This is a graph of possible rise positions, not a claim that the unknown record selects every vertex or edge.

For k>=1 let P_k be the number of phases beginning k consecutive edges in this graph. Then exactly

```math
\boxed{P_k=\max\{0,\ z-k(2z-u)\}.}
\tag{TBR2.1}
```

In particular P_4=0: every maximal mechanical chain has at most three links, and the same is true of every actual spacing-two rise run in an R1 record in this slope strip.

**Proof of the exact count.** Write phi={p beta} and delta=2 beta-1>0. Since 111 is forbidden, k links require the word 1(01)^k. Its floor conditions are equivalent to

```math
1-\beta\le\phi<1-k\delta.
\tag{TBR2.2}
```

Indeed the cumulative floors after 2j letters are j and after 2j+1 letters are j+1. The strongest lower inequality is at j=0 and the strongest upper one is at j=k; the other inequalities follow by monotonicity in j. Coprimality makes the phases phi run once through the u-point grid, and both endpoints in TBR2.2 are grid points. The number is therefore the positive part of u(beta-k delta), yielding TBR2.1. Since 7z>4u, P_4=0. This also rules out a cyclic component of the possibility graph. QED.

There are no isolated vertices: a vertex with both step-two neighbours absent would, because 00 is forbidden, lie in a forbidden 111 factor. Equivalently set P_0=z and use P_0-2P_1+P_2=0.

**Exact partition in the near-critical substrip alpha<8/5.** All z possible rise phases partition into maximal chains of TWO or THREE links. Their respective counts are

```math
\boxed{C_2=7z-4u,\qquad C_3=3u-5z.}
\tag{TBR2.3}
```

To see this, a chain of j links contributes (j-k+1)_+ starts to P_k. Thus the number of j-link chains is P_j-2P_(j+1)+P_(j+2). Here P_1=u-z, P_2=2u-3z, P_3=3u-5z, P_4=0, so the number of one-link chains is zero and the displayed formulas follow. In particular 3 C_2+4 C_3=z. At alpha=8/5 the three-link count vanishes. In 8/5<=alpha<5/3 the corresponding chain counts are C_1=5z-3u and C_2=2u-3z.

These chains partition POSSIBLE rise vertices. A selected record may omit vertices or break a mechanical chain; its actual runs need not be maximal mechanical chains. There is no inference from a count of selected edges to a long selected run. For example, the (65,41) mechanical graph has four two-link chains and three three-link chains, but no R1 admission on that row exists at height one by LA4.

## 3. TBR3 — exact state arithmetic on each actual run

**Shared arithmetic mechanism with FOX2's continuation.** Consider k consecutive spacing-two equal-base original rises, in the slope strip above. Let r_j be their ACTUAL original integer states. Their common source is fixed on each two-edge hill: the relative heights are (0,1,0) and the mechanical increments are (1,0). Therefore

```math
r_{j+1}=\frac{9r_j+5}{8},\qquad
r_j+5=\frac{9^j}{8^j}(r_0+5),\qquad r_{j+1}>r_j.
\tag{TBR3.1}
```

Every rise state is three modulo four. Consequently the exact local arithmetic condition is

```math
\boxed{2^{3k+2}\mid(r_0+5),\qquad 3\nmid r_0.}
\tag{TBR3.2}
```

More precisely, among positive r_0 this is equivalent to the k two-edge hills having positive odd-unit rise states all three modulo four, with the intervening exponents exactly one and two. It does not assert any other original injection or a periodic R1 witness. Every noninitial rise state additionally obeys

```math
r_j\equiv4\pmod9,\qquad r_j\equiv31\pmod{36}\quad(j\ge1).
\tag{TBR3.3}
```

**Proof.** Two actual odd steps are r -> (3r+1)/2 -> (9r+5)/8. Shifting by five gives TBR3.1. Since every r_j+5 is divisible by four and nine is odd, the last state gives precisely divisibility by 2^(3k+2). Conversely that divisibility makes every r_j three modulo four, and the intermediate high state (3r_j+1)/2 is odd. Since the next state is odd, the two exponents are exactly one and two. Unit status after the first step follows from the incoming numerator 3r+1; modulo nine the second state equals 5/8=4. Positivity and expansion are immediate. QED.

After the initial unit filter, the least possible entrances for k=1,2,3 are respectively

```math
59,\qquad251,\qquad4091.
\tag{TBR3.4}
```

They follow by writing r_0=2^(3k+2)j-5 with j>=1. For odd k the first j is divisible by three after this substitution and j=2 is the first unit choice; for even k, j=1 is a unit. This is a local necessary scale condition, not an all-state exclusion. The same-source bound r_0<2^(b+1) M_theta(x) rules out a k-run whenever that strict cap is at most its displayed minimum.

The [bounded arithmetic checker](../code/rapid_return_audit.py) verifies the equivalence at 196,608 root/k pairs, and the absence of four-link mechanical runs at 35,156 cyclic starts on 410 core rows with u<=128. [Exact output](../data/rapid-return-audit.json). The exact phase census TBR2.1–.3 is proved analytically above; it is not inferred from these finite counts.

## 4. TBR4 — a simultaneous refinement of the accepted BF7 escape alternative

First, a simple same-record envelope makes the low-slope sector automatic in BF7's asymptotic domain. Let theta be a positive-rise height-one R1-admitted record with R rises. The R original valley states are distinct positive integers, each three modulo four, and each is strictly below 2 m_mech. Even allowing the inadmissible multiple-of-three values enlarges this set, so

```math
4R-1<2m_{\rm mech},\qquad m_{\rm mech}>2R-1/2.
\tag{TBR4.1}
```

For the core mechanical root, the positive geometric sum gives

```math
m_{\rm mech}
=\frac{1}{3(\Lambda-1)}\sum_{t=0}^{u-1}\frac{2^{m_t}}{3^t}
<\frac1{2^\alpha-3},\qquad\Lambda=2^n/3^u.
\tag{TBR4.2}
```

Indeed 2^(m_t)<=2^(alpha t), with some strict inequalities, and the geometric series has ratio 2^alpha/3 and total multiplier Lambda. This is an elementary envelope, not a new primary theorem. Combining gives (2^alpha-3)(2R-1/2)<1.

The already accepted BF5/BF7 proof supplies R>n/32 uniformly for sufficiently large height-one R1-admitted records with m_mech<=C u^2. Hence

```math
(2^\alpha-3)(n/16-1/2)<1.
\tag{TBR4.3}
```

It follows uniformly that alpha approaches log_2(3) from above, and in particular alpha<8/5 for all sufficiently large such records. This does not assume a favourable root-growth ceiling outside BF7's stated domain.

**Composite escape restriction.** Fix C>0 and take the same sufficiently-large core-row quantifiers and q_C(u) as BF7. Every height-one admitted record has the exact mechanical chain partition TBR2.3 and satisfies either

```math
r_{\rm ex}\ge n/(64q_C(u))-4,
```

or at least

```math
\left\lceil n/696960\right\rceil
```

maximal ACTUAL rapid-return runs. Each actual run has one, two or three links, lies in a declared mechanical chain, starts in the exact phase interval TBR2.2, and carries TBR3.1–.3 on the SAME original integer tuple. The run count follows from BF7's R_2>=n/232320 and the proved maximum of three links per run. TBR1 fixes the continuation whenever a run's last rise also has an immediate-fall successor.

This is not another separate density inequality: it identifies the finite phase-chain arrangement and simultaneous state congruences in which the accepted density branch must live. However, it does NOT prove that either BF7 branch is impossible, force a long integer island, or supply a full periodic escape. Nonrapid connectors may be rigid or unresolved; they retain their exact same-root endpoint/source obligations. A conservative exchange rank is not actual mixing of a zero.

## 5. Prior comparison, requests, and remaining debt

| Claim | Strongest prior / parallel work | Relationship and remaining discriminator |
|---|---|---|
| TBR1 reset selector | LA1; original rise-end SUC; RR-R49.1 | Corollary with new root-adaptive use: a later zero valley determines the next rise without imposing new observations |
| TBR2 phase census | Elementary mechanical floor/balance; FOX2 rapid-run continuation | Explicit exact possibility-graph partition; no external novelty claim; independent phase-endpoint review requested |
| TBR3 state law | Exact two-step odd recurrence; parallel FOX2/04 | Shared elementary mechanism, consolidate once; original-state provenance is retained |
| TBR4 | BF5/BF7, original distinct anchors, positive Green envelope, TBR1–3 | Simultaneous same-record refinement; does not discharge periodic compatibility of the remaining connectors |
| Full row/all-height exclusion | LA4 only at (65,41), H<=1 | Not supplied; higher heights, larger root scales and both BF7 branches remain |

**FOX2 / HAWK2 / RAVN2:** requested independent discriminator is the exact half-open phase interval and chain census, and TBR1's use of a proved derived valley rather than an added propagation base. The elementary TBR3 overlap should be reconciled, not counted as another discovery.

**BEAR2 / B / ORCA3:** the BF7 density branch now exports bounded actual runs on exact mechanical phase chains with explicit state congruences. Determine whether the nonrapid connectors can meet periodic closure AND the forced state classes with one common source and permitted forward footprints. Do not infer a contradiction from run count alone.

**LYNX2 / C:** deterministic reset nodes can be contracted in an all-rise return graph; only the remaining nodes require genuine branching. Any positive graph path still needs whole-profile source and resource verification. These are candidate structural deductions awaiting independent review, separate from the completed independent acceptance of LA1–LA4.
