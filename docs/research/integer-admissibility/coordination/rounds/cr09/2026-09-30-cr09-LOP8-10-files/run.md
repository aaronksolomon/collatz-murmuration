# CR09 LOP8/10 J2 row-preflight run record

Status: preregistered; not yet executed.
Authority: explicit maintainer instruction to pursue the proposed local J2-feasibility target.
Source baseline: 70ee0880; new LOP8/10 code is the recorded local delta.

- Domain: every integer pair 5<=u<=9, 0<z<u, gcd(u,z)=1, D=2^(u+z)-3^u>1; every legal height profile on those rows is covered by the outward maximum-height bound M<=z. No profile or state assignment is searched.
- Predicate: classify the first inherited scale rejection; independently compare the full-domain root-free state ceiling with the adopted basin floor and the largest possible exact product on u distinct odd states above that floor with Lambda=2^(u+z)/3^u.
- Controls: exact geometric-sum numerator bound, strict versus inclusive interval arithmetic, candidate count conservation and independent recomputation of every certificate before delivery.
- Excluded work: no successor-sum test, no RUNE assignment DFS, no E1/E2, no new cycle/basin verification, no expansion after the finite panel.
- Limits: at most 40 row pairs inspected, 40 accepted-domain row certificates, 9 product factors per row, 10-second external wall ceiling; standard-library Python 3.12, one process, no dependencies or paid services.
- Streaming: one flushed JSONL row per accepted-domain pair, terminal summary saved even on normal empty outcome; timeout status/logs preserved separately.
- Raw path: working_data/LOP8/cr09-j2-preflight-20260930/ (local only). Compact row certificates and result summary are copied to this owned results/ directory after completion.
- Launch: detached screen session cr09_lop8_j2_preflight, through owned code/launch.sh, with stdout/stderr redirected to raw run.log; status file records exit code. Exact command and interpreter/hash identities will be recorded before launch.
- Outcomes: a rejection certifies emptiness only for the named inherited gates/domain; a survivor would need full remaining S1-P0 audit and supplies no J3 separation. No absence outside this panel is inferred.
