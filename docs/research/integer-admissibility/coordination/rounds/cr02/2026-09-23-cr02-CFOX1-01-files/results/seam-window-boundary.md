# CFOX1 — paired strictness and the finite-seam observation boundary

Date: 2026-09-23. Status: candidate analytic statements with proofs; independent review and promotion pending. This file follows the [results standard](../../../../../../results-file-standard.md). Section labels are contribution-local, not allocated canonical theorem IDs.

Shared model: **CR02-R0**, [RABT1/01, R0.1–R0.9](../../2026-09-23-cr02-RABT1-01-work.md), frozen at commit `76a9d49d71cefe1cbd4a37b30a2c19ca5bd34c2a`, blob `9debbb21d27ee605d63b73c2919be362ffe56fc5`. [CFOX1/01 Entry 2](../../2026-09-23-cr02-CFOX1-01-work.md) supplies the first full common-source witness. No shared revision is changed here. Additional proposed cuts are explicitly named intersections with R0, not silently added baseline clauses.

## Prior-result comparison

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta supplied / remaining | Disposition / owner |
|---|---|---|---|---|
| Paired parameterized S1 | TIGR1-PRE/T1; CFOX1 R0 witness and saturation | corollary of the two current lanes; new shared-model strictness | A fully compatible R0 witness and a source-independent rejection of its entire carrier at the same root | Candidate paired proof; credit TIGR1 for the cut and CFOX1 for the independent witness |
| Fixed finite seam-window R0 survival | RR-R39; GC-R8; CFOX1 three-anchor example | strengthening of the model-specific adversary | Arbitrarily prescribed fixed seam spans/horizons, exact common placement, all integer anchors and actual segments; exact demand equals budget | Candidate proof; CFOX1 |
| Survival of one-generation PRE/successor source cuts | TIGR1-PRE; RABT1 RC.9 and the fixed-window construction | orthogonal method boundary | Prepare compatible finite integer arcs so both additional clauses hold; no global propagation claim | Candidate proof; CFOX1 |
| Uniform exclusion or adaptive-observation lower bound | R0-COV | unresolved | Rejection of the covered family, not a boundary-local survivor or removal of one displayed source | Not claimed |

Repository-relative comparison only. The Green operator, CRT, parity cylinders and inverse-Collatz arithmetic are inherited. The finite-window proof is analytic; no expanded numerical test is claimed.

## Common context and imports

Use the positive coprime domain $n=u+z$, $0<z<u$, $D=2^n-3^u>1$. Set $m_t=\lfloor tn/u\rfloor$, $a_t=m_{t+1}-m_t-1$, $\omega_t=2^{m_t}3^{u-1-t}$. The section-local ratio is $\delta=D/3^u$. For a legal height source $y_t=2^{-L_t}$, $v=\operatorname{Green}(y)$ and

```math
2^{1+a_t}v_{t+1}-3v_t=y_t,\qquad
X_t^{\mathrm{odd}}=2^{L_t}v_t.
```

Import the exact R0 definitions, candidate window, metadata gates and comparator ledger. In particular R0 already imposes the full LEGAL height-one hull, not the weaker expected-adjacency singleton hull. Every control here lies in a convex hull of genuine legal sources with the SAME histogram, rise and observation record. The mixture itself need not be dyadic.

## 1. Paired S1: the common R0 witness is killed by TIGR1's inverse cut

### 1.1 Exact fixture and rejecting clause

The [replay receipt](../data/receipt.json) certifies CFOX1's R0 witness at

```math
(n,u,z)=(24727,15601,9126),\quad
x=154642999,\quad
(c_0,c_1,R)=(9127,6474,6474),\quad H=1,
\qquad (\ell,K,M)=(2,3,2),\quad g=1.
```

Its common anchored states, in temporal order $0,1,u-1$, are

```math
154642999,\quad231964499,\quad206190665.
```

It is a relaxed common witness, NOT a cycle. It satisfies every frozen R0 clause and exact Demand = Budget; the full source and all cyclic Green equations are independently reproducible from the delivered code.

[TIGR1/01 Entry 2, PRE/T1](../../2026-09-23-cr02-TIGR1-01-work.md), blob `d6714482efb8414d2b0bede5c6c327c31a63fe46`, supplies the sound inverse-height clause. At an anchored odd unit state $Y$ with height $h_s$, an unobserved predecessor height $h$ requires

```math
e=1+a_{s-1}+h-h_s\ge1,\qquad
2^eY\pmod9\in\{4,7\}.
\tag{CF-PRE}
```

This is inherited integer-edge arithmetic: $(2^eY-1)/3$ must be an odd positive integer not divisible by three. The new application is a source-aware restriction in R0; its attribution remains TIGR1's.

For the fixture, $x\equiv67\pmod{108}$ and $Y=(4x-1)/3\equiv8\pmod9$. Since $a_{u-2}=1$ and $h_{u-1}=0$, the exponent is $e=2+h$. The recorded $H=1$ permits only $h=0,1$. Then $2^eY$ is respectively $5,1\pmod9$, neither allowed. The retained predecessor-height set is EMPTY. Therefore the cut rejects EVERY R0 source at this record/root, not merely CFOX1's particular convex combination:

```math
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,
\qquad
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\cap\Phi_{\mathrm{PRE}}=\varnothing.
\tag{CF-S1-FIXTURE}
```

The modular calculation is exact algebra; no additional search is a premise.

### 1.2 Parameterized strictness, rather than a single numerical coincidence

**Bound Result. Status: proved candidate, combining the two lanes.** Retain the two legal sources of CFOX1 Entry 2 and strengthen its domain to

```math
u\ge9,\qquad \log_2 3<n/u<8/5,\qquad
0<\delta\le1/8192.
```

Their root interval $(r_7,r_6)$ has length $256/(6561\delta)>216$. Choose

```math
x=175+216\left(\left\lfloor\frac{r_7-175}{216}\right\rfloor+1\right).
\tag{CF-S1-ROOT}
```

Then $r_7<x<r_6$. Since $175\equiv31\pmod{72}$, ALL of CFOX1's R0 feasibility and exact repayment-saturation proof applies unchanged. Since $175\equiv67\pmod{108}$, TIGR1-PRE rejects every permitted predecessor height at the terminal anchor. Thus (CF-S1-FIXTURE), with this parameterized record and root, holds on every row in the displayed domain.

Upper continued-fraction approximants to $\log_2 3$ supply infinitely many such coprime rows. This is a parameterized STRICTNESS theorem on one common R0 model, and a zero-necessary exclusion of the stated root/height subclass. It does not assert that every zero has $g=1$, height at most one or the selected root congruence. Those are explicit coverage boundaries. No new prime-determinant assumption, basin floor or inverse arithmetic theorem is introduced.

## 2. Every fixed finite seam observation has a surviving common-witness family

### 2.1 Exact policy and conclusion

**Bound Result. Status: proved candidate.** Fix integers $b\ge1$ and $\ell\ge1$, independently of the row. Put

```math
b_+=b+\ell+2,\qquad
A=\{0,\ldots,b_+\}\cup\{u-b,\ldots,u-1\},\qquad
O=\{0,\ldots,b\}\cup\{u-b,\ldots,u-1\},
\qquad K=2b+\ell+3,\quad M=2b+1.
\tag{CF-WIN-POL}
```

For all sufficiently far UPPER continued-fraction approximant rows $(n,u)$ to $\log_2 3$, there are a nonreconstructing record $\theta$ with this policy, $g=1$, $H=1$, a candidate integer $x\in J_\theta$, and ONE common witness satisfying

```math
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,\qquad
\operatorname{Demand}_\theta(x)=\operatorname{Budget}_\theta(x).
\tag{CF-WIN-SURV}
```

All observed words are read from the actual legal sources below; their induced anchors and caps are retained. The statement concerns fixed seam-local spans and horizons. It is NOT a lower bound for arbitrary interior/adaptive observations, arbitrary methods, or the size of a zero-refutation certificate.

### 2.2 Legal sources and a movable interior defect

Let $r_*=\log_2 3-1$. Its binary mechanical increment sequence has no adjacent zeros, no three adjacent ones, and infinitely many occurrences of 11. The first two assertions follow from $1/2<r_*<2/3$ and the floor-increment counts over intervals of lengths two and three. If there were only finitely many 11 pairs, its eventual density would be at most $1/2$, contrary to density $r_*$.

Choose a FIXED index $t_*>b_++3$ with limiting increments $a_{t_*-1}=a_{t_*}=1$. For sufficiently close upper row slopes, this whole finite pattern is unchanged and $t_*+3<u-b-1$. Then $a_{t_*-2}=a_{t_*+1}=0$ and $a_{t_*+2}=1$.

Set $E=\{t:a_t=0\}$. Let $L^-$ be the indicator of $E\setminus\{0\}$, and form $L^+$ by moving its support at $t_*+1$ to $t_*$. Both supports are isolated legal height-one sites, avoid the mandatory anchors $0,1,u-1$, and have

```math
c_1=R=\sigma=k:=u-z-1,\qquad c_0=z+1.
\tag{CF-WIN-META}
```

They coincide throughout both seam arcs, but are distinct, so their shared record does not determine a full word. All observed ell-bit windows lie in the common arcs: a length-ell window contains at most ell odd starts, and the prefix allowance $b_+$ exceeds the furthest possible induced phase. Fixed prefix/suffix bits and the next-odd caps in R0-OBS are therefore shared too.

At the moved site $\omega_{t_*+1}=4\omega_{t_*}/3$, so their roots satisfy

```math
r_+-r_-=
\frac{\omega_{t_*+1}-\omega_{t_*}}{2D}
=\frac{\omega_{t_*}}{6D}>
\frac1{27\delta},\qquad \delta=D/3^u.
\tag{CF-WIN-WIDTH}
```

To justify the strict last bound, an eligible site with $a_{t_*-1}=1$ has $\{t_*z/u\}<z/u$. Writing $\varepsilon=n/u-\log_2 3>0$ gives

```math
\omega_{t_*}/3^u
>\tfrac13\,2^{t_*\varepsilon-z/u}
=\tfrac29\,2^{(t_*-1)\varepsilon}>2/9.
```

Every site of E has weight greater than $3^u/4$, as proved in CFOX1 Entry 2. Thus both sources and EVERY strict mixture have root loss greater than $k/(9\delta)$, satisfying the strict RR-R29 gate. Also $k/(z+1)\ge1/3$ eventually. The zero-height DX gate passes by $m_{\mathrm{mech}}>u/(6\delta)$ and $2^{\ell_0}\ge2m_{\mathrm{mech}}>u$. For observed distinct-prefix subsets, $N\le M$ is fixed and eventually $k/N\ge1/3$; their saturated entropy bound holds since $N\le2^d\le(2d+1)3^d$. Hence every R0 metadata gate is met, not discarded.

### 2.3 A finite CRT preparation makes ALL anchored segments actual

Use two AUXILIARY common physical blocks solely to construct the witness. They are not extra R0 input fields. Let $P_*$ be the common prefix through the odd bit at phase $b_++1$, and let $V_*$ be the common terminal block starting at odd phase $u-b-1$. Write their lengths $p,a$ and the odd count of $V_*$ as $s=b+1$.

These two blocks and their lengths eventually stabilize along the chosen approximants. Initial positions involve floors of finitely many $j n/u$; terminal positions use $m_{u-j}=n-\lceil jn/u\rceil$. Irrationality of $\log_2 3$ makes each finite floor/ceiling pattern stable. The moved site is outside both blocks.

Choose a residue class of x satisfying

```math
x\equiv\operatorname{ent}(P_*)\pmod{2^p},\qquad
2^a x-\rho(V_*)\equiv0\pmod{3^s}.
\tag{CF-WIN-CRT}
```

Of the three possible refinements of the second congruence modulo $3^{s+1}$, precisely one makes the integer entrance

```math
B(x)=\frac{2^a x-\rho(V_*)}{3^s}
```

divisible by three; choose either of the other two. CRT gives one fixed residue $x\equiv\xi\pmod Q$, where $Q=2^p3^{s+1}$. The prefix starts 11 and the suffix ends 10, so this class includes the original root pins. Integrality of the full suffix endpoint equation forces every suffix prefix to be integral and its actual parity word to be $V_*$; this is the existing parity-cylinder/PS fact, not an additional assumption.

Consider the finite concatenation $V_*P_*$ with the root x at its seam. Every physical state is $A_i x+B_i$ with $A_i>0$. Its distinct physical times have distinct slopes: an intervening nonempty binary block has multiplier $3^q/2^d\ne1$ by unique factorization. There is therefore a finite, explicit threshold

```math
X_* = 1+\max\left(0,
\max_i\frac{-B_i}{A_i},
\max_{i\ne j}\frac{|B_i-B_j|}{|A_i-A_j|}\right)
\tag{CF-WIN-THRESH}
```

above which all these states are positive and pairwise distinct. The initial suffix state is a unit modulo three, and actual shortcut evolution preserves that property, so every state of the concatenation is a unit. The auxiliary blocks include the next odd state after every anchor and the preceding odd state before every anchor, in addition to every observed segment endpoint.

Upper approximants have $\delta\to0^+$ and $u\to\infty$. Eventually (CF-WIN-WIDTH) exceeds Q, while $r_->m_{\mathrm{mech}}/2>u/(12\delta)>X_*$. Select ONE root by

```math
x=\xi+Q\left(\left\lfloor\frac{r_--\xi}{Q}\right\rfloor+1\right),
\qquad
\tau=\frac{x-r_-}{r_+-r_-}\in(0,1).
\tag{CF-WIN-ROOT}
```

No root enumeration is involved. Define $y=(1-\tau)2^{-L^-}+\tau2^{-L^+}$. It belongs to the exact legal height-one hull with the common record, and its Green root is x. Recursion forward along the fixed prefix sources and backward along the fixed suffix sources shows that all anchored states are exactly the prepared integer itinerary states. Therefore they are positive, odd, unit and distinct; all observed segments are actual; their common-horizon endpoints are distinct; and OddNext is injective on the entire anchored inventory. This verifies EVERY R0.4 clause on the SAME source. The PS hull contains both legal endpoint roots, so it also contains x and gives $x\in J_\theta$.

### 2.4 Why exact demand and budget still agree

At a fixed x, every y in $\mathscr Y_\theta(x)$ has the same source coordinates on the contiguous prefix and suffix anchor arcs. The Green recurrence pins ALL their normalized states, forward and backward respectively. Thus every anchored state and the observed objective are constant throughout that continuous feasible set. Its exact ceilings are the integer values of the prepared tuple. That tuple is feasible for the integer projection and attains every ceiling simultaneously. Coordinatewise decrease of the repayment cost gives (CF-WIN-SURV), including exact equality of demand and budget.

This is stronger than citing GC-R8 alone: all anchored integrality, both distinctness requirements and observed actual trajectories survive the same common placement constraints. It does not make the unobserved interior source dyadic or its entire itinerary integral.

## 3. One-generation local cuts can also be satisfied

**Status: proved candidate for an EXPLICIT proposed refinement, not a new shared R1.** Add to R0 (i) TIGR1-PRE at every anchored odd state, including its source-coordinate convex cut, and (ii) the one-generation successor source alignment and joint rise/histogram screens of [RABT1 RC.9](../../2026-09-23-cr02-RABT1-01-files/results/rise-coverage.md), original proof blob `1d9b32087573c41b476e536bcafbee65e4f41bf1`.

The fixed-window construction in Section 2 already satisfies both. The auxiliary tail begins one odd phase BEFORE its first tail anchor, and the auxiliary head extends to the next odd phase AFTER its last prefix anchor. At every relevant predecessor/successor the two legal sources agree, so the mixed coordinate is still the genuine dyadic value. The prepared actual finite integer itinerary makes the predecessor exponent pass PRE, including its unit condition. Its next-odd valuation gives exactly the common successor height and state, hence the successor source equality holds.

For the joint rise and residual-histogram screens, both genuine legal bridges have those same newly implied heights and total rise k. They directly witness feasibility of the jointly augmented anchor data; no independent per-site extremum or repeated excursion charge is used. Thus the mixed source also satisfies the displayed linear source constraints. More generally any valid LINEAR inequality for the convex hull of those same-record legal sources already holds for the mixture.

This does not contradict Section 1. Its root congruence was intentionally chosen to FAIL a short inverse constraint. Section 2 chooses a different fixed CRT class making a longer actual tail possible. One cannot silently reuse the rejected numerical fixture as a survivor of PRE.

Nor does this claim survive unlimited forward/backward propagation, arbitrary interior anchors, or a zero-necessary nonlocal observation policy. Repeated phase-aligned propagation can eventually reach the two fractional sites; full propagation is reconstructive. The theorem quantifies fixed finite seam-local information only. It provides a precise next discriminator: a mandatory interior interaction or a growing propagation/selection rule, rather than another bounded seam inventory test.

## 4. First omitted clause and scope boundary

At phase $t_*-1$ the common height is zero and $a_{t_*-1}=1$. A two-bit observation there distinguishes 11 from 10. In the first case R0-OBS forces $y_{t_*}=1/2$; in the second it forces $y_{t_*}=1$. The strict mixture has $1/2<y_{t_*}<1$ and is removed either way. This locates a specific omitted source/segment clause. It does not prove that every remaining source at the same root is removed, or that every zero supplies an observation selecting such a discrepancy.

Consequently the paired S1 in Section 1 is substantive local strictness, whereas Sections 2–3 give a boundary on how far fixed seam-local tests can be extrapolated. No full-row exclusion, neutral child, prime-D assumption, noncoprime transfer, uniform certificate lower bound or strategy change follows.

Sources: [GC-R3–R7](../../../../../direct-exclusion/geometric-complexity/results/GC-response-results.md), [GC-R8–R9](../../../../../direct-exclusion/geometric-complexity/results/GC-repayment-boundary-results.md), [DX-R18](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), [DX-R19–R23](../../../../../direct-exclusion/preimage-cover/results/DX-transport-results.md), [RR-R36–R39](../../../../../descent-completion/relative-response/results/relative-response-cycle-kernel-results.md), the frozen R0 receipt, and the attributed teammate contributions. Section 1's numerical fixture is supported by the [delivered source](../code/r0_witness_check.py) and [receipt](../data/receipt.json); the parameterized proofs do not depend on a numerical census.
