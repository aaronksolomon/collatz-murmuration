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

## Exact launch registration
Interpreter: `.venv/bin/python`, Python 3.12.4; standard library only.
Source: 7a86c276 plus these new owned code bytes:
- `launch.sh` SHA256 `47c0259738bd097aec5057b149ab5190d5f4caa1eea9dc2873697462517f0f10`
- `row_preflight.py` SHA256 `7522b52e473545bf71f8d57be9fc2e28967879c0933b1c2b731ea6830d5d1b27`
- `run_guard.py` SHA256 `fa5cf9369b973cbaf88a1afbdfe6de38eaed925d5f4c3b69938b909dbb06c48d`
- `verify_preflight.py` SHA256 `82abee8fd3d69ad74046a6a8a2977437563687721835e654424b6827c5ad5169`

Launch command:

```bash
screen -dmS cr09_lop8_j2_preflight /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-10-files/code/launch.sh
```

Status: `cat working_data/LOP8/cr09-j2-preflight-20260930/process_status.json`; progress/log: `working_data/LOP8/cr09-j2-preflight-20260930/run.log`.

## Completed run and independent review

Status: completed, research worker exit 0; external timeout not reached.
The phrase "one process" above means one research worker plus its timeout
supervisor. All 30 pairs were inspected; nine met the registered row predicate.
All nine fail first at excursion rank, and independently at both the basin
ceiling and exact J2 product cap. Zero assignment nodes, zero eligible rows,
no successor-moment evaluation. The greatest outward ceiling is
63749632/111389, below 573.

Durable evidence: [rows](results/rows.jsonl), [summary](results/summary.json),
[process status](results/process_status.json), and independent
[verification receipt](results/verification.json). Raw log remains local only
at the registered ignored path; all mathematical certificates and checker code
needed on a clean clone are tracked here.

Existing assistant OTTR9 independently accepted the proof, exact domain coverage
and product maximization, read-only. D>0 versus D>1 does not omit a RUNE row:
D=1 is impossible modulo 8 in this panel. OTTR9 requested additional checks
of stored n, required rank, rejection keys, pair count and maximum ceiling;
these were added to the checker. No executed probe bytes or saved certificates
changed. Three checker line wraps were also repaired. The strengthened checker
passes on both the original and the copied evidence; explicit-file Ruff passes
on the three Python files. No research rerun or broad test suite was used.

Saved-data validation command (from repository root):

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-10-files/code/verify_preflight.py docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-10-files/results
```

Final preserved SHA256 identities (supersede only the checker's preregistered
bytes; original launch identities above remain historical):
- `code/launch.sh`: `47c0259738bd097aec5057b149ab5190d5f4caa1eea9dc2873697462517f0f10`
- `code/row_preflight.py`: `7522b52e473545bf71f8d57be9fc2e28967879c0933b1c2b731ea6830d5d1b27`
- `code/run_guard.py`: `fa5cf9369b973cbaf88a1afbdfe6de38eaed925d5f4c3b69938b909dbb06c48d`
- `code/verify_preflight.py`: `d461d52c28aabfefcfdb68ed14393cf6b96588ebc55d1f7487e3c8d6571f8948`
- `results/process_status.json`: `2d1c78c98732ae1f83a5dda37c86203cd3cd7c05b7816ed2405af3e8e904dea7`
- `results/rows.jsonl`: `c16574187ad54f55ffec241706c8f37b946efba27ddd0f3ad5c07cdf95f3c752`
- `results/summary.json`: `14e3e35d2aa7cb2724c84fc3e6f9c05f4b1ef57089bb3d810d2d2284c7826539`
- `results/verification.json`: `f52479e2519b2a89d5b2c6bbf206ccfb2d0ea85d97a5c35cf0ef91360499b230`
