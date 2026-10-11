# DENALI01/02 finite construction check — preregistration

- Owner: DENALI01. Date: 2026-10-10 (America/Los_Angeles).
- Status at prerecord: planned; no run has been executed.
- Parent: DENALI01/02 mathematical candidate: dense nonunit legal bridges with a high-valuation height spike and small Archimedean loss; not asserted integral.
- Source intake: RP01 direct, IA-R2.0/R2.26, IA-R3.35/R3.36, RBN-R11.

## Exact search/probe scope

Generate convergents of log(3)/log(2) using Python Decimal precision 70, keep those strictly above the constant with coprime (n,u), 100 <= u <= 5000. At most eight rows. For each retained row: n=u+z, a_t=floor((t+1)z/u)-floor(tz/u); use k in {1,2,3} if M=2*3^(k-1) and T=ceil(M*u/z) satisfy T+2<min(inv_z mod u,u-inv_z mod u). Generate the ramp L_t=floor(tz/u) for t<=T, else 0. Greedily select up to floor(u/1000) height-two gadgets [t-1,t] with a_{t-2}=a_{t-1}=1, disjoint supports and each top's Knight neighbors empty. Exclude temporal/rank collisions with the ramp.

Check legality, zero endpoints, nonnegative gaps and gap sum z; coprimality/primitive counts; high q internal coefficient valuation via exact integer arithmetic; count of distinct v3(q)>=1, normalized rooted loss Delta/rho_mech and explicit 4*Lambda*support/u upper bound. For at most two rows with u<=500 also verify the exact odd-phase rational transfer closes. Record whether D divides rho, separately; never infer impossibility of D-divisibility from finite nonhits.

## Resource limits

- Local Python 3 standard library only: decimal, fractions, math, json.
- At most eight rows, 3 tested k per row, O(u^2) worst-case conflict checks but target O(u); u<=5000; no downloaded data, installations, paid calls, external compute or long runs.
- Intended command: `python3 rp01_dense_nonunit_probe.py`.
- Outcome expectations: successful generator/inequality sanity checks or exact smallest failed assumption. The asymptotic existence proof is analytic and not established by samples.
- Preserve probe source, environment, input rows, checks, failures and summary adjacent to this run file.


## Additional bounded check #2 — preregistered before execution

- Purpose: Check a nonzero linear-density selection of height-two gadgets; first convergent run included only (485,306), for which floor(u/1000)=0, so it did not test gadget interactions.
- Scope: For u in {1009,2017,3001}, n=ceil(u*log_2 3) via Decimal 70-digit calculation; keep gcd(n,u)=1, D>0. For each, k in {1,2,3} subject to the same inverse-distance ramp condition; target floor(u/200) gadgets. At most nine cases, u<=3001. All other exact checks as in #1; no claim that these rows are continued-fraction convergents or that the asymptotic lower phase bound applies at these finite scales.
- Code: separate `rp01_dense_nonunit_probe_gadgets.py`, derived from first probe with only the row selection and gadget density changed; Python standard library, no installations or external jobs.
- Planned command: `python3 rp01_dense_nonunit_probe_gadgets.py`; report every checked case and any nonactivation.
- At prerecord: no #2 execution yet. The first probe output/source will be preserved unchanged.

## Completed executions and preservation

- **Run #1:** Executed after the first preregistration was published as commit `8d869334b6f76912809a22101162e521cc3fa219`. Command: `python3 rp01_dense_nonunit_probe.py`. One upper convergent row (485,306) and k=1,2,3 produced three activated cases. All exact legality, valuations, cost and (u<=500) rational recurrence checks passed. Its floor(u/1000) gadget target was **zero**; this was not silently credited as a dense test.
- **Run #2:** Executed after the second preregistration was published as commit `e1d3466b2e03bea62677bba93492ec9c7115cd89`. Command: `python3 rp01_dense_nonunit_probe_gadgets.py` after the exact recorded source transformation. Three coprime near-ceiling rows u=1009,2017,3001, k=1,2,3 each: nine activated cases with 5,10,15 height-two gadgets respectively. All exact legality/valuation/cost checks passed.
- **Environment:** Python 3.13.5, Linux 6.18.44 x86_64, no additional dependencies.
- **Source preservation:** [run #1 source](rp01_dense_nonunit_probe.py); [exact run #2 variant builder](create_gadget_variant.py), which reconstructs the second source from the first by the original deterministic replacements.
- **Complete row/case/outcome report:** [results.md](results.md), with exact count, run activation/nonactivation, 3-adic valuations, mechanical cost, gap ceilings and separate full-D outcomes.
- **Falsifier boundary:** All 12 finite `rho % D` evaluations were nonzero. This is a *missing integral gate* for the generated rational examples, not evidence of a global zero-fiber theorem. No prime-D, full-D, actual integer orbit or asymptotic theorem follows from the finite probes.
