# IBEX13/01 bounded supporting check — prerecord

- **Owner and round:** IBEX13, CR13 active invocation 2026-10-09, 15:02 PDT.
- **Purpose:** Falsify or calibrate candidate service 2-adic fingerprint, two-ended CRT uniqueness and loss, and find an explicit *non-singleton legal head/tail fiber* rejected by the candidate-root window. This is not a search for a Collatz countercycle.
- **Frozen mathematics:** Candidate IBEX13-1–16 in \`../2026-10-09-cr13-IBEX13-01-work.md\`; IAQH-R1/R7, IAQH-I1. Status author-checked only.
- **Domain:** Positive rows \(u\in\{5,\ldots,9\}\), \(a=1\), \(k\in[1,u-1]\), \(n=u+k\), \(D=2^n-3^u>0\); service vectors \(p_j=\lceil(j+1)u/k\rceil\le v_j\le u\) nondecreasing. Pairs of thresholds \(1\le T_2\le12\), \(1\le T_3\le8\), \(2^{T_2}3^{T_3}>2M\). For each observation fiber compute reduced-root CRT residue and full endpoint divisibility.
- **Bound:** Entire finite declared domain only; no random sampling, no internet, models, installations or expensive jobs. Local Python 3 stdlib \`itertools, fractions, math\`; expected at most tens of thousands of vectors across all rows, with a 20-second time budget. Stop if beyond bounds. Print only the first few verified witnesses and total counters.
- **Algorithm:** Enumerate sorted legal \`v\` with \`combinations_with_replacement(range(1,u+1),k)\` and \`v_j>=p_j\`. Calculate \(\rho_0\) using \(q_t=\lfloor tk/u\rfloor\), \(\rho_0=\sum_t2^{t+q_t}3^{u-1-t}\), \(S=\sum_j2^j(F(p_j)-F(v_j))\), \(\rho=\rho_0-S\), ordinary \(M=\sum_t2^{\lfloor nt/u\rfloor}3^{u-1-t}/D\). Head = labelled \(v_j\) where \(j+p_j<T_2\). Tail = labelled \((j,v_j)\) where \(v_j>u-T_3\). Group fibers and compute \(r_N=[D^{-1}\rho]_{2^{T_2}3^{T_3}}\) for one representative; verify it agrees across the fiber and compare \(0<r_N<2M\). Recompute \(\nu_2(S'-S)\) and lower \(\nu_3\) on candidate pairs. Verify no fiber with 2+ integral endpoints when \(N>2M\).
- **Evidence policy:** Bounded computational examples remain calibration; mathematical proof does not depend on enumeration. Append precise outcomes, counts, bugs and test cases to this same file before citing them. No canonical modification.

## Run status

Prerecorded, no code executed at time of publication.


## Execution outcome — local bounded check, 2026-10-09

**Status:** Completed; candidate-supporting finite verification only, not an independent proof review.

The preregistered Python 3 standard-library enumeration of positive rows \(5\le u\le9\), \(a=1\), \(1\le k<u\), \(D>0\), thresholds \(1\le T_2\le12\), \(1\le T_3\le8\), \(2^{T_2}3^{T_3}>2M\), finished in approximately 0.93 seconds of local execution. Enumeration used integer arithmetic and \`fractions.Fraction\`, sorted service vectors by \`itertools.combinations_with_replacement\`, and observation groups keyed by the labelled observed head and tail services.

| Measurement | Exact count |
|---|---:|
| Admissible positive determinant rows | 12 |
| Legal service vectors | 3,561 |
| Non-singleton head/tail observation fibers (across admissible thresholds) | 18,013 |
| Selected distinct-pair arithmetic checks (first and last vector in each fiber) | 18,013 |
| Failed congruence consistency, 2-adic equality, 3-adic lower bound or endpoint-fiber uniqueness checks | 0 |

The pair check confirmed the exact lowest dyadic exponent \(\nu_2(\Delta S)=j_-+t_-\) (since \(a=1\)) and \(\nu_3(\Delta S)\ge u-h_+\), as well as common \(D^{-1}\rho\bmod N\) for all members of each observed fiber and at most one integer endpoint hit per fiber. This is limited verification of candidate lemmas already justified algebraically in the work note.

**Explicit prime-\(D\), \(R=1\) proper-rejection calibration (inside preregistered domain).** At
\((u,k,a,n,D)=(6,5,1,11,1319)\) with \(D=1319\) prime,
\(p=(2,3,4,5,6)\), \(\rho_0=1805\), \(M=1805/1319\), let \(T_2=3,T_3=2\), \(N=72>2M=3610/1319\). The two distinct sorted legal service vectors

\`\`\`math
v=(2,3,4,5,6),\quad \rho(v)=1805;
\qquad
v'=(2,4,4,5,6),\quad \rho(v')=1661
\`\`\`

share exact head observation \(\{(0,2)\}\) and tail observation \(\{(3,5),(4,6)\}\); the tail cutoff is \(u-T_3=4\). Their exact numerator difference is \(-144=-2^4 3^2\); first change index \(j_-=1\), \(t_-=3\), last changed upper service \(h_+=4\), matching both valuation bounds with equality. Both produce the same candidate root \(r_N=19\) modulo \(72\), which exceeds \(2M\). Therefore this *nonsingleton legal observation fiber* is rejected by the small-root pin without evaluating its complete \(D\)-attainment separately. Neither profile is an actual integer cycle; both roots are positive rationals, and this is **not generic target exclusion**. Primality is elementary by trial division by \(2,3,5,7,11,13,17,19,23,29,31\).

**Declared-bound discrepancy:** A supplemental exploratory scan was run up to \(u=12\) without first amending the registered \(u\le9\) bound. No claims, counts, or examples from \(u>9\) are reported or used; the documented numerical evidence here is restricted to the original bounded \(u\le9\) domain. This protocol deviation is recorded for review rather than silently broadening the reported evidence.

**Next decision:** Independent semantic comparison against EIS-R6 (2-adic numerator injection) and RT-R7.9 (two-sided CRT bounded-coordinate pinning). The result is likely a transparent quotient-service specialization/quantifier refinement, not a new autonomous endpoint obstruction. A better attack must couple the selected root to an additional same-word trajectory/return property instead of repeating root-window filtering.
