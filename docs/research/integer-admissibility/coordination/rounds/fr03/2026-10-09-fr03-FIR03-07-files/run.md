# FIR03/07 — preregistered bounded exhaustive original-ARR ell=58 stopped-code residue/weight audit

- **Identity:** FIR03, immutable token in [FIR03/01](../2026-10-09-fr03-FIR03-01-work.md). Date 2026-10-09.
- **Authority:** FR03 2026-10-09 amended AGENTS explicitly allows bounded generators/enumeration preregistered here. No long/open-ended job, installation, paid/external compute or network.

## Genuine scope and proposed exact joint gate

Original accepted FR02 R1/R6, **one original compulsory ARR10/ARR11 population with common selected length ell=58**, root \(2^{71}+3\le x<2^{75}\), all heads/heights/phases, \(r\le47\), \(Q\le\lfloor(3r+29-2\ell)/5\rfloor\). For one actual source,
\[
X_s=A_sx(1+\theta_s),\quad
w_s=(\Lambda A_s)^{-1},\quad
0\le\theta_s<\delta=\Lambda-1
\quad\Longrightarrow\quad
w_s X_s=x(1+\theta_s)/\Lambda\le x<2^{75}.
\tag{FIR07.1}
\]
Reviewed GC85 absolute source injection assigns each actual source to its own (r, first-H85-stopped-code) and an odd residue \(a_C\in[1,2^{85})\), satisfying \(X_s\equiv a_C\bmod2^{85}\). Positivity gives \(X_s\ge a_C\). Therefore **on that same actual integer and weight**
\[
w_s<\min(1,2^{75}/a_C)\le
c_C/2^{20},\quad
c_C=\min(2^{20},\lceil 2^{95}/a_C\rceil).
\tag{FIR07.2}
\]
The last expression is an exact *upward integer rounding*, not a random-uniform estimate. Charging every formal code once, including unoccupied/duplicate residues, is a valid upper bound on the **same original ARR canonical mass**, not a product of independent marginal resources.

**Question/falsifier:** Compute all allowed ell58 first-H85 stopped-code residues, sum exact \(c_C\), and check if
\(\sum_C 68 c_C<583575000\cdot2^{20}\).
If yes and independently semantically audited, excludes the **ell_*=58 selected face only**, all licensed roots/heads; if no, preserve an exact formal code/residue/weight survivor (not an integer cycle). No assumption of actual source realization.

## Code-language enumeration and bounded execution

For \(r=\lceil(2\ell-29)/3\rceil,\ldots,47\), \(L=85-r\), \(q=\lfloor(3r+29-2\ell)/5\rfloor\), and \(j=\lceil(L-q)/2\rceil,\ldots,\lfloor(L+1)/2\rfloor\), the accepted R6 first-capture code consists of the \(j-1\) earlier positive exponents \(2+d_i\ge2\), with \(d_i\ge0,\sum d_i\le B=\min(q,L-2j+1)\); the capturing jth exponent is **saturated** and is absent from the numerator. Recurrence \(\rho_{i+1}=3\rho_i+2^{E_i}\), \(E_{i+1}=E_i+e_i\), yields \(\rho_{r+j}\) and \(a_C=-3^{-(r+j)}\rho_{r+j}\bmod2^{85}\) exactly, independent of unspecified overshoot. This generates exactly N(L,q) codes by stars-and-bars.

- **Domain/limits:** at most 11,071,526 codes at ell58 (verified exact in FIR03/06), r<=47, j<=28, B<=10; single C++17 standard-library pass, unsigned 128-bit exact modular arithmetic, integer-only ceilings and per-r counters, recursion depth <=28, constant memory beyond counters/stack. One-core local computation, execution ceiling 60 seconds, no orbits/root scan, no randomness, no installs. Abort if per-r code inventory mismatch, odd-residue/exact initial-run valuation mismatch or 128-bit overflow.
- **Command:** compile source [enumerate.cpp](enumerate.cpp) mirrored locally at /mnt/data/fir03_ell58_weight.cpp using g++ -O2 -std=c++17 -o /mnt/data/fir03_ell58_weight, run /mnt/data/fir03_ell58_weight; source to be published before execution. Save exact output and code SHA in [result.md](result.md).
- **Checkpoints:** (1) prerecord and published source, (2) exact closed-code per-r count equals independently audited N(L,q), (3) each a odd and v2(a+1)=r+1, (4) pure integer \(\sum c_C\) and rational comparison, (5) smallest falsifier or exact histogram, (6) semantic independent review before scientific promotion.

**Status:** PREREGISTERED BEFORE EXECUTION; no results yet. 


## Outcome receipt (2026-10-09, single preregistered execution)

- **Source:** published [enumerate.cpp](enumerate.cpp), commit 639279b239a48d4653da81cadbd8db10032cb1f6, Git blob c72e7701d1f14d7cdc6f17f2d749307961c8cd60, **same SHA as compiled/executed local source**.
- **Command executed once:** g++ -O2 -std=c++17 /mnt/data/fir03_ell58_weight.cpp -o /mnt/data/fir03_ell58_weight ; /mnt/data/fir03_ell58_weight, stdout written to /mnt/data/fir03_ell58_weight_result.json. Bounded finite run completed normally within the preregistered wall limit, zero code/language/valuation assertions failed.
- **Full result and per-r certificate:** [result.md](result.md), commit e74c7eeaaf151554429a08aad0562d2bbf873614. Exactly 11,071,526 first-capture code leaves; 10,706 positive residue classes at or below 2^75. Upward-rounded canonical source weight units sum = **89,738,192,189**, unit denominator **1,048,576**. Candidate upper **85,581.009091...** vs accepted compulsory original selected lower **8,581,985.294117...**. Integer inequality **6,102,197,068,852 < 611,922,739,200,000** passes.
- **Independent mechanical cross checks on output:** Sum of per-renewal source counts and sum of full residue-bit-length histogram counts both equal 11,071,526; corresponding summed upward-rounded weight units both equal 89,738,192,189. All per-r counts match the separately preregistered FIR03/06 exact accepted R6 code inventory, and every emitted residue was positive odd with expected v2(a+1)=r+1.
- **Scientific status:** **promising conditional ell=58 face-exclusion *candidate*, NOT independently accepted**. Next external/adversarial obligation is first-capture code-to-absolute-residue/source transfer plus root-uniform actual-weight inequality on the **same** selected source, followed by an independent code audit. No root/head/path/cycle existed or was searched in this run.
- **Resource final:** No expansion beyond 11,071,526 formal codes, no independent random distribution assumption, no long/open-ended job or external compute, no subsequent invocation/background execution.
