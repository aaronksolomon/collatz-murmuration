# MAPLE04 support — independent ROOTGATE finite-certificate review

Date: 2026-10-12.

**Disposition: ACCEPT the finite certificate and its stated one-scalar failure implication.** The accepted conclusion concerns x=2^74-5 on the adopted FR04 row. It does not exclude the row, an entire S129 class, or the other licensed roots.

## 1. Review identity and exact evidence

I authored the independent verifier after the parent's generating run. I did not author the generating program or generate the orbit data. I had coauthored the FJ local construction and the analytic head continuation; this is an independent arithmetic replay of ROOTGATE's finite certificate, not another noncoauthor review of FJ itself.

The verifier uses repeated division by two for every exact valuation. It verifies only the supplied prefix and never continues the trajectory or searches another input. The parent added its exact invocation to the registered run record, verified remote commit e761459c53d0a988f1e1e508d61ebd89c5f3216f, and then executed it once under the existing resource limits. The generator's preregistration/execution boundary is commit 8542698f39099107ee55048636f5d4abba909c79.

For this receipt I read the actual complete 129-state CSV, generating result JSON, verification result JSON and registered command. I also checked their local file hashes and the copied generator/verifier source hashes. I did not execute a further numerical check.

The exact identities are:

| Artifact | SHA256 |
|---|---|
| Generator root_gate_check.py | 76cbaea9155a7e405620dcddda57fe632e9d69bdb4018b692d8d5cdd63c9a66a |
| Complete root_gate_trace.csv | 5422e6c400f145313ef78c35b218c5ab0a32977b69b362ffcf50a219da0c7145 |
| Generating root_gate_result.json | c64379ff46727e89da9415466b231ee8c4fafd7e1c4d321b2a34518d7de85513 |
| Independent root_gate_verify.py | 5c169b4fb90189577509abd539cdbea9772932cb525c87f6e9c0bb87f3ac9a73 |
| Returned root_gate_verification.json | f32a2fd7811c10df8c11a135b01f1461735dbb7ec0c43fd5edc78481aa64f54a |

The CSV's original CRLF bytes are preserved in its pinned hash.

## 2. Verified arithmetic and first failure

The independent verifier returned PASS after checking all 128 transitions, every state and every accumulated exponent. It confirmed

$$
X_0=2^{74}-5=18889465931478580854779,\qquad
(u,z)=(137528045312,80448749305).
\tag{RGV.1}
$$

For every supplied edge it independently formed 3X_j+1, divided by two until the quotient was odd, and compared both the exact exponent and quotient against the certificate. It recomputed

$$
E_j=\sum_{i<j}e_i,\qquad
U_j=\left\lfloor\frac{jz}{u}\right\rfloor,\qquad
L_j=j+U_j-E_j
\tag{RGV.2}
$$

by integer arithmetic. All states are positive odd and prime to three.

The first negative canonical height and first state below the required floor both occur at phase 128. The decisive terminal data are

$$
\begin{aligned}
X_{127}&=184790604883783490533973,
& E_{127}&=198,
& U_{127}&=74,
& L_{127}&=3,\\
X_{128}&=2165514900981837779695,
& E_{128}&=206,
& U_{128}&=74,
& L_{128}&=-4.
\end{aligned}
\tag{RGV.3}
$$

The incoming exponent is exactly eight:

$$
3X_{127}+1=2^8X_{128}.
\tag{RGV.4}
$$

Since alpha_127=U_128-U_127=0, the exact height update is

$$
L_{128}=1+L_{127}+\alpha_{127}-e_{127}=1+3-8=-4.
\tag{RGV.5}
$$

Independently of the canonical-height condition, the actual integer fails the required floor:

$$
X_{128}<2^{71}=2361183241434822606848,
\quad
2^{71}-X_{128}=195668340452984827153>0.
\tag{RGV.6}
$$

The entire preceding prefix was checked, so “first” is certified: for all 0<=j<=127, L_j>=0 and X_j>=2^71. The first below-root diagnostic is also 128, but no minimum-root premise is used in either required failure.

## 3. Analytic prefix and resource checks

The verifier separately checked the published first-48 formula

$$
X_{2j}=3^{2j}2^{74-3j}-5,\qquad 0\le j\le24,
\tag{RGV.7}
$$

and its odd-index counterpart, the exact word (1,2)^24, and the first accumulated-exponent-34 crossing at index 23. It also checked the independently derived continuation through phase 69:

$$
(1^7,2,1,2,1^6,2,1,2,1,6)
\tag{RGV.8}
$$

from phase 48, including the exact H and K congruences and phase-64/69 formulas. Thus the analytic continuation and the registered run agree.

The certificate has 129 states and 128 transitions. The largest state uses 87 bits, the largest transition numerator uses 88 bits, and no state repeats in the recorded prefix. These are far within the registered bounds of 10000 transitions and 4096-bit states. The verifier processed the supplied rows only.

The returned verification elapsed time is metadata, not an independent reconstruction of the generator's timing. Nothing in the mathematical acceptance depends on a timing estimate, an unrecorded continuation, or a heuristic convergence claim.

## 4. Exact consequence for the late FJ attachment

**Claim.** No positive odd trajectory beginning at this fixed x can attach to the late FJ packet while preserving the required high floor at every intervening state. Nor can it preserve the adopted nonnegative canonical heights throughout that attachment.

**Proof.** The positive odd Collatz successor and its exact valuation are deterministic. Consequently, any actual trajectory beginning at x must agree with the verified certificate through phase 128. At that phase its state is the integer in RGV.3, which fails the required floor by RGV.6, and its accumulated exponent yields the negative canonical height in RGV.5.

Every late FJ history begins at an index at least a-56, with a>=2^36. In particular, a-56>128. Any claimed actual head-to-late connector therefore contains the already failed prefix. Neither choosing a different member of FJ's affine late family nor a different backward-generated incoming history can alter the unique first 128 forward states from the unchanged x. This proves both stated obstructions. □

This conclusion uses the adopted global floor X_j>=2^71 and the canonical-height condition L_j>=0 directly. It does not assume that the designated root is the minimum of a cycle.

## 5. Relationship to the accepted FJ result

The previously accepted FJ arithmetic remains unchanged: its local fixed integer pieces, scalar corridor, ordered clocks, two-ended budget, declared formal hull and discrete middle nonattainment are still exactly the reviewed statements. Its frozen author text remains blob 625cff7c784666e52ad38b636fc253e636ed36d8, published with its independent receipt in d0e3e9d3dc32e8a2ec0f6154435d02383bebb95d.

FJ expressly left the full licensed root and head-to-oldest attachment unproved. ROOTGATE now determines the status of that particular omitted gate for the chosen scalar: the required global attachment is impossible, and its two required predicates already fail at phase 128.

The actual first-48 prefix and the S129 first-support label r_first=7 remain valid local observations. The numerical result does not reject every root in that class or show that the S129 classification was incorrect. It demonstrates why passing a surviving first-support screen and a finite actual head prefix does not certify the full canonical high-floor continuation.

The five-edge gap was already independently nonattained. This new head obstruction supplies a second, earlier failed genuine gate; it does not turn the local example into an original-ARR witness or add a new original-selected occupied-weight bound.

## 6. Scope and closure

Accepted:

- The exact one-root finite trajectory certificate through phase 128.
- Simultaneous first failure there of nonnegative canonical height and the required 2^71 floor.
- Agreement with the published first-48 formula and analytic continuation through phase 69.
- Impossibility of the claimed canonical high-floor head attachment from this fixed scalar to any late FJ family member.

Not claimed:

- Full-row exclusion, rejection of another scalar, or rejection of an entire surviving S129 first-support class.
- Original ARR membership, compulsory selected mass, or a new bound on original occupied weight.
- Convergence to one or existence of an eventual cycle; no repeated state was found or needed in the checked prefix.
- Impossibility of every ordinary positive odd continuation after phase 128 when the failed canonical/floor requirements are dropped.
- A new independent review of the original FJ construction.

The tested extension is closed. No replacement-scalar search or additional numerical execution follows from this receipt.

## Source locations

The registered run, both programs and returned evidence belong to:

docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-files/

Within that directory, run.md owns the registration/execution history; results/root_gate_trace.csv is the full certificate; results/root_gate_result.json and results/root_gate_verification.json own the reported and independently verified outcomes.

Adopted source guards are FR03 C1–C6, especially C2–C4, in docs/research/integer-admissibility/coordination/rounds/fr03/2026-10-09-fr03-CPR1-01-files/results/FR03-results.md, blob d8d37cefd34418db592c8c6b9101618cac0e3e46. The analytic precursor and the preserved pending history are in head_attachment_attempt.md.

