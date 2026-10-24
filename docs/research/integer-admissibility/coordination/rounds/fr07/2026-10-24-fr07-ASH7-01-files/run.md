# ASH7/01 bounded numerical-admission run record

Date: 2026-10-24, America/Los_Angeles. Owner: ASH7.
Status at preregistration: **not run**.
Authority: actual maintainer invocation of ASH7 in active FR07 and the standing
bounded-code allowance in local/shared AGENTS; no installation or external job.
Scientific object: ASH7/01 §3, exact B-to-A source residue at selected20.

## Preregistered domain and predicate

- Only selected length ell=20. B word is 21 one-exponents followed by 20
  exponents 2+d_i with d_i>=0 and sum d_i=4; exactly binomial(23,4)=8855 words.
- B odd duration 41, total exponent 65. Following A's exact maximal one-run
  is 33. For each B word with affine numerator rho, compute the unique
  residue gamma=3^(-41)*(2^65*(2^34-1)-rho) modulo 2^100.
- Necessary numerical admission predicate: 0<gamma<2^85+2^45. The modulus
  exceeds this all-root/all-head absolute source cap, so a genuine nonterminal
  B source must equal gamma. Positive candidates are only local relaxations.
- Retain every admitted word/residue and its exact forward verification;
  record minimum residue and full enumeration count even if zero candidates.
- No other ell, row, root enumeration or arbitrary continuation is run.

## Controls and independent checks

The explicit local control g=(1,2), next maximal run 4, has source 27,
intermediate 41 and image 31. It must recover gamma=27 modulo 2^9 and the
actual word/run. Verify the affine identity and full exponent history for
every enumerated residue; preserve diagnostic evidence if a check fails.
One independent same-domain verification may use a different enumeration
or algebraic formulation. It must preserve the identical domain and source
cap and be identified separately from author code.

## Command, limits and preservation

Runtime: Python 3.12.14, standard library only; exact integer arithmetic.
Planned command, from this artifact directory:

```bash
python3 ba20_residues.py --output ba20_output.json --events ba20_events.jsonl
```

The platform exec session is the connected-environment execution equivalent.
The code flushes JSONL checkpoints every 256 words and a completion record,
persists each admitted witness as discovered, and records the minimum-so-far.
The run has 8855 words maximum and a 60-second process budget; no automatic
extension. Code, final output and complete compact event log will be committed
in this matching owned artifact directory. A partial/failed process supplies
only explicitly marked partial evidence. No seed or stochastic sampling.

Source pins: FR03 results d8d37cefd34418db592c8c6b9101618cac0e3e46;
FR04 results 7a71a7c90c2973d10769afacb71fe3ffbb05c642;
PINE6/10 ef8f4ca6e112fbe5b7bca10fab401281495e4f55;
MAPLE7/01 first destination d7d9ce284aa50f19313593a5abb438586aa57af1.
No source or canonical code is changed by the run.

## Outcome branches fixed before execution

1. Zero numerical candidates: publish the exact no-BA-continuation consequence
   at selected20, independently check the certificate and derive its true G
   path/exit consequence. No claim of whole selected20 exclusion.
2. One or more candidates: preserve them all and replace the B repertoire by
   the admitted-candidate upper in the existing same-G inequality. State the
   first missing A-tail/root/incoming/ARR attachment; no claim of attainment.
3. Nonfiring count: preserve the exact remaining freedom and the comparison
   with the 8855-word prior; next theory requires additional attachment rather
   than unannounced larger enumeration.
4. Control/count/verification failure or interruption: retain diagnostic and
   checkpoints; HOLD all numerical theorem claims. Correct only the identical
   declared domain and record the correction before any rerun.

## Outcome (append after execution)

Pending.

### Author execution, 2026-10-24

Completed at source-code commit ac2069aff38329c85de68ab35eeeb8b76666ccf0.
Actual command added the process ceiling: `timeout 60s python3 ba20_residues.py
--output ba20_output.json --events ba20_events.jsonl`, from this directory.
Python 3.12.14; standard library; no environment changes. The platform exec
process completed in under one second, so no resumable session was needed.
All checkpoint events were flushed and preserved.

- Status: complete, 8855/8855 words and native prefixes verified.
- Candidate count below the strict source cap: 0.
- Exact minimum residue: 150482172876701466701594623.
- Source cap: 38685626227703317962686464.
- Gap above cap: 111796546648998148738908159.
- Explicit local control: passed.
- Code SHA256: 17773e43d0f405edf17846bf2a618ff0839c3c1d1ed4a00e813eba1b3bce459a.
- Ordered residue SHA256: bfc60473da74321f89bc9e9f18f2523c44d295534da9a387330a0647a7bd0234.
- Complete evidence: ba20_output.json and ba20_events.jsonl; no raw numerical
  evidence is omitted or only held in transient memory.

The preregistered zero-candidate branch fired. ASH7/01 Entry3 states the
conditional graph consequence; independent same-domain verification is
requested and not yet recorded here. No other length or row was run.

### Independent same-domain verification and exact path consequence

Noncoauthor `/root/independent_review` used the preregistered independent
check allowance, executed `timeout 60s python3 ba20_independent_check.py`
from this directory, and completed all 8855 unique weak compositions in
under one second. Its recursive enumeration and backward inverse-edge
cylinder propagation do not import author functions. Every native prefix,
maximal next run, modulus and explicit control was checked again.

Status: complete; zero admitted residues; exact minimum, tail and target
agree with the author output. Artifacts: ba20_independent_check.py,
ba20_independent_output.json and ba20_independent_events.jsonl.
Checker SHA256: b154b4bef7f2ad46eab6fbc17c75b5402cbcc650daa67bbed4298518f07d1470.
The checked author-output SHA256 is
3134ce070a0c6e91b079b172c87328cda5e0e76aa4768f47753282f11f4cf1b6.

The reviewer also independently evaluated the seven-term rational expression
for the derived no-BA path-weight coefficient; path_weight_check.json
preserves the exact fractions. This is algebraic verification of the
preregistered zero-candidate branch's path consequence, with no additional
word/length/root enumeration. It gives kappa<8 and W_*/kappa>1923.
Research acceptance, canonical adoption and formal verification are distinct.

### Saved-count recombination with independently checked PINE7 data

No word/root/row/CF search was added. After PINE7 published its independent
main-CF receipt, ASH7 extracted exactly the ten selected20 height rows of
the reviewed greedy_upper counts (source row blob
e956247f52da9173b2274ee3d3bdd03eb3f10fd0; independent report blob
d0f88a81febabb26bb69062679b0d5c092eaf0a4).
ba20_peer_counts.json preserves that small input and its source pins.

Command: `python3 joined_bounds.py`, in this directory. This evaluates ten
saved records with Fraction arithmetic and writes joined_bounds.json.
The independently reproduced no-BA theorem sets the actual BA count to zero.
The maximum normalized AA+AB count is1462; the actual cell multiplicity
charge is125545291/256. Exact consequence: heavy-group original exit weight
>6921 and whole-trim own-class original exit weight>4039983. This is a new
same-witness combination, with separate independent semantic/arithmetic
review requested before acceptance. The optional unreviewed global/minimum
fields of the PINE producer are not used.

### Independent saved-count and exact-destination receipt

Noncoauthor `/root/independent_review` executed this command exactly once
from `/workspace/scratch/a8b230c23744`, using Bash and the existing
`python3` interpreter:

```bash
python3 ash7/2026-10-24-fr07-ASH7-01-files/joined_independent_check.py /tmp/ash7-joined-review/pine_rows.jsonl /tmp/ash7-joined-review/pine_independent_report.json
```

The two inputs were exact saved copies of PINE's producer rows at Git blob
e956247f52da9173b2274ee3d3bdd03eb3f10fd0 and its independent report at
d0f88a81febabb26bb69062679b0d5c092eaf0a4. The checker verifies those
full-file hashes before comparing all thirty selected20 main count fields.
It uses a common integer denominator for the ten height sums and does not
import or execute the author recombination script. No CF/word/trajectory
search or additional length was run.

Observed process exit code: 0. Exact reported result:

```json
{"status":"ACCEPT","matched_count_fields":30,"maximum":"1462","L20":"125545291/256","heavy_floor":6921,"whole_floor":4039983,"minimum_exit_count":6929,"minimum_source_exit_union":22249}
```

This invocation did not separately print an interpreter version or measure
a research runtime; the earlier numerical scan recorded Python 3.12.14.
Its complete independent output is joined_independent_output.json, blob
5c368965d0b75d27addbe6daa61429c2decaaff3. The checker Git blob is
e5b603a4d4f6178166e5d113c15999f2a5dc972d and SHA-256 is
f8648f66d815581d30620b0d261952546ffaf8217f8f0562cad47e4255a16b1a.

The separate review_joined.md, blob
5563d081d22b8680d6e4515a645988b2434cf3b7, independently ACCEPTS the
mathematics, source scope, arithmetic and fidelity of Entry5 at published
work blob a55358a81d8d8513ce5957930c17a8b4947b9452. It was published in
commit b466021af70d377ae7fc851526d38b9257fd35d9. The initial review.md
remains unchanged. Every declared ASH execution is complete; this receipt
authorizes no further numerical work and reports no background run.
