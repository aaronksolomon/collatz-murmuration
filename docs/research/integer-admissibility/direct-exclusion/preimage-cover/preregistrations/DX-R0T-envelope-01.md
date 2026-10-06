# R0T dyadic-envelope scale connector

Date: 2026-09-12. Status: preregistered before execution. Authorized bounded
continuation of [R0T](../planning/DX-root-lab-03.md); exact connector DX-R6.

Panel: $(27,17),(100,63),(149,94),(485,306),(997,629),(1539,971),
$(4701,2966)$ with horizon $\min(n,\lceil\log_2(B+1)\rceil)$, where
$B=\lfloor m_{\mathrm{mech}}\rfloor$. Add the named large frontier
$(217976794617,137528045312)$ at horizon 75, using the already proved
$m_{\mathrm{mech}}<2^{75}$ import in DX-R2. Do not construct its determinant
or mechanical numerator. The computed domain is the dyadic *superset* of
candidate roots, not the actual large-row root interval.

Count every barrier-admissible prefix by depth/weight and every first-forbidden
prefix. The parity-cylinder bijection gives exact root masses in the whole
dyadic envelope. Check conservation at every depth. Save each weight vector,
prefix count, discarded mass and surviving mass immediately. Limit: 30 seconds;
no sampling, no root enumeration. Focused tests compare independent integer
trajectories in small envelopes and the rational-Catalan count at full row.

Expected: most envelope integers reject, but the exact residual remains very
large. Payload: complete recurrence and residual count; terminal unresolved
question is how to cover these remaining legal histories collectively. If
zero remain, preserve exact recurrence closure; if counts fail conservation,
suspend interpretation. No claim about later trajectories or endpoint return.

Launch: `screen -dmS dx-r0t-01 /bin/zsh tools/run_dx_envelope.zsh`.
Output `working_data/direct_exclusion/DX-R0T-01/`; sibling `.log`; shared
`working_data/direct_exclusion/notes/DX-root-summary.md` manifest.
