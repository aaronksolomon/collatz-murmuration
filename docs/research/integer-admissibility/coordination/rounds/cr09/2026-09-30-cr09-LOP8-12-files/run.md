# LOP8/12 scalar row-admission run record

Status: preregistered, not executed.
Authority: user resumed local computation within CR09; owned bounded support
to S1/S2. Source baseline cbb9a26f plus this owned code/input delta.

- Input: exact n,u and catalog metadata for all rows of the existing
  `data/convergents_log2_3.csv` with 10^10<=u<=10^18 (74 rows). Frozen
  `inputs.json` records the catalog hash and integer inputs. Existing floating
  epsilon, sign and coverage flags are ignored.
- Predicate: first rejection among integral/coprime strip, positive demand,
  adopted CB-R11 period floors, AOP-R4 closest row, distinct-odd product cap,
  three-free product cap, and applicable AOP-R15.12. Each independent capacity
  comparison is retained. Overlap of intervals is inconclusive, never a pass.
- Arithmetic: exact rational atanh log bounds (128 terms for log2/log3;
  16 for the near-one AOP-R15 ratios), rational progression moment bounds,
  outward dyadic serialization at 192 bits. No rounding drives classification.
- Controls: inherited-excluded and negative-demand catalog rows; four fixed
  exact finite product fixtures in saved-data validation; independent MPFR
  directed 512-bit checker reconstructing all reported comparisons.
- Limits: one research worker plus timeout supervisor, 74 rows, no u-sized
  loops, external 60-second ceiling, no retries/automatic expansion. Python
  3.12 standard library plus unchanged `collatz.cycle_bounds`; gmpy2 only for
  the independent saved-data checker. No network/model call, no E1/E2.
- Preservation: flushed JSONL per row; terminal summary, compact shortlist,
  process status and log under `working_data/LOP8/cr09-row-admission-20260930/`.
  Small certificates, input and independent validation receipt will be copied
  to this owned `results/` directory for clean-clone reproducibility.
- Launch: detached screen `cr09_lop8_row_admission`, through `code/launch.sh`;
  stdout/stderr go to the raw `run.log`. Exact command and hashes are appended
  before launch. `process_status.json` distinguishes complete/capped/failed.
- Routing: earlier rejection stays a control; below-capacity demand only
  keeps the scalar gate open; ambiguous intervals remain unresolved; no claim
  of a feasible J2 assignment follows. Nonrejected rows are inputs for RUNE's
  skeleton work, not a new global cycle bound or automatic search expansion.

## Exact launch registration

Interpreter: `.venv/bin/python`, Python 3.12.4. Independent checker: gmpy2 2.3.0 / MPFR 4.2.2.
Reviewed source baseline: cbb9a26f plus the owned files below.

- `code/launch.sh` SHA256 `5f977ea888f4384cfff9c8b8c57d8b4ad2d551b25e46819f6bcc3a11f56e4894`
- `code/row_admission.py` SHA256 `ab3cc807031a8802afdc8d4eb19bca0401ad1bd60123db85eee64cd01fdaecda`
- `code/run_guard.py` SHA256 `d0bc0b2fd11ec76ee37c6f4856022134909c16c42fbba0316c9675cd6b17011e`
- `code/verify_admission.py` SHA256 `a0c5924e31031d2ff6407d8c9ed0bdda30348482de34680e27028f4bce895c4a`
- `docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/inputs.json` SHA256 `6fce81b059ce80f7f371c47f67d65273e78d2dde4d7cb8e443ee19c9c544e909`
- `collatz/cycle_bounds.py` SHA256 `b9c495879170eac3ca109fc4c8d73978d1e584bc3203b8304f865a79f56cf2a3`

```bash
screen -dmS cr09_lop8_row_admission /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/code/launch.sh
```

Status: `working_data/LOP8/cr09-row-admission-20260930/process_status.json`;
progress: same directory `rows.jsonl` and `run.log`. The worker creates its
row file exclusively; a repeated launch cannot silently overwrite it.
Explicit-file Ruff passes on all three Python sources. OTTR independently
accepted the mathematics; bounded code audit continues in parallel.

## Prelaunch code review amendments

OTTR independently accepted the arithmetic/coverage implementation. Before
execution, the supervisor was corrected to distinguish nonzero worker exit
as failed, and both classifiers were aligned to the same saved outward
intervals after the checker's independent enclosure validation. Shortlist
z/scope checks were added. These were code-quality corrections, not a domain
change. No research run has occurred yet.

Wording correction to the preregistration: only certified outward intervals
drive classification; rounding may conservatively leave an unresolved result.
Final code hashes superseding the initial preregistered bytes are:
- `row_admission.py` SHA256 `d637834dbe6a8a8232779d30de0992c741b3f93a90ee174804795f0e3cc1d546`
- `run_guard.py` SHA256 `867ed6a4198ad58bce7707afc67cb50da16021eeef3c14fdedb52a5bf92dc549`
- `verify_admission.py` SHA256 `8c02070593a342f940bf741db57573230019556582fc7fb0485569c27891e78f`

Explicit-file Ruff passes after these changes.
