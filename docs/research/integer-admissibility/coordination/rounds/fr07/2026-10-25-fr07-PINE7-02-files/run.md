# PINE7/02 fixed first-source native65 run record

Owner: PINE7. Date: 2026-10-25 America/Los_Angeles.
Status: **completed; producer FAIL, independent reproduction ACCEPT**.
Scope: one named root, the first source of the §13 construction, exactly
65 physical transitions. No population or selected-length exclusion.

## Record chronology

This matching-files record was first created AFTER the two executions.
The substantive preregistration was published BEFORE execution in
[work §14](../2026-10-25-fr07-PINE7-02-work.md), at commit
782e5537bd13a7492f9defeed0e08b9d66973c4d, work blob
289e032fd4231c58d1024cca9fd3e85d6416fe01.
The required separate files/run.md location was omitted at that time;
this record corrects the location transparently and does not represent
a retroactive preregistration or authorize another execution.

The frozen work used by BOTH programs was commit
354f2d5ebd49a9c9c8cdfdfa2dc90e67075fdd67, blob
c421b45b226def923454fde0c555fc58f5780117, SHA-256
a9af09d086c20e29618b09f00be6de6755d8841040773361f76541da4455b6fa.
Those bytes stayed unchanged through both executions.

## Fixed domain and discriminator

Use n=217976794617, u=137528045312, z=80448749305,
x0=2^73−1=9444732965739290427391, h=0 and p0=4096.
Let q_s=sz−u floor(sz/u), and select only the first index s in
30800,...,30811 with q_s in the OPEN interval
(33709842709,57079296007).
Set A_s=3^s/2^(s+floor(sz/u)).
Select the least integer X congruent to27 modulo32, not divisible
by three, and strictly above A_s(x0+4100).

Check source minimality, 4100<P_X<4164 and the initial11011 guard.
For exactly65 physical shortcut transitions, retain every actual integer,
parity, odd count a(k), and H(k)=q_s+n a(k)−uk.
Separately record the first H<0, first odd-state height below zero,
and first numerical state below x0, if any. Preserve the complete trace
after a failure.

A failure rejects this fixed assignment's stronger native65 extension.
A pass would admit only this one observed source. Neither outcome supplies
a population frequency, a matching-capacity upper, a global attachment
or permission to enlarge the domain. An input/premise error stops the
run without changing the root, source or horizon.

## Published programs and preserved evidence

| Item | Publication commit | Git blob | SHA-256 |
|---|---|---|---|
| [Producer](first_source_native65.py) | 6f766b75481da3ee3a320dc788aac84d09d8ea9c | 7a3e0304017ec6eef82409da4a176bb9ad79a41e | 012aba4cf71af2457b449fed317960f79cc7c4c5e70abb5767298bd84b0488c0 |
| [Producer evidence](first_source_native65.json) | ffb3ccb70b0ddc82078d24429528734dcd863f4a | 9b331e9702a4ab16c3ac13f030c4f4c71e6959e0 | 2648d39d53a7c07730a84ddfb1439f09f7fc1750b30bdab0b66062013cbe8889 |
| [Independent checker](check_first_source_native65.py) | f13d4e4ea536a3ce7b7864144b4e6709b8102f31 | 418ba0af3da5d577996a65ddfa79770ab9a9cb4b | c3d012e9abb977235bd5742bda546b7ac3ff0974980217d8ca1748036c34fa75 |
| [Independent evidence](first_source_native65_check.json) | 586a675f04afac953bae448a4848d2218db635bc | d9ae49d3a3feb91fbb9f7e697132d78c10b6164d | 9ec8f6bd227b83122d428e77a0311e11531cf3ddc15dd512d8ff4d62452e983e |

Both programs were published before their execution. The producer author
was /root/run_gate_analysis. The independent checker author was the
noncoauthor /root/certificate_review. The checker reconstructs its
own source and native history before reading producer numerical data.
Its source selection uses two modulo96 classes and its native path uses
accelerated odd edges, independently of the producer's direct physical
steps. The full-work hash, rather than each author's differently delimited
section digest, binds both programs to the same work snapshot.

## Commands and limits

Each command was executed ONCE, sequentially, from the directory containing
the frozen work file and its matching files directory.

~~~text
timeout 30s python -I 2026-10-25-fr07-PINE7-02-files/first_source_native65.py --output 2026-10-25-fr07-PINE7-02-files/first_source_native65.json
~~~

~~~text
timeout 30s python -I 2026-10-25-fr07-PINE7-02-files/check_first_source_native65.py --producer 2026-10-25-fr07-PINE7-02-files/first_source_native65.json --output 2026-10-25-fr07-PINE7-02-files/first_source_native65_check.json
~~~

Each process had a30-second wall ceiling, an internal256-MiB address-space
limit and a200-KiB JSON output ceiling. The checker also applies an internal
29-second alarm. The runtime was Linux, Python3.12.14, standard library only.
No dependency installation, network research execution, floating-point
admission, Lean/Lake check or external job was used. Output creation was
exclusive. This record creates no automatic rerun or expansion.

## Actual executions and outcomes

| Measure | Producer | Independent checker |
|---|---|---|
| Recorded UTC start / report time | start 2026-10-25T23:57:32.838931+00:00 | report created 2026-10-26T00:00:05.243726+00:00 |
| End / measured elapsed | arithmetic end 2026-10-25T23:57:32.845994+00:00, before serialization | wall11725225ns; CPU11722128ns |
| Exit code | 0 | 0 |
| Peak RSS | 11136KiB | 12160KiB |
| Evidence bytes | 37741 | 22714 |
| Domain used | one root, one source, seven phase candidates,65 transitions,66 states | same independently reconstructed domain |
| Diagnostic outcome | FAIL | FAIL |
| Reproduction verdict | not applicable | ACCEPT;760 checked fields, zero mismatches |

The tool response's negligible wall_time_seconds field is not a substituted
scientific runtime measurement. The table uses recorded in-program timings
and identifies their scope.

Both programs find s=30806, q_s=48794567590 and
X=12077979491728182592603.
The first negative canonical walk, first negative odd height and first
state below x0 all occur at physical17, odd edge10:

~~~math
Y=5441227806145152694021,\qquad
H=-109414256544,\qquad L=-1.
~~~

The source passes the early-rise guard and avoids the old Q11 cylinder.
The outcome rejects this input's stronger native65 extension while leaving
the weaker local/mean theorem at its stated scope intact. Work §17 derives
the separate symbolic cylinder115803 modulo262144; no new source was run.

## Independent review and reproduction requirements

[The cylinder and execution receipt](independent-native65-cylinder-review.txt)
independently accepts work §§16–17 and the preserved fixed trace at the
recorded scope. Acceptance of the reproduction is not admission of the
source. The later §18 construction changes the schedule and centers;
it is analytic and was not numerically executed.

For a future separately authorized reproduction, create an isolated
directory with these exact relative paths:

- 2026-10-25-fr07-PINE7-02-work.md from commit
  354f2d5ebd49a9c9c8cdfdfa2dc90e67075fdd67.
- 2026-10-25-fr07-PINE7-02-files/first_source_native65.py from commit
  6f766b75481da3ee3a320dc788aac84d09d8ea9c.
- 2026-10-25-fr07-PINE7-02-files/check_first_source_native65.py from commit
  f13d4e4ea536a3ce7b7864144b4e6709b8102f31.

Check the table's source hashes and frozen whole-work SHA-256. Keep the
script filenames and relative layout, use fresh output paths and retain
the original evidence unchanged. The checker intentionally rejects the
current appended work file, whose hash differs from the frozen execution
source. Timing/provenance metadata need not reproduce byte for byte;
the numerical trace and checked mathematical fields must agree.

Exactly two research executions were performed in this successor. Source
inspection, scalar proof arithmetic, review and document/publication
checks are distinct from research execution. No process remains running
for this diagnostic.
