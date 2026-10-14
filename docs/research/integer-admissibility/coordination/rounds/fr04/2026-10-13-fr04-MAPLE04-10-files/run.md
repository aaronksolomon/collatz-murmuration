# MAPLE04 / FR04 / 10 — bounded saved-witness accounting prerecord

Status: prerecord before numerical execution. Owner: MAPLE04. Date: 2026-10-13 America/Los_Angeles. Authorization: explicit user resume and the 2026-10-13 FR04 theory-wave board; shared/local bounded-research rules apply. No Lean execution.

## Fixed inputs and hypothesis

Only CPR1/14 `witnesses.json`, Git blob `c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d`, at baseline `d1b82d0da13d38a6d33bffca79d2373dc264eb66`. Roots: P0108=28620478945370358832123 (108 saved transitions); P0149=22452399238371927284731 (99); P0112=28086369906650861427707 (124). Any local normalized input copy is explicitly an extract, not the original byte-identical JSON.

Question: can a packet/connector inequality `w_a <= kappa*sum_[a,b) w + Phi(a)-Phi(b)` hold on all consecutive same-length local eligible records for one root with `kappa <= 7781/5440000`? Test both `Phi=c*w+d` and the larger `Phi=c_h*w+d`, 0<=h<=9. Constants may be root-/length-specific. Never pool distinct roots/lengths to refute this more permissive class.

## Work and limits

1. Replay exactly 331 saved odd-to-odd transitions and compare every exponent to the saved transcript. Check indexed `L_t=t+floor(t*z/u)-sum_(j<t)e_j`, positive odd states, floor `2^71`, and the stated first negative-height failure. No extension after the saved failure.
2. Extract complete true reset blocks with verified markers, source>=54, source height 0..9, r<=47, 1<=ell<=44 and the exact public cone; reset endpoints must be strictly before the failure and have the next e=1. Group by the same root and ell. Preserve all skipped physical packets, never certify original ARR membership.
3. For consecutive members compute exact Fraction-valued K, R, endpoint heights and physical endpoints. Check the three published characteristic gaps and their local clocks; distinguish local clock C from original interval weight (factor 3*w_at_gap_start).
4. Scalar test: all opposite-drift pairs within each fixed group, at most 400^2 comparisons in total; print the exact strongest lower and its two witness intervals. If the bound is above epsilon, preserve a short exact elimination proof. If not, report nonfiring rather than broaden inputs.
5. Height-sensitive test: at most 15 small linear programs, one per existing root/ell, at most 124 constraints and 11 variables. Installed SciPy may propose a primal or dual; floating output is not a certificate. Attempt exact rational reconstruction on each proposed support with installed SymPy/Fraction. Accept a barrier only when nonnegative dual coefficients cancel every height coefficient **exactly**. A feasible fixture potential does not establish universal validity. No installation; if dependencies are absent or exact recovery fails, retain only the scalar result.
6. Preserve code, normalized inputs, exact output rows and successful/failed checks in this owned artifact directory. No new seeds, stochastic trial, external job or canonical edits. One worker, at most 400 transitions, 15 small LPs, 45 seconds per local execution; stop on a scope/identity mismatch. Up to two corrective reruns for code/transcription errors only, with the failed attempt recorded.

Command: `python accounting_audit.py --output accounting-results.json > accounting-output.txt` from the matching owned files directory, after source/input publication. Environment versions and exact source/input hashes are recorded with the outcome. No paid calls or Lean/Lake execution.

## Decision branches

- Exact countercertificate: prune only the named local potential class at its own root/length domain; derive an exact mathematical witness proof and preserve licensing/ARR/seam deficits.
- Nonfiring or feasible restricted potential: retain its model, coefficients and admitted rows as a bounded control, not an occupied upper; proceed analytically to the full reset-partition accounting.
- Invalid transcript or extraction: stop affected inference, preserve failure and repair only the input/implementation discrepancy; do not silently replace the witness.

Outcome: not run at prerecord publication.
