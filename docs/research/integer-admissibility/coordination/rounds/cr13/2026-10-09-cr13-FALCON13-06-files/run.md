# FALCON13/06 bounded experiment prerecord

Date: 2026-10-09 America/Los_Angeles. Active user-resumed CR13, original FALCON13 identity.

Question: In nontrivially absorbed a=3, R=1 critical rows n=u+3k, does height-3 quotient legality force the cyclic exponent factor count below the source integer-injection threshold, improving ORCA13-SP2/SP3? Distinguish any non-firing grammar capacity from actual attained distinct factors.

Plan: run a standalone Python 3 stdlib exact-integer script locally, without packages, network or external models. Build four-state transfer matrices T_c indexed 0..3 with T_c(i,j)=1 when j<=min(3,i+c), c=0,1. Test rational periodic clocks 00001, 000001 and floor-coded words for u in {60,120,300,600} with k nearest beta*u, beta=(log2(3)-1)/3. Compare counts of length-s paths to 3^(s/2) using exact integer squared inequalities. For at most eight absorbed rows with u divisible by six and u<=600, k nearest target slope and D>0, compute exact mechanical numerator M, source s=ceil(log_3(2^12*M)), and maximal four-state local path bound across cyclic mechanical windows. Max 8*600*40 transfer multiplications, matrix 4x4, under one million scalar operations. Abort if limits fail. Persist source code, checked output and smallest unexpected non-firing result.

A bound >=u does not establish existence of a high-diversity legal word or a countercycle. A bound <u would exclude only the selected height-3 genuine integer target via R4. Do not extrapolate from finite rows to a uniform claim.

Status: preregistered, not run.
