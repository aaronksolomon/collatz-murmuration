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

## Completed outcome — appended 2026-10-13 America/Los_Angeles

The prerecorded command completed once, with no corrective rerun: three fixed saved roots, **331 exact transitions, six root/length groups, 29 consecutive-pair rows and six small LP proposals**. Every saved exponent, named first failure, physical floor/coarse height envelope check before failure, exact weight/clock identity and three named saved connector clocks passed. No root was added and no transcript was extended.

Execution used CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 already installed. Source targets ordinary Python 3.12-compatible syntax; no claim of a Python 3.12 replay is made. Only SciPy support selection was floating point. Each exported positive dual was reconstructed exactly with SymPy and then checked independently of the floating values using Fraction sums for nonnegativity, unit cost normalization and cancellation of all ten height coefficients. This is an **author computational check**, not an independent semantic review.

### Exact source and evidence identities

| Artifact | Git blob | SHA256 / availability |
|---|---|---|
| [accounting_audit.py](accounting_audit.py) | `1449d884339817b86d5ce0c7f268c1fb75d1dabf` | `b4e899dc18381f5c6f7a4ab35b1732f9bcbc7adad24fa000fecc36b311ea4493`; published and remote blob checked before execution |
| [witness-inputs.json](witness-inputs.json) | `cc1db76b5dab00ba19a4dd717f7ec7308bac8b0a` | `8dbb9e76e795655606d950936454b64603b8999830fcf872463694ce55faff76`; normalized extract, not the upstream bytes |
| [accounting-output.txt](accounting-output.txt) | `f6e16b0477a8c5f496aabee6b7d2d7d551dbfaf6` | `ff54c975688ef8239b0c63571da84623c9d840b049140b4532385d8cb6db6191`; all 29 rows and six dispositions, 4219 bytes |
| Full `accounting-results.json` | `2d965f64888cdf7faac259bc04f20852cbd535e7` | `92ca25d627afd23db7fb1db2478b8eee2fccb0b387f6f8ae04d3068abaf8e225`; 104907 bytes, retained in the conversation artifact bundle, **not uploaded to Git**; regenerated by the committed command |

Preregistration was published at `26e7e45f66b3e85cafa7b52943f4b5f4e7638c92`, input at `271a0e03ab935b517c17ef962c20fda365a84cff`, and executed source at `71f15124e7324858ebcee877a666d1fb174e540c`. Two low-level ref-update attempts failed; the subsequent successful Contents API publications supplied the executed main-branch inputs. No failed ref update is counted as publication. Stderr was empty.

### Findings and preserved nulls

The homogeneous height model has exact positive lower certificates at local length one for P0108, P0112 and P0149. The shortest after-head certificate is P0112's `(81,83),(83,89)`, giving `kappa>=282/589`. Its direct analytic proof, including the extension to independent additive constants at each height, is [HAP1](height-affine-certificate.md). P0108 gives the larger numerical lower `1773774584588/3195893023963` but has weaker head-ancestry coverage; do not merge their scopes.

For P0112 lengths two/three and P0149 length two, the scalar test was nonfiring and the normalized dual LP had no feasible dual. These outputs are **not physical infeasibility**, no cycle exclusion, and not independently certified global potential feasibility. Their exact rows remain in the output. No independent-random-sample or density interpretation is warranted.

The subsequent complete-reset/seam derivation and periodic inverse-state HAP2 proof in [reset-balance-and-periodic-potential.md](reset-balance-and-periodic-potential.md) are analytic developments from the same two saved words, not a second numerical run. No Lean/Lake execution, package installation, external model call or new seed search occurred.
