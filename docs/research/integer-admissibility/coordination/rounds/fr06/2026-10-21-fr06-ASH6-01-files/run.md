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
