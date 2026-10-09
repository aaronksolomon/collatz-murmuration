# FIR03/07 — exact ell=58 stopped-code/source-residue/canonical-weight certificate

**Status:** Potential conditional genuine-target **selected-length 58 exclusion**; **INDEPENDENT SEMANTIC + IMPLEMENTATION AUDIT PENDING**. Not a fixed-row or Collatz cycle exclusion.

- **Prerecord:** [run.md](run.md), commit 9cb380e34f0eb8320e6fa638eda212411ccac968 (before execution).
- **Source:** [enumerate.cpp](enumerate.cpp), commit 639279b239a48d4653da81cadbd8db10032cb1f6; Git blob **c72e7701d1f14d7cdc6f17f2d749307961c8cd60**, verified identical against the executed local file by git hash-object.
- **Execution:** existing g++ 14.2.0, C++17 standard library, optimized, 128-bit exact unsigned modular arithmetic; one finite pass of /mnt/data/fir03_ell58_weight. No trajectory search, install, external compute, root scanning, random sampling or further resource use.
- **Language:** original accepted R6, exactly ell=58, H=85, initial r=29..47, all allowed first-crossing prefixes and excesses. Independent prior [FIR03/06](../2026-10-09-fr03-FIR03-06-rev.md) already verified its closed total N(L,q)=11,071,526.

## Exact observed results

| Quantity | Exact result |
|---|---:|
| Fully enumerated accepted stopped codes | **11,071,526** |
| Independently verified closed-code count | **11,071,526** |
| Codes with positive odd least residue a at most 2^75 | **10,706** |
| Sum of upward-rounded 2^-20 weight units | **89,738,192,189** |
| Candidate root-uniform upper on actual original selected weight | **89,738,192,189 / 1,048,576 = 85,581.009091...** |
| Accepted compulsory original ARR selected weight lower | **583,575,000 / 68 = 8,581,985.294117...** |
| Integer cross multiplication | **6,102,197,068,852 < 611,922,739,200,000** |

The source emits a **complete per-renewal table** with nineteen renewal counts/weight unit totals and a **24-bin residue-bit-length histogram**, and checks that both views total 11,071,526 codes. It checks all prefix counts against the closed formula N(L,q), every computed source residue is positive odd and has exact initial zero-run valuation v2(a+1)=r+1, the 3-adic inverse in Z/(2^85), and the unrounded-to-rounded integer bound. Numeric margin is a factor **100.279** in the needed direction; this enormous margin is *not* a substitute for independent semantic validation.

## Analytic same-source necessary transfer

For **one actual source** of the **original** compulsory ARR selection, accepted R1 gives canonical physical odd integer \(X_s=A_s x(1+\theta_s)\), \(0\le\theta_s<\delta=\Lambda-1\), canonical weight \(w_s=(\Lambda A_s)^{-1}\) and one licensed root \(2^{71}+3\le x<2^{75}\). Multiplying the identities on the **same source**, not independent representatives,
\[
w_s X_s=x(1+\theta_s)/\Lambda\le x<2^{75}.
\tag{FIR07.1}
\]
Its accepted stopped code (including actual renewal r) fixes an **absolute** source residue
\[
X_s\equiv a_C=-3^{-(r+j)}\rho_{r+j}\pmod{2^{85}},
\quad 1\le a_C<2^{85},\quad a_C\text{ odd}.
\tag{FIR07.2}
\]
Any positive integer with this residue satisfies \(X_s\ge a_C\), even if the physical representative exceeds the modulus. Thus
\[
\boxed{w_s<\min(1,2^{75}/a_C)\le c_C/2^{20},\qquad
c_C:=\min(2^{20},\lceil 2^{95}/a_C\rceil).}
\tag{FIR07.3}
\]
This integer rounding is deliberately **upward**, and root-/phase-uniform, requiring no presumed distribution of residues. The accepted one-root height-0..9 physical source interval has diameter strictly less than \(2^{85}\), so one formal (r,code) is occupied by **at most one** actual selected source anywhere on that same root. Summing the upper bound **once for every formal code** (including unused codes) is therefore a valid **same-population** weight upper if the stopped-code assignment and implementation are sound.

For ell=58 the complete positive word is much longer than the first captured H=85 code: the captured j-th exponent **does not appear** in the numerator \(\rho_{r+j}=\sum_{i=0}^{r+j-1}3^{r+j-1-i}2^{E_i}\), so the enumerator needs only the first \(j-1\) positive exponents \(2+d_i\), subject to \(\sum d_i\le\min(q,85-r-2j+1)\), and can forget all terminal overshoot and later letters. It enumerates precisely the accepted closed N(85-r,q) code language for every permitted r; this exact equivalence is a primary independent-review obligation.

**Conditional contradiction if independently certified:**
\[
\frac{583575000}{68}
<W(\mathcal A_{58})
\le\frac{89738192189}{1048576}
<\frac{583575000}{68}.
\]
This concerns the **selected common length ell_*=58 only**. Separately reviewed GC85 and FIR03/06 currently exclude 59–63 at their conditional domain; these are not extra resources to add to FIR07. The remaining \(\ell_*\le57\) and genuine shared integer paths/cyclic closure stay unresolved.

## Exact audit priorities

1. Semantics: original FR02-R6 initial r and first absolute H=85 saturation code, terminal-capture exponent omission, source residue FIR07.2 at the **same actual root reset valley**, and exact canonical weight FIR07.1 even on seam/root cases.
2. Implementation: rederive the modular numerator recurrence and Newton inverse of 3 in the executable, modulo \(2^{85}\) under unsigned 128-bit arithmetic; verify the stars-and-bars prefix code count and per-renewal weight totals, exact integer ceil rounding, and output checksum. Reproducing via an **independent implementation** is desirable before theorem promotion.
3. Strongest prior: BIRCH03 GC85 and ELM03/07–08 already established absolute stopped-code uniqueness, but not the **actual same-code decoded source size / original canonical weight** price. FIR07 is a potential new joint connector within that one existing mechanism. Never multiply it by separate code, phase or weight resources.

**Next action:** independent semantic/code audit. If accepted, preregister fresh bounded adjacent-length tests; if falsified, preserve the smallest counter-code and repair the affected conditional statement. No global cycle exclusion is claimed.
