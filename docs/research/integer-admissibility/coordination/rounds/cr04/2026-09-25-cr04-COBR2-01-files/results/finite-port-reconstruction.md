# COBR2-C7–C8 — bounded ports force pure-power reconstruction

Contribution: `cr04/COBR2/01`, analytic and finite-certificate artifact.  
Clock checkpoint: 2026-09-25 08:07:47 -07:00 (America/Los_Angeles).  
Owner: [COBR2/01](../../2026-09-25-cr04-COBR2-01-work.md).  
Sources: [C1+–C6](wide-cell-arithmetic.md), unchanged CR03-R1, GC-R4/GC-R11, and the three preregistered [run records](../run.md).  
Status: candidate computer-assisted class theorem. Analytic deduction is proved below; the finite premise was checked by two different exact author algorithms. Independent mathematical and computational review is pending. No canonical promotion or new all-cycle bound is asserted.

## Consequence first

On the precise isolated-span-two source class below, **an R1 admission whose exceptional incoming states are all at most 100000 has an everywhere pure-power source**. It therefore reconstructs a genuine legal zero by C2, possibly at a different histogram. This is uniform over row length, number of isolated cells, their base heights and terminal-gap strata. The numerical restriction is on actual incoming states, not a bound on row size.

The decisive extra fact is not merely that the bounded defect graph has no simple two-defect cycle. Its only recurrent component supports one primitive auxiliary loop, and that loop's two formal legal-source expansions require DIFFERENT canonical roots. The common legal bridge condition kills it before histogram or later R1 gates are considered.

“Pure-power” means $2^{-K}$ with integer $K$. Dyadic rationals such as $5/8$ are not pure powers. This terminology replaces the ambiguous shorthand in the earlier artifact; its displayed hypotheses and formulas remain unchanged.

## Shared source-class receipt ISP2-R0

1. **Domain/carrier.** The positive coprime core $n=u+z$, $0<z<u$, $\gcd(n,u)=1$, $D=2^n-3^u>1$. Fix an unchanged R1 record $\theta$, a root $x$, and ONE admitted source $y$ with $v=\operatorname{Green}(y)$.
2. **Observation/budget.** The original all-rise record and original-only propagation semantics are unchanged. Choose nonadjacent nonanchor sites $B$. For each $i\in B$, the outside source heights are fixed at $h_i+2,h_i$, and every supporting profile has middle height in $\{h_i,h_i+1,h_i+2\}$. Triplets may share a fixed boundary but not a variable site. Outside $B$, the MEAN source values are pure powers; supporting profiles need not be concentrated there.
3. **Root window/pins.** The original root window, terminal pins, factor observations and injection constraints remain imposed. The root source is one and the root is a positive integer.
4. **Common witness/ports.** The actual outside states $2^{h_i+2}v_{i-1}$ and $2^{h_i}v_{i+1}$ are positive odd units modulo three, all from THIS SAME $v$. Their provenance must be established from existing clauses or a proved implication. A fixed source height alone is not an integer-state hypothesis.
5. **Old gates.** All original mean-source clauses and all individual supporting-profile global and tuple-conditioned support gates remain. The theorem does not need to assume those gates are transparent; it proves a stronger necessary implication before they are used.
6. **Resources.** All original profilewise histograms, rises and other resources remain exact. Unlike C5, this class does not require a common base height or endpoint-only middle heights. No expected-histogram replacement is made.
7. **Scope/coverage.** ISP2-R0 is a class of witnesses in UNCHANGED R1, not a new comparator or an assertion that every R1 witness belongs to it. A whole-record application must prove these hypotheses for EVERY candidate witness. If actual zeros lie in the class, their point-mass inclusion is unchanged.
8. **Prior.** RABT2-C1 handles span one. C1+–C6 supplies the new arithmetic and integer defect dictionary. GC-R4/GC-R11 supplies source legality. The finite graph and canonical-root check are the new remaining premises. No external historical novelty is claimed.

## C7 — finite-port pure-power reconstruction

**Claim/status.** On ISP2-R0, suppose every site with a non-pure-power mean has incoming state

```math
X_i=2^{h_i+2}v_{i-1}\le100000.
\tag{C7.1}
```

Then every source coordinate is a pure power. Consequently $y=2^{-K}$ for a legal zero $K$ at root $x$, preserving original anchor heights, rise set and terminal gap. Its histogram may differ. If a representing distribution is nonconcentrated, $\operatorname{area}(K)\le\sum_hhc_h-1$. On a record selected from a minimum-area zero at the same row/root, this last alternative is impossible.

**Proof, arithmetic reduction.** At an exceptional site, C1.3 forces normalized mean $\sigma\in\{5/2,7/2\}$ and incoming mechanical coefficient four. Collapse its two transitions. By C6, all remaining block-boundary states are actual positive odd-unit integers and the exceptional map is

```math
X\longmapsto (9X+b)/2^k,\qquad b\in\{13,17\},\quad k\in\{5,6\}.
```

All other transitions are ordinary accelerated odd transitions after retaining any pure-power intermediate states. The total expanded counts remain exactly $(n,u)$. A nonempty exceptional set therefore yields a closed walk in the finite tagged defect graph of Run 2. Condition C7.1 includes EVERY exceptional entrance; no unseen large entrance is silently discarded.

**Proof, finite graph premise.** The complete mixed graph has 3125 tagged entrances and 9418 edges. Every ordinary continuation from a tagged defect exit reaches one in at most 103 listed states and stays below 9038142; no registered cap truncated coverage. Removing the single edge $(251,13)\to(251,13)$ leaves a directed acyclic graph. The published topological rank assigns strictly increasing ranks along all 9417 remaining edges. The SCC algorithm and a separately implemented topological-elimination check agree.

Thus every nonempty closed defect walk repeats the SAME loop, whose primitive expanded counts are $(27,17)$. Repeating it $r$ times gives $(27r,17r)$; the core coprimality hypothesis forces $r=1$. Ordinary continuation through the return without taking the defect reaches one and cannot produce a different return. This is checked as part of the complete ordinary path, not assumed from an unverified stopping conjecture.

**Proof, canonical obstruction.** The sole loop is

```text
251 -(9X+13)/32-> 71 -> 107 -> 161 -> 121 -> 91 -> 137 -> 103
 -> 155 -> 233 -> 175 -> 263 -> 395 -> 593 -> 445 -> 167 -> 251.
```

Its two formal expansions replace the exceptional block by $(2,3)$ and $(4,1)$. The remaining denominator exponents are

```text
1,1,2,2,1,2,1,1,2,1,1,1,2,3,1.
```

For an exponent word $e$, let $j_t=\sum_{s<t}e_s$ and $S_t=17j_t-27t$. A rooted word is a legal canonical bridge exactly when its root is a global maximum of the cyclic score $S$. Indeed the rotated bridge condition is $17(j_{r+t}-j_r)-27t\le0$. Coprimality makes all 17 score residues distinct modulo 17, so the maximum is unique.

The scores for the $(2,3)$ expansion are

```text
0,7,31,21,11,18,25,15,22,12,2,9,-1,-11,-21,-14,10.
```

The $(4,1)$ expansion changes only the second entry, from 7 to 41. Their unique legal root indices are therefore 2 and 1. There is no common canonical root.

Yet any ISP2-R0 mean realizing this loop would make BOTH formal profiles legal at its original root. Away from the exceptional site, take the pure-power mean heights $K_t$. Averaged legal-source inequalities ensure their legality on every unaffected edge. At the exceptional site, either extreme $h_i+2$ or $h_i$ lies between its pinned outside heights, so either replacement is nonnegative and legal. Both leave the root height zero and all other coordinates unchanged. These profiles need not have the original histogram, but they must be legal bridges at the SAME root. That contradicts the distinct score maxima.

The exceptional set is empty. C2 supplies reconstruction and area descent. QED, conditional only on the stated finite graph certificate.

### What the certificate does and does not prove

The result is not confined to checking one row: the finite graph handles every possible closed defect walk with bounded entrances, and coprimality reduces the only recurrent possibility to the displayed row. No whole-row profile enumeration was used. It is also not a new ordinary Collatz verification bound, because the rejected objects are fractional common-source admissions rather than ordinary trajectories.

The result does NOT eliminate pure-power genuine-zero admissions by itself; does not identify the reconstructed histogram with the original one; does not cover adjacent variable cells, arbitrary larger height spans, or unproved integer ports; and does not say anything about exceptional entrances above 100000. The earlier uniform-height resource-parity argument is unnecessary for this stronger canonical-root proof and is not a second independent exclusion result.

## C8 — a same-root sufficient threshold, without reconstructing all states

**Analytic corollary/status: author proof.** Write $\Lambda=2^n/3^u$ and $m_t=\lfloor tn/u\rfloor$. For any positive common source with $v_0=x$,

```math
v_t=\frac{3^t}{2^{m_t}}
\left(x+\sum_{s=0}^{t-1}\frac{2^{m_s}}{3^{s+1}}y_s\right)
<\Lambda\frac{3^t}{2^{m_t}}x\qquad(0\le t<u).
\tag{C8.1}
```

The complete sum equals $(\Lambda-1)x$, by the root Green equation; each proper prefix is strictly smaller. This is an imported Green positivity/recurrence consequence, not a new independent-response estimate.

For the possible exceptional left ports $T=\{i-1:i\in B\}$, whose fixed heights are $K_t$, define

```math
\mu_\theta=\max_{t\in T}\left(2^{K_t}\Lambda\frac{3^t}{2^{m_t}}\right).
```

Then

```math
x\le\frac{100000}{\mu_\theta}
\quad\Longrightarrow\quad
\text{every ISP2-R0 admission at }x\text{ has a pure-power source.}
\tag{C8.2}
```

The set $T$ is empty only in the already pure-power case. One may bound only the ports of genuinely exceptional sites when they are known. To apply C8.2 to all candidate roots in a fixed record, first show every surviving witness has the ISP2-R0 structure and that the upper endpoint of its unchanged root window satisfies the threshold. This preserves the order of the root and source quantifiers; it does not select a favorable tuple.

## Evidence, prior comparison and review request

[Run 2 code](../code/defect_graph_audit.py), [Run 2 output](../data/defect-graph-audit.json), [Run 3 checker](../code/sole_loop_audit.py), [Run 3 output](../data/sole-loop-audit.json), and the complete [rank certificate](../data/sole-loop-ranks.b64) are retained. The 6250 decoded rank bytes have SHA-256 `882089bd635a7fc6e0c6a3e1a308a2b6e1b21de789369f3b88928a7956a9d823`. Repository blobs of all three executed Python files and the encoded rank certificate were checked against the local executed bytes before this publication.

| Claim | Strongest prior | Delta / limitation |
|---|---|---|
| C7 arithmetic form | C1+–C6; RABT2 span-two local control | Closes all-length cyclic compatibility on the bounded-port class, not just independent local ports. |
| C7 legal-root obstruction | Canonical legal bridge dictionary | Two formal expansions have different required roots; a cyclic integer trace is insufficient. |
| C7 source reconstruction | C2; GC-R12 deterministic-root implication | Same-root genuine zero may change histogram; no point-mass claim without the area selector. |
| C8 root threshold | Common Green recurrence and positive kernel | Imports a bound into C7; neither an independent-marginal comparator nor another product inequality. |
| Whole-record / all-row exclusion | Frozen R1-C6 and CR04 mission | Still needs structural coverage and treatment of genuine zeros and larger ports. |

**RAVN2 / independent reviewer requested:** audit the formal-profile legality step in C7, the exact scope of the complete defect graph, and the use of core coprimality. C8's root quantifier must remain common to all ports. The numerical premise should be independently regenerated and the rank certificate checked, not accepted solely from an author's success flag. No round closure or canonical integration is requested here.
