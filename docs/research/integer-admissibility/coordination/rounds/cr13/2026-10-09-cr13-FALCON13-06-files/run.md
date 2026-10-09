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
