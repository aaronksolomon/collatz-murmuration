# Proposed IAQH-R13 insertion — exact physical PIN gluing

**Document status:** C-P final-repair **proposed theorem text**, NOT yet integrated. Author RAVEN13; 2026-10-09 PDT. Exact source [RAVEN13/19](../2026-10-09-cr13-RAVEN13-19-work.md), blob \`74a30f7a2506891c46ba406c83dfea279b2f1fac\`. Earlier proposal [RAVEN13/22](../2026-10-09-cr13-RAVEN13-22-prop.md), reviewed blob \`fd78a23ddc6af071fbbf906e548d0ecfcc7c9b04\`; independent assembled-text audit [FALCON13/13](../2026-10-09-cr13-FALCON13-13-rev.md), blob \`4301f28e1ea5064b93fbd249741778b422c15991\`, ACCEPT with two scope repairs now incorporated. [OTTER13/11 §6](../2026-10-09-cr13-OTTER13-11-work.md), blob \`2d2cad5e927f3ec949b7530a64cae3d424b46037\`, independently ACCEPTS the original PG1/PG2 algebra. This altered export needs a **new FALCON independent delta receipt**.

**Proposed destination:** insert after the independently adopted IAQH-R8–R12 entries, if any, and before the Open boundary of [IA-quotient-closure-results.md](../../../../results/IA-quotient-closure-results.md); provisional stable code IAQH-R13 follows [OTTER13/15 §5](../2026-10-09-cr13-OTTER13-15-prop.md). Do not assume held C-H R11/R12 already proved/adopted. If Codex changes the final allocation, reconcile the unique ID and every tag/index entry together. R1–R7 remain unchanged.

---

## IAQH-R13 — Exact physical past-state PIN gluing

**Status: Proved analytically under the displayed legal-word, positive-row and licensed-depth hypotheses; promotion pending independent review of this export.**

Fix a positive integer row
\[
u<n<2u,\qquad D=2^n-3^u>0
\]
and one canonically maximum-walk-rooted legal length-\(u\) exponent word \(e=(e_0,\ldots,e_{u-1})\), \(e_i\ge1\), \(\sum_i e_i=n\). Define \(E_t=\sum_{i<t}e_i\), \(m_t=\lfloor tn/u\rfloor\), the **ordinary physical height** \(L_t=m_t-E_t\ge0\) and \(L_0=L_u=0\). These are *not* quotient heights \(H_t\) or the quotient mechanical floor \(q_t\) of IAQH-R1/R7. Put
\[
 M=\frac{\rho_{\mathrm{mech}}}{D},
\quad \rho_{\mathrm{mech}}=\sum_{j=0}^{u-1}2^{m_j}3^{u-1-j},
\quad U_t=2^{L_t+1}M.
\]
For each cyclic phase \(t\in\mathbb Z/u\mathbb Z\), denote its positive **rational** periodic root by
\[
 Y_t^{\mathrm{rat}}=\frac{\rho_t(e)}{D},\qquad
 \rho_t(e)=\sum_{j=0}^{u-1}
 2^{\sum_{0\le i<j}e_{(t+i)\bmod u}}3^{u-1-j}.
\]
All \(Y_t^{\mathrm{rat}}\) are \(3\)-adic integers since \(3\nmid D\), and the imported TRA-S135 strict phase cap is
\(0<Y_t^{\mathrm{rat}}<U_t\). An **actual** positive odd integer cycle realizing this same indexed word would have integer states \(X_t=Y_t^{\mathrm{rat}}\).

For any integer \(1\le s<u\), let \(f_i=e_{(t-s+i)\bmod u}\) for \(0\le i<s\), and define the **cyclic chronological past** exponent sum, block numerator, and ordinary least residue
\[
\mathcal E_{t,s}=\sum_{i=0}^{s-1}f_i,\qquad
\mathcal B_{t,s}=\sum_{j=0}^{s-1}
 2^{\sum_{0\le i<j}f_i}3^{s-1-j},\qquad
 \mathsf{Pin}_t(s)=
 \left[2^{-\mathcal E_{t,s}}\mathcal B_{t,s}\right]_{3^s}
 \in\{0,\ldots,3^s-1\}.
\tag{IAQH-R13.1}
\]
The bracket chooses the least **ordinary integer** representative; parity is not a property of a \(3\)-adic residue class. The actual same-word cyclic past identity gives
\(2^{\mathcal E_{t,s}}Y_t^{\mathrm{rat}}
=3^sY_{t-s}^{\mathrm{rat}}+\mathcal B_{t,s}\),
hence
\[
\mathsf{Pin}_t(s)\equiv Y_t^{\mathrm{rat}}\pmod {3^s}
\quad\text{in }\mathbb Z_3.
\tag{IAQH-R13.2}
\]
This congruence is imported \(3\)-adic integer-history information, not an additional independent closure modulus.

**Licensed-depth hypothesis — NOT automatic for every legal rational word.** Select a cyclic vector of integers \(s_t\) satisfying
\[
1\le s_t<u,\qquad 3^{s_t}\ge U_t,\qquad
s_{t+1}\le s_t+1\quad(t\bmod u),
\qquad
\pi_t:=\mathsf{Pin}_t(s_t).
\tag{IAQH-R13.3}
\]
When **every** minimal depth \(s_t^{\min}=\min\{s\ge1:3^s\ge U_t\}\) obeys \(s_t^{\min}<u\), the minimal depth vector satisfies (R13.3): writing \(\omega_t=m_{t+1}-m_t\in\{1,2\}\), legality gives \(L_{t+1}-L_t=\omega_t-e_t\le1\) and \(U_{t+1}\le2U_t\), whence \(3^{s_t^{\min}+1}>U_{t+1}\). Independently, **if** some integer \(r<u\) satisfies \(3^r\ge\max_t U_t\), the uniform choice \(s_t=r\) is valid. The imported TRA-S137 large-cycle depth guard applies only with its original hypotheses; neither its actual-target factor-injection implications nor \(s_t<u\) should be assumed on an arbitrary short rational calibration row.

**Local gluing conclusion.** At any original indexed edge \(t\to t+1\), suppose its two PIN representatives are positive **odd** integers within their **respective physical** caps, and the PIN at the outgoing phase has the prescribed actual \(2\)-adic valuation:
\[
 \pi_t,\pi_{t+1}\in2\mathbb Z_{\ge0}+1,\qquad
 \pi_t<U_t,\quad \pi_{t+1}<U_{t+1},\qquad
 \nu_2(3\pi_t+1)=e_t.
\tag{IAQH-R13.4}
\]
Then the **full exact original indexed odd-step transition** is forced without separately imposing neighbor equality:
\[
\boxed{2^{e_t}\pi_{t+1}=3\pi_t+1.}
\tag{IAQH-R13.5}
\]

**Weaker ordinary-rise clause.** If \(L_{t+1}=L_t+1\), the **positive/odd/physical-cap conditions alone**, i.e. R13.4 without its outgoing-valuation hypothesis, already imply R13.5. This rise is in **ordinary physical height \(L\)**; it is not a universal statement about quotient \(H\) changes.

**Proof.** Let \(\omega_t=m_{t+1}-m_t\in\{1,2\}\), and write
\(y=(3\pi_t+1)/2^{e_t}\). Under R13.4, \(y\) is a positive **odd integer**. Equation R13.2 and the rational recurrence
\(2^{e_t}Y_{t+1}^{\mathrm{rat}}=3Y_t^{\mathrm{rat}}+1\)
show
\[
y-Y_{t+1}^{\mathrm{rat}}
=\frac3{2^{e_t}}(\pi_t-Y_t^{\mathrm{rat}})
\in3^{s_t+1}\mathbb Z_3.
\]
Depth compatibility in R13.3 gives \(y\equiv\pi_{t+1}\pmod{3^{s_{t+1}}}\). Using
\(U_{t+1}=2^{\omega_t-e_t}U_t\), \(\omega_t\ge1\), \(e_t\ge1\), and strict physical caps yields
\[
0<y<\frac3{2^{\omega_t}}U_{t+1}+2^{-e_t}
\le\frac32U_{t+1}+\frac12
<2U_{t+1}\le2\cdot3^{s_{t+1}}.
\tag{IAQH-R13.6}
\]
The penultimate strict comparison is justified by \(U_{t+1}>\pi_{t+1}\ge1\). Also \(0<\pi_{t+1}<2\cdot3^{s_{t+1}}\). Two odd integers in this open interval that are congruent modulo odd \(3^{s_{t+1}}\) differ by a multiple of \(2\cdot3^{s_{t+1}}\), which the common open interval forbids unless the difference is zero. Hence \(y=\pi_{t+1}\), proving R13.5.

If instead \(L_{t+1}-L_t=1\), the identity \(\omega_t-e_t=1\) forces \(\omega_t=2,e_t=1\) because \(e_t\ge1\). In particular \(U_{t+1}=2U_t>1\). Without any outgoing-valuation assumption, put
\(d_t=2\pi_{t+1}-3\pi_t-1\). Equation R13.2 and R13.3 imply \(3^{s_{t+1}}\mid d_t\), and the two odd PIN values make \(2\mid d_t\). Their strict positive boxes imply
\[
1-\frac32U_{t+1}<d_t<2U_{t+1}
\le2\cdot3^{s_{t+1}}.
\tag{IAQH-R13.7}
\]
Since \(U_{t+1}>1\), its lower bound exceeds
\(-2\cdot3^{s_{t+1}}\) as well. The **only** even integer divisible by \(3^{s_{t+1}}\) and strictly between those bounds is zero; thus \(d_t=0\). This proves the ordinary-rise clause. \(\square\)

**Scope.** For an actual positive odd integer profile with a depth vector satisfying R13.3, the imported TRA-S135 cap and the same-word past congruences give \(\pi_t=X_t\), making all tests **necessary**. Conversely, if all \(u\) phase PINs are positive odd under their caps and all their prescribed outgoing valuations hold, R13.5 gives a genuine positive odd integer *cyclic profile* realizing \(e\). CC-R5 identifies this with endpoint integrality \(D\mid\rho(e)\). Its **least odd period remains separately checked** (e.g. from primitive \(e\), or the applicable IAQH-R2.5 quotient-coprime condition). Thus the **complete all-phase PIN/valuation transcript reconstructs exact endpoint closure**; it does **not** independently exclude a singleton integer cycle, prove a universally rejecting phase, or form a second congruence budget. R13 includes the automatic \(a=1,R=1,D_*=D\) branch, possible prime \(D\) **only conditionally per row**, and the nonautomatic \(a>1,Q\mid D,R=1\) and \(D_*=1\) cases algebraically where the displayed depths/caps exist; no infinite prime supply, nearcritical transfer or high-height activation is asserted.

**Discussion.** For a fixed ordinary-height cap \(L_t\le h\), every exponent satisfies \(1\le e_t\le h+2\). **If** a common integer depth \(r<u\) exists with \(3^r\ge2^{h+1}M\), a finite time-inhomogeneous graph can track the original phase, ordinary height, and a cyclic length-\(r\) past exponent memory. It retains only positive odd \(\mathsf{Pin}_t(r)<U_t\) and \(\nu_2(3\mathsf{Pin}_t(r)+1)=e_t\), and requires *both* height closure and cyclic past-memory closure. R13 glues its accepted neighboring phases automatically; the separate explicit equality in KITE13-H2's older exact graph is redundant under these stronger local tests. This remains a **reconstructive fixed-height exact decision procedure**. On the licensed \(u\ge512\), fixed-\(h\) domain where TRA-S135's \(M\) bound supplies \(r=O_h(\log n)<u\), the graph has \((h+1)(h+2)^r=n^{O_h(1)}\) memory/height states (plus phase and cyclic-wrap book-keeping) as a function of numerical \(n\), **not** polynomial cost in binary input length \(\log n\).

**Distinct binary occupied-rise corollary, with all hypotheses.** Suppose additionally **the specific word** is binary \(e_t=1+b_t\), \(b_t\in\{0,1\}\), in the **divisor-one ordinary-height** clock
\(c_t=\lfloor(t+1)(n-u)/u\rfloor-\lfloor t(n-u)/u\rfloor\in\{0,1\}\);
then \(L_{t+1}-L_t=c_t-b_t\in\{-1,0,1\}\), so its cyclic number of rises equals its number of drops and equals \(C_q/2\), where \(C_q=\#\{t:L_t\ne L_{t+1}\}\) is IAQH-R4's change count when \(a=1,H=L\).
For **this same word**, if all \(u\) cyclic length-\(s\) **past** binary factors are pairwise distinct for some \(1\le s<u\), IAQH-R4.1 (pure word counting) gives
\[
u=p_b(s)\le s+1+sC_q
\quad\Longrightarrow\quad
\#\{\text{ordinary }L\text{-rises}\}
=\frac{C_q}{2}\ge\frac{u-s-1}{2s}.
\tag{IAQH-R13.8}
\]
**Only if** the two requisite full physical PINs are positive odd/inside their caps **at every one of these rises**, the weaker rise clause forces **at least that many original true edges** in the one PIN vector without imposing outgoing valuations at those edges. There is **no theorem forcing that occupied-PIN population on a selected nonclosing legal word**, and no right to use this binary count at \(a>1\), for nonbinary gaps, or at unlicensed phase depths. The factor-unique word condition is not an independently established integer cycle.

**Open boundary.** The theorem gives lossless integer closure when *all* original physical PINs and outgoing valuations are retained, while proper selected-phase PIN rejection remains a potential zero-selective route. Neither R13 nor R4 forces an unavoidable rejecting proper subset on every hypothetical nontrivial cycle. Subcritical-past/sparse-seam nonclosing integer vectors (RAVEN/15–19; KITE and BOBCAT, subject to their independent composite audits and product-balance limitations) **do not meet R13's full attached PIN premise**, and are not countercycles. Generic prime-\(D\), nontrivial absorption \(a>1\), ultra-close gaps, arbitrary height and actual least-period exclusion remain open.

**Source map:** KITE13/09 G1 (blob \`3fcd03e063a842de463dc60256dce2f7c42c37e9\`), KITE13/10 H2 (blob \`2084365212709ddcfda3ac10aec73c472ac59703\`) provide prior phase past-state/finite graph. RAVEN13/12 PIN1 (blob \`321e24690cf0666f4da93f9f41dfc5318bbf3498\`) gives predecessor orientation. RAVEN13/19 PG1/PG2 (blob \`74a30f7a2506891c46ba406c83dfea279b2f1fac\`) proves extra local integer gluing; OTTER13/11 §6 (blob \`2d2cad5e927f3ec949b7530a64cae3d424b46037\`) and FALCON13/13 C-P (blob \`4301f28e1ea5064b93fbd249741778b422c15991\`) independently ACCEPT the source and earlier export algebra, the latter **requiring precisely the depth and rise restrictions incorporated here**. Canonical TRA-S135–S137 (blob \`d08d6c0501acbdd5aec8fb136771edced1faca82\`), IAQH-R1/R4/R7 (blob \`85598188154b393be9d1f909d176c4260e6ef9f8\`), XRS-R30a (blob \`00abffb8376c2c05519a6572628f63df29a11d6a\`) and CC-R5 (blob \`eb79bac106bfe8941d964d0c83a40de95b1a5655\`) are imports, not newly proved independent conditions.