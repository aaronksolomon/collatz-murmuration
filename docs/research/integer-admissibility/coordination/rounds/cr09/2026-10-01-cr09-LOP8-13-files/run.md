# LOP8/13 fixed-root phase preflight — operational record

## Preregistration

Authority: maintainer's 2026-10-01 request to begin fixed-root phase computation
after preparing the existing agents' next directions. Connected bounded local
check; no main E1/E2, paid call or automatic expansion.
Source baseline: `8589e6d7`. Mathematical design and inclusion reviewed by
OTTR9; primary imports are AOP-R13.7/.8, canonical CBR-Z.1/.2, the reviewed
P3 rooting repair and P3's gap/run-length bounds. The scalar row certificate
and $m_{\rm mech}>10^{22}$ bound are reused, not recomputed.

### Fixed domain and predicate

- Row: `(n,u,z)=(217976794617,137528045312,80448749305)`.
- Basin floor `A=2^71`. Exactly 64 distinct roots
  `A+3+12j` and `A+11+12j`, `j=0..31`, in increasing order. They are
  positive odd, three-free, above A and below `10^22<m_mech`.
- Adjacent excursion types `(a,h_minus,k,h_plus)`, with odd-run lengths
  `1<=a,k<=85` and terminal even gaps `1<=h_minus,h_plus<=3`, in P3's
  alphabet. Canonical root legality also requires `k>=2`.
- Root-local cylinder predicate: AOP-R13.7/.8 at that fixed root. Decode
  the unique outgoing type with `k=v2(r+1)` and
  `h_plus=v2(3^k*((r+1)//2^k)-1)`, then test each incoming pair via
  `3^a | 2^h_minus*r+1`. Use exact integers only.
- Canonical endpoint predicates:
  `h_plus<=floor(k*z/u)` and `h_minus>=ceil(a*z/u)`.
  These are precisely nonnegative heights at the ends of the two local
  zero-gap runs; intermediate heights are nonnegative as well.
- A root is rejected for P3 if no adjacent type survives these necessary
  conditions. A surviving type is only a local compatibility certificate.
  No claim about its multiplicity or realization in the full scaffold.
- Fixed gate order: outgoing length, outgoing gap, outgoing canonical
  endpoint; then incoming canonical endpoint and ternary cylinder.
  Roots failing an outgoing gate require no incoming enumeration.
  Within each surviving root, enumerate all 255 incoming pairs, preserving
  first-failure counts and every surviving type with its full CRT class.

### Scope and interpretation

This is a static phase screen already contained in the retained S1 local
conditions. It assigns no neighboring states and imposes no finite or
completed physical recurrence. Root values are never pooled. It omits full
word realization, exact phase multiplicities, shared physical inventory,
Hall, remaining global CBR conditions, exact J2 and successor closure.

- Rejected root: exclude only that fixed root in the declared P3 family.
- Surviving root: supply exact local types to RUNE/CIR for realization or
  a stronger same-root preflight; not a feasible full fiber.
- No survivors: no row-wide extrapolation or automatic root-range expansion.
- Cap/failure: preserve partial rows and status; no inferred completion.

### Limits, output and independent control

At most 64 roots and 16,320 incoming-pair tests; one worker, external
10-second cap, no network or extra dependencies. Stream/flush one JSONL
record per root with terminal counters, first failure and exact surviving
types. No random seeds or state search. An independent saved-data checker
enumerates outgoing types with the direct AOP-R13.8 modular formula rather
than the worker's valuation decoder, checks incoming inverse congruences,
all CRT certificates, endpoint heights, coverage and summary counters.
These independent equivalent predicates are the control; historical cycle
checks and completed LOP8/12 runs are not repeated.

Raw path: `working_data/LOP8/cr09-root-phase-20261001/`, containing
`roots.jsonl`, `summary.json`, `process_status.json`, `run.log`.
Detached screen: `cr09_lop8_root_phase`. Launch requires a fresh directory
before any redirection, preserving any earlier run. Supervisor records
nonzero/timeout outcomes. Compact evidence will be copied to `results/`.
Interpreter: `.venv/bin/python`, Python 3.12.4, standard library only.
Exact hashes and launch command will be appended after code review and before
execution; outcomes and durable links follow in this same record.

## Prelaunch review and source identity

OTTR9 independently accepts the final mathematical scope and exact endpoint
conditions, including canonical-root local-minimum status and the disjoint
adjacent runs. IBEX independently accepts code coverage, first-failure logic,
modular verifier, CRT evidence and process preservation. Explicit-file Ruff
passes. The checker was factored into small helpers without changing predicates.

Frozen file identities:
- `code/root_phase.py` SHA256 `8ffc6f7b490c58e298116be70182f99847887c9f6582a4babd280b82b3eb8f8e`
- `code/verify_root_phase.py` SHA256 `de04e7eb91b7e460ce4747e417f1f93af907b32b687b562045fd55b7562c02a2`
- `code/run_guard.py` SHA256 `3c5f67c7503efbe133416e68db0b2ed908db5978ec7a71e400a9d115023d03eb`
- `code/launch.sh` SHA256 `e9e81ccfd7f97a40713c2ef8bbc8e7d3419bb0889408753b787c9e646144b5e0`

Exact launch:

```bash
screen -dmS cr09_lop8_root_phase /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-13-files/code/launch.sh
```

Status check: read `process_status.json`, `summary.json` and `run.log` in the
registered raw directory. A complete summary does not override a nonzero
process status. No background continuation after terminal completion.

## Completion and review

Launched from committed source `84d3b549` with the frozen identities above;
completed exit 0 within the ten-second ceiling. Counts: 64 roots, 30 rejected
(10 outgoing-gap, 20 outgoing canonical-height), 34 local survivors,
65 surviving adjacent types, 8670 incoming pairs checked. Zero neighboring
states assigned and zero full root fibers tested.

The independent checker passes on raw and copied evidence, including 16128
direct outgoing modular cylinders and every saved CRT/height certificate.
This validates coverage and the registered local predicate only. No research
run was repeated. OTTR9's mathematical and IBEX's code reviews are reused.

Durable: [root/type certificates](results/roots.jsonl),
[summary](results/summary.json), [process status](results/process_status.json),
[independent validation](results/verification.json). The streamed log is
local-only at the registered ignored path. Reproduce the saved-data check:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-13-files/code/verify_root_phase.py docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-13-files/results
```

Preserved output identities:
- `roots.jsonl` SHA256 `0a8bda5921f5c74b1b16b312a94a6940f6c7a52dabc927878a1dae664a1d9ab4`
- `summary.json` SHA256 `9dd46e0d7362397aa500fbce01fe8e8ba83afd279f7ce94dcdf66faa44cc035d`
- `process_status.json` SHA256 `2d1c78c98732ae1f83a5dda37c86203cd3cd7c05b7816ed2405af3e8e904dea7`
- `verification.json` SHA256 `ad0332c1bdbe5d9db81a8165549b934907f5329ce3728f3691b490afdd86b18a`
