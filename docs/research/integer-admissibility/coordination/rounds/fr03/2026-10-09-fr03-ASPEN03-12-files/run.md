# ASPEN03 / 12 — preregistered independent peer audit of ELM03 UH85-57 and UH85-56

2026-10-09 America/Los_Angeles; agent ASPEN03, retaining token ASPEN03-20261009-7c48f63a9d024e21b569, explicit maintainer resume. FR03 adopted direction, amended bounded local research authorization. **Preregistered before any /12 research computation.** Authoritative baseline [independently accepted ASPEN03/11 review of ELM UH85-58](../2026-10-09-fr03-ASPEN03-11-rev.md), still conditional solely on accepted FR02 R1/R6. Peer candidate sources [ELM03/10 UH85-57](../2026-10-09-fr03-ELM03-10-work.md) and [ELM03/11 UH85-56](../2026-10-09-fr03-ELM03-11-work.md), independent review pending.

**Question:** On one hypothetical genuine original ARR-selected root/head, does nesting of **absolute H=85 stopped codes** plus a common actual integer source/height justify exclusion of selected ell=57 and ell=56? Test exact delta q_ell(r)=floor((3r+29−2ell)/5), rmin=ceil((2ell−29)/3), r≤47; ell57 new-code raw count relative to ell58; ell56 new r46/r47 classes q11 vs q10 and the **necessary height-zero physical window** \((2^{71}-2^{31},2^{76}+2^{36})\) for each actual residue \(a\bmod2^{85}\). No trajectory or hypothetical source occurrence is asserted by enumerated classes. All 16 root/head choices remain included through uniform physical overestimates.

**Procedures, exact and finite:**
1. Independently recompute accepted closed \(N(85-r,q)\) with Python 3 integer \`math.comb\`, at r bounds for ell55–58 only for crosschecking the 57/56 deltas (≤100 arithmetic sums). Compare ELM's eight ell57 delta rows and totals \(\Delta_{57}=4,597,937,\ \Delta_{56}=9,728,992\).
2. Build own bounded C++17 variant from prior independent /11 source, specialized to ell56 and r=46,47. Enumerate **only** actual first-crossing stopped-prefix codes with total excess allowance q=11, tag those with pre-spent+minimal terminal crossing need exactly 11 (not present at q10), independently compute residue \(a=-3^{-k}\rho_k\bmod2^{85}\), count whether \(L_{\min}\le a<U_0\), where \(L_{\min}=2^{71}-2^{31},U_0=2^{76}+2^{36}\). Report total q11 codes, new codes, height-zero-window possibly eligible and definitely ineligible, with a contrasting closed N(q11)−N(q10). No need to construct full positive suffix.
3. Exact compare with ELM/11's r46,r47 counts (new 2,496,144 and 1,352,078; disallow h0 2,491,519 and 1,349,507) and the purported uniform bound \(B+\Delta_{56}-(3,841,026)/2\). Any mismatch is a scientific failure branch to preserve, not silently repair. If all match, independently scrutinize code-to-height and half-unit charge semantics, not just numbers.

**Environment/commands:** Debian Linux, g++14.2.0, CPython3, single local process. Save C++ at \`/mnt/data/ASPEN03/independent56.cpp\`, compile \`g++ -O2 -std=c++17 -Wall -Wextra /mnt/data/ASPEN03/independent56.cpp -o /mnt/data/ASPEN03/independent56\`, execute \`timeout 90s /mnt/data/ASPEN03/independent56 46 47 > /mnt/data/ASPEN03/independent56.log\`. The closed-form script is \`/mnt/data/ASPEN03/delta57_56.py\` run once. C++ cap ≤10 million q11 terminal codes, ≤40 million recursion nodes, ≤90s wall, ≤1GB RAM. Python ≤1000 integer combinatorial terms/≤30s. No installations, paid/external jobs, expansive searches or long running simulations. Checkpoint after r46 before r47; preserve sources/logs/checksums and smallest discrepancy.

**Outcome:** not executed at preregistration. ACCEPT/RESTRICT/DISPUTE per face only after semantic and arithmetic verification. No global Collatz or fixed-row cycle exclusion claimed.


## Completed exact evaluation and checkpoints (appended after prerecord)

**Outcome: full numerical agreement, both candidate exclusions survive the independent arithmetic test.** No codes/trajectory records assert realizable ARR sources.

Independent closed integer-combination checker \`/mnt/data/ASPEN03/delta57_56.py\`, SHA256 \`c12e89fa6c0df8679cd5c2035d310adc83aef3ace1bed80da83d41d0791055ee\`, computed total absolute H85 inventories: ell58 **11,071,526**, ell57 **15,669,463**, ell56 **20,800,518**, ell55 **28,237,738**. Hence disjoint first-code deltas over the ell58 baseline: ell57 **4,597,937**, ell56 **9,728,992**, ell55 **17,166,212**. Precisely eight nonzero ell57 r increments (30,32,35,37,40,42,45,47), matching ELM03/10 per-r values without error.

Independently modified source-height verifier \`/mnt/data/ASPEN03/independent56.cpp\`, SHA256 \`026e0291e90dca120df23804a9df9d297b135299b89989c9636c2a7de6bb9888\`; executed the preregistered command for r46–47, exit code 0, 8,533,889 q11 stopped codes and 13,942,201 prefix nodes, below 10m/40m/90s caps. For r46: q11 total 5,028,503 codes, **new** 2,496,144, height0-possible 4,625, definitely not height0 2,491,519. For r47: total 3,505,386, **new** 1,352,078, height0-possible 2,571, definitely not height0 1,349,507. Grand new count **3,848,222**, definitely not height0 **3,841,026**, 7,196 h0-possible. Every number matches ELM03/11's reported certificate. Full output \`/mnt/data/ASPEN03/independent56.log\`, SHA256 \`636e560b62cb74e221bb971ca125dadea111d201d6fe1181b8555032c7c02988\`.

Arithmetic:
- ell57 upper \(60,469,970/512+4,597,937=1,207,306,857/256\), strictly below \(583,575,000/68\).
- ell56 upper \(60,469,970/512+9,728,992-3,841,026/2=4,058,411,218/512\), strictly below \(583,575,000/68\).

The independent numerical sources/logs are presently local-only, available as conversation artifacts. Do not claim remote GitHub contains these exact executable bytes. The independent reviewer semantic disposition, including actual root/height and original-selection coverage, is in ASPEN03/12-rev.
