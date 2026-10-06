# RABT3/03 bounded endpoint-rigidity audit

Owner: continuing RABT3; [active proof](../2026-09-26-cr05-RABT3-03-work.md).  
Preregistered before execution: 2026-09-26 08:30 -07:00 (America/Los_Angeles).  
Purpose: falsify QB1's next-original-state uniqueness, residue separation or local normalization under their literal hypotheses, not enlarge the LA4 row census or construct a full periodic witness.

## Domain and fixed limits

- Rows `(n,u)=(5,3),(7,4),(65,41),(485,306)`; verify each is in the positive coprime core.
- Every canonical phase `0 <= p < u` and distance `2 <= d <= min(27,u-1)` with mechanically allowed rises at both `p` and `p+d`; indices are lifted periodically.
- Every entrance `3 <= r <= 1023`, `r == 3 mod 4`, `3` not dividing `r`. Enumerate every locally allowed integer next-rise endpoint using exact integer inequalities, original rise-end SUC and common PRE plateau filtering. Assert at most one endpoint.
- One exact fixed-high-plateau fixture per context with `d>=3`: solve the necessary power-of-two congruence for a positive odd-unit entrance using at most four consecutive representatives. The modulus is `2^(m_q-m_p+2)`. This tests the nonempty high branch and its stronger residues at entrance scales beyond the small interval; it is not a new local-lift theorem or a periodic escape.
- Independently compare integer-transfer coefficients against literal Fraction Green propagation for phases `p<12`, distances `d<=10` and entrances `r<=63` from the same rows. Test base heights `b=0,3,20` on those fixed finite fixtures. No new globally observed positions are imposed.
- Check exact interval-width inequalities and the complete residue tables. Preserve terminal counts, compact digest, representative nonempty low/mixed and high branches, and maximum integer bit lengths.

Environment: Python 3.13.5, standard library only, no installation/network/external jobs/paid calls.  
Command from this directory: `python code/check_endpoint_rigidity.py > outcomes/endpoint-rigidity.json`  
Execution limit: one bounded run, 45-second timeout; no automatic domain expansion. An assertion failure stops the run and is reported. Ordinary coding corrections may be documented and rerun on the SAME preregistered domain; successful execution does not replace independent semantic review.

Checkpoints: final counters and digest; this is a compact finite run, not a background process. Code and outcome will be published with the return. No numerical evidence is claimed until execution completes.

## Outcome

Pending at preregistration.

### Completed execution — 2026-09-26, America/Los_Angeles

One execution completed on the preregistered domain. No assertion failure, rerun or expansion occurred. Elapsed Python time was 1.768654 seconds; exit status zero.

| Counter | Result |
|---|---:|
| Rows | 4 |
| Mechanical phase/distance contexts | 3123 |
| Small-entrance/context pairs | 530910 |
| Nonempty small transitions | 32496 |
| Nonempty low-predecessor transitions | 28445 |
| Strictly mixed low transitions (no individual plateau attains the endpoint) | 26632 |
| Fixed-high nonempty exact fixtures | 2976 |
| Literal Fraction/base-normalization comparisons | 11610 |
| Strict width checks | 2856 |

Every tested pair had at most one endpoint. High fixtures attained 46-bit states, and all passed the stronger high-branch residue table. These are finite tests, not the proof of the root-uniform statement. The theorem rests on the width/separation argument in QB1.

Artifacts: [executed checker](code/check_endpoint_rigidity.py), [terminal JSON](outcomes/endpoint-rigidity.json). The JSON has only presentation reformatting on publication; its fields, counters, examples and digest are unchanged.

Executed checker SHA-256: `15b539966796acbb236ca1ec48a6c7d0da153116326066a64577a7c6726282f2`.  
Executed AND published checker Git blob: `af86dbfe324004f90aaf252c9324f059caf7e968`; repository fetch verified this against the local bytes.  
Transition digest: `dd4a9b7f814fd3b5bd1c4af184a92a2650901c6ecf1e33d03f4a1d3cbb2808fa`.

The examples include a genuinely fractional LOCAL interval at `(65,41), p=1, d=7, r=31, s=35`, with permitted plateau lengths 2,3,4,5 and no deterministic plateau attaining 35. Thus endpoint uniqueness does not silently imply source rigidity. This is not a periodic root in that row's height-one window, a shared-histogram global source, or an R1 escape.

No further execution is running. The analytic claims still need independent semantic review.
