# CR13 C-I/C-P assembled insertion v2 — physical past-state PIN gluing

Date: 2026-10-09 (America/Los_Angeles). **Proposed mathematical insertion, version 2; NOT canonically promoted or independently cleared at these bytes.**
Provisional label **IAQH-R13** belongs to OTTER13's collision-free integration map, *not* a new numerical code assignment. Source owner RAVEN13/22 retains its original R8 draft; this is an OTTER13-owned prepared **export** of its unchanged analytic mathematics with FALCON13/13's two required scope repairs, disjoint IAQH notation, and renumbered formulas. If RAVEN publishes an independently reviewed corrected successor, use the reviewed owner version rather than duplicate authorities.

**Proposed destination:** insert after ORCA C-H's independently accepted and actually integrated IAQH-R8–R12 clauses, before `## Open boundary` in `docs/research/integer-admissibility/results/IA-quotient-closure-results.md`. If a proposed R8–R12 clause remains on hold, Codex resolves exact final numbering with an explicit code map; do not silently present held content as accepted. Preserve original IAQH-R1–R7 unchanged.

## IAQH-R13 — Exact physical past-state PIN gluing

**Status: Proved on the stated conditional positive-row/compatible-depth domain; final export review pending.**

In the IAQH common canonical-root convention fix integers
\[
u<n<2u,\qquad D=2^n-3^u>0,\qquad
e_t\in\mathbb Z_{\ge1},\quad E_t=\sum_{i<t}e_i\le m_t=\lfloor tn/u\rfloor
\]
with \(\sum_{t<u}e_t=n\), \(L_t=m_t-E_t\ge0\), \(L_0=L_u=0\), and cyclic indices. No integrality or true least period is assumed for this legal word. Write
\(X_t^{\mathrm{rat}}=\rho_t(e)/D>0\) for its uniquely determined *rational periodic* states, \(M=\rho_{\mathrm{mech}}/D>0\) for the **ordinary**, not quotient-mechanical, root cap, and
\[
U_t:=2^{L_t+1}M,\qquad
g_t:=m_{t+1}-m_t\in\{1,2\}
\quad(t\bmod u).
\tag{IAQH-R13.1}
\]
For \(1\le s<u\), put \(f_{t,s;j}=e_{t-s+j}\) for \(0\le j<s\), and set
\[
F_{t,s}:=\sum_{j=0}^{s-1}f_{t,s;j},\qquad
\Theta_{t,s}:=\sum_{j=0}^{s-1}
 2^{\,\sum_{i<j}f_{t,s;i}}3^{s-1-j},\qquad
P_t(s):=\bigl[2^{-F_{t,s}}\Theta_{t,s}\bigr]_{3^s}.
\tag{IAQH-R13.2}
\]
Here brackets mean the least **ordinary integer** representative in \(\{0,\ldots,3^s-1\}\) of a residue in \(\mathbb Z/3^s\mathbb Z\). Inversion of \(2^{F_{t,s}}\) is legitimate modulo \(3^s\). Unlike canonical IAQH's \(q_t\) and \(r_t\), these symbols refer only to the local cyclic past.

Assume a *licensed compatible depth vector*
\[
1\le s_t<u,\qquad 3^{s_t}\ge U_t,\qquad s_{t+1}\le s_t+1
\quad(t\bmod u);
\qquad p_t:=P_t(s_t).
\tag{IAQH-R13.3}
\]
**Depth availability is a hypothesis, not a claim for every legal rational word.** Whenever every minimal integer \(s_t^{\min}=\min\{s\ge1:3^s\ge U_t\}\) is strictly below \(u\), these minima are compatible because \(U_{t+1}=2^{g_t-e_t}U_t\le2U_t<3U_t\). Independently any \(r<u\) with \(3^r\ge\max_t U_t\) yields a compatible *uniform* choice \(s_t=r\). Actual-cycle depth availability can be imported from TRA-S137 **only in that result's original large-cycle domain**.

**Exact local gluing.** For an original edge \(t\to t+1\), suppose
\[
p_t,p_{t+1}\in2\mathbb Z_{>0}+1,\quad
0<p_t<U_t,\quad 0<p_{t+1}<U_{t+1},\quad
\nu_2(3p_t+1)=e_t .
\tag{IAQH-R13.4}
\]
Then *without imposing or testing an independent neighbor equality*,
\[
\boxed{2^{e_t}p_{t+1}=3p_t+1.}
\tag{IAQH-R13.5}
\]
**Weaker rising-height clause.** If \(L_{t+1}=L_t+1\), the oddness and the two strict physical boxes in R13.4 **alone** already imply R13.5, *without* assuming the outgoing valuation condition. Both implications hold for arbitrary allowed \(e_t\) and gap gcd \(a\), not only binary exponent words.

**Proof.** For the rational periodic profile, exact cyclic composition gives
\[
2^{F_{t,s}}X_t^{\mathrm{rat}}
=3^sX_{t-s}^{\mathrm{rat}}+\Theta_{t,s}.
\tag{IAQH-R13.6}
\]
Since \(D\) is prime to \(3\), all \(X_t^{\mathrm{rat}}\) are \(3\)-adic integers. Reducing R13.6 proves
\(P_t(s)\equiv X_t^{\mathrm{rat}}\pmod{3^s}\).
For an actual integer cyclic profile \(X_t\), TRA-S135's strict phase bound \(0<X_t<U_t\le3^{s_t}\) therefore makes its true original state equal the unique least residue: \(X_t=p_t\). This statement does *not* assume such a profile exists in the proposed local test.

For local gluing set \(y=(3p_t+1)/2^{e_t}\), a positive **odd integer** by the last hypothesis of R13.4. Subtract the rational recurrence
\(2^{e_t}X_{t+1}^{\mathrm{rat}}=3X_t^{\mathrm{rat}}+1\):
\[
y-X_{t+1}^{\mathrm{rat}}
=\frac{3}{2^{e_t}}\left(p_t-X_t^{\mathrm{rat}}\right)
\in3^{s_t+1}\mathbb Z_3
\subseteq3^{s_{t+1}}\mathbb Z_3 .
\]
Hence \(y\equiv p_{t+1}\pmod{3^{s_{t+1}}}\).
Since \(U_{t+1}=2^{g_t-e_t}U_t\) and \(g_t\in\{1,2\}\),
\[
0<y<\frac{3U_t+1}{2^{e_t}}
=\frac3{2^{g_t}}U_{t+1}+2^{-e_t}
\le\frac32U_{t+1}+\frac12
<2U_{t+1}\le2\cdot3^{s_{t+1}}.
\]
The strict penultimate inequality uses \(U_{t+1}>p_{t+1}\ge1\).
Both \(y\) and \(p_{t+1}\) lie in the same open interval
\((0,2\cdot3^{s_{t+1}})\), are odd and are congruent modulo the odd \(3^{s_{t+1}}\).
Their difference is therefore a multiple of \(2\cdot3^{s_{t+1}}\) smaller in absolute value than that modulus, so it vanishes.

For a rise \(L_{t+1}-L_t=1\), necessarily \(g_t=2,e_t=1,U_{t+1}=2U_t\).
Let \(d=2p_{t+1}-3p_t-1\). Even with **no** valuation assumption, \(d\) is an even integer. The same \(3\)-adic congruences, now applied after multiplying the original rational recurrence by \(2\), show \(3^{s_{t+1}}\mid d\); compatibility licenses this divisibility. Strict physical boxes give
\[
1-\tfrac32U_{t+1}<d<2U_{t+1}\le2\cdot3^{s_{t+1}}.
\]
As \(U_{t+1}>1\), the lower bound is greater than \(-2\cdot3^{s_{t+1}}\). Since \(d\) is divisible by \(2\cdot3^{s_{t+1}}\), it is zero. \(\square\)

**Target inclusion and exact limitation.** If the original word actually attains an integer endpoint \(D\mid\rho(e)\), its positive integer periodic states lie in all the licensed physical boxes and equal \(p_t\) by R13.6. Conversely, *if every* original phase has positive odd \(p_t<U_t\) and every prescribed outgoing valuation, R13.5 holds at every original edge, so CC-R5 gives \(D\mid\rho(e)\) and a positive integer periodic orbit. The *least odd period* remains separate unless primitivity or the accepted quotient-coprime criterion is given. This full-phase condition is a **reconstructive equivalence**, not a new independent determinant obstruction or a theorem forcing a bad PIN on hypothetical cycles. The elementary gluing includes the automatic \(a=1,R=1,D_*=D\) case (possible prime \(D\) rowwise), Mersenne-absorbed \(a>1,R=1\), nonabsorbed \(R>1\), and the \(D_*=1\) case, **provided the licensed depths and boxes hold**. It neither proves a generic cycle exclusion nor identifies a canonical root with the numerical minimum.

**Discussion.** For fixed ordinary height \(\max L_t\le h\), an admissible common depth \(r<u\) satisfying \(3^r\ge2^{h+1}M\) permits a finite cyclic original-phase automaton using the legal height transitions, the actual \(r\)-past word, occupied odd boxes and the local valuation tests; the separate neighbor-equality test used in KITE13-H2 becomes redundant *within this changed decoder*. All-phase closure remains reconstructive. With accepted row bounds a fixed-\(h\) licensed depth is \(O_h(\log n)\) on its qualifying large-row domain, giving \(n^{O_h(1)}\) states in **numerical \(n\)**, not a polynomial bit-complexity theorem.

Only on the **binary ordinary-height case** \(a=1,\ e_t\in\{1,2\}\), where cyclic ordinary rises and drops have increments \(+1,-1\) and there are no other nonzero increments, does \(\#\{t:L_{t+1}=L_t+1\}=C_q/2\). If *the same word* has distinct cyclic length-\(\ell_f\) factors, IAQH-R4.1 gives \(C_q\ge (u-\ell_f-1)/\ell_f\). Consequently **only if both physical PINs on each counted rise are positive odd and in their strict boxes** does the rise clause glue at least \((u-\ell_f-1)/(2\ell_f)\) of the original indexed edges. No such occupancy is forced for arbitrary legal words, and the binary rise count does not extend to arbitrary \(a\), alphabet or quotient \(H\).

## Proposed source/index/open-boundary patch (not applied)

- **Source map** after IAQH-R7: “IAQH-R13 (provisional): KITE13/09-G1 and /10-H2 earlier past-residue/finite-memory reconstructions; RAVEN13/12 PIN1; RAVEN13/19 PG1/PG2 blob `74a30f7a2506891c46ba406c83dfea279b2f1fac`; OTTER13/11 §6 source-audit blob `2d2cad5e927f3ec949b7530a64cae3d424b46037`; FALCON13/13 export review blob `4301f28e1ea5064b93fbd249741778b422c15991` with two required scope repairs. The changed R13 export needs an additional revision-specific review.”
- **Open boundary addition:** “The full licensed phase-PIN and outgoing-valuation test reconstructs integer cyclic recurrence and endpoint attainment; no unavoidable proper rejecting original phase has been proved. Short/subcritical pasts and sparse nonzero seams need not attain full occupied physical PIN precision, and neither condition implies generic cycle exclusion.”
- **Theory result index §12 proposed line:** “**IAQH-R13 — Exact physical past-state PIN gluing.** *Proved on the stated licensed-depth and occupied physical-box domain.* Adjacent original-phase positive odd past representatives with the correct outgoing valuation must glue exactly; on an ordinary-height rise no outgoing valuation test is needed. All-phase use reconstructs the integer endpoint; it does not independently exclude the original cycle target.”
- **No essential computation** is imported. KITE's finite row-41 DP, RAVEN's parity-only OL2 classification, LG1/long sparse memory, and any new product-balanced high-basin integer-vector union retain their independently stated audit/evidence holds. Existing IAQH-R1–R7 are untouched, and no new compact companion is requested.

**Exact proposal/review boundary:** RAVEN13/22 original blob `fd78a23ddc6af071fbbf906e548d0ecfcc7c9b04`; independently accepted source PG1/PG2 at RAVEN13/19 `74a30f7a2506891c46ba406c83dfea279b2f1fac` by OTTER13/11; changed-text scope repairs explicitly required by FALCON13/13 `4301f28e1ea5064b93fbd249741778b422c15991`. Neither RAVEN nor OTTER may self-clear this revised export. **FALCON13** is the named independent reviewer of THESE EXACT BYTES; Codex alone performs canonical edits after clearing reviews.
