# FALCON13/06 bounded experiment prerecord

Date: 2026-10-09 America/Los_Angeles. Active user-resumed CR13, original FALCON13 identity.

Question: In nontrivially absorbed a=3, R=1 critical rows n=u+3k, does height-3 quotient legality force the cyclic exponent factor count below the source integer-injection threshold, improving ORCA13-SP2/SP3? Distinguish any non-firing grammar capacity from actual attained distinct factors.

Plan: run a standalone Python 3 stdlib exact-integer script locally, without packages, network or external models. Build four-state transfer matrices T_c indexed 0..3 with T_c(i,j)=1 when j<=min(3,i+c), c=0,1. Test rational periodic clocks 00001, 000001 and floor-coded words for u in {60,120,300,600} with k nearest beta*u, beta=(log2(3)-1)/3. Compare counts of length-s paths to 3^(s/2) using exact integer squared inequalities. For at most eight absorbed rows with u divisible by six and u<=600, k nearest target slope and D>0, compute exact mechanical numerator M, source s=ceil(log_3(2^12*M)), and maximal four-state local path bound across cyclic mechanical windows. Max 8*600*40 transfer multiplications, matrix 4x4, under one million scalar operations. Abort if limits fail. Persist source code, checked output and smallest unexpected non-firing result.

A bound >=u does not establish existence of a high-diversity legal word or a countercycle. A bound <u would exclude only the selected height-3 genuine integer target via R4. Do not extrapolate from finite rows to a uniform claim.

Status: preregistered, not run.


## Exact bounded results, 2026-10-09

Executed after prerecord in Python 3.13 stdlib. All determinant, numerator, path-count and depth arithmetic was exact-integer; the displayed excess estimates are only floating diagnostics. All source rows obey u divisible by 6, n=u+3k, D>0, 7|D and R=1. No prime determinant or integer-cycle outcome is inferred.

| Row (u,k,n) | epsilon (approx) | gcd(u,k) | source s for H<=3 | distinct c-factors | total height-three local path capacity |
|---|---:|---:|---:|---:|---:|
| (600,117,951) | .02249957 | 3 | 16 | 17 | 679334 |
| (282,55,447) | .04057480 | 1 | 15 | 16 | 395965 |
| (564,110,894) | .08114959 | 2 | 15 | 16 | 395965 |
| (246,48,390) | .09922482 | 6 | 14 | 15 | 235708 |
| (528,103,837) | .13979962 | 1 | 15 | 16 | 395965 |
| (210,41,333) | .15787485 | 1 | 14 | 15 | 235708 |
| (492,96,780) | .19844965 | 12 | 14 | 15 | 235708 |
| (174,34,276) | .21652487 | 2 | 13 | 14 | 135053 |

Every finite height-three path bound was >=u, therefore non-firing. Even the height-two source comparison did not fire on these moderate rows. An upper capacity >u never proves an attained set of u distinct quotient factors. Five-step periodic pattern 00001 yielded exact path counts N_3(00001)=139 and N_3((00001)^8)=4759071244; finite initial boundary overhead makes N^2>3^s for s=5,40 despite the asymptotic common-vector proof.

Algorithm: T_c(i,j)=1 iff j<=min(h,i+c), i,j=0..h. A local path count is (1,...,1) product(T_c) (1,...,1)^T, summed over distinct cyclic mechanical length-s words. For actual absorbed rows compute n=u+3k, D=2^n-3^u, numerator rho_mech=sum_{t<u}2^floor(tn/u)*3^(u-1-t); depth s is the least positive integer with 3^s*D >= 2^12*rho_mech. That exact criterion, not floating logs, was used. Source script retained in the working container at /mnt/data/falcon13_h3_probe.py. No external jobs, installs or network were used for local calculation.

## Next bounded-check prerecord, before execution

Explore height-four extension on the same sparse-mechanical geometry, using five-state T_0,T_1 and positive vector w. Test common supersolutions (T_1 T_0^g)w <= kappa^(g+1) w at g=4 and 5, with rational kappas 5/3, 17/10 and 12/7 (<sqrt(3)). Find candidate w by at most 50 positive power iterations for each kappa, followed by at most 30 rational/integer roundings, coefficients <=10000; compare inequalities **exactly** with integer cross multiplication. Below 100000 five-by-five scalar arithmetic operations; no packages, external tasks or network. If found, use analytic polynomial ratio for g>=5 rather than extrapolating numerically; if none found report only failure of this particular bounded vector search. Preserve shortest obstruction and relative prior scope.


## Further prerecord: height five or six exact vector potential

After FA-H4's exact potential, extend the *same* bounded finite experiment to h=5,6 (six/seven-state matrices). For each height test positive Perron-style vectors of \(T_1T_0^4\) using at most 60 power iterations and integer-coordinate rounding denominators 1 through 40. Candidate rational growth bases \(5/3,\ 17/10,\ 12/7,\ 19/11\), all below \(\sqrt3\); report exact coordinate inequalities for gap lengths \(g=4,\ldots,12\) only (at most 2 heights x 4 bases x 40 roundings x 60 iterations x 7x7 arithmetic). This remains a bounded, no-network/no-install standard-library Python calculation. A feasible vector may extend FA-H4 after a separate analytic proof using the binomial ratio \((g+j)/g\). A failed search is *not* proof of intrinsic height-five supercriticality; retain the numerical first obstruction and the exact separate theorem scope. For the actual-cycle transfer the ordinary height cap increases to \((h+1)a\), with the genuine R4 depth recomputed, not inherited from FA-H4.

## Further bounded prerecord: height-seven through height-twelve boundary

Next authorized local standard-library only check: for h=7,...,12 construct exact (h+1)-state T_c matrices, A_g=T_1*T_0^g, and compute <=70 positive power iterations for A_4. Test rational kappa values 17/10, 12/7, 19/11, 26/15 (the last is >sqrt3 and is diagnostic only), with up to 50 integer roundings of the approximated positive vector. For each test verify exact integer inequalities A_g w<=kappa^(g+1)w for g from 4 through max(12,ceil(h/(kappa-1))); at most 6*4*50*70*(13x13 matrix-vector multiplications), below 10 million scalar operations. If a subcritical supersolution exists, certify analytically for all longer g by the binomial ratio bound 1+h/g; if none exists record only failure of this finite candidate search. Also print diagnostic positive Perron eigenvalue estimates for A_4, explicitly not proof without a rational vector. This evaluates only the legal-language upper-bound mechanism; endpoint equality and actual orbit are never asserted. Preserve exact smallest success/failure and code. No paid calls, installations or external jobs.


## Late bounded check and preservation

The preregistered height-7–12 candidate-vector test was executed in the local Python 3 standard-library kernel. The search used exactly the specified fixed set of rational comparison bases and exact componentwise checks for the finite \(g\) range; eigenvalue approximations were only used to seed trial vectors. It found, for each \(h=7,\ldots,12\), a **positive integer** candidate vector verifying a common cone bound at finitely many \(g\) with rational \(\kappa<\sqrt3\). For h=7,8,9 a passing base is \(\kappa=17/10\); for h=10,11,12 a passing base is \(\kappa=12/7\), with the latter tests run through \(g=15,16,17\), respectively. The binomial growth ratio \(1+h/g\) can extend those inequalities analytically beyond the checked range; these results are **supporting finite matrix certifications only**, since the later ORCA-COMP1/FALCON-UNI1 stars-and-bars factor inequality already gives a stronger all-height consequence. We did not turn these computations into a new series of separately credited exclusion theorems.

The exact 3/4/6-height verifier is now committed as [verify_potential.py](verify_potential.py) alongside this run. It checks the rational cone inequalities, their induction threshold, and two exact absorbed-row factor-capacity evaluations using integer arithmetic only; running it produces:

\`\`\`text
height=3, kappa=5/3, checked g=4..5 PASS
height=4, kappa=5/3, checked g=4..6 PASS
height=6, kappa=17/10, checked g=4..9 PASS
absorbed row u=282, k=55, gcd=1, s=15, mechanical factors=16, height-3 path capacity=395965
absorbed row u=600, k=117, gcd=3, s=16, mechanical factors=17, height-3 path capacity=679334
\`\`\`

All examined finite row capacities exceed \(u\), i.e. the local-path upper bound is **non-firing**. No actual endpoint \(D\mid\rho\) was found or sought in this test. Work file /06 records the corrected strongest prior (ORCA-COMP1/UNI1), the absorbed-branch target scope, and the separate FALCON-BNP1 root-envelope/anchored-prefix connector. Nothing in these runs supplies the missing actual integer middle-state genealogy.
