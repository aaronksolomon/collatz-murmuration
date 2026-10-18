# OAK5/01 — frozen preregistration: Q=3 full-source reset-cylinder census

Author OAK5; 2026-10-18 America/Los_Angeles.
State: **preregistered before research execution**; results not yet known at publication.
Research remit: FR05 selected H8 V one genuine root/head; bounded support test for OAK5-P3, specifically strengthen the global Q=3 source deletion count on 35–44 without assuming common height/cell or identical incoming words.

## Discriminator and outcomes

On the exact FR04 target numerical row, retained H8 sources of selected length ell=35..44 and outgoing surplus Q=3 possess one actual complete reset word
`(1^r, 2+d_1, ..., 2+d_ell)`, where r is an integer with 1<=r<=47, 2ell+15<=3r+29, and d_i>=0 integers with sum3. Enumerate ALL such words, exactly 2,875,911 syntactic templates across all ten lengths (count derived by elementary weak-composition formula; not an outcome). For every template compute the exact odd-source cylinder with a TRUE terminal reset marker Y==3(mod4). Count templates whose unique least positive odd X modulo 2^(E+2) falls inside the necessary numerical source envelope 2^71 < X < 2^85+2^45. Because E=r+2ell+3>=92 at ell>=35, 2^(E+2)>2^85+2^45, so there is at most one source integer for each template. This is a finite purely local necessary screen independent of original ARR membership and the licensed global root/head.

Hypotheses retained: exact integer word equation, all exponent values positive, true initial/terminal reset markers, selected source cone and source upper/lower size necessary bounds. Must NOT credit any local feasible word as an original selected member, a common realization, a closed cycle or a capacity upper.

Predeclared interpretation branches:
1. If total surviving local cylinders N_ell < published P3.2 cap B_ell for any ell, derive stronger same-set global source deletion at that ell; if a uniform bound sufficiently small, reapply FR04-R1.5 to V_ell\{Q=3}, retaining all original weights and endpoints. This remains a necessary matching, not a capacity upper.
2. If no improvement in all ten lengths, record source upper absorption and pivot to heterogeneous connector joins, not automatic expansion.
3. If unexpected multiple representatives, arithmetic mismatch, incomplete or out-of-bounds code, stop conclusions and correct the declared model in a successor; do not silently expand domain.
4. A null cylinder population may show local unavailability at that ell, not global cycle absence unless original-source coverage is logically established.

## Bounded resources and exact algorithm

Environment: Python 3 standard library (no network, packages, GPUs or Lean). One exact integer run, at most 2,875,911 words, each 35..44 tail edges and 19..47 leading one-edges; length range ell35..44 only, Q exactly3 only, all r allowed by cone, no searches outside this fixed domain. Implementation may optimize by computing each tail word once, reusing the r-dependent inverse of odd 3^R modulo 2^(E+2). Pure modular arithmetic, no floating approximation. Total theoretical input cases <=2,875,911 and at most 15180 distinct tails per ell. Output per-ell template counts, surviving cylinder counts and extremal examples (if any), plus independent small exhaustive sanity checks of word attainment and residue uniqueness. Stop on assertion failure or clear resource/time exhaustion; return partial counts labeled incomplete, without inflating to a proof.

Formula: with R=r+ell, E=r+2ell+3, C_tail from (2+d_1,...,2+d_ell), one-run C=(3^r-2^r), and C(g)=3^ell(3^r-2^r)+2^r C_tail. Source marker cylinder is
3^R X+C(g) ==3*2^E (mod 2^(E+2)).
The least positive odd source residue is X=[(3*2^E-C(g))*(3^R)^(-1)]_(2^(E+2)).
If 2^71<X<2^85+2^45, independently verify all true 2-adic valuations and final marker by forward exact integer simulation, and positive odd states. This verification reuses the same claimed word but not the modular shortcut. If a candidate fails, report it as a bug and do not count the result.

Command (after this record is remotely verified): `python3 q3_cylinder_audit.py`, with the matching owned script subsequently published in this files folder. No expanded ell, Q or numerical intervals without separate permission/registration.

## Resource and proof limitations

Runtime is bounded by this finite enumeration; no stochastic panels or extrapolated density. The enumeration is supporting finite evidence and can become an exact bounded assertion only after independent code, arithmetic and inclusion review. A manuscript statement should distinguish a proved symbolic implication from a checked finite table. OAK5-P3's analytic upper B_ell remains authoritative until this audit is checked.

## Completed bounded audit — 2026-10-18 (America/Los_Angeles)

Execution: \`python3 /mnt/data/oak5_q3_cylinder_audit.py\`, Python 3.13.5 (standard library), single local run of the preregistered algorithm. Complete matching source script is [q3_cylinder_audit.py](q3_cylinder_audit.py), published Git blob \`eefae1f4b06d4f650e83b435b23111178a086ec2\` = local \`git hash-object\`; local source SHA-256 \`8c67ab61a296813d42b1f37cfb6e37820fa1ca3053a9546e09f2f16abf5399de\`. Exact case enumeration completed with no assertion or resource failures. Each admitted word separately passed the explicit prefix-power coefficient formula, original odd-valuation forward simulation, positivity and terminal marker \`Y % 4 == 3\`.

| ell | First r | Syntactic templates | Admitted positive odd source cylinders with \`2^71<X<2^85+2^45\` |
|---:|---:|---:|---:|
| 35 | 19 | 225330 | 32 |
| 36 | 20 | 236208 | 7 |
| 37 | 20 | 255892 | 0 |
| 38 | 21 | 266760 | 0 |
| 39 | 22 | 277160 | 0 |
| 40 | 22 | 298480 | 0 |
| 41 | 23 | 308525 | 0 |
| 42 | 24 | 317856 | 0 |
| 43 | 24 | 340560 | 0 |
| 44 | 25 | 349140 | 0 |
| **Total** | — | **2875911** | **39** |

Interpretation: every genuine original \(Q=3\), ell35..44 selected source must occur among these local admissible templates; the actual selected population may use **fewer or none**. For ell37..44, there are no such source integers even under the larger local class, so the genuinely selected \(Q=3\) subclass is empty in that conditional cycle setting. There is **no** new root/head admissibility claim, no cycle closure, no H8 capacity upper, and no sound extrapolation to ell27..34 or Q>=4.

Conservative source-to-matching transfer through reviewed OAK5-P2 (same original selection, old H8 V predicates, fresh FR04-R1.5 matching) yields the **author-checked finite-supported candidate**: for each ell35..44, \(W(\mathcal V_\ell^{\ge4})>7795420187/2176\), and one original closed-interval-disjoint H8 matching on exactly those \(Q\ge4\) sources has later weight \(>4470296347/4352>1027182\) and at least 1027183 edges. Finer per-length cutoffs are documented in OAK5-P4. This replaces the weaker unreviewed P3 numerical cap for the same selected lengths, *conditional on independent review of the code and inclusion*. Old P3 stays intact as an analytic-only fallback.

The regression checks compare the tail recurrence and direct prefix-power formula on declared samples and on all 39 hits; the exact modular residue computation enumerates all 2,875,911 candidates. The audit is a finite computation, not machine-checked formal verification. No expansion in ell, Q, source interval, or head/root search was performed.