# JASPER4/02 — fixed correction and attachment discriminators

Date2026-11-19, America/Los_Angeles. OwnerJASPER4. Authorized wave2 resume;
claim token unchanged. One operational record for the matching successor.

## Preregistration A — analytical interfaces and saved recovery anchor

Status: not run at this addition. Purpose: verify the proposed native first-reset
correction floor and the exact arithmetic connecting the saved peak tail to its
remaining prefix inventory. This does not replay either finite recovery census.

Fixed inputs:

- Saved phase-B seed1988859 for83steps, expected peak/endF78457189112 and62odds;
  separately trim2237467 for80steps, same endpoint and60odds. Check the explicit
  first3steps, divisibility statuses, the actual tail minimum and correction.
- The prescribed family m=64t+27 for t in[0,1,2,10], sixsteps, word110111,
  fiveodds, endpoint243t+107. Check actualminimum, a2/b1, correction
  1+287/(243m), sharp first-reset floor, and one-unit gap above the integer
  ceiling of the formal all-odd-first endpoint243t+105+13/16.
  Also record the adverse comparison: rounding to the actual endpoint parity
  already reaches the actual endpoint. This uses the same four fixed paths.
- Named exact rational comparisons with theta=3**306/2**485, g=1−theta,
  M_A191069,M_B2256663,B78533882356,A_A=1+1/(3M_A),A_B=1+1/(3M_B):
  (3A_B)**75*B<2**138*M_A;3**153>2**241;
  kappa=theta/g*(C_tail*A_B**76*A_A**170−1)<1/3;
  kappa>1−1/(1024g), to retain a nonempty scalar permission interval.
  Preserve exact margins. No threshold scan or replacement threshold if failure.

Command from repository root:
`python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-JASPER4-02-files/verify_interfaces.py`.
Python standard library; exact integers/Fractions;20seconds,10000transitions,
1MiB output. One process. Flush per-case records to interfaces.jsonl; write
interfaces-summary.json with hashes and counters. Preserve failures and stop;
correct only affected claims. Author validation is not independent review.
Use the connected platform's persistent process API, with unbuffered per-case
stdout and flushed JSONL evidence; the job is not extended beyond the declared
limit. Capture stdout/stderr in interfaces-console.log. Evidence files must not
already exist; an implementation guard refuses automatic reruns.

## Preregistration B — one fixed recovery anchor and incoming signature

Status: not run at this addition. Question: can a specific maximum-recovery tail
join an actual prefix that contributes meaningful root alignment? Fixed anchor
m2237467, required prefix405steps/246odds, supplied tail80steps/60odds to
F78457189112, entrance interval[F,B78533882356]. Finding a candidate would
establish one joined object; failure tests only this specified heuristic.

Domain and algorithm: inverse accelerated odd steps
v'=(2**e*v−1)/3 with e in the FIXED set{1,...,8}, at most246 odd levels and
total division budget405. Use a deterministic beam of width64 at each level.
Reject nonintegral/nonpositive/nonodd predecessors, insufficient remaining
time for remaining odd inputs, and nonterminal multiples of3. Preserve the
final multiple-of3 ancestor option and leading even padding.

Safe bounds: a path endingF>F_A cannot contain a state<M_A. For a partial
prefix obligation(a remaining shortcut steps,b remaining odds,v endpoint),
its original source lies in
[2**a*v/(3**b*A_A**b),2**a*v/3**b]. Reject only if this interval misses[F,B].
This uses the already published PhaseA certificate and one uniform prefix
floor. Do not use the unverified new chronological76 comparison as a search
prune. Remaining exponents outside1..8 and discarded beam states remain
explicitly unsearched.

Beam selection: order by the used extra-even budget sum(e)−depth ascending,
then distance of the projected entrance2**remaining_steps*v/3**remaining_odds
from the midpoint(F+B)/2 ascending, then predecessor value and exponent tuple.
Retain64 after exact duplicate-state/signature elimination. These are heuristic
preferences, not a mathematical ordering of all possible alignments.

Limits:150000 attempted edges,30seconds,depth246,1MiB retained outputs; stop
at the first fully replayed qualifying attachment, exhausted beam, or first
resource limit. No extension, second seed, alternate beam, or automatic rerun.
Report termination reason and deepest completed layer. A candidate must be
replayed from its displayed x for all485steps, with exact count, survival,
endpoint, affine numerator/root, correction, and alignment inequalities.
Independent verification is separate and required before an attainment claim.

Command:
`python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-JASPER4-02-files/probe_anchor.py`.
Python standard library; one process, no installation/network/paid job. Emit
progress at each16completed levels and flush anchor-progress.jsonl; terminal
anchor-result.json preserves counters, parameters, final beam, hashes, and
an exact full witness if found. A timeout or edge cap preserves the partial
frontier. Research interpretation belongs in the matching work file.
Use the same platform process API, with flushed progress and preserved frontier;
capture stdout/stderr in anchor-console.log. Existing output evidence blocks an
automatic rerun. The final code and its static source review precede invocation.

## Execution outcomes A and B

Both ran once in the existing Python3.12.14 standard-library environment through
the connected platform's persistent exec API, with unbuffered stdout and flushed
JSONL. Both finished on the initial platform yield. The displayed platform stdout
was preserved verbatim in the matching console log after completion; no process
was rerun to produce a log. Source analysis and static AST parsing preceded
execution. Neither finite recovery census was repeated.

The preregistration was remotely published at commit
`9e2274132adc76697d1ca3283233f5bff63c6465`; its pre-run SHA-256 was
`e42e7e979e22754e6a04d9210f444eacd43038c692124c562ce45f7894818fc8`.

| Run | Outcome and counters | Preserved evidence |
|---|---|---|
| A | PASS;60 named checks,7 cases,187 native transitions,0.002 seconds | interfaces.jsonl; interfaces-summary.json; interfaces-console.log |
| B | Completed declared beam;no candidate;depth215;105256 attempted edges;34187 admitted;21031 beam discards;0.759 seconds | anchor-progress.jsonl; anchor-result.json; anchor-console.log |

A's code was published at `52457bbb06389f57f732d73856e8fda4f59a28f7`;
code SHA-256 `185fadf7ea11dcbef974d635932f9dad6bf07edfd49ac4608677ee0bafefedba`.
Its event SHA-256 is
`2b3a4ed924f543450f51678c2cb6d9abef63522cc2250a1aa52b7401337a6475`.
All four selected exact comparisons passed, including kappa76<1/3. The same
four short paths confirmed that endpoint-parity rounding absorbs that control.

B's code was published at `61f05fb98b0ed9ef1c388827b7a073a9ffbe3d38`;
code SHA-256 `f7f56b0145d7af39fe8c1ccdb10557bac0e7806149476f6449aaee376e9c8033`.
Its result SHA-256 is
`dc131e2bcd1348803c18e86652801d4d39dcff1ad57d9ac7dbc5a5955ed3c0d9`;
progress SHA-256
`7e00b2b8344f62e915b7cee136d0947d2db37a64db159c15624992c6e618df47`.
The two structured outputs total109668 bytes. Rejection counts were51293
nonintegral,17110 premature multiples of3,2666 insufficient remaining clock,
and zero for floor/interval/positivity/parity. No complete candidate existed,
so candidate replay count and native replay transitions are both zero.
The terminal frontier is empty; all215 layer hashes and selection counts are
preserved. This is not a complete-tree exclusion or an independent replay.
No search extension, extra seed, alternate beam, rerun or installation occurred.

The later ONYX4 first87-odd result strengthens the analytical consumer only.
It did not change either run's fixed domain, code, ordering or pruning.

## Preregistration C — independent fixed constructions and exact constants

Status: not run at this addition. Purpose: independently validate the specified
closed arithmetic and native sharpness constructions, without repeating or
extending inverse probe B. Independent reviewer J4LIT may write and invoke this
checker after this preregistration is published. Do not import or read either
producer implementation; implement directly from the mathematical definitions.

Fixed trajectory domain, no parameter scan:

- The already specified anchor2237467 for80steps toF_B,60odd inputs.
- Full-row family A: least positive CRT solution q≡2 mod9 and
  3^304 q≡1 mod2^178; m=(2^307 q−13)/9;485steps; word11 0 1^304 0^178;
  endpoint(3^304 q−1)/2^178. Check allstates>2,306odds, firstdescent485,
  least odd SOURCE m, exact C=1+[13/9−2(2/3)^306]/m and
  root(13·3^304−2^307)/D. Check0<offsetgain<1 versusall-odds-first and
  ordinary-ceiling absorption. The endpoint may be the overall minimum.
- Full-row family B: least positive CRT solution q≡1 mod3 and
  3^305 q≡1 mod2^176; m=(2^309 q−17)/3;485steps;
  word1 0^3 1^305 0^176;endpoint(3^305 q−1)/2^176. Check306odds,
  allstates>2, firstdescent2, minimumat4, a1/b3,
  C=1+[17/3−8(2/3)^306]/m, root(17·3^305−2^309)/D,
  4<offsetgain<5 and four-unit gap beyond the parity-rounded relaxation.
  Compute CRT representatives by modular inverses, not a source search.
- Local second-reset family at t in the fixed list[0,2]: m=1024t+251,
 10steps,word1101101111,8odds,endpoint6561t+1619, actualminm,
  a2/b1/ell2/second-reset1. Check C=1+11045/(6561m), first-reset
  floor1+8965/(6561m), added2080/(6561m), endpointgap65/32,
  ordinary and parity-conditioned ceilings bothy−2. No incoming475/298
  prefix or full-row alignment is inferred from these two local paths.

Fixed exact comparisons:3^153>2^241;3^221>2^349;theta>500/501;
theta*A_B^306<1023/1024;(3*A_B)^75*B<2^138*M_A;
kappa76<1/3;0<kappa87<kappa76; kappa76>1−1/(1024g).
Use the same exact constants and C_tail definition as A. Report the exact
fractions and fixed-point decimal orientations of kappa76/87 and their source
intervals, with decisions based only on integers/Fractions. No alternate
threshold, parameter, or second attempt if a predicate fails.

Command from repository root:
`python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-JASPER4-02-files/independent_fixed_checks.py`.
Python standard library only; one process;20seconds;2000native transitions;
1MiB retained outputs; expected fixed trajectory total1070transitions.
Refuse existing output files. Stream and flush independent-fixed.jsonl per
case; preserve full generating parameters, observed words/states, exact
diagnostics, checks and failures. Write independent-fixed-summary.json with
source hashes, parameters, counters, status and output hash; preserve stdout
as independent-fixed-console.log through the platform process output. Stop
at the first failed predicate or limit. This independent fixed validation is
separate from the symbolic review and from any full-tree exclusion.

## Execution outcome C — independent fixed validation

PASS on the single declared invocation: five native cases plus one fixed
comparison record, 88 exact checks, 1070 native transitions, no failed predicate.
Elapsed time was0.013139266 seconds. The checker did not read/import producer
implementations and did not replay the beam or either finite seed catalogue.
The fixed output set totals273176 bytes, inside the1MiB ceiling.

The exact arithmetic independently gives
`kappa76=0.302070413287018904260892733079...` and
`kappa87=0.284890740599191971316608890547...`; displayed decimals are only
orientation. Exact Fractions determine every sign. The87-based source interval
is approximately[78514554920.52986546024,78537346079.72131319362), with the
same strict upper endpoint as before. Both full-row CRT controls were natively
replayed for485 steps and their complete state lists and words preserved.
The two local second-reset controls independently retain the two-unit gain
beyond parity-conditioned rounding. No incoming475/298 prefix is asserted.

Artifacts: independent_fixed_checks.py; independent-fixed.jsonl;
independent-fixed-summary.json; independent-fixed-console.log.

| Evidence | SHA-256 |
|---|---|
| Independent checker | c4bb569e00fa4d81b434a65bf3c93cc8bf07815a1bebde4d317adf80e3c470e6 |
| Streamed case evidence | 6ffd31b2aca587f0427dfe8e88bedf179f2ea23003ca7e48307a1857f52e6c2b |
| Captured platform stdout | fb532512c4b687df5a2d7db93ce5b2e60ae5fb5a4e97f8483de1394c7e0acf7b |
| Pre-run manifest | 3d23607200117fbd26eedf0d1e89007e14b13eb9a22c26caaa39052a7b54898c |
| Work assembly at invocation | be7b8a30206135608d9143ccf290255566792a9342637de51d7ed0e5f9023e5e |

The post-run console file's hash matches the checker's independently recorded
expected stdout hash. No retry, adaptive expansion, extra parameter, source
search, installation or background process occurred. The later paired bound
is an analytical strict improvement over the checked87-based quantity; it
was not added to this fixed computational domain after invocation.

## Independent semantic review and closure

The retained independent-review.md accepts proof correctness and the scoped
scientific consequences through Entry8, with the explicit ordinal-block and
integer-dyadic-index clarifications. Review SHA-256:
`54655a02a80022572547abd4b521f77d7e4e214427fe614cd9ef5d26b1cf7932`.
Accepted pre-return work SHA-256:
`28b095ec0dcfec3286033a303572a7091359a51d543bb477640fb66af409f77c`;
accepted substantive-body SHA-256:
`2332a60ad1eb1defcbbc5abb0f12158b97a5f46335b13322d0dc4c5ddefde8a9`.
The final header/return entry does not change that accepted body.

All three declared runs are complete. Author/interface checking, the bounded
constructive beam, independent fixed validation, and semantic proof review are
kept separate. No research process remains. Source-format/JSON/link/hash checks
and remote publication readbacks are document/evidence checks, not new research
runs. No installation or metered external research job was used; separate token
or monetary usage telemetry is unavailable. Mathematical preparation used two
coauthor helpers and one independent reviewer, with their roles disclosed in
the work and review rather than treated as independent duplicated charges.
