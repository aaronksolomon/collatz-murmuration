# DENALI01/12 — original-root dyadic-prefix-compatible finite legal seed controls

- **Owner/date:** DENALI01, 2026-10-12 America/Los_Angeles.
- **Preregistration:** [run.md](run.md), committed and remotely verified before executing code, commit `3dd489300b86ccbb2092400a8cafa057c8a33739`.
- **Executable source:** [rp01_prefix_seed_probe.py](rp01_prefix_seed_probe.py), commit `2558a0f595f937e8815552e7b17693c77bfa062b`; `python3 rp01_prefix_seed_probe.py`.
- **Environment:** Python 3.13.5, Linux-6.18.44-x86_64-with-glibc2.41, Python standard library only; exact Python integers for weights, remainder, modular inverses and Collatz prefixes.
- **Scope:** Exactly the four preregistered rows and all positive integer seeds \(x\equiv3\pmod4\) up to \(\min(4095,\lfloor m_{\rm mech}\rfloor)\). No random test or expanded seed window; at most 200 individual parity steps per seed. Every completed prefix checked against an independently generated actual integer Collatz prefix.
- **Status:** bounded exact finite **controls**, not a zero-fiber theorem, full-\(D\) cycle witness, or mathematical confirmation of asymptotic prime rows.

## Counts and exact conditions

For each row let \(D=2^n-3^u\), \(m_{\rm mech}=\rho_{\rm mech}/D\), and
\[
B_0=\min\{b\ge1:2^b>m_{\rm mech}\}.
\]
Starting at each eligible integer seed \(x\), generate the real deterministic integer Collatz parity prefix through the first next odd entrance at physical index at least \(B_0\). Reconstruct its temporal \(g_t\) and \(L_{t+1}=L_t+a_t-g_t\). Retain only \(L_t\ge0\), and finish the word with one legal reset to zero followed by mechanical gaps. The resulting completed word has **exactly** the first \(B_0\) parity bits of the seed's true orbit and satisfies
\[
R_{B_0}(w(L))=\rho(L)D^{-1}\bmod2^{B_0}=x
\le \lfloor m_{\rm mech}\rfloor<2^{B_0}.
\]
This is **a real dyadic prefix-compatible legal original word** but usually a nonadmissible *full* word.

| (n,u,z) | \(B_0\) | \(\lfloor m_{\rm mech}\rfloor\) | Seeds checked | Feasible legal original prefixes | Other seeds rejected by negative bridge height |
|---|---:|---:|---:|---:|---:|
| (485,306,179) | 17 | 72058 | 1024 | 106 | 918 |
| (1600,1009,591) | 9 | 452 | 113 | 25 | 88 |
| (3197,2017,1180) | 13 | 5356 | 1024 | 150 | 874 |
| (4757,3001,1756) | 11 | 1973 | 493 | 94 | 399 |

No seed activated the invalid-data, excessive-run-length or time-cap branch. All **375** feasible prefixes passed the independent exact modular-cylinder check \(R_{B_0}=x\). The script records the first three legal completions per row, not all 375 completion polynomials; it checks the exact full-\(D\) remainder **only for those 12 first reported examples**. Every one of those twelve had \(\rho(L)\not\equiv0\pmod D\).

## Three explicit starts per row

The smallest compatible seed was **27 on every tested row**, followed by 31 and 47; all satisfy \(x\equiv3\pmod4\).

| (n,u,z) | Seed x | Number of complete odd gaps prescribed | Maximum completed bridge height | Positive bridge sites | \(\Delta/\rho_{\rm mech}\) |
|---|---:|---:|---:|---:|---:|
| (485,306,179) | 27 | 13 | 3 | 10 | 0.022672846 |
| (485,306,179) | 31 | 13 | 3 | 12 | 0.027121765 |
| (485,306,179) | 47 | 13 | 3 | 11 | 0.023350765 |
| (1600,1009,591) | 27 | 7 | 2 | 4 | 0.001961159 |
| (1600,1009,591) | 31 | 7 | 2 | 6 | 0.002753603 |
| (1600,1009,591) | 47 | 7 | 1 | 5 | 0.002031471 |
| (3197,2017,1180) | 27 | 10 | 2 | 7 | 0.002036275 |
| (3197,2017,1180) | 31 | 10 | 2 | 9 | 0.002628112 |
| (3197,2017,1180) | 47 | 10 | 2 | 8 | 0.002080706 |
| (4757,3001,1756) | 27 | 8 | 2 | 5 | 0.000841588 |
| (4757,3001,1756) | 31 | 8 | 2 | 7 | 0.001133391 |
| (4757,3001,1756) | 47 | 8 | 1 | 6 | 0.000867479 |

For example, on row (485,306,179) seed 27 has \(B_0=17\), \(\lfloor m_{\rm mech}\rfloor=72058\), and the preserved height prefix through its reset is
\[
(L_0,\ldots,L_{15})
=(0,0,0,0,1,1,2,2,1,2,1,2,3,2,0,0).
\]
The full subsequent bridge is zero. Its actual first 17 parity bits match the Collatz trajectory starting from 27, and its actual cylinder residue is \(R_{17}=27\). Yet its **formal full-word root** \(\rho(L)/D\) is not 27 and is not integral.

## Critical stronger-prior limitation: verified basin dominates these finite rows

Every tested mechanical root ceiling is below \(2^{71}\), so the previously imported Barina-verified basin **already excludes every hypothetical nontrivial positive integer cycle on these rows**. In particular all tested seed integers are \(\le4095\ll2^{71}\). Thus these controls *cannot* be promoted as hard integer-cycle candidates: if one of their completed words were genuinely integer-admissible at this same root, the root pinned by the prefix would be a seed already known to enter the trivial cycle. This is a **partial-prefix feasibility** calibration only; it does not produce new cycle-facing exclusion beyond the established basin.

What the finite controls **do** demonstrate, precisely, is that original-root dyadic-prefix consistency and maximum-root legal gap constraints are **jointly realizable** without full-\(D\) repayment, whereas DENALI01/08 and FUJI01/06 tested other noncompatible prefixes. A meaningful next hard-domain experiment or theorem must either work above the verified basin, or give a matched threshold/relative-cost argument while acknowledging the finite basin's dominance.

**Next action:** on the *same* completed word/root, compare its pinned \(R_{B_0}\) against rooted cost via \(\Delta=\rho_{\rm mech}-D R_{B_0}\) **only under actual integral attainment**. If a legal completion class has a certified \(\Delta\) upper bound smaller than \(\rho_{\rm mech}-D R_{B_0}\), reject that entire class, with no use of detached witnesses. To seek survivors, choose prefixes yielding \(R_{B_0}\) close enough to \(m_{\rm mech}\) that this required loss matches the available positive budget, and then distribute future edits frequently enough for DNI-W4; neither condition is sufficient for full-D.

No work remained running asynchronously; the code/output can be reproduced from the source under the stated finite limits.
