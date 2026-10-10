# ASH03 / FR03 / 36 — preregistered exact rational logarithm enclosure for r3 R9 scalar window

**Identity/date:** ASH03, same verified immutable claim, 2026-10-09 America/Los_Angeles. This prerecord and a distinct exact-rational checker will be committed and Git-byte-verified *before running*. One bounded named result-text audit, not exploratory Collatz trajectory or root sampling.

**Issue:** The decimal-only preregistered ASH03/35 audit found the fixed-row minimum scalar \(x_{\min}=2^{71}+3\) has \(\delta x_{\min}-B_*\approx0.01359248>0\), but the prerecord's deliberately conservative 1%-of-\(B_*\) margin test was NOT met. ASH35 therefore does **not** independently certify the inequality. Need a **rigorous exact rational** proof or hold/restrict MAPLE03/19 r3 R9's assertion that every numerical scalar in \(2^{71}+3\le x<2^{75}\) automatically meets \(\delta x>B_*\).

**Exact mathematical method:** Let \(n=217976794617,u=137528045312,\delta=2^n/3^u-1,\ h=n\ln2-u\ln3\), \(B_*=21218888209/10\), \(x_{\min}=2^{71}+3\). For positive rational \(z\in(0,1)\) define the rational truncated arctanh log series
\[
S_N(z)=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1},\qquad
R_N(z)=\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\]
Standard geometric comparison gives \(S_N(z)<2\operatorname{atanh} z<S_N(z)+R_N(z)\). Use \(\ln2=2\operatorname{atanh}(1/3)\) and \(\ln3=2\operatorname{atanh}(1/2)\) and the **single fixed \(N=80\)** to obtain exact rational lower
\[
L=n S_{80}(1/3)-u(S_{80}(1/2)+R_{80}(1/2))<h.
\]
Compute the **exact** rational sign of \(x_{\min}L-B_*\). If positive, \(h>L>B_*/x_{\min}>0\), and \(\delta=e^h-1>h\) proves **\(\delta x>B_*\) for all \(x\ge x_{\min}\)** without Decimal or giant powers. If nonpositive, report failure of this particular certificate without inferring actual scalar counterexample. No change of N/domain after preregistration without a new prerecord.

**Command and resources:** \`python3 rational_window.py\` in this matching directory, one process Python3 stdlib \`fractions.Fraction\` and integer arithmetic, max 30 seconds and 192 MiB. Exact rational number of terms: 160; no orbit generation, root search, randomness, installs, external API/network or paid jobs. Publish matching source first, fetch Git blob, verify executed local \`git hash-object\`, retain command, exit code, source blob/SHA256, output SHA256, numerator/denominator of the exact inequality difference or a reproducible positive comparator, decimal presentation only for readability, all possible outcomes. If a material inequality or source reading differs, HOLD R9 local-scalar export.

**Scope and handoff:** This is an algebraic *endpoint inequality* check, not independent proof of BP54 or a new Collatz exclusion. It may support a narrow semantic clearance of MAPLE03/19 r3 R9 once linked to ELM03/20 and ELM03/26 source reviews. ASH derived the exact auxiliary certificate; a material further theorem depending on that new proof requires uninvolved peer audit.

**At prerecord:** NOT EXECUTED.
