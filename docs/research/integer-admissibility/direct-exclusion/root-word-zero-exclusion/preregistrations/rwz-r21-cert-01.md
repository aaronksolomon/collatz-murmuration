# RWZ R21 Exact Certificate 01 Preregistration

Date: 2026-08-19

Status: implementation prepared; focused launch-gate verification passed;
canonical detached run not launched

## Purpose

This round decides the two multiplier targets not settled by the audited
$Q=20$, boundary-$Q=24$, and `RWZ-R14` chain in the fixed top-contact cell

```math
(\operatorname{edge}_2(F),\operatorname{edge}_3(F),
t_1,p_{t_1},a_1)=(5,21,5,0,2).
```

The residual depth is $Q=24$, and the only registered multiplier targets are

```math
\mu\in\{1,3\}.
```

The late branch and every contributing early second-cap schedule are tested.
Both targets are checked against every schedule even if a witness is found
early. No verified-basin, state-size, or $x_{\min}<2^{75}$ bound is imported.

## Pinned Provenance And Exact Scope

The implementation must first regenerate all $18{,}206$ exact top-contact
tuples and validate the two base ledgers:

- `RWZ-k2-env-01-top-tuples.csv`, SHA-256
  `d04dad6a949271a4ce8b2b9459fdb8f0d8602d9cc32e2191f1bc149a6a78dcf9`;
- `RWZ-k2-env-01-edges.csv`, SHA-256
  `9075e6014b707846e8b4391eeba3549c4e9192ed850ad899710e35f6fc162672`.

It then validates the following stopped-$Q=20$ artifacts:

- `RWZ-k2-prefix-01-depths.csv`, SHA-256
  `c0778b7930f504fb09ea0ce337e359444c18f8e178772e42bea42060f82366be`;
- `RWZ-k2-prefix-01-tuples.csv`, SHA-256
  `f783873f21fab2ca589cdec791e723740825457941527d1e5c32676ef0d682ff`;
- `RWZ-k2-prefix-01-checkpoint.json`, SHA-256
  `3c556c06073b5e3819a7486703e2a5869e1312de80df435e8df083cb96455256`.

The exact reused implementations are pinned as well:

- `probe_rwz_r22_cert.py`, SHA-256
  `2a259920b858a4054b2d1f55b885ad63fbf3ea45d7dab5dac19f002dd0e4d396`;
- `probe_rwz_k2_prefix.py`, SHA-256
  `dada39055b85ce0203cb5a2570e47c1b9407f0a7675bcc16929f1b178c37c1b2`;
- `probe_rwz_k2_boundary.py`, SHA-256
  `cecfe85da86503fd365e91ffb7de436238010993d501d252836b575a013c6dbc`.

Any dependency drift requires a new audit rather than silent reuse.

The exact reconstruction controls are

```math
N_{Q=20}=17{,}530,\qquad
\max\operatorname{edge}_3=21,\qquad
\text{the }r=21\text{ boundary tuples}
=\{(5,21,5,0,2),(7,21,7,0,4)\},
```

where each tuple is ordered as
$(\operatorname{edge}_2,\operatorname{edge}_3,t_1,p_{t_1},a_1)$.

The old boundary-$Q=24$ artifacts are also pinned:

- `RWZ-k2-bdry-01-tuples.csv`, SHA-256
  `257f33aad9ddc07377e9dfd9eb50665d90ddf0b1ac8e4fd56463252ea36ac151`;
- `RWZ-k2-bdry-01-slices.csv`, SHA-256
  `1ca09146b2565e7b35604b8369ece2ab139dfb36af823986cd94749ffc03ec36`;
- `RWZ-k2-bdry-01-checkpoint.json`, SHA-256
  `4484a4a771170ca81500009728ded2be5e2873b276dfe4a3b05139979d31a575`;
- `RWZ-k2-bdry-01-witnesses.jsonl`, SHA-256
  `973ef331474f7788a800c668f33ae622ab1795e79a986ac9e414015a627122b9`.

That run exhausted all $153$ schedules of $(7,21,7,0,4)$, but the fixed cell
stopped at its first compatible multiplier witness,

```math
\mu=5,\qquad (t_2,a_2)=(16,7),\qquad
\text{schedule ordinal }43.
```

Its aggregate $196=43+153$ schedule count therefore did not decide
$\mu=1$ or $\mu=3$ over fixed-cell schedule ordinals $44,\ldots,173$. This
successor tests that precise missing domain rather than repeating the old
maximum-boundary question.

The fixed cell has exact multiplier range $\mu\in\{1,3,5\}$. The
cross-multiplied `RWZ-R14` margin for $\mu=5$ must be recomputed as

```math
88{,}404{,}185{,}268{,}882>0.
```

Thus `RWZ-R14` disposes of $\mu=5$, leaving exactly the two registered targets
$\{1,3\}$.

## Exact Schedule Domain

For the fixed cell, schedules comprise one late branch and every

```math
5<t_2<29,\qquad
2<a_2\le
\left\lfloor\frac{zt_2-1}{u}\right\rfloor.
```

Exact enumeration must give

```math
N_{\mathrm{sched}}
=1+\sum_{t_2=6}^{28}
\left(
\left\lfloor\frac{zt_2-1}{u}\right\rfloor-2
\right)
=173,
```

namely one late and $172$ early schedules. A canonical run must refuse any
other cardinality. The late grouping is independently checked at the boundary
$t_2=29$: its first possible term has valuation
$29+p_{29}-5\ge24$, its retained cap and path ceilings agree with the late
branch through phase $28$, and every retained terminal prefix extends to an
actual later generator.

For one schedule, a monotone path starts at $p_5=0$ and obeys the ambient
ceiling and, after an early switch, bottom occupation $p_t<a_2$. Its local
normalized term is

```math
\tau_{24}(t,p;c)
=\mathbf 1_{p<c}
2^{t+p-5}(2^{c-p}-1)3^{-(t-5)}
\pmod{2^{24}},
```

with $c=a_1=2$ before the switch and $c=a_2$ after it. The two exact targets
are

```math
\operatorname{tar}_{\mu,24}
:=-\mu3^{21+5+1}\pmod{2^{24}},\qquad
\mu\in\{1,3\}.
```

## Independent Engines And Witness Checks

Every one of the $173$ schedules is evaluated by both corrected exact
engines from the R22 certificate:

1. forward bitset reachability retaining overlap, seam, genuine-gap, and late
   tags;
2. independently directed backward suffix reachability.

Their complete residue bitsets must agree schedule by schedule. A mismatch is
a failed run, not a mathematical outcome. A direct small-depth path
enumeration and the earlier prefix implementation provide a third launch
control.

For each target that occurs in any schedule, the first occurrence is
reconstructed as an explicit path. The path must then agree in four
coordinates:

1. the corrected forward/back-engine normalization;
2. the independent prefix-tool normalization and multiplier reconstruction;
3. the direct modulo-$2^{24}$ determinant coordinate;
4. the unnormalized collision modulo $2^{27}$.

Subsequent matching schedules remain recorded, and computation continues
through schedule $173$ for both targets.

## Outcomes

The mutually exclusive outcomes are:

1. **both targets eliminated:** neither registered target belongs to the
   union over all $173$ schedules;
2. **one or both targets retained:** every retained target has an explicit
   cross-checked witness, while all $173$ schedules were still processed;
3. **stopped or failed:** only completed schedule rows are usable and neither
   target receives a final decision.

A retained target is a two-cap prefix-relaxation witness, not a legal ideal,
full-$D$ zero, neutral filter, or cycle. An empty target matrix is a finite
certificate for only the named fixed-cell obligation until independently
audited and combined with its analytic provenance.

## Durability And Outputs

Output prefix:
`working_data/root-word-zero-exclusion/RWZ-r21-cert-01`.

Required artifacts are:

- `*-controls.json` — pinned hashes, reconstructed $Q=20$ boundary, old-Q24
  scope, `RWZ-R14` margin, and schedule cardinality;
- `*-schedules.csv` — all $173$ schedules, dual equality, residue counts, and
  both target checks;
- `*-targets.csv` — the two decisions and match counts after all schedules;
- `*-union.csv` — union cardinality, hash, geometry counts, and terminal
  status;
- `*-witnesses.jsonl` — first reconstructed witness for each retained target;
- `*-events.jsonl` — start, heartbeat, schedule, witness, signal, and terminal
  events;
- `*-checkpoint.json` — current stage, exact counters, provenance, command,
  and status;
- `*-summary.md` — continuously refreshed operational manifest;
- `*.log` — combined detached standard output and error.

Schedule rows are flushed and synchronized before the next schedule begins.
The checkpoint and manifest are refreshed during inner layers and after every
completed schedule. `SIGHUP`, `SIGINT`, and `SIGTERM` are deferred to a
durable inner-layer or completed-schedule boundary. Existing final and
temporary outputs are refused. The launch gate includes an actual deferred
`SIGTERM` test that requires a stopped checkpoint and durable
`signal-boundary` event.

## Detached Launch

- session: `rwz_r21_cert_01`;
- runner: `tools/run_rwz_r21_cert.zsh`;
- implementation: `tools/probe_rwz_r21_cert.py`;
- focused tests: `tests/test_probe_rwz_r21_cert.py`;
- planned command:
  `screen -T xterm -dmS rwz_r21_cert_01 /bin/zsh tools/run_rwz_r21_cert.zsh`.

The wrapper requires an exactly two-digit run label and uses shell noclobber
for its log. Launch-gate verification passed with seven focused tests, the
targeted Ruff check and format check, math-notation check, and shell syntax
check. The full repository suite was not run. This preregistration does not
launch the canonical detached run.

## Execution Record

Canonical run `RWZ-r21-cert-01` was launched detached as

`screen -dmS rwz_r21_cert_01 /bin/zsh USER_HOME/Desktop/Projects/collatz/tools/run_rwz_r21_cert.zsh 01`.

It completed all $173$ schedules, $173$ forward/backward checks, and both
registered targets with no retained target or witness. Independent audit
recomputed the complete reachable union, its cardinality
$569{,}219$, its SHA-256
`fb2c04d9ebb67c18af79fa79f69f7ef490707e600789345d37c6cc71776bd75d`,
and the pinned $Q=20$/old-$Q=24$/`RWZ-R14` splice. The factual return is
[`RWZ-r21-cert-01.md`](../compute-returns/RWZ-r21-cert-01.md), and the
operational record is
[`RWZ-r21-cert-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-r21-cert-summary.md).
