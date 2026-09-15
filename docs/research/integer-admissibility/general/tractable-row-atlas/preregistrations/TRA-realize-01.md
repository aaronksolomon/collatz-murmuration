# TRA Realize 01 — Canonical Carrier Availability

Date: 2026-09-07

Status: user-authorized S2 follow-up, preregistered before physical-realization
evaluation. TRA-horizon-01 supplies 147 first-critical candidates on eight
rows; its other seven rows supply none in the tested pools. Larger truncated
pools remain truncated. No new candidates or rows are added here.

Source `working_data/tractable-row-atlas/TRA-horizon-01-candidates.jsonl`,
SHA-256 `c9e547c4c9daa248f3d9d3195a1222819b401c95cf913867f3edb088d72de096`.
Select every record with status `critical`, ordered by decreasing row length,
then increasing candidate integer. This is an availability check, not a
prospective scaling prediction.

## Predicate And Exact Prior

The canonical prior must be enforced. For a binary prefix of length $j$ and
weight $b_j$, the necessary prefix condition is $n b_j-u j\ge0$ at every
position. For a full word this is exactly the unique maximum-walk rooted
language of CRF-R6/R6a: the position of its $t$th one is
$t+P(t)\le t+\lfloor t(n-u)/u\rfloor=\lfloor tn/u\rfloor$.
Thus the prefix check can reject impossible canonical observations before
generation; it is not a minimum-integer root test.

For a compatible prefix, form its putative critical observation with
$r_3=[x]_{3^{u-A}}$. Replay its necessary state progression and enter the
generator only if it is exactly the singleton $\{x\}$. Preserve multi-state
branches without choosing an integer. Generate all positive fixed-count
prehistories ending at $x$, then retain precisely those for which the full
word is canonical. The initial entrance congruence is modulus one.

On complete families, report word count and number of distinct canonical
numerator residues modulo $D$. On coprime rows canonical words are distinct
necklaces, and the residue count equals the number of canonical endpoint
phases by $\rho=\rho_{\mathrm{mech}}-4S_+$ and the unit endpoint coefficient.
Two distinct words with distinct residues certify properness. Do not call
their actual residue values endpoint coordinates.

Record window-filtered hidden prehistories and exit-envelope comparisons
separately. This does not decide all-row coverage. No physical word after
complete enumeration certifies an impossible observation; a cap does not.

## Budget, Streams And Routes

Per candidate: stop before a reverse frontier exceeds 4000 states or
cumulative accepted reverse states exceed 20,000. Preserve that full frontier
and word prefixes before reporting the cap. Continue remaining cases.
Global: 120 seconds, 64 MiB data, 3 GiB RSS. Every case, completed word and
reverse depth streams durably; heartbeat at least every 1.5 seconds.

Tool `tools/probe_tra_realize.py`, wrapper `tools/run_tra_realize.zsh`, session
`tra-realize-01`. Launch `screen -dmS tra-realize-01 /bin/zsh
tools/run_tra_realize.zsh`. Output prefix
`working_data/tractable-row-atlas/TRA-realize-01`: `-cases.csv`,
`-words.jsonl`, `-events.jsonl`, `-checkpoint.json`, `.log`.
Pin source, implementation and preregistration in the event stream. Shared
manifest: TRA-c01-01-summary.md; monitor its log and `screen -ls`.

- Proper hard carrier: preserve complete carrier/entrances; S2/P3 frame is
  available, but a separate row/threshold forecast must precede scaling tests.
- Proper carrier with empty windows or envelope rejection: preserve exact
  certificate, T1 transport question rather than more inverse enumeration.
- Noncanonical prefix / complete empty generator / nonproper realization:
  retain these distinct availability outcomes; T1 missing proper-cover premise.
- Per-case cap: preserve frontier, no absence/cardinality claim; T1 exact
  recurrence compression question.
- Replay mismatch or closure match: preserve first witness and stop for S0
  repair or independent cycle audit.

Controls: canonical predicate versus one-position/gap definition and unique
canonical rotation on small coprime words; existing inverse/control tests.

## Preflight Correction Before Physical Evaluation

The first launch stopped at the panel-size assertion, before any canonical
or inverse predicate. The eight row counts sum to **127**, not 147; the
selection rule and source hash are unchanged. Preserve `TRA-realize-01`
as the failed count gate. Rerun under output/session prefix `TRA-realize-02`
using the same wrapper (log now `TRA-realize-02.log`), all 127 selected
records and unchanged limits. No physical outcome informed this correction.
