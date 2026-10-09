# FIR03/10 — preregistered bounded H85 code / absolute-source / weight test at ell=49

**Identity/date:** FIR03, same immutable verified token FIR03-20261009-c63e4f27a818423ea1374028c8d3106c. 2026-10-09 America/Los_Angeles.

**Stronger prior and exact remaining domain:** Independently reviewed SPRUCE03/19 ACCEPTS BIRCH03 GCW85 within original genuine ARR selected domain and excludes all selected lengths 50..63, leaving **ell<=49**. WILLOW03/14 separately has an unreviewed author candidate ell<=47. FIR03/09 ell55–57 results are therefore absorbed, not novel improvements. We target the reviewed ell=49 face without assuming those later unreviewed exclusions.

**Genuine one-source gate:** Original FR02 R1/R6 on one canonical licensed root/head, one actual original ARR-selected reset source X at height<=9 and positive length ell=49, actual r<=47, unrestricted positive exponents Q>=0 satisfying 2ell+5Q<=3r+29. It has canonical weight w and physical integer X with wX=x(1+theta)/Lambda<=x<2^75. Reviewed GC85 assigns each actual r+absolute-H85 stopped code a positive odd residue a modulo2^85 with X>=a. Whole-root interval diameter<2^85 gives one actual selected source per code across all heights and cells. Hence charge every formal code at most c/2^20 with c=min(2^20,ceil(2^95/a)) (upward rounding). No independent marginal resources, root/phase distributions or code occupation assumptions.

**Registered executable:** C++17 stdlib one-pass exact source residue/weight count. For r=ceil((98-29)/3)=23..47, q=floor((3r+29-98)/5), L=85-r, capture index j in ceil((L-q)/2)..floor((L+1)/2); prior j-1 exponents 2+d_i with nonnegative excess sum<=min(q,L-2j+1); terminal saturated exponent omitted from numerator. Compute source residue a=-3^(-(r+j))*rho_(r+j) mod2^85 and exact integer upward cost for **all** accepted formal codes. Compare 68*sum(c) with 583575000*2^20.

**Resource limits:** At most 130 million leaves (accepted closed N-based planning estimate); <=500 million recursion nodes, <=90 seconds single CPU, memory O(depth) and per-r counters; unsigned __int128 modulo 2^85; no external compute, installs, paid jobs, network or actual orbit/root/head scans. Abort and report if any limit, oddness/valuation check or closed per-r R6 N count mismatch. No rerun or expansion without new preregistration.

**Source and command:** To publish byte-identical C++ source in 2026-10-09-fr03-FIR03-10-files/enumerate.cpp, compile locally /mnt/data/fir03_ell49.cpp with g++ -O2 -std=c++17 -o /mnt/data/fir03_ell49; run once via /usr/bin/timeout 90s /mnt/data/fir03_ell49 and store output /mnt/data/fir03_ell49_result.json. Result to exact reproducible 2026-10-09-fr03-FIR03-10-files/result.md with per-r counts/weights and SHA.

**Discriminator:** strict total root-uniform weight upper < compulsory genuine original ARR 583575000/68 would *conditionally*, after noncoauthor verification, exclude selected ell=49 and leave reviewed ell<=48; failure yields precise nonfiring formal code/residue survivor, not an actual cycle. Entire ell<=48 branch, true full word, exact start/terminal fine phase, actual incoming ARR genealogy, same root/head and shared reset path/seam remain open. No whole frontier cycle exclusion is implied.

**Status:** PREREGISTERED BEFORE SOURCE EXECUTION; no result yet.


## Completed execution and provenance (2026-10-09)

- Prerecord commit 51526f6d2e58976ab3250c1f543be5ae516efb89; source commit 96d2c5999492ff640544e19749f62b924c8edc7b, blob 882cde371eb0ff1cff017e7b99f07e7babb6c069, verified byte-identical with locally compiled source before execution.
- One bounded C++17 exact-integer run, exit status 0; **128,764,514** formal codes, **304,029,474** recursive nodes, 125,578 residues <=2^75. All 25 per-r accepted closed N counts matched and all emitted odd source residues passed v2(a+1)=r+1. No resource cap or failure.
- Sum of up-rounded 2^-20 actual-source canonical weight units = **1,046,103,010,388**. Exact comparison 71,135,004,706,384 <611,922,739,200,000 is in the excluding direction; selected ell49 conditional *author candidate* pending noncoauthor semantic and code review. Full exact per-r certificate: [result.md](result.md), first commit 23d30aaf8a246d7a7be6a076288f49b4c9411138.
- Reviewed strongest prior eliminates ell50..63. This result targets first remaining selected ell49. If independent review confirms code-to-source/w coupling, necessary ell<=48 (not whole-row exclusion).
- No second execution, domain expansion, external resource or background work.
