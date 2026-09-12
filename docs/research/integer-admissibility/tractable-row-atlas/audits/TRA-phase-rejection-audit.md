# Cofactor Rejection And Zero-Coverage Audit

Date: 2026-09-11. Status: analytic review complete; TRA-S105–S112 promoted
with the attribution and scope clarifications below.

## Source And Review Scope

The user supplied the follow-on GPT theory return beginning “There is a
concrete advance on rejection, together with a new zero-coverage statement.”
It continues the preceding downset return, reviewed in
[the first audit](TRA-phase-minimal-audit.md). This is a claim-level integration,
not a verbatim transcript. The mathematical payload is retained in
[the new results](../results/tra-phase-rejection-results.md) and
[work Entry 30](../work/tractable-row-atlas-work-02.md#entry-30-cofactor-rejection-and-zero-coverage).
No model was invoked, no probe was launched, and no strategy reconciliation
was performed.

## Claim Disposition

| Received claim | Verified disposition |
|---|---|
| State envelopes (1)–(2) | S105.1: proved for all rational legal profiles. Mechanical cyclic arc lengths differ from their phase-zero lengths by zero or one; the positive gauge gives the height factor. No identification of the canonical root with the orbit minimum is needed. |
| Factor multiplicity (3)–(5) | S105.2: proved. Expanded covariance, parity of the cofactor-scaled integer states, and primitive-period proof. Equal factors imply a dyadic residue class; distinct starts give distinct states. |
| Cube factor bound and rejection (6)–(9) | S106: proved. Explicitly count the two kinds of exceptional starts, extended mechanical windows and optional disjoint swaps. Allowing all swaps only overcounts; restrictions near the splices cannot increase the bound. The displayed arithmetic is exact. |
| Scalable rejection (10) | S106.4: proved conditional row-family criterion. The strict exponent margin makes the factor count sublinear. S100's unspecified effective exponent does not establish this margin for all near-critical rows. |
| Odd-run denominator and maximal cap (11)–(13) | S107: proved from the usual odd-run identity after cofactor scaling and S105's envelope. Independently rejects the displayed cap and gives exponential cofactor growth under S100 trimming. |
| Constant-height run bound (14)–(16) | S108: proved with runs defined as at most one lap of distinct odd indices. The premise supplies enough distinct internal block starts; it never allows repeated-lap pigeonhole counts. |
| Distributed support, bottom floor and deep prefixes (17)–(27) | S109: proved. The all-zero bridge is separately excluded by the existing normalized endpoint at the empty ideal. The bottom conversion is already SDP-R18l.8. On the displayed row the ceiling proves the minimum cutoff is at most 48, not equality. The weaker 97-site bound and both numerical floors follow unchanged. |
| Tail-anchored full minima (28)–(29) | S110: proved ternary counterpart of S98. The displayed family has first support 2 and one zero run of length 50, so it meets the stated 97-site necessary bound but lies outside the head downset. This is not an actual-zero counterexample or a claim that every other zero restriction is met. |
| Legal persistent extra height outside the cube | S111: proved with the explicit interior-pair hypotheses. Added a displayed-row witness at odd indices 50 and 51, using mechanical floors 28,29,29 at 49,50,51. The example disproves cube membership forced by the generic hypotheses; it does not by itself disprove the factor estimate on a larger class. |
| Neutral-removal divisors and span (30)–(35) | S112: correct, but the divisor mechanism is already RWZ-R6.2–.4 and the mechanical-ceiling localization is RWZ-R29b. Promote as a temporal/root-window corollary with explicit attribution. The exact dyadic valuation and the non-exact ternary divisor must remain distinct. |
| Coverage and residual rejection (36)–(37) | Both remain open. The claimed finite-descent equivalence for head coverage is correct. Cube/cap/deep-prefix rejection and the new distributed-support domain prove neither full head coverage nor rejection of its entire remaining legal class. |

## Corrections And Scope Clarifications

1. **Cutoff minimum versus usable cutoff.** With
   $k_0=\min\{k:2^{\lfloor kn/u\rfloor}>2m_{\mathrm{mech}}\}$, the supplied
   upper bound proves $k_0\le48$. It does not prove $k_0=48$. The bound 97
   is valid using the admissible cutoff 48 regardless. The tail counterfamily
   meets this displayed necessary condition; its compliance with every
   optimal height-dependent cutoff is not asserted.
2. **Empty support.** Equal component counts require nonempty support.
   The packet's $E_D(\varnothing)=1$ and full zero-fiber equivalence exclude
   $L=0$ for $D>1$, closing this step before deriving the support floor.
3. **Ordinary span versus cyclic interval.** The removal endpoints satisfy
   $1\le r\le s\le u-1$ in the canonical temporal cut. The result excludes
   short ordinary intervals in that cut; it does not exclude a small cyclic
   interval crossing the cut. A near-full ordinary span also leaves widely
   separated small pieces possible. No cell-count or component-count lower
   bound is supplied here.
4. **Overlap is not new theorem debt.** The bottom conversion and neutral
   edge divisors already have proofs. Their role here is conversion of the
   new run bound and specialization to the retained root window. They are
   not presented as newly discovered primitive statements.

The main rejection and numerical coverage conclusions require no correction.

## Symbols And Coordinates

| Received notation | Reconciled notation |
|---|---|
| $\mu$ | Existing $m_{\mathrm{mech}}(n,u)$. |
| $q(L)$ | $\operatorname{Cof}_D(w(L))$; local $q$ is only an explicit abbreviation. This is the full target denominator, not a sheet cofactor. |
| $Y_j$ | Cofactor-scaled physical state $X_j^{\mathrm{clr}}=qX_j^{\mathrm{ph}}$; the reserved reduced Knight indeterminate $Y$ is not reused. |
| $R_H$ | Local $\operatorname{StateCeil}_H$; avoids reusing rooted residue $R$. |
| $F_\ell$, $\mathcal C_c$ | Local $\operatorname{CubeFac}(\ell)$ and $\operatorname{Cube}_c$, with the exact prior isolated-swap cube definition. |
| $\gamma=z/n$ | Written directly as $z/n$, with local real limit $\operatorname{ZeroFrac}_\infty$; the modular Knight-unit family is not reused. |
| $Q$, $\mathscr D_c$, $\epsilon_t$ | Prior $L^{\mathrm{cap},c}$, $\operatorname{PrefDown}_c$, and binary selector entries $k_t$. |
| $r_k=\lfloor kn/u\rfloor$ | Existing mechanical position $m_k$ extended to integer $k$; $r$ stays available for a Knight rank or an explicitly local support endpoint. |
| $\Omega_{\rm gap}$ | Local $\operatorname{GapAdm}_{k_0}$, with exact run threshold; not an ordered fixed-point cross determinant. |
| Tail length $d$, $\mathscr T_d$ | $k_{\mathrm{tail}}$, $\operatorname{TailDown}_{k_{\mathrm{tail}}}$; avoids the reserved sheet divisor $d=\gcd(n,u)$. |
| $\Delta$, $U$, $R$ in the removal window | $\Delta x=x_K-x_L$ and $\operatorname{RootWidth}=\lfloor m_{\mathrm{mech}}\rfloor-B$; no new scalar mechanical $U$ or rooted-residue $R$ meaning. |
| $H$, $c_{\rm supp}$, $p_w^{\rm cyc}$ | Height $H=\operatorname{ht}(L)$, explicitly defined cyclic support-component count, and the existing cyclic physical factor count. |

No persistent symbol is added to the global registry. The source uses both
physical-bit lengths and odd-step counts; all cutoffs and spans retain their
specified clock.

## Verification And Dependency Record

The review checked the supplied packet and Delta 03, TRA-S98–S104, the
canonical glossary, RWZ-R2/R3/R6/R29/R31, SDP-R18l.8 and AOP-R13.
The positive gauge is used directly rather than importing RWZ-R3's stronger
minimum-root-dependent state window. Existing Bugeaud provenance is already
recorded for S100; no new external theorem or literature claim is introduced.

Direct exact-integer evaluation confirmed $m_{48}=76$,
$\lceil81z/n\rceil\le30$,
$82\cdot2^{30}+158=88046829726<n$,
$\lceil u/98\rceil=1403347402$,
$\lceil1403347402/2\rceil=701673701$, $3^{48}>2^{76}$, and the three
mechanical floors used by the interior-pair witness. These are fixed
arithmetic checks of displayed derivations, not a probe or empirical promotion.

## Preserved Follow-On Questions

The new family rejection and the zero-complete distributed-support condition
are separate advances. A proposed head route still needs an independently
proved implication putting every minimal zero inside its selected head
principal downset, plus rejection of the whole downset. The actual remaining
class permits persistent extra heights and greater local factor complexity;
full minimality is already automatic there.

Retain three scoped adverse dispositions for later theory: a stronger
condition selecting only a special family exports its precise coverage
implication; a failed local-removal proposal retains the ordinary-span
obstruction and asks about allowed global compensation; and residual
membership or denominator decoding without contradiction remains an exact
reformulation, not exclusion. Directions, state packets, navigation and
manuscript files are not reconciled in this integration.
