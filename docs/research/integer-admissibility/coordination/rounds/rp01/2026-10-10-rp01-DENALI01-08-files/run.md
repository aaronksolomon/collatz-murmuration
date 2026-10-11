# DENALI01/08 — initial-root dyadic cylinder screening preregistration

- Identity/remit: DENALI01, user-authorized RP01 mathematical lead. Date 2026-10-10, America/Los_Angeles.
- Hypothesis: The slow dense/nonunit legal witnesses may evade the **size-only** FUJI01/04 initial all-odd-cylinder bound but might still be rejected by a short exact **2-adic prefix address** before full-D repayment is calculated. This is a *test of one generator*, not a universal theorem.
- Status: Preregistered before any new computation.
- Comparison: DENALI01/05, DENALI01/07, FUJI01/04, RBN-R1 cylinder setting, canonical CRF-R6.

## Exact bounded domain

Generate the same ramp/gadget algorithm as DENALI01/06 for exactly the coprime rows (n,u,z)=(485,306,179), (1600,1009,591), (3197,2017,1180), (4757,3001,1756), and k in {1,2,3}, with M=2*3^(k-1), T=ceil(Mu/z), at most floor(u/200) height-two gadgets. Keep only cases with T<u/2 and a protected high-rank neighbor. No continued-fraction extrapolation is inferred for the latter three rows. At most 12 cases, u<=3001. No additional random or exploratory searches.

For each generated legal gap array g, construct the exact prescribed binary word w=product(1 followed by g_t zeros), assert length n and weight u. Compute rho_mech and D using exact integers, x0 bound m_mech=rho_mech/D. Let B be the least positive integer with 2^B*D>rho_mech (so 2^B>m_mech). Compute the unique parity-cylinder entrance residue R_b (0<=R_b<2^b) for each prefix b<=min(n,4B) by exact bit lifting, recording R_B and the first b>=B with R_b*D>rho_mech, if any. Also record whether initial all-odd run T+1 alone violates x0<=m_mech, and separately rho%D without drawing general inferences.

Outcome branches: (a) all steep ramps rejected by first all-odd cylinder; (b) slow candidates survive that size bound but fail short dyadic address; (c) survive all <=4B tested bits (sound **non-firing**); (d) invalid generation/check discrepancy; record actual counts including nonactivation, one witness per branch, and specific first missing gate. A short-prefix rejection is one legal candidate's **integer impossibility**, not a uniform zero theorem. A non-firing prefix is not evidence of full-D integrality.

## Resource and preservation

- Python 3.13 standard library only; <=12 cases, <=3001 odd sites, <=4B prefix bits per case, exact integer arithmetic. No downloads, installations, external compute, paid calls or open-ended searches.
- Planned command: `python3 rp01_cylinder_probe.py`; archive exact source, output, execution receipt and potential discrepancy in matching 08-files directory.
- Compute only after this preregistration is remotely verified.

## Completed execution and audit receipt

- First preregistration verified on remote main at commit `1f97a16eca9f5cf073f441bb55c01c5adf382879` **before** the bounded program ran.
- Executed: `python3 rp01_cylinder_probe.py`; exact source [rp01_cylinder_probe.py](rp01_cylinder_probe.py), commit `b962ed497fe0463d416e7bab8063de9b2e04e66b`. Source was rerun once with an independent exact consistency assertion `R_B==(rho*D^{-1}) mod 2^B` on the **same preregistered** twelve cases; all passed. No expanded domains.
- Environment: Python 3.13.5, Linux-6.18.44-x86_64-with-glibc2.41, standard library.
- Activated cases: **12 of 12**; none skipped or mechanically invalid. All had coprime legal bridge, exact word length and weight; same original word/root used for its cylinder and rho.
- Outcome: 12/12 rejected within the finite declared budget `B<=b_fail<=B+4<=4B`, where `B` is the first modulus exponent `2^B>rho_mech/D`; six long-odd-run size rejections, six genuinely using additional prefix information. Each also had `rho % D != 0` on this finite generator. Exact B, cylinder residues, root bounds and first rejection lengths preserved in [results.md](results.md), commit `5e64793374aa7b386ac95356bd4baffe0bbceb90`.
- Inferential limit: this is exact finite nonattainment of **the twelve specific words**, already implied by their nonzero full-D character, not generic admissibility exclusion. The broader slow profile family remains open. No resource expansion, external computation or installations.
