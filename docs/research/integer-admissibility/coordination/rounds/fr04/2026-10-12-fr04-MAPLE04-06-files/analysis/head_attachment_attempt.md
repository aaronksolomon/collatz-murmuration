# MAPLE04 helper — actual head attachment attempt for x=2^74-5

> Final outcome: the registered finite certificate has passed independent
> replay. At phase 128 the required floor and canonical-height conditions
> both fail, excluding this fixed scalar's genuine head attachment. See
> Section 8 and root_gate_review.md. Earlier analytic/pending entries are
> preserved below as the record of the attempt.

Date: 2026-10-12. Analytic successor to the independently accepted five-edge fixture. **Author analysis; exact continuation and proposed test below have not received an independent review in this file.** No shared edits, numerical research execution, Lean run, or orbit-search output is supplied.

The five-edge candidate remains frozen at local blob 625cff7c784666e52ad38b636fc253e636ed36d8 and was published with its independent receipt in commit d0e3e9d3dc32e8a2ec0f6154435d02383bebb95d. This note does not revise or enlarge that accepted local claim.

## 1. Conclusion and exact remaining question

The specified scalar x=2^74-5 has an actual positive odd prefix through phase 69 with nonnegative canonical heights and the high floor. Its continuation immediately after phase 48 contains long exponent-one runs; the first additional exponent six occurs at edge 68 and still leaves height seven. Thus this analytic extension does not itself give an early head obstruction.

It also does not construct the actual connector to the late fixture. On a fixed scalar x, the entire forward orbit and its accumulated exponent are deterministic. The affine free parameter used to establish a nonempty late scalar corridor cannot subsequently be chosen independently of that orbit.

A bounded exact single-root test, specified in Section 5, can decide whether a required canonical-height or floor gate already fails before any late packet. No such test has been executed by this helper. A failure would remove this scalar from the proposed *joint canonical high-floor witness class*, while leaving the already accepted local five-edge observation-class result unchanged.

The complete five-edge fixture already has an impossible internal integer gap, independently of this head question. The new question is whether the actual root has an additional early obstruction to even attaching to the left late packet with all intervening genuine predicates.

## 2. Exact continuation through phase 69

Use the adopted row

$$
(n,u,z)=(217976794617,137528045312,80448749305),\qquad
\beta=z/u,\qquad
m_j=j+\lfloor j\beta\rfloor.
\tag{HA.1}
$$

For the actual odd trajectory, write

$$
X_0=x=2^{74}-5,\quad
e_j=\nu_2(3X_j+1),\quad
X_{j+1}=(3X_j+1)/2^{e_j},\quad
E_j=\sum_{i<j}e_i,\quad L_j=m_j-E_j.
\tag{HA.2}
$$

The already certified first 48 edges have exponents (1,2)^24 and

$$
X_{2j}=3^{2j}2^{74-3j}-5,\qquad 0\le j\le24,
\qquad X_{48}=4\cdot3^{48}-5,\quad E_{48}=72.
\tag{HA.3}
$$

Define the positive odd integers

$$
H=\frac{3^{48}-1}{64},\qquad
K=\frac{3^{10}H+17}{2048}
=\frac{3^{58}-57961}{131072}.
\tag{HA.4}
$$

Their integrality and parity follow from the exact modular calculations below.

### 2.1. First seven ones and the following two positive edges

For any odd integer X>1 with nu_2(X+1)=s>=2, its consecutive exponent-one run has exactly s-1 edges. Indeed, along such a run,

$$
X_j+1=(3/2)^j(X+1);
\tag{HA.5}
$$

for j<s-1 the state is 3 modulo four, and at j=s-1 it is 1 modulo four.

The elementary lifting-the-exponent identity gives

$$
\nu_2(3^{48}-1)=2+\nu_2(48)=6.
\tag{HA.6}
$$

Thus nu_2(X_48+1)=8, and exactly seven exponent-one edges lead to

$$
X_{55}=2\cdot3^7H-1.
\tag{HA.7}
$$

The congruence H=215 mod4096 implies H=7 mod16. Consequently

$$
3X_{55}+1=2(3^8H-1)
\tag{HA.8}
$$

has exact valuation two, since 3^8H-1=2 mod4. Therefore

$$
e_{55}=2,\qquad X_{56}=(3^8H-1)/2.
\tag{HA.9}
$$

Here X_56=3 mod4, and its next exponent is one. The following exponent is two:

$$
X_{57}=(3^9H-1)/4,\qquad
e_{57}=2,\qquad X_{58}=(3^{10}H+1)/16.
\tag{HA.10}
$$

For the last valuation, H=23 mod64 and 3^10=41 mod64 give 3^10H+1=48 mod64, of valuation four; the existing denominator is four.

The H congruence can be checked by an exact binomial identity, without following an orbit. Put a=(3^16-1)/64=672605. Then

$$
H=3a+192a^2+4096a^3\equiv215\pmod{4096}.
\tag{HA.11}
$$

### 2.2. Six more ones and the next five edges

Since 3^10H+17=2048 mod4096, definition HA.4 makes K odd and gives

$$
X_{58}+1=128K.
\tag{HA.12}
$$

Thus there are exactly six exponent-one edges from phase 58 to phase 64:

$$
X_{64}=2\cdot3^6K-1.
\tag{HA.13}
$$

A second exact congruence is

$$
K\equiv3909\pmod{4096}.
\tag{HA.14}
$$

For a compact analytic check, expand 3^58=(1+8)^29 modulo 2^29. Terms of order at least ten vanish. The surviving terms give

$$
(1+8)^{29}\equiv512418409\pmod{2^{29}},
\quad
512418409-57961=3909\cdot2^{17}.
\tag{HA.15}
$$

For explicit audit, the contributions modulo 2^29 are 1897065 for the sum of orders 0 through 3, followed by 97284096, 133267456, 506462208, 427819008, 285212672 and 134217728 for orders 4 through 9. Their sum is 1586160233, which reduces to the residue in HA.15. These are terms of a displayed binomial proof, not output from a trajectory search.

HA.14 implies the following exact continuation:

$$
\begin{array}{c|c|c}
j & e_j & X_{j+1}\\ \hline
64&2&(3^7K-1)/2\\
65&1&(3^8K-1)/4\\
66&2&(3^9K+1)/16\\
67&1&(3^{10}K+19)/32\\
68&6&(3^{11}K+89)/2048.
\end{array}
\tag{HA.16}
$$

The terminal valuations can be read from small residues. In particular,
3^9K+1=48 mod64 has valuation four, and

$$
3^{11}K+89\equiv2048\pmod{4096}
\tag{HA.17}
$$

has exact valuation eleven, yielding e_68=11-5=6. Every displayed quotient is odd and positive.

The full new edge word from phase 48 through phase 68 is therefore

$$
(1^7,2,1,2,1^6,2,1,2,1,6).
\tag{HA.18}
$$

The hand expansion stops at the exact phase-69 expression in HA.16. No eventual descent or convergence claim is inferred.

## 3. The additional prefix still passes the required local gates

The resulting checkpoints are

| Phase j | E_j | m_j | L_j |
|---:|---:|---:|---:|
| 48 | 72 | 76 | 4 |
| 55 | 79 | 87 | 8 |
| 56 | 81 | 88 | 7 |
| 57 | 82 | 90 | 8 |
| 58 | 84 | 91 | 7 |
| 64 | 90 | 101 | 11 |
| 65 | 92 | 103 | 11 |
| 66 | 93 | 104 | 11 |
| 67 | 95 | 106 | 11 |
| 68 | 96 | 107 | 11 |
| 69 | 102 | 109 | 7 |

The intervening exponent-one runs preserve nonnegative heights: on phases 48 through 55, L_j=U_j-24; on phases 58 through 64, L_j=U_j-26. Earlier phases were already certified. All these heights are bounded by U_j.

For 0<j<u, the adopted fixed-row estimate gives

$$
A_j=\frac{3^j}{2^{E_j}}
=2^{L_j+(q_j-j\lambda)/u}>1
\quad\text{when }L_j\ge0,
\qquad
q_j=[jz]_u\ge1,\quad j\lambda<1/4,
\tag{HA.19}
$$

where lambda=log_2 Lambda. Exact integer iteration gives

$$
P_0=0,\quad
P_{j+1}-P_j=\frac1{3A_j}>0,\quad
X_j=A_j(x+P_j).
\tag{HA.20}
$$

Hence every nonroot state through phase 69 exceeds x>2^71, and

$$
0<P_j\le j/3\le23<\delta x.
\tag{HA.21}
$$

Thus the continuation also satisfies its correct fine-phase corridors. The heights exceeding nine at phases 64 through 68 do not violate a global head rule: the bound h<=9 concerns original selected packet sources, not every orbit state.

No new canonical-root license follows from this finite continuation. It preserves the previously checked S129 first-support class r_first=7 but does not establish all licensed filters.

### No minimum-root assumption in the proposed test

The adopted FR03 context explicitly says that no minimum-root assumption is supplied. The proposed test therefore checks the actual required L_j>=0 and X_j>=2^71 directly.

For clarity, there is a derived implication on this fixed row: HA.19–20 show that an actual legal nonroot prefix has X_j>x. Therefore X_j<=x at j<u would imply failure of the canonical-height condition somewhere by that index. This implication is proved from the adopted phase/height inequalities, not from an added minimum-root premise. A below-x event remains a diagnostic; the certificate should still report the exact E_j and L_j that identify the required failed gate.

## 4. Why corridor nonemptiness does not give the head attachment

The accepted fixture uses the late phase a with 2^36<=a<=2^36+10. Its complete left packet begins at phase a-2 with

$$
R=616979+3145728r,\qquad L_{a-2}=5.
\tag{HA.22}
$$

An actual attachment to that packet from this fixed scalar would require

$$
X_{a-2}(x)=R,\qquad
E_{a-2}=m_{a-2}-5,
\tag{HA.23}
$$

together with every intervening canonical-height and floor constraint and the supplied shared past. If the first equation holds, r is fixed by the actual orbit value; it is no longer freely chosen from the nonempty scalar interval. Its actual next exponents must also be (1,3), followed by the fixture's retained prefix.

The proof that some r places R or Z in the correct scalar corridor establishes none of HA.23. Likewise, the actual incoming54 constructed backwards from R is not automatically the past traversed by the forward orbit of x. A selected backward history must agree with that unique prefix on every shared index.

There is also no possibility of repairing the entire fixture by a successful head-to-left connector: its five-edge Z→V relation already fails exact integer attainment. A new early certificate would identify an additional missing genuine gate, and in particular explain why this particular numeric scalar does not witness a canonical high-floor joint configuration.

The current analytic prefix reaches only phase 69. It neither attains nor rejects the forward orbit at phase a-2.

## 5. Proposed bounded exact test — not executed

### Fixed question and inputs

Test the one fixed x=2^74-5 on the row HA.1. No alternate roots, affine parameters, head classes, other rows or fixture variants are scanned.

Primary question: does the actual prefix violate either required condition L_j>=0 or X_j>=2^71 at an index j<=10000, before the late fixture's oldest possible supplied state at a-56>=2^36-56?

Secondary diagnostics: earliest X_j<x, any repeated positive odd state, and exact agreement with the analytic checkpoints HA.3–18. A below-x diagnostic is not promoted into an extra assumption.

### Proposed resource and stopping bounds

- At most 10000 odd Collatz transitions from the single input.
- Positive integer arithmetic only; no floating-point estimates or external services.
- Maximum 4096 bits for every state and for the temporary integer 3X_j+1. If the next transition would exceed the cap, stop and report the cap honestly.
- Preserve the first canonical-height failure when encountered. Continue within the same fixed bound only until the first floor failure, a repeated state, or a cap, so a short actual descent certificate can be retained if it exists.
- Stop once a floor failure has been certified; full convergence to one is unnecessary for this task.
- No extensions of step or bit bounds, or alternate-root searches, follow from a cap result.
- Use a single process. The proposed cap is small; no detached search, paid call, installation or Lean job is part of the test.

These are a proposed preregistration for the parent to place in an owned files/run.md before execution. This helper has not executed or preregistered the run on shared surfaces.

### Exact transition and record

Starting from E_0=0, for each transition form N_j=3X_j+1, compute e_j as the exponent of its largest dividing power of two, and set

$$
X_{j+1}=N_j/2^{e_j},\qquad
E_{j+1}=E_j+e_j,\qquad
m_{j+1}=(j+1)+\left\lfloor\frac{(j+1)z}{u}\right\rfloor,
\qquad
L_{j+1}=m_{j+1}-E_{j+1}.
\tag{HA.24}
$$

Preserve the complete witness prefix from state zero, including every integer state and edge exponent, rather than only a terminal number. Each row should contain j, decimal X_j, incoming exponent (blank at zero), E_j, m_j, L_j, and the three diagnostic flags X_j<x, X_j<2^71, L_j<0. A complete integer ledger proves that reported first indices are first within the recorded actual prefix.

The manifest should preserve the fixed input expression and integer value, row, source hashes, code hash, limits, stop reason, elapsed time, number of checked transitions, maximum bit length, earliest flagged indices and the hash of the complete ledger. Repeated-state claims must name both indices and the common integer; no recurrence is inferred from a hash alone.

The source baseline should include the accepted FJ publication d0e3e9d3dc32e8a2ec0f6154435d02383bebb95d and adopted FR03 blob d8d37cefd34418db592c8c6b9101618cac0e3e46. This file's analytic checkpoints are predictions, not evidence replacing the execution ledger.

### Independent certificate verification

An independent verifier can read the preserved prefix without searching any additional trajectory. It should:

1. Verify the exact prescribed input, row and consecutive indices.
2. Verify positivity and oddness of all states, e_j>=1, and every identity 2^{e_j}X_{j+1}=3X_j+1. Oddness of the target makes the exponent exact.
3. Recompute the accumulated exponents, m_j and L_j using integer division, and verify all earliest flags from the full prefix.
4. Verify the analytic first-48 word and HA.18/checkpoints, or report any discrepancy before using the later result.
5. Verify the stopping rule, step cap, bit cap, source/code/data hashes, and any repeated-state equality.
6. State exactly which genuine gate fails and distinguish that result from original ARR membership or complete-row exclusion.

No second search, different input or stronger resource commitment is needed for this verification.

### Interpretation of possible outcomes

| Outcome | Valid conclusion |
|---|---|
| L_j<0 for some recorded j<=10000 | This fixed numeric root cannot support the required canonical legal prefix to the late fixture. No minimum-root premise is used. |
| X_j<2^71 for some recorded j<=10000 | Its actual trajectory fails the required global high floor before the late fixture. This independently rules out a genuine high-floor witness from this x. |
| X_j<x alone | Diagnostic to compare against E_j and L_j; report required predicates directly. |
| A repeated state | The recorded positive odd path has a genuine finite cycle segment; any inference about the fixed-row least-period target must explicitly compare that cycle's period/exponent budget. |
| No failure before a cap | Only the checked prefix survives. The vast remaining head-to-late connector is still unproved; no formal fill-in or tail convergence is inferred. |
| Disagreement with an analytic checkpoint | Stop promotion and reconcile the author derivation or implementation using the preserved exact ledger. |

## 6. Source and claim boundary

- Adopted FR03 common C1–C6 and R6/R9: docs/research/integer-admissibility/coordination/rounds/fr03/2026-10-09-fr03-CPR1-01-files/results/FR03-results.md, blob d8d37cefd34418db592c8c6b9101618cac0e3e46.
- Fixed-row numeric delta lower used to preserve the corridors: OAC-R22.1, docs/research/integer-admissibility/descent-completion/order-apery-carry/results/order-apery-carry-results.md, blob 2505a435d34b795ee9d2544b58984310c9e73e14.
- First-support screen only: TRA S113/S127/S129, docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md, blob 918fb722c083ff3e4a97d4611a336587408fc020.
- Accepted local five-edge fixture: connector_five_edge.md, exact author text blob 625cff7c784666e52ad38b636fc253e636ed36d8; publication with independent receipt d0e3e9d3dc32e8a2ec0f6154435d02383bebb95d.

The new exact continuation is a finite analytic derivation using valuation identities, binomial congruences and the actual recurrence. It is not a numerical research run. The proposed bounded check has no result in this note. Full head attachment, original ARR occupancy and the remaining cyclic seam remain unproved.

## 7. Parent-executed numerical outcome — independent replay pending

After this analytic note was saved, the parent reported execution of the one-root test following verification of its remote preregistration commit 8542698f39099107ee55048636f5d4abba909c79. The executed preregistration stops at the first required canonical-height or floor failure; it does not adopt the optional continuation after a height failure suggested in Section 5.

I read the returned result JSON and the displayed portions of its complete CSV. The **reported** first failure is simultaneous at phase 128:

$$
X_{128}=2165514900981837779695
<2361183241434822606848=2^{71},
\qquad
E_{128}=206,\quad U_{128}=74,\quad L_{128}=128+74-206=-4.
\tag{HA.25}
$$

The recorded predecessor has E_127=198 and L_127=3; the incoming edge to phase 128 has exponent eight. With alpha_127=0, the exact height update is 1+3-8=-4. The result reports 129 states, maximum observed state size 87 bits, and first below-root diagnostic also at phase 128. All of these first-event and full-prefix claims remain pending independent replay at the time of this append.

The returned artifacts are:

- source/docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/results/root_gate_trace.csv
- source/docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/results/root_gate_result.json

The result pins trace SHA256 5422e6c400f145313ef78c35b218c5ab0a32977b69b362ffcf50a219da0c7145 and generating-script SHA256 76cbaea9155a7e405620dcddda57fe632e9d69bdb4018b692d8d5cdd63c9a66a.

I independently authored root_gate_verify.py using repeated division by two for all transition valuations, plus direct accumulated-exponent/phase/floor checks. It also checks the full first-48 formula and the independently derived continuation through phase 69. The verifier has not been executed by this helper. Its execution awaits the parent's addition of the exact command to the registered run record.

If the replay passes, HA.25 is a concrete additional missing-gate certificate: this particular scalar's actual trajectory fails both required global conditions long before a-56>=2^36-56. It cannot provide the genuine canonical high-floor head attachment to any member of the late fixture family. This neither excludes another scalar in the sixteen surviving first-support classes nor changes the accepted local scope of FJ.

## 8. Final independent replay receipt — ACCEPT at the one-scalar scope

The parent registered the exact independently authored verifier command at remotely verified commit e761459c53d0a988f1e1e508d61ebd89c5f3216f and executed it once. I then read the complete actual CSV, result JSON, verification JSON and registered command, and checked the file/source hashes without another numerical execution.

The returned verification is PASS. It confirms all 128 transitions, the published first-48 formula, the analytic continuation through phase 69, and simultaneous first failures at phase 128:

$$
X_{128}=2165514900981837779695<2^{71},
\qquad L_{128}=-4,
\tag{HA.26}
$$

with previous height three and incoming exponent eight. The verifier confirms 129 recorded states, maximum state size 87 bits, maximum transition numerator size 88 bits, and no repeated states. Its complete report SHA256 is f32a2fd7811c10df8c11a135b01f1461735dbb7ec0c43fd5edc78481aa64f54a.

The final scoped review is [root_gate_review.md](root_gate_review.md). It accepts the finite certificate and the resulting impossibility of the required canonical high-floor head attachment from this one scalar to the late fixture. The required floor failure itself suffices; no minimum-root assumption is introduced.

This result supersedes the *pending* status in Section 7 and the earlier absence of a numerical result in Sections 1–6. Those sections are retained as the analytic and preregistration history. It does not alter the accepted local FJ arithmetic, exclude other roots or an entire S129 class, prove convergence, or justify searching a replacement scalar. The tested extension is closed.



