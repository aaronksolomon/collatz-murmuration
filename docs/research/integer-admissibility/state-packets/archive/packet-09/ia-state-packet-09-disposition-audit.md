# State Packet 09 — Self-Containment Disposition Audit

Date: 2026-08-01

Status: review-only pre-edit audit; `ia-state-packet-09.md` is not changed by
this audit

Scope: every independently retained theorem statement, open interface,
closed-route statement, historical result, and empirical row in Packet 09.
Equation-numbered parts of one theorem are grouped only when they use the same
local objects and require the same repair.

## 1. Test And Dispositions

A packet statement is self-contained iff:

1. every nonstandard symbol is defined in Packet 09's dictionary or in the
   statement itself;
2. its domain and hypotheses can be recovered without opening a source file;
3. its conclusion is an equation, inequality, cardinality, existence or
   nonexistence statement, exact equivalence, or a compact false-route
   boundary; and
4. a result code supplies provenance only, not missing mathematical content.

| Disposition | Meaning |
|---|---|
| **KEEP** | Already self-contained and compact. |
| **DEFINE** | Keep the result, but add a compact local definition or hypothesis block. |
| **SYMBOLIZE** | Replace descriptive prose by a formula using packet/canonical notation. |
| **MERGE** | Retain the content only inside a stronger adjacent result or one shared definition block. |
| **DEDUP** | Remove this duplicate occurrence; retain the theorem in its main spine location. |
| **REMOVE** | Omit from the packet: it is external-context shorthand, obsolete provenance, diagnostic-only data, or too weak for the critical state. |

## 2. Dictionary Repairs Required Before Result Editing

These are definitions, not additional results.

| Object | Current state | Disposition |
|---|---|---|
| Positive integral repayment | Used throughout CTF but not defined | **DEFINE:** $L$ has positive integral repayment iff $(\mathsf A_a^{\mathrm{br}})^{-1}v(L)\in\mathbb Z_{>0}^u$. |
| Rooted character | Packet defines only $\operatorname{Char}_a$ | **DEFINE:** add the phase-rooted $\operatorname{Char}_{a,t}$ and state $\operatorname{Char}_{a,0}=\operatorname{Char}_a$. |
| Caps | $\operatorname{Cap}_k(L)$ and “proper cap” are used but absent | **DEFINE:** $\operatorname{Cap}_k(L):=v(L)\mathbf1_{\{L>k\}}$ (with the source's exact indexing convention) and $0\le k<H$ proper. |
| Descent rank | Packet uses $\delta$ while CTF also uses $r_{\mathrm{def}}(L)$ | **MERGE:** state once that $r_{\mathrm{def}}(L)=\delta=\#\{t:g_t>0\}$. |
| Coarea data | Packet later uses $m,e,\sigma$ | **DEFINE canonically:** $m_{\mathrm{top}}(L)$, $e_{\mathrm{exc}}(L)$, and $\operatorname{slack}_{\mathrm{co}}(L)=z+1-H-m_{\mathrm{top}}(L)$. Avoid bare $m,e,\sigma$. |
| Defect states | Packet later uses $W_i$ | **DEFINE canonically:** $W_i^{\mathrm{def}}=(x_{\tau_i}+1)/2$ on the positive branch. |
| Cofactor closure and full gluing | Used as prose predicates | **DEFINE:** replace them everywhere by their displayed divisor/seam equations, or define the predicates once. |
| Sheet potential gradient | $\nabla\mathbf r$ and $c_s^{\mathrm{sh}}$ appear without definition | **DEFINE:** $c_s^{\mathrm{sh}}=r_{s+1}-r_s$ and $\nabla\mathbf r=(c_s^{\mathrm{sh}})_s$. |
| Semimodule core objects | $B_L,T_u,T_z,[u]_Y,\nu_h,I_L,N_L$ enter only in SDP-R18--R18b | **DEFINE LOCALLY:** keep them in the SDP-R18 block rather than expanding the global dictionary. |
| Signed notation | NDC uses bare $A,\sigma,\gamma_t$ beside packet $\mathsf A_a^{\mathrm{br}},s,g_t$ | **NORMALIZE:** use $\mathsf A_a^{\mathrm{br}}$, $s=\operatorname{sgn}(D)$, and $g_t$. |

## 3. Inherited IA Spine

| Result/block | Self-containment finding | Disposition |
|---|---|---|
| IA-R1.2 | $A_I,B_I,\Theta_I$ are not defined. | **DEFINE:** add the three block products/sum in one line; retain the formula. |
| IA-R1.3 | $C$ and its cyclic dimension $m$ are only implicit. | **DEFINE:** declare $C=(A_i\operatorname{shift}-B_i)_{i\bmod m}$; retain determinant/SNF. |
| IA-R1.5 | $\mathscr K_d,f_d,m_{f_d},D$ are defined. | **KEEP.** |
| IA-R2.1 | All operators are defined. | **KEEP.** |
| IA-R2.2 | $\alpha,y,H$ are defined locally or in the dictionary. | **KEEP.** |
| IA-R2.27 | $J_h$ is absent. | **DEFINE:** $J_h:=\{r:L_r^{\mathrm K}\ge h\}$; retain the boundary/plateau inequality. |
| IA-R2 untagged loss-layer line | $\operatorname{wt}_\omega,\partial_z,\operatorname{rise}$ are absent. | **SYMBOLIZE:** expand $\operatorname{wt}_\omega(J_h)=\sum_{t\in J_h}\omega_t$ and either define the $z$-boundary/rise in one line or remove the secondary inequality. |
| IA-R2.43 | All symbols and the cycle domain are stated. | **KEEP.** |
| IA-R3.4 | The groups are defined but the maps are not. | **DEFINE:** display the injection $[r]\mapsto[D_{\mathrm{red}}r]$ and reduction map. |
| IA-R3.5 | Exact and uses defined row data. | **KEEP** after IA-R3.4's maps are added. |
| IA-R3.8 | Exact; “cofactor closure” needs no prose alias. | **KEEP** with the divisor equation as the predicate. |
| IA-R3.9 | $\nabla\mathbf r$ is missing. | **DEFINE** the cyclic gradient; retain the energy identity. |
| IA-R3.18--IA-R3.20 | Lifted variables are defined; scope $d>1$ and the common lift gauge are missing. | **DEFINE** the scope once, then **KEEP** all three formulas. |
| IA-R3.21 | “cofactor closed” points backward. | **SYMBOLIZE:** replace it by $D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)$. |
| IA-R3.23 | $B_H^{\mathrm{leg}}$ is undefined. | **DEFINE** its exact extremal defect-oscillation expression; otherwise **REMOVE** this line. It is not meaningful as written. |
| IA-R3.24--IA-R3.25 | “full gluing” is missing; the bounds themselves are compact. | **DEFINE** $\widehat H_s=\widehat R_{s+1}$ once; retain both formulas and the $2^{71}$ hypothesis. |
| IA-R3.28 | Exact recurrence in already defined lift variables. | **KEEP.** |
| IA-R3.42 | $U,\mathbf d^-,\mathbf b^J,e_t,J$ are undefined and bare $U$ conflicts with sheet notation. | **DEFINE/SYMBOLIZE:** introduce a theorem-local repayment vector $\mathbf u$, $J=\{L=H\}$, and the peeled source; retain only if the complete four-symbol definition fits in two lines. |
| IA-R4.14 | Contracted amplitudes and $\Theta_I$ are not locally typed. | **MERGE** with IA-R1.2 after defining the positive contracted circuit specialization. |
| IA-R4.16 | $\operatorname{gap}_0,\operatorname{wt}_i,\ell_i^{[b]}$ and “budget” all point outside. | **SYMBOLIZE** only if their three definitions are imported; otherwise **REMOVE** from the packet spine and retain the simpler exact pin-budget boundary in Section 8. |
| IA-R5.9 | Fully symbolic in packet notation. | **KEEP.** |
| IA-R5.15f | $n(I),\ell(I),q_{\mathrm{first}},q_{\mathrm{last}}$ need a contracted-segment definition. | **DEFINE** one local tuple; retain the two-atom classification. |
| IA-R6.2--IA-R6.4 | $n_k^{\mathrm{ch}},D_k^{\mathrm{ch}}$ are only named “chord data.” | **DEFINE** $u_k^{\mathrm{ch}},n_k^{\mathrm{ch}},D_k^{\mathrm{ch}}$ from the canonical glossary; retain both formulas. |
| IA-R7.0--IA-R7.3 | Exact domain and canonical symbols are present. | **KEEP.** |
| RBN-R9.3 | $\mathcal L,C_{\mathrm G},c_{\mathrm{LF}}$ are absent and the imported estimate is not the packet-level conclusion. | **REMOVE** this display; state the resulting IA-R8 complexity bounds directly. |
| IA-R8.0d--IA-R8.0e | Bare $K,H_Q$ are undefined/deprecated. | **SYMBOLIZE:** use $\lvert\operatorname{supp}Q_L^{\mathrm K}\rvert$, $\lVert Q_L^{\mathrm K}\rVert_\infty$, and $\operatorname{ht}(L)$. |
| IA-R8.4c | $L_J$ is absent. | **DEFINE:** $(L_J)_r^{\mathrm K}=\mathbf1_J(r)$; retain the cyclotomic formula and nonadmissibility. |
| IA-R9.0 | Domain and conclusion are exact. | **KEEP.** |

## 4. Positive CTF Spine

| Result/block | Self-containment finding | Disposition |
|---|---|---|
| CTF-R1 | Becomes exact after repayment/cap definitions. | **KEEP** after the dictionary repair. |
| CTF-R1a | Present only as “no vanishing proper cap.” | **SYMBOLIZE:** for minimal positive height, $0\le k<H\Rightarrow D\nmid\operatorname{Char}_a(\operatorname{Cap}_k(L))$. |
| CTF-R1b | $\eta,B$ and the cap window are absent. | **DEFINE** the low $B$ bits of the integral repayment; retain the congruence. |
| CTF-R1c--CTF-R1d | The three half-sources and their class space are absent. | **DEFINE** $v^-,b^{\mathrm{top}},e^{\mathrm{top}}$ together, then retain both class and nonrepayment statements. |
| CTF-R2 | $\Theta_j,\ell,\sigma$ are local but not introduced. | **DEFINE** the entrance block and use a nonconflicting local $\sigma_{\mathrm{exit}}\in\{1,2\}$. |
| CTF-R2a | The five $(A,B,q)$ arc types are meaningful after CTF-R3 defines an arc. | **MERGE** immediately after the CTF-R3 arc equation. |
| CTF-R3 | Arc equation, product identity, and height/rank bound are compact. | **KEEP**, replacing bare $m_{\mathrm{top}}$ by $m_{\mathrm{top}}(L)$. |
| CTF-R3a | “extremal two-sided CRT hierarchy” is only a source pointer. | **SYMBOLIZE:** import the proper-window CRT interval and unique-representative inequality; otherwise remove the phrase. |
| CTF-R3b | “amplitude cap and dichotomy” is only a source pointer. | **SYMBOLIZE** the cap and two branches in the same local window notation as CTF-R3a. |
| CTF-R3c | $Y_{n,u,H}$ is absent. | **DEFINE** its explicit formula, then retain $Y_{n,u,H}<155\le x_{\min}$ exclusion. |
| CTF-R4 | $b_s,c_s^{\mathrm{sh}}$ are absent. | **DEFINE** sheet carry $c_s^{\mathrm{sh}}$ and its valuation level $b_s$ locally. |
| CTF-R5 | Every digit symbol is absent. | **DEFINE** the low/high $B$-bit split and transfer matrix $A$ in one block; retain the identity. |
| CTF-R5a | $\operatorname{Debt}_{B_{\mathrm{dig}}}$ and $B_{\mathrm{dig}}$ are absent. | **DEFINE** canonical digit depth/debt; retain the zero-digit consequence. |
| CTF-R5b | Only a theorem name and a negative caveat remain. | **SYMBOLIZE** the exact ordered-excursion identity if compact; otherwise **REMOVE** and keep only “does not imply legal deletion” in Section 8. |
| CTF-R6 | $P_B,Q_B^{\mathrm{mod}},b_B,A$ are absent. | **DEFINE** the debt state once; retain the recursion. |
| CTF-R6a | “synchronizes” has no displayed equality. | **SYMBOLIZE** the exact debt/carry equality, or **MERGE** into CTF-R6. |
| CTF-R7 | “eventual same-class scale coalescence” has neither equivalence relation nor scale map. | **SYMBOLIZE** the coalescence equation with its quantified scale. |
| CTF-R7a--CTF-R7c | Three named contractions point wholly outside. | **MERGE** into one compact rational-contraction formula if they share the same transfer map; otherwise remove the names. |
| CTF-R8--CTF-R8a | “transport” and “rerooting unit” are unspecified. | **MERGE/SYMBOLIZE** one conjugacy equation and one unit factor. |
| CTF-R9 | Boolean deletion closure has no algebra. | **SYMBOLIZE** the indexed deletion law. |
| CTF-R10 | Exchange holonomy has no defined refinement or holonomy. | **DEFINE** only if a single cocycle identity suffices; otherwise **REMOVE** as too context-heavy. |
| CTF-R11 | Decoder is merely named. | **SYMBOLIZE** its exact prefix-extrema reconstruction map. |
| CTF-R12--CTF-R12a | Representative cycles and space--scale code are unnamed objects. | **SYMBOLIZE** the finite-state recurrence/classification; otherwise merge into one sentence with exact domain cardinality. |
| CTF-R13 | $\operatorname{Poset}(a)$ is absent and SDP-R18 gives the stronger canonical gap-poset dictionary. | **MERGE** into SDP-R18; remove the opaque $\operatorname{Poset}(a)$ line. |
| CTF-R13a--CTF-R13b | Prose-only and structurally subsumed by SDP-R18's legal-cell/gap-ideal cover law. | **MERGE** into SDP-R18.7--SDP-R18.11. |
| CTF-R13c | Rational-Catalan cardinality is exact and self-contained. | **KEEP.** |
| CTF-R14--CTF-R14a | “vertical calculus,” “positive lift,” and “sibling exchange” are undefined. | **SYMBOLIZE** one vertical-cover response identity and strict-order consequence; otherwise remove. |
| CTF-R15 | “normalization and component lowering” has no map. | **SYMBOLIZE** the normalized odd-state map and lowering identity, or merge with CTF-R15a. |
| CTF-R15a | Bare $m,e,\sigma$ are locally explained but noncanonical. | **SYMBOLIZE:** $H+m_{\mathrm{top}}(L)+\operatorname{slack}_{\mathrm{co}}(L)=z+1$ and $1\le e_{\mathrm{exc}}(L)\le\operatorname{slack}_{\mathrm{co}}(L)$. |
| CTF-R15b--CTF-R15c | “gate,” “pins,” “amplitudes,” and “digits” are external labels. | **SYMBOLIZE** their exact inequalities/congruences; retain only those used by R16--R19. |
| CTF-R16--CTF-R16b | All three are prose-only parameter forcing. | **SYMBOLIZE** the forced rectangle/inequality system in canonical coarea notation. |
| CTF-R17--CTF-R17a | “source/lift pins” and “global pin” are source pointers. | **SYMBOLIZE** the exact congruence and shortest-arc bound. |
| CTF-R17b | “relaxed clumped families” are undefined. | **DEFINE** the two tile families and give one explicit relaxed solution, or **REMOVE** from the spine and retain its role in the closed-route section. |
| CTF-R17c | “both clumped families” depends on CTF-R17b's missing definition. | **MERGE** with a locally defined R17b family and state $n\ge232\Rightarrow\varnothing$. |
| CTF-R18 | Uses noncanonical bare coarea symbols. | **SYMBOLIZE:** $m_{\mathrm{top}}(L)\le4e_{\mathrm{exc}}(L)\le4\operatorname{slack}_{\mathrm{co}}(L)$ and $H+5\operatorname{slack}_{\mathrm{co}}(L)\ge z+1$. |
| CTF-R18a | $G_I^{\mathrm{gap}}$ is in the canonical glossary but not Packet 09. | **DEFINE** $G_I^{\mathrm{gap}}=\sum_{t\in I}g_t$ locally; retain the inequality. |
| CTF-R18b | $\ell,h,\Gamma_{\mathrm{run}},\zeta$ are absent. | **DEFINE/SYMBOLIZE** the zero-run variables; retain only if the full bound fits in a compact block. |
| CTF-R18c | Bare $\sigma$ is noncanonical. | **SYMBOLIZE** both lower bounds with $\operatorname{slack}_{\mathrm{co}}(L)$. |
| CTF-R19.2 | $r_{\mathrm{def}}$ duplicates packet $\delta$. | **SYMBOLIZE:** $\delta<(35/4)\operatorname{slack}_{\mathrm{co}}(L)$. |
| CTF-R19.6--CTF-R19.7 | $W_i$ is absent; $h_i,d_i$ are present. | **DEFINE** $W_i^{\mathrm{def}}$ and retain both exact equations. |
| CTF-R19.10 | “tokens” are not defined. | **DEFINE** $\mathcal T_I^{\mathrm{def}}$ and state $\#\mathcal T_I^{\mathrm{def}}=G_I^{\mathrm{gap}}\le\operatorname{slack}_{\mathrm{co}}(L)$. |
| CTF-R19a.3--CTF-R19a.4 | The packet names formulas but does not show them. | **SYMBOLIZE:** import the one-defect nonexistence and exact two-defect equations. |

## 5. Signed Negative Foundation

| Result/block | Self-containment finding | Disposition |
|---|---|---|
| NDC-R1.1--NDC-R1.4 | Bare $A$ and rooted character are undefined/inconsistent. | **SYMBOLIZE** with $\mathsf A_a^{\mathrm{br}}$ and locally defined $\operatorname{Char}_{a,t}$. |
| NDC-R2 | $\mu,v,y$ need one signed-repayment declaration. | **DEFINE** once and retain the three equivalent equations. |
| NDC-R2a | $m^-$ is absent. | **DEFINE:** $m^-:=\min_t y_t$; retain product and bound. |
| NDC-R3 | Exact cap deletion appears only as prose. | **SYMBOLIZE** the character equivalence and coordinatewise strict lowering. |
| NDC-R4 | Arc variables are inherited from CTF-R3 and the sign is explicit. | **KEEP** after the common arc definition. |
| NDC-R4a | “reversed extremal CRT window” is only a pointer. | **MERGE** with the CTF-R3a window after stating the sign reversal. |
| NDC-R5.6--NDC-R5.8 | $\operatorname{Code}_B,\operatorname{Debt}_B$ are absent. | **DEFINE** the signed code/debt pair locally; retain the opposite-cone identities. |
| NDC-R6a | Exact atom data use packet symbols. | **KEEP**, correcting typography to `$-5:$`. |
| NDC-R6b | $\operatorname{Char}(v)$ is unrooted and proper cap residues are only described. | **SYMBOLIZE** with $\operatorname{Char}_{a,0}(v)=68\cdot139$ and display the two nonzero residues. |
| NDC-R6c | “class shadows” are undefined. | **SYMBOLIZE** the doubling-orbit period equation if it matters; otherwise **REMOVE** as calibration detail. |
| NDC-R7.1--NDC-R7.6 | Uses deprecated $\gamma_t,\sigma$. | **SYMBOLIZE** with packet $g_t,s$; retain both equations. |
| NDC-R7.4 | Bare $m$ is absent. | **DEFINE** the minimum odd magnitude/root used by the theorem; retain $m\equiv-s\pmod4$. |
| NDC-R7.9--NDC-R7.10 | $m$ and $O_m(1)$ point outside. | **DEFINE** $m$ and replace $O_m(1)$ by the explicit theorem constant if compact; otherwise keep only the exact slope bound $n/u>\log_2(26/9)$. |
| NDC-R7a | “height-zero $z=1$” is exact in packet notation. | **SYMBOLIZE:** $D<0,z=1,H=0\Rightarrow(n,u,L)=(3,2,0)$. |
| NDC-R8 | $h,S_{\mathrm{in}},S_{\mathrm{out}},R_C,A_C,B_C$ are absent. | **REMOVE** unless all variables can be defined in one standard-run line; it is not needed by the SDP-R18b spine. |
| NDC-R9 | Entirely prose-only and superseded in presentation by the common CTF/SDP coarea dictionary. | **MERGE** only the sign-transport equation into the relevant CTF result; remove the name-only sentence. |
| NDC-R10.1--NDC-R10.3 | $h_i,d_i,\delta,Q,\mathscr H_i$ are defined. | **KEEP.** |
| NDC-R10.5--NDC-R10.6 | Local $A_j,B_j,c_j,M_j$ are explicitly defined. | **KEEP**, replacing $\sigma$ by packet $s$. |
| NDC-R10a | Equality classification is only named. | **SYMBOLIZE** the exact $\min_iM_i=1$ alternatives. |
| NDC-R10b | Low-rank table is self-contained. | **KEEP.** |
| NDC-R10c | The prose claim lacks a set/count formula and is duplicated later. | **SYMBOLIZE once** in the finite section; remove this prose duplicate. |

## 6. SDP Spine And Open Boundary

| Result/block | Self-containment finding | Disposition |
|---|---|---|
| SDP-R1 | Cone/background terminology is present only in prose. | **SYMBOLIZE** the signed top-peel class equality and opposite Green-response identity after CTF/NDC source definitions. |
| SDP-R2 | $\Psi_s$ and $\delta$ are defined; the bijection is exact. | **KEEP.** |
| SDP-R3 | All four obstruction presentations are defined except rooted $\operatorname{Char}_{a,0}$. | **KEEP** after the rooted-character definition. |
| SDP-R4 | Exact classification using packet data. | **KEEP.** |
| SDP-R5 | Lift indices $\ell_i,k_i,p_i$ are not defined. | **DEFINE** the binary/ternary lift equations locally; retain both budgets. |
| SDP-R6 | “ballot root,” “proper window,” and reconstructed representative are not stated. | **SYMBOLIZE** the ballot partial-sum condition and CRT interval; otherwise remove this prose-only result. |
| SDP-R7 | Polynomial and resultant conditions are exact. | **KEEP.** |
| SDP-R8 | Exact conclusion; imported hypotheses are identified elsewhere by IA-R9.0 and CC-R11. | **KEEP**, but state those two hypotheses explicitly rather than “its imports.” |
| SDP-R9--SDP-R9a | Adjacent-pair and parity conclusions are prose-only. | **SYMBOLIZE** the paired-return equality and landing parity. |
| SDP-R10 | Finite domain and exact orbit conclusion are clear. | **SYMBOLIZE** as a quantified $\operatorname{Ret}_s$ statement plus the three periodic atoms; avoid transition-count prose here. |
| SDP-R11--SDP-R11a | The endpoint factor and Mersenne implication are not displayed. | **SYMBOLIZE** the open-segment product/balance and the exact implication. |
| SDP-R12--SDP-R12a | Positive margin is displayed; negative contact equation is not. | **KEEP** the positive formula and **ADD** the negative Diophantine equation. |
| SDP-R13 | Main circuit equation is exact; CRT class, ray equation, and prime-allocation law are prose-only. | **SYMBOLIZE** those three clauses or remove them individually. Do not retain “one exact class” without the congruence. |
| SDP-R14 | Domain, counts, and conclusion are exact. | **KEEP**, preferably as one cardinality-zero formula. |
| SDP-R15 | Three decisive inequalities are exact. | **KEEP**; remove the external `CB-R5` name from explanatory prose unless its certificate is stated. |
| SDP-R16 | Exact all-length conclusion and positive conditional boundary are present. | **KEEP.** |
| SDP-R17 | Every decorated CRT symbol is introduced only by the result itself, but its factors are not defined. | **DEFINE LOCALLY** $\mathfrak a_i^\Psi,\mathfrak b_i^\Psi$, coefficients, and representative before retaining R17.1--R17.5. |
| SDP-R17a | Content and reduced sources are not defined. | **DEFINE LOCALLY** the gcd content and divided source vector; retain both formulas. |
| SDP-R18.1--SDP-R18.3 | $B_L,[u]_Y,[z]_Y,T_u,T_z,\operatorname{Core}_{\mathrm{desc}}$ are absent. | **DEFINE LOCALLY** the $q$-integer, flat boundary, transversals, and core. |
| SDP-R18.4--SDP-R18.11 | Semimodule, gap ideal, lattice laws, numerator, and cover update are mathematically self-contained. | **KEEP** after “normalized semimodule” is defined in one sentence. |
| SDP-R18.12--SDP-R18.13 | $\nu_h$ is absent; the modular equivalence is otherwise exact. | **DEFINE** $\nu_h$ or replace $\sum_h\nu_h$ by the already displayed variation expression; retain R18.13. |
| SDP-R18a | Minimal-generator criterion, count, mean, and variance are self-contained. | **KEEP.** |
| SDP-R18b | Presentation is compact but $I_L,N_L,m$ and grading conventions are absent. | **DEFINE LOCALLY** the descent monomial ideal, numerator, and shift; retain the presentation, determinant, SNF, and Collatz gauge. |
| Open CTF-C1 | Formula is meaningful after cap/repayment definitions. | **KEEP.** |
| Open CTF-C2 | “pins, closure, and budget” points outside. | **SYMBOLIZE** its hypotheses as one displayed system or remove this open item. |
| Uniform tight-ray dynamics | Uses defined $\Psi_s,\operatorname{Ray},\operatorname{Ret}$. | **KEEP**, preferably with the proposed inequalities displayed. |
| Prime-power flat-core cancellation | Meaningful after SDP-R18 core definition. | **KEEP.** |
| Legal semimodule decomposition | Meaningful after SDP-R18. | **KEEP.** |
| Positive Green no-crossing | “same class” and “response difference” are not typed. | **SYMBOLIZE** with $[v(L)]=[v(M)]$ and $\mathsf G_a^{\mathrm{br}}(v(L)-v(M))$. |
| Noncoprime sheet-semimodule transport | Uses defined sheet and semimodule objects and states the missing relation. | **KEEP.** |

## 7. Closed Routes And Historical Results

### 7.1 Closed-route list

| Item | Self-containment finding | Disposition |
|---|---|---|
| Independent-congruence stacking | Exact consequence of SDP-R3. | **KEEP.** |
| Sign-neutral cap descent | Exact $-17$ counterexample boundary. | **KEEP** after NDC-R6b includes its cap residues. |
| Cap class determines cone lift | Exact SDP-R1 boundary. | **KEEP** after SDP-R1 is symbolized. |
| Open-ray cyclic cancellation | Endpoint factor is not displayed. | **MERGE** with symbolized SDP-R11. |
| Arithmetic subrelation implies legal deletion | Clear structural nonimplication. | **KEEP.** |
| Proper-divisor cap descent | Points to an undefined “projected-zero population.” | **MERGE** with a self-contained CTF-E16 witness. |
| Universal all-legal loss bounds | Supported by CBR-R1 but the list line alone is vague. | **MERGE** with CBR-R1's symbolic counterfamily. |
| Universal strict span--pin budget | Supported by CBR-C2 but the budget is undefined. | **MERGE** with a compact CBR-C2 counterexample inequality. |
| Fixed radius one or two | “interval-hull witnesses” and radius are absent. | **MERGE** with RT-E1 only if its finite population/radius is defined; otherwise remove. |
| Raw census as explanation | General scope warning, not a mathematical result. | **KEEP** as one short interpretation rule. |
| Finite absence beyond scope | Exact SDP-R10/R14/R15/R16 distinction. | **KEEP.** |

### 7.2 Historical theorem rows

| Result | Self-containment finding | Disposition |
|---|---|---|
| CBR-R1.2--CBR-R1.4 | Current packet shows only the losses, not the two ratios that tend to zero; $\Delta_{\mathrm{rot}}$ is absent. | **SYMBOLIZE:** define $L_u=e_2$, show $Q_{L_u}^{\mathrm K}=2+X-X^2$, and retain the two normalized limits. This fully replaces the prose “both bounds false.” |
| CBR-C2 | Presently only names “witnesses.” | **SYMBOLIZE:** retain one exact witness $\operatorname{gap}_{\mathrm{actual}}(L)<0$ with its row/domain and define the gap from canonical span costs; omit panel narrative. |
| CRF-R23 | $J,c$ are unexplained. | **DEFINE/SYMBOLIZE:** $J=t-k$, $c=u-t$, hence required precision $3^{J+c}=3^{u-k}$. |
| CRF-R30 | “favorable-node predicates” are absent. | **SYMBOLIZE:** define the ordered pair and retain $\alpha=n(U_R)-1$, $\beta=u(U_L)-1$, which implies the two predicates have no joint solution. |
| SP-R13 | The user's example is not locally meaningful as written. | **DEFINE:** add $I_p=[\alpha_p,\beta_p]\cap\mathbb Z$, $W_p=\beta_p-\alpha_p+1$, $\Pi_p=3^{o_p}$, $r_Q\equiv2^{-\ell_p}c_p\pmod{\Pi_p}$, $\tau_p=[\beta_p-r_Q]_{\Pi_p}$, and $\mathcal M_p=I_p\cap(r_Q+\Pi_p\mathbb Z)$ before the equivalence. |
| CC-R10 | No formula or constant; now superseded by SDP-R15 on the live negative rank-three use. | **REMOVE.** |
| CC-R11 | Formula is present but hypotheses point outside. | **SYMBOLIZE:** $n,u\in\mathbb Z_{>0}$ and $n\log2-u\log3>0\Rightarrow D>10^{-3}n^{-13.3}2^n$. Retain because SDP-R8/CTF depend on it. |
| WFE-W7 | The minimized object is absent. | **SYMBOLIZE:** for the clumped word $w=1^u0^z$, state $\min_jX_j(w)=(3^u-2^u)/D$ and its near-critical limitation. |
| CRF-C1 | “diagnostic” has no mathematical conclusion and no live dependency. | **REMOVE.** |
| CRF-C2 | Same defect as CRF-C1. | **REMOVE.** |
| CBR-C1 | Exact null result can be concise. | **SYMBOLIZE:** $\#\{L\ne0:3\le n\le22,\gcd(n,u)=1,D>0,D\mid\rho(L)\}=0$. |
| SP-R10 | Pure law-of-excluded-middle routing with no restriction. | **REMOVE.** |
| SP-R23 | Only a special sufficient route to SP-R13 and no uniform coverage. | **REMOVE** after SP-R13 is stated correctly. |
| L2-R5 | Strictly subsumed and no live dependency. | **REMOVE.** |
| L2-R16 | Circular target is a useful non-reuse warning. | **KEEP AS WORDS**, but state the circular dependence $p=p(\arg\min_jX_j)$ explicitly. |
| L2-R18 | Oversized identity superseded by endpoint compression. | **REMOVE** unless the exact endpoint formula is itself needed elsewhere. |
| ML-R7--ML-R8 | Outside the declared Collatz branches and no live dependency. | **REMOVE.** |
| CC-R9 | Counts necklaces without $D\mid\rho(w)$ and supplies no IA restriction. | **REMOVE.** |

## 8. Empirical And Finite Rows

### 8.1 Pre-CTF rows

| Result | Self-containment finding | Disposition |
|---|---|---|
| WU-E1 | “three compression mechanisms” is undefined; counts alone convey no result. | **REMOVE.** |
| WU-E2 | $G_{\mathrm{lift}}$ and its population are absent; finite lower bound has no live consequence. | **REMOVE.** |
| WU-E3 | “quarter-prefix completion” and “required weight” are absent. | **REMOVE.** |
| WU-E4 | “continuation” and record policies are absent. | **REMOVE.** |
| PLC-E1 | “prime-local/resultant coordination” states no equation or count by outcome. | **REMOVE.** |
| RT-E1 | “interval radius” and population are absent, but the result supports a retained closed-route boundary. | **DEFINE/SYMBOLIZE** only if the finite set $\mathcal P_{\mathrm{LH}}$ and least excluding radius $b_{\min}(L)$ are retained: $\max_{L\in\mathcal P_{\mathrm{LH}}}b_{\min}(L)=6$. |
| RT-E2 | Decoder, sources, closure, and “constant proper power” are all external. | **REMOVE.** |
| RT-E3 | Sampled motif/pin-defect panel has no defined predicate. | **REMOVE.** |
| RT-E4 | “common-suffix keys” are undefined and the row is diagnostic only. | **REMOVE.** |
| RT-E5 | Fibers and potential cycles are undefined; no live theorem imports it. | **REMOVE.** |
| RT-E6 | Support/fiber collision is undefined and finite local. | **REMOVE.** |

### 8.2 CTF rows

| Result | Self-containment finding | Disposition |
|---|---|---|
| CTF-E1 | Exact and program-shaping, but the ten-row domain and predicates are omitted. | **SYMBOLIZE:** define the displayed row set $\mathcal R_{E1}$ and state $\#\mathcal L^*=1{,}552{,}622$, $\#\text{proper-cap tests}=5{,}347{,}050$, and both zero counts $=0$. |
| CTF-E2 | Graph vertices/edges are absent and the bounded acyclicity was only exploratory. | **REMOVE.** |
| CTF-E3 | Relaxed arc language is absent. | **REMOVE.** |
| CTF-E4 | Exact but tied to CTF-E3's artificial arc types and superseded by later structural rank results. | **REMOVE.** |
| CTF-E5 | “overshoot panel” has no predicate or domain. | **REMOVE.** |
| CTF-E6 | “incidence” and “full-zero class” are undefined. | **REMOVE.** |
| CTF-E7 | Green-order pass/falsifier/tree-node predicates are absent. | **REMOVE.** |
| CTF-E8 | Explicitly diagnostic pilot. | **REMOVE.** |
| CTF-E9 | Explicitly pilot with no theorem. | **REMOVE.** |
| CTF-E10 | Finite calibration only; objects absent. | **REMOVE.** |
| CTF-E11 | “charge landscape” gives no exact conclusion. | **REMOVE.** |
| CTF-E12 | Atlas is an external resource, not a packet result. | **REMOVE.** |
| CTF-E13 | Flat-gate failure could be important, but neither gate nor atlas is defined. | **REMOVE** unless one exact counterexample can be stated in packet notation. |
| CTF-E14 | Decoder calibration only. | **REMOVE.** |
| CTF-E15 | Census predicates are absent and it adds no current boundary beyond E1/E16. | **REMOVE.** |
| CTF-E16 | Supports the closed proper-divisor route and has a very compact witness. | **SYMBOLIZE:** retain $(n,u,q,L)=(12,7,23,(0,0,1,2,0,0,1,0))$ with $\operatorname{Char}_a(v(L))\equiv0\pmod{23}$ and every proper cap character nonzero modulo $23$. Omit the full panel table. |
| CTF-E17 | Million-profile sample; no structural conclusion and proper-factor collisions remain. | **REMOVE.** |
| CTF-E18 | Skeleton/signature objects are absent and the result is descriptive compression only. | **REMOVE.** |
| CTF-E19 | Strong complete negative frontier, but categories and domain are omitted. | **SYMBOLIZE:** define the E1 roots with $m_{\mathrm{top}}(L)\ge3$, give the three-category partition $(218881,225445,174553)$ with survivor count $0$, and retain “no full obstruction zero” as the exact boundary. |
| CTF-N1 | Current prose does not give the witness. | **SYMBOLIZE** the relaxed path $183\ge155\le175$ on row $(12,7)$ and state explicitly that its two arcs come from different bridges, hence it is not a circuit. |

### 8.3 Signed finite rows

| Result | Self-containment finding | Disposition |
|---|---|---|
| NDC-R10c | Exact finite theorem but currently prose/counts without set notation. | **SYMBOLIZE:** define $\mathcal N^-_{\le20}$ and state $\#\mathcal N^-_{\le20}=16100$, size survivors $=2331$, and $D\mid\rho(w)$ only for $-1,-5,-17$. |
| SDP-R10 | Already retained in the theorem spine. | **DEDUP** this table row. |
| SDP-R14 | Already retained in the theorem spine. | **DEDUP** this table row. |
| SDP-R15 | Computer-assisted proof component, not an empirical observation; already retained in the theorem spine. | **DEDUP.** |
| SDP-R16 | Proved corollary, already retained in the theorem spine. | **DEDUP.** |
| Historical $\rho$-cascade null model | Undefined and explicitly not an obstruction theorem. | **REMOVE.** |

## 9. Net Recommended Shape

The next edit should not expand every external shorthand. It should:

1. add one compact common dictionary block for repayment, caps, coarea, defect
   states, rooted characters, and sheet gradients;
2. convert the IA/CTF/NDC spine's important name-only results into equations,
   merging transport variants that share one algebra;
3. keep SDP-R14--SDP-R18b essentially intact while completing their local
   definitions;
4. replace the historical section by a small set of exact formulas:
   CBR-R1, CBR-C2, CRF-R23, CRF-R30, SP-R13, CC-R11, WFE-W7, CBR-C1, and the
   L2-R16 circularity warning; and
5. reduce empirical retention to CTF-E1, CTF-E16, CTF-E19, CTF-N1,
   NDC-R10c, and optionally RT-E1, each stated as a finite set/cardinality or
   explicit witness rather than as a panel description.

This produces more mathematical state with fewer context-dependent lines.

## 10. Exact Code-Coverage Checksum

The grouped rows above explicitly govern all of the following labels even
when one disposition applies to the entire displayed block:

- parent IA families `IA-R1`, `IA-R3`, `IA-R4`, `IA-R5`, `IA-R6`, `IA-R7`,
  and `IA-R9`, including `IA-R3.19` and `IA-R7.1`;
- `NDC-R1.3`, parent families `NDC-R5`, `NDC-R6`, `NDC-R10`, and
  `NDC-R10.2`;
- `CBR-R1.2`, `CBR-R1.3`, and `CBR-R1.4`;
- `CTF-R7a`, `CTF-R7b`, `CTF-R7c`, `CTF-R16`, `CTF-R16a`, `CTF-R16b`,
  and parent `CTF-R19a`;
- `SDP-R13.5`; `SDP-R15.1`, `SDP-R15.2`, `SDP-R15.3`;
  `SDP-R17.1`, `SDP-R17.3`, `SDP-R17.4`, `SDP-R17.5`;
  `SDP-R17a.1`, `SDP-R17a.2`;
  `SDP-R18.2`, `SDP-R18.5`, `SDP-R18.6`, `SDP-R18.8`, `SDP-R18.9`;
  `SDP-R18a.1`, `SDP-R18a.2`, `SDP-R18a.3`, `SDP-R18a.5`; and
  `SDP-R18b.1`, `SDP-R18b.2`, `SDP-R18b.3`, `SDP-R18b.4`.

This checksum is only an audit guard; it adds no result or disposition.
