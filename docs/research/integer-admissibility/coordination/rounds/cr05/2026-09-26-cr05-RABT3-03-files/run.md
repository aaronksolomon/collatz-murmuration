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
