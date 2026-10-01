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

## Completed scalar panel

Launched at main aa68156d with the final code hashes above. Worker completed
exit0 within its60-second ceiling. All74 registered rows were processed:
24 reject for negative demand, one positive row rejects at CB-R11's odd-period
floor, and49 are not rejected by the named scalar gates. No ambiguous interval,
state enumeration or successor-moment selection occurred. Among rows passing
CB-R11, none was additionally removed by the three product/envelope checks.

The independent MPFR512 checker passes all74 certificates, metadata/duplicate
coverage, summaries, shortlist and four finite-product fixtures. It passes on
the copied evidence as well. No research rerun was performed. The readable
shortlist columns are estimates only; dyadic interval endpoints in rows.jsonl
are the certificates.

Durable output: [rows](results/rows.jsonl), [summary](results/summary.json),
[shortlist](results/shortlist.csv), [status](results/process_status.json), and
[validation](results/verification.json). Raw stream/log remains local at the
registered ignored path. All scientific evidence needed to check the panel is
preserved here, along with inputs and code. Saved-data check from repo root:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/code/verify_admission.py docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/results
```

Output SHA256 identities:
- `process_status.json`: `2d1c78c98732ae1f83a5dda37c86203cd3cd7c05b7816ed2405af3e8e904dea7`
- `rows.jsonl`: `ff672aa9ff51b53cfde33e0f73743ad193bb20597d23b2290a0f8726d4299175`
- `shortlist.csv`: `eb5322ee074f7041fc1eed8f6ef680d416f825827caa1edb0ad1c351deaa77db`
- `summary.json`: `aa6462d3492e98447440cd5f700b3acead6fc2174659aa8786ca801d01254b38`
- `verification.json`: `323153f1a83158b3cb148b2466ac6392aa7268208f642cdb67d3fe03a6c41156`

## Branch B preregistration — binary repeated-block/defect exclusion

Status: preregistered, not executed. Same user-authorized local target;
this branch uses the completed scalar panel rather than resampling it.

- Domain: first scalar-nonrejected row (217976794617,137528045312,
  80448749305); all 12 catalog convergent block-count pairs (ell,s) with
  ell<=10^6 and 0<s<ell. The frozen splice-inputs.json records exact inputs.
- Family per pair: every binary block B of length ell with s ones, repeated
  M times, followed by every binary defect C with c=u-M ell>0 and t=z-M s
  ones. No block order is sampled. Require M>=2 and 0<=t<=c.
- Predicate: a uniform height upper bound and factor-count upper bound
  contradict CBR-R29 throughout a certified integer interval of M. Preserve
  that entire interval, its endpoint certificates, and any untested interval.
- Arithmetic: exact integers/Fractions, reuse positive E lower endpoint from
  the independently validated scalar row. Compute R=(u/3)(1+1/E_low), smallest
  b with 2^b>=R, H=2(c+ell), K=H+b. Reject if ell+c+K-1<u (which also gives
  K<u). Equivalent strict inequality: 3M ell>2u+3ell+b-1.
- Coverage: Mmax=min(floor(u/ell),floor(z/s),floor((u-z)/(ell-s))) with c>0;
  Mmin=max(2,floor((2u+3ell+b-1)/(3ell))+1). If Mmin<=Mmax, preserve the
  exact excluded interval; no claim for M<Mmin or nonbinary defects.
- Limits: 12 certificate rows, external 10-second timeout, one worker plus
  supervisor. No word/state enumeration, huge exponentiation, J2 solving or
  paid calls. Detached screen cr09_lop8_splice, raw path
  working_data/LOP8/cr09-splice-preflight-20260930/; stream flushed per pair.
- Review/control: OTTR independently accepted the uniform height, canonical
  rotation, factor-count and R29 transfer. Independent saved-certificate
  checker plus fixed small binary-word fixtures validate endpoint arithmetic.
- Routing: rejection is an application of existing R29 to this represented
  subclass on a scalar-admitted row; not a global exclusion, not arbitrary
  static J2 emptiness, and not a claim that compression generally is impossible.

### Branch B exact launch registration

Interpreter: `.venv/bin/python`, Python3.12.4; standard library only.
- `code/splice_preflight.py` SHA256 `76c0763cee8b771cf9a9c2a857a182a9d1f4e176cef9c546f8ec076509b3f7c3`
- `code/splice_guard.py` SHA256 `df3435e0147438c3b7739fb97a58b16abbdd684d4819c9fb4e484aea335e0c76`
- `code/verify_splice.py` SHA256 `0e1c77c3a164623945d6d45da0a0687a4997b292f00bad34cce79b180be8db1e`
- `code/launch_splice.sh` SHA256 `b5478ef27ad34750aa9a4eed2f8c72406f6af7afebe82d65e04084d735e78c3a`
- `splice-inputs.json` SHA256 `95af47bcc12514b70f9061db7f9f9b81f67cafb62d91e8e031bd193bafab55bf`

```bash
screen -dmS cr09_lop8_splice /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/code/launch_splice.sh
```

Status/log: `working_data/LOP8/cr09-splice-preflight-20260930/` contains
process_status.json, rows.jsonl and run.log. Mmax uses (u-1)//ell to enforce
the registered c>0 condition exactly. No materialized huge power occurs:
only 2^b is formed, with b the bit length of the small rational envelope.
Explicit-file Ruff passes. Independent code review is in progress; OTTR's
mathematical transfer review is complete.

### Branch B completion and review

Launched from committed source 7162852e with the registered hashes. Completed
exit 0 within the ten-second ceiling. All 12 block-count families have a
nonempty certified rejecting interval of repetition counts; b=76. Zero target
words or states were enumerated. The independent verifier accepts all 12
certificates and 13 coprime small binary-word fixtures, and passes on the
copied evidence. No research rerun occurred.

IBEX independently reviewed both branch source files and accepted interval
endpoints, complete binary-order coverage, monotonicity across every repetition
count between endpoints, provenance and verifier checks. Its optional Mmax
wording clarification is already explicit in the exact-launch entry above.
OTTR's mathematical review is recorded in the owned work. These are separate
code and mathematical reviews, not an author reread.

Durable evidence: [certificates](splice-results/rows.jsonl),
[summary](splice-results/summary.json), [status](splice-results/process_status.json)
and [verification](splice-results/verification.json). Raw log is local only
at the registered ignored path. Check from repository root:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/code/verify_splice.py docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/splice-results
```

Output SHA256 identities:
- `process_status.json`: `2d1c78c98732ae1f83a5dda37c86203cd3cd7c05b7816ed2405af3e8e904dea7`
- `rows.jsonl`: `12cf3ac49d01dd08fe9a22f75678f21ef61b4084fefc1714caa816903d2d8571`
- `summary.json`: `4b03c8d0176332adc336cbee965014c9edc8daba4eaee569ad9ddb1a5bcb0971`
- `verification.json`: `8a579bf3be2fb176e8a8eb0ea15a602af8f39b86118897ab642b9e042f68a15f`

### Branch C preregistration — R20 reach above the basin floor

Authority: continuing the maintainer-authorized local computation in CR09.
Source cutoff `aa086585`; CBR-R20.1–6 and RUNE9/03 S1-P3.8/.12.
This is a new bounded exact certificate calculation, not a rerun of A/B.

- Fixed input: `(n,u,z)=(217976794617,137528045312,80448749305)`,
  `A=2^71`, `Lambda>1` reused from the accepted scalar panel. No floats,
  state enumeration, random seeds or word construction.
- General gate: for `k=1..31`, calculate `W(k,0)` exactly, and
  `bmax=floor((u-1)/W)`. For every admissible `h>=0,b>=1`, the right
  endpoint of an R20 forbidden interval is at most `bmax*3^k`.
  `W(k,h)>=W(k,0)` and `2^h Lambda>1` justify this bound.
- Infinite-depth reduction: verify
  `T(32)=binom(floor(32n/u)-1,31)>=u`. The single summand
  `T(k)=binom(floor(kn/u)-1,k-1)` is nondecreasing in `k`, since
  `n/u>1`, and `W(k,h)>=T(k)`. Therefore no `Wb<u` is possible
  for any `k>=32`. If this cutoff certificate fails, record failure
  and stop; do not expand the range silently.
- Dense-support gate (strengthened in prelaunch OTTR9 review): universally
  `d=z-s>=0`, so `kd+2^k b<u` requires `2^k<u<2^38`, hence
  `k<=37`. Every right endpoint is strictly less than `u(3/2)^37`.
  Verify this rational upper bound is below `A`. This conclusion is
  row-wide; no probabilistic-scaffold rank premise is needed.
- Predicate/outcome: if all general upper endpoints and the dense bound
  are below `A`, the respective R20 forbidden bands cannot intersect any
  basin-allowed root. This also makes the corresponding R20 population
  bound automatic and its strict deficit condition inactive there.
  A failed comparison is only inconclusive; preserve it, with no rejection
  or feasibility claim. R20.5 exact incoming cylinders remain active.
- Limits: 31 streamed rows, one cutoff comparison, one dense comparison;
  one worker, external 10-second cap. Independent saved-data checker uses
  factorial binomials, not probe imports; mathematical and code reviews
  precede launch. Historical checks are reused.
- Raw output: `working_data/LOP8/cr09-r20-reach-20260930/`, `rows.jsonl`,
  `summary.json`, `process_status.json`, `run.log`. Detached screen
  `cr09_lop8_r20_reach`; exact command/hashes follow before execution.
  Compact certificates and checker output will be copied to `r20-results/`.

OTTR9 independently accepted the all-depth monotonic reduction, h/b coverage,
strict endpoint logic and population-bound consequence before execution. Its
row-wide dense-support simplification supersedes the narrower P3-specific
`k<=28` proposal before launch; the frozen worker uses `k<=37`.

### Branch C exact launch registration
Interpreter: `.venv/bin/python`, Python 3.12.4; standard library only.
- `code/r20_reach.py` SHA256 `c229ba40b5018f414c1c3b68f4e3a1d9594dcd6d9c9a5458eec46ba90c773fe1`
- `code/r20_guard.py` SHA256 `481c2a3f46c6d677079d37927c568d2bf84cd76b9c3cf1c44955c97d7262c2a8`
- `code/verify_r20.py` SHA256 `88775c5a538f4d1feb886b6c9dd5c33d855d96d69e7155eb34d8561090451c70`
- `code/launch_r20.sh` SHA256 `272e53a6e284d03c5e8de67edae628b52e72df8cedd9c43da9281ee68441285a`

```bash
screen -dmS cr09_lop8_r20_reach /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/code/launch_r20.sh
```

Status check: read the registered raw `process_status.json`, `summary.json`
and `run.log`. The supervisor records nonzero failures and the external cap;
the worker flushes every certificate row. Explicit-file Ruff passes using
`.venv/bin/ruff` (the `uv run` wrapper could not access its external cache).

IBEX independently accepted code coverage and checker arithmetic. Its two
prelaunch corrections are applied: explicit `u<2^38` premise checks and an
exclusive run-directory creation before any log/status redirection. A verifier
pass certifies consistency; the two saved nonfiring flags govern the conclusion.

### Branch C completion and review

Launched from committed source `3c3be118` with the registered hashes;
completed exit 0 within the ten-second ceiling. Preserved 31 certificate
rows. Both `general_nonfiring` and `dense_nonfiring` are true. The exact
general maximum is 3357773378163 at k=22; T(32)=11554258485616>u.
The dense rational upper endpoint is below 2^63 and hence below 2^71.
No target states were enumerated. Independent factorial-based saved-data
validation passes on the raw output and the durable copy; no run repeated.

OTTR9's mathematical review and IBEX's code review are recorded above.
The accepted prelaunch fixes are in the frozen launch source. The result
covers all displayed R20 general/dense bands, not the exact R20.5 incoming
cylinders or other CBR gates; no candidate feasibility or J2 claim follows.

Durable evidence: [certificates](r20-results/rows.jsonl),
[summary](r20-results/summary.json), [status](r20-results/process_status.json),
[validation](r20-results/verification.json). The raw log remains local-only
at the registered ignored path. Reproduce the saved-data check:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/code/verify_r20.py docs/research/integer-admissibility/coordination/rounds/cr09/2026-09-30-cr09-LOP8-12-files/r20-results
```

Output SHA256 identities:
- `rows.jsonl`: `059b489de5cd4674be75dbabaad9c7fcdd0eb2b1b65f745e26edc691cd54f897`
- `summary.json`: `9454dbb5b1b5e042f1e09eb74007f3085c0cf3b5f2e0f12a510dfb3e008178fc`
- `process_status.json`: `2d1c78c98732ae1f83a5dda37c86203cd3cd7c05b7816ed2405af3e8e904dea7`
- `verification.json`: `d0c4ada3c067bc6b0fca58d4e644f4a4d999fa041301c97d555f5ed139a3c0bb`
