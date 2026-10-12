# DENALI01/14 — preregistered two-sheet dense/nonunit factor-complexity adversarial check

- Agent: DENALI01, already invoked/resumed RP01 lead, 2026-10-12 America/Los_Angeles.
- **Status: preregistered before execution.** Theory proposal still subject to falsification and independent review. Same original root/word and genuine full-D target must not be inferred from formal rational phase tests.
- Motivation: Test a new **fixed-positive-density height-two legal** family with \(\Theta(u)\) temporal edits but \(O(b)\) distinct \(b\)-bit factors. Unlike EIGER01/05 C3, total edit variation is linear, so EIGER-W2's coarse \((V+1)b+1\) cap cannot exclude it. If true, use integer cylinder injectivity to prove *restricted parametric family* full-D nonattainment, preserving its source/genealogy predicates.
- Prior comparator: EIGER01/05 W1–W3, independently reviewed DENALI01/10 & FUJI01/07; EIGER01/06 W4; EIGER01/08 W6, DENALI01/11; canonical IA-R2.26/28/36.

## Frozen generator and exact finite domain

For each odd prime p in **exactly** \(\{11,13,17,19,23,29,31,37\}\), put \(u=2p\) and \(z\) the smallest odd integer strictly greater than \((\log_2 3-1)u\), computed using Decimal 70 digits. Set \(n=u+z\), \(C=2z-u\), and \(r_t=[tz]_u\). Proposed Knight-height profile:
- \(H_r=2\) at odd \(1\le r\le C-1\);
- \(H_r=1\) at even \(u-z+1\le r\le z-1\);
- zero otherwise.
Set \(L_t=H_{r_t}\) for \(0\le t<u\), and \(L_u=0\).

Check exact gcd, D>0, prescribed small-slope strip \(u/2<z<2u/3\), legality \(g_t=a_t+L_t-L_{t+1}\ge0\), max height 2, \(g_t\le2\), matching bit length \(n\)/weight \(u\), distinct internal \(v_3(q_r)=1\) coefficients where \(q_r=2^{2-H_r}-2^{2-H_{r-1}}\), count \(\ge C/2\), full temporal variation \(V=\sum|L_{t+1}-L_t|=2C\), and D divisibility of exact \(\rho(L)\) recorded separately. Enumerate exact cyclic binary factor counts \(p_w(b)\) for \(b=1,2,3,4,5,8,12,16,20\), restricted \(b\le n\). Assert the **conservative theoretical** bound \(p_w(b)\le 6[8(b+1)+1]\) for each b and preserve actual counts. This does not numerically prove the infinite theorem.

Independent bit/cylinder sanity: for each row compute the parity word's exact canonical boundary polynomial \(Q_L^{\rm K}\) and verify its distinguished congruence \(Q(\gamma)\equiv0\bmod D \iff\rho(L)\equiv0\bmod D\) using \(\gamma\equiv2^a3^b\bmod D\) with Bézout \(a u+b n=1\), or record inability. Exact comparisons only, no random search, no modular prime supply inference. For no-hit outcomes preserve that they do not prove generic Collatz exclusion.

## Execution resources and falsifiers

Standard Python 3 only (math, decimal, json); <=8 rows, u<=74, <=9 factor lengths, <=20 bits, <=8*74*20 *constant operations. No installs, Lean compilation, external/paid jobs or long searches. Planned command `python3 rp01_two_sheet_probe.py`. Record every validation check and first failed row/counterexample; preserve script, outputs, outcome summary in this matching folder. No output is a proof without analytic argument; no actual integer cycle is claimed.
