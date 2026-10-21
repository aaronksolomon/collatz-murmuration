# ASH6/01 preregistered bounded exact-capacity arithmetic

Author: **ASH6**. Date: **2026-10-21, America/Los_Angeles**.
State at registration: **BEFORE EXECUTION**.
Related [owned mathematical argument](../2026-10-21-fr06-ASH6-01-work.md), first publication commit \`cb961ffb80a47f74b168f8006bbd9263f34bc09b\`.
Status: candidate arithmetic test, not proof acceptance, root census, or permission to enlarge.

## Question and exact hypothesis

Does a fully *attained* per-$(r,h,\ell,J)$ stopping precision (ASH6-A.1–A.4), optionally sharpened by same-code physical positions (ASH6-B.1–B.6), give a strict numerical selected-source capacity for **the unchanged genuine original** $\mathcal A_\ell$ below FR05-R1.3's $c_0x$ in any of the four licensed root bands, especially at selected length 34 where a uniform $h+J$ stop is not attained?

Use solely fixed row $(n,u,z)=(217976794617,137528045312,80448749305)$, $J=72,73,74,75$, $\ell=31,\ldots,40$, $1\le r\le47$, $0\le h\le9$, $H=\min(h+J,r+2\ell)$, $L=H-r$, $K=2^{h+J-H}$, exact $q_c,q_\pm,\tau$ from FR05-R1.5 and $N(L,q)$ from FR05-R1.4. Baseline adopted $c_0$ is FR05-R1.3. Only $\ell=34,\ldots,40$ need the separately derived positional $\widetilde B$; earlier 31–33 run baseline adaptive counts only.

## Command, finite limits and verification plan

Run **one** deterministic Python 3 standard-library script \`python3 mixed_capacity.py\` (published in this matching evidence directory); exact integers and \`fractions.Fraction\`, no random input, no internet, external jobs, roots, trajectories or Lean. The program will run at most $10\times4\times47\times10=18{,}800$ $(\ell,J,r,h)$ cases, with at most eight lattice placements per code when $\ell\ge34$. Positional sums are evaluated with **outward upward dyadic rounding of each positive summand** to denominator $2^{32}$, then multiplied by the exact nonnegative integer $N$; this gives a valid rational upper on ASH6-B.6 without huge common-denominator arithmetic. Use $\gamma(v)=(1+2v/3)/(1+2^{-40})$ and the exact adopted piecewise rational $b(v)$. No floating-point estimates enter exclusions.

Write per-$(\ell,J)$ comparisons \`1+B_adaptive\` and, for $\ell\ge34$, \`1+B_positional_outer\` versus the weakest genuine-root lower $c_0\,2^{J-1}$ for **full-band exclusion**, and implied root cutoff $(1+B)/c_0$ when applicable. Compare with FR05's strongest *valid* previously adopted bound: fixed $h+72$ for length34 and attained $h+J$ for lengths35–40. Never use FR05's flagged invalid direct length34 table entries as upper bounds.

Precondition checks: assert $0<\tau<u$, $N(L,q_-)\le N(L,q_+)$, $r<H\le r+2\ell$, and for $\ell\ge35$ exactly $H=h+J,K=1$; for $\ell=34,J=72$ same. Assert positional upper $\le$ adaptive bound up to documented dyadic rounding tolerance, and that every reported strict comparison uses **the upper**, not an optimistic approximation. Record whether newly excluded strata, new root ceilings, or merely nonfiring reductions occur. Preserve all failures and first missing transfer. No automatic scope expansion.

Expected cases to distinguish: (a) genuine strict full-band inequality; (b) improved *conditional* root ceiling without full-band exclusion; (c) no gain over strongest FR05; (d) overflow, implementation disagreement or invalid saturation assumption, in which case withhold mathematical claim pending repair.

## Outcome

Pending preregistered execution. Append results and exact script/output identity below rather than replacing this section.


## Pre-execution integrity repair (v2, same bounded question)

The first attempted command \`python3 mixed_capacity.py\` stopped at the **assertion** \`ell==34 and J==72 implies H=h+72,K=1\` on a stratum with \`q_c<0\`, so no original selected source can occupy it. No arithmetic table or cycle test was completed. The failed script remains preserved as \`mixed_capacity.py\` and must **not** be cited as a completed computation.

Correction before rerun: use \`python3 mixed_capacity_v2.py\` with *identical* fixed domain, capacity formulas, rounding, lower bound and publication intent, changing only the assertion's quantifier to nonempty feasible stopped-code strata (\`N(L,q_+)>0\`), and skipping costly positional terms when both code counts vanish. The FR05 best-valid baseline is still accumulated over all rows, including empty ones for the adaptive inventory, so no old capacity is improperly discarded. A correction to the work-text's unqualified uniform-attainment shorthand will appear in successor ASH6/02; the A.1/B.6 summed bounds count impossible strata as zero and are unchanged.

No enlarged search, random test, root enumeration, physics experiment or extra computation is authorized by this repair. If v2 reports new inequalities, they remain author-checked candidates pending independent semantic review.


## Bounded execution v2: completed exact arithmetic (author check only)

Run: \`python3 mixed_capacity_v2.py\` from the matching evidence directory on Python 3; script SHA-256 \`4c8ee28e342da7d2f7b28c4763ccf76543b2f12ace4e3b50910be6e804572ca8\`. Successful run produced 40 $(\ell,J)$ rows (470 $(r,h)$ strata each), all exact \`fractions.Fraction\` comparisons, with a strict outward $2^{-32}$ round-up on each relevant positive positional reciprocal. Generated local output \`mixed_capacity_output.json\` SHA-256 \`277751effaa7ed5978dc8cfbd60bae70b4d1912a900efa935aba5f90cf73875b\` (40 KB; **local-only**, full details reproducible from the published v2 script), console SHA-256 \`a124e84a3e5c2829bbad05fe8a91c3a2db64fba5b978c06911b30952\`. No root, full trajectory, head or source population enumeration. No Lean/formal compilation. Original v1 failure described in previous paragraph remains preserved.

**Finite output, strongest-root comparison.** Decimal entries below are *human displays*, not outward certified constants; the stated coarse ceilings in the successor use exact rational inequalities from v2. The largest surviving band root ratio after combining all four root bands is reported. At $\ell=31$ the result remains nonfiring beyond the licensed $x/2^{71}<16$. At $32$ and $33$, use A.4 alone; at $34$–$40$ the final strict ratio uses the B.6 positional upper:

| Selected $\ell$ | largest candidate $x/2^{71}$ bound | active band $J$ | used capacity $B$ | FR05 strongest valid per-band $B$ |
|---:|---:|---:|---:|---:|
| 31 | 16.000000000 (no new bound) | 75 | 177400976.974373 | not applicable |
| 32 | 15.778948859 | 75 | 143667402.640500 | not applicable |
| 33 | 12.771582183 | 75 | 116285314.895546 | not applicable |
| 34 | 10.333676609 | 75 | 94088173.168811 | 310347692.392754 |
| 35 | 8.360314491 | 75 | 76120701.799080 | 76144474.565691 |
| 36 | 5.026617148 | 74 | 45767371.796250 | 45778852.021745 |
| 37 | 4.066436097 | 74 | 37024918.806446 | 37034289.722368 |
| 38 | 2.459778665 | 73 | 22396295.327928 | 22403187.667077 |
| 39 | 1.480479289 | 72 | 13479769.896956 | 13483212.806387 |
| 40 | 1.192203597 | 72 | 10855018.360171 | 10858000.930410 |

**Result interpretation.** This is an **author-only candidate conditional restriction** of licensed roots at selected lengths 32–34, plus smaller exact improvements at 35–40, *not exclusion of any length* and not a new global Collatz theorem. FR05's full-root interval and its already-excluded 41–44 remain unchanged. The v2 comparator confirmed the unchanged FR05 $B$ when $\ell=34,J=72$, and $\ell=35$–$40$ on all $J$; the new adaptive and positional capacities are consistently no larger. Six viable mixed-stop strata occur at $(\ell,J)=(34,75)$, with $H=r+68<h+75$ and multiplicity $K=2,4,8$; these are **not** silently treated as attaining $h+75$. The J75 length34 adaptive $B$ is $2899384173399510922025/30806282149888$, while the valid FR05 fixed72 band capacity is $2390164644104456904351/7701570537472$. The positional upward-rounded bound is $389030998577834535823684552569/4134749198284922814464$.

**Independent internal combinatorial check.** An alternate dynamic programming prefix enumeration (rather than the closed-form binomial CDF used by the script) agreed at 1,890 $(L,q)$ pairs, $15\le L\le84$, $-3\le q\le23$, covering the code-budget range used. This is an *author-computed implementation cross-check*, not independent agent review. The first attempt at this cross-check had a reversed feasibility inequality and was corrected before the 1,890 comparisons; it did not change the capacity script or results.

**Required next external review.** [OAK6/01](../2026-10-21-fr06-OAK6-01-work.md) (noncoauthor) ACCEPTS only the prior ASH6/01 analytic A.4/B.6/C.1/C.2 argument at the pinned source blob, not these newly executed numerical inequalities; it correctly flags the viable-stratum qualification. The exact numeric certificate and conservative global ceilings appear in successor [ASH6/02](../2026-10-21-fr06-ASH6-02-work.md) and still need independent arithmetic acceptance. Even an accepted root shrinkage leaves the entire union of shorter selected classes 1–31, so no whole-target exclusion is inferred.
