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
