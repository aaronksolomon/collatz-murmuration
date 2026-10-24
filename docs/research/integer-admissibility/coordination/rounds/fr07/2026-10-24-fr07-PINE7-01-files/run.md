# PINE7/01 bounded adjacent-run evaluation

Author: PINE7. Date: 2026-10-24 (America/Los_Angeles).
Owning work: [PINE7/01](../2026-10-24-fr07-PINE7-01-work.md), Entry 1 r1.
Status on registration: NOT RUN.

## Authority and question

The maintainer's actual PINE7 invocation activates the FR07 standing connected-researcher permission for bounded supporting code. This is a finite exact evaluation of a newly derived upper, not a cycle/root census or a new row search. No installations, paid/external jobs, Lean/Lake or formal diagnostics.

Question: does the phase-conditioned adjacent maximal-run gate give
$K_\ell:=\max_{h=0}^{9}2^{-h}C_{\ell,h}<15319$ on the mixed selected lengths 6–21?

## Frozen domain and predicates

- One fixed FR row (n,u,z)=(217976794617,137528045312,80448749305).
- Exactly ell=6,...,21 and h=0,...,9.
- Exactly AA,AB,BA; no BB. This is 480 count records, summarized in 160 height records and 16 length records.
- Root upper x<2^75 covers all licensed bands. Strip denominators48 for AA and220 for AB/BA.
- Exact moduli2^84,2^72,2^77; rotation steps3^53,3^53,3^41; target widths2^(ell+30),2^(ell+30),2^(ell+23).
- Source-index interval lengths are the exact ceilings (P7.13).
- Main certificate: greedy decomposition by decreasing distinct continued-fraction denominators of the exact rotation; use the minimum block bound if denominator1 appears twice. Each block bound is (P7.14).
- Supporting comparison on the SAME 480 strata: exact gate count in the full source envelope0<X<2^(h+76), evaluated by floor sums. This is a coarser valid interval bound and is not an attained population.
- No enumeration of large root, source, word or trajectory ranges.

Controls: exact gate/ceiling-valuation agreement for ell6–21, the three pairs and t=0,...,255; a deterministic toy floor-sum comparison at moduli4,8,16,32,64, odd steps below their modulus, widths1,...,min(8,m-1), interval lengths0,...,min(64,m), and all interval starts modulo m. Use prefix sums/sliding windows so toy checks remain bounded. Check each uniform block bound and greedy upper against toy exact maxima. These controls test the counter, half-open endpoints and unknown-position upper; they are not evidence of actual FR attainment.

## Command, environment and resource ceiling

From this directory:

~~~bash
python -u adjacent_runs.py --output .
~~~

Runtime: available system Python, standard library only; interpreter version/platform recorded by the script. Maximum wall time60seconds for the main run, memory256MiB, no network and no subprocess research. The platform execution session is the detached/pollable equivalent; output streams and every completed row is flushed to JSONL before the next row. If the tool returns a session, record it below and poll only for completion/output.

Expected artifacts:
- adjacent_runs.py: exact producer and controls.
- adjacent-runs.jsonl: streamed 480 pair records with exact block decompositions and coarse envelope count.
- adjacent-summary.json: exact rational height/length maxima and exiting-weight bounds.
- adjacent-run.log: progress and terminal counters.
- independent_check.py and independent-check.json, only if a noncoauthor independently reproduces the SAME finite certificate.

## Outcomes and preservation

1. Positive uniform margin: preserve every row, denominator/decomposition, maximum and rational lower. Export the same-G necessary exit theorem for noncoauthor review. Seek an actual bound on exited-image accommodation separately; do not call this selected-length exclusion.
2. Nonfiring length/height: preserve that exact row. Distinguish whether the upper is loose due interval discrepancy or whether its numerical main term already exceeds the demand. The successor is an analytic comparison of the same adjacent-run gate or an additional literal-tail attachment, not automatic domain enlargement.
3. Semantic or control failure: preserve the first explicit input/output discrepancy, mark dependent numerical conclusions HOLD, and repair only the counter/proof on this frozen domain before any rerun.
4. Execution limit/failure: preserve partial JSONL and counters; no numerical claim from missing rows.

All code and compact evidence needed to reproduce the conclusion will be committed in this owned matching directory. They remain candidate evidence until independently verified; Codex integration/adoption is separate.

## Execution record

Pending first execution.


## Completed execution and independent check

**Main run: complete.** Platform execution session99934, command as registered, Python3.12.14/Linux, elapsed2.417seconds. The producer was already published at commit76edd1003b78a4af7e5c2cf7f5135959566c3100 before execution. No source/domain change or retry was required.
All480 pair rows,160 height records and16 length summaries were persisted. The controls completed1,219,672 floor-sum,22,234 greedy,1,952 block and12,288 gate comparisons without failure. Every length's main uniformCF margin is positive.

The worst normalized main upper is12650 at ell21,h0, with the three pair bounds390,4863,7397. The margin below15319 is2669. The direct original-weight transfer yields the exact strict lower
51625968200823124276652539904/38726058781514086692095539 (>1333).

**Independent numerical review: ACCEPT.** /root/certificate_review implemented its own exact-rational checker and computed its480 rows BEFORE inspecting the main producer or output. Runtime0.142seconds;12,288 gate,1,952 block and22,234 greedy controls passed. All480 records/decompositions,160 height summaries and16 length summaries match exactly. The independent check covers the mainCF certificate; it does not reproduce the main producer's supporting global-envelope/minimum fields, which are unused in the theorem.

Reproduction:

~~~bash
python -u adjacent_runs.py --output .
python -u independent_check.py
python -u independent_check.py --compare
~~~

The last command compares existing independent evidence without rerunning the panel. No larger domain is implied by these commands.

| Artifact | SHA-256 |
|---|---|
| adjacent_runs.py | 6e714591b53cb8a127fdd5167abad2f68f31e3253fc188a65893105dd8e46b73 |
| adjacent-runs.jsonl | 31a7a7b6f55c49d2e3a2d0cb086e66c803dfe95f3a8bc2b4bbdce01625bb4919 |
| adjacent-summary.json | 000bb6a733dd8dd8dac21c8315eb1b4e91db897fd36a2eba74082a339767ad73 |
| independent_check.py | c2f960248dec7a0c324c1abb4b600ad129bf977915fa78530492ea6e3966a970 |
| independent-check.json | 145c0fce1b3d1433b07b7e05f8d870f4e9d0648dc0ed53c425ee4449195a8279 |

The initial independent report hash before producer inspection was d9d74678cd518c23d014986d880571f2b853237ae3df880b070c901805f62646. The final report adds the exact comparison and is compact JSON with the full independently computed records preserved.

Main evidence publication commits: log6e2ef9ecb1442071aaab911a7bf8151fda907082; rowsba391c7306e0f89e9ed8f1992b1a4e9cc84cdfca; summary304a90b5b345bff2cba6a781b75171f3cf00246c. Independent checker/report publication commits:e40c607a5a093711a76f4462bb9a14e499a258dc andd64e660225b573758269199cfa2245a4138d844a.

No actual cycle/source attainment, exited-image capacity upper, selected-length exclusion, installation, external job or formal Lean check was inferred/performed. This completes the registered finite run series; further activity is analytic comparison on the assigned original target, not automatic panel expansion.

## Final-byte publication check

The original producer publication omitted one final newline relative to
the executed local file. The final remote producer blob
`f76d2f57ee433eb79bb8686b0406c88f0afd9381` now matches the exact executed
10,770-byte file and its SHA-256 printed above. This is a final-newline
repair only: no executable statement, domain, output or review changed,
and no rerun was made. The correction preserves the original publication
in Git history and makes the delivered bytes match the recorded evidence.

All subsequent height/cell recombinations use the already saved main
`greedy_upper` rows and exact rational arithmetic only. They do not run
a new source census, CF panel or root/word search; their mathematical
scope and independent delta review are recorded in the owned work.


## Saved-data cell recombination — fixed formula before execution

Command: `python -u recombine_cells.py`, in this matching artifact directory.
The input is the existing 480-row certificate, SHA-256
`31a7a7b6f55c49d2e3a2d0cb086e66c803dfe95f3a8bc2b4bbdce01625bb4919`.
Only its already reviewed `greedy_upper` fields are read. For each of the
same sixteen lengths, sum the ten height charges with coefficients
53 for AA and 38 each for AB/BA, and weights `2**(-h)` represented as exact
fractions. Remove BA only at selected20 using its existing independent
certificate. Evaluate the resulting original-weight lower and the four
unchanged all-length case formulas from Entry5. Output:
`cell-recombination.json`, containing all exact rational values.

This is a finite saved-data formula evaluation, not a new research panel.
It has no network, word/source/phase/root enumeration or CF calculation;
the bound is 480 saved records, 60 seconds and 256 MiB. A positive margin
will be offered for a separate delta receipt. A nonpositive margin or
input/hash mismatch will be preserved and will not enlarge the domain.
The preceding accepted results remain unchanged unless an actual shared
premise error is identified.



## Completed saved-data recombination

The registered formula evaluation completed with exit0, reading the same
480 main records. The largest refined charge is L21=984404399/256,
and the exact mixed-range strict lower exceeds2364275. The imported
no-BA20 result yields charge125545291/256 and strict lower4039983.
The unchanged case formulas have strict integer lowers4289411,
1002623,1072352 and8578822 for lengths1–5,22–24,25–31 and32–40,
respectively. This yields the all-length strict lower1002623 on the
same original own-group-exiting source weight.

The independent reviewer separately derived the strict-cell coefficients,
recomputed all saved-data charges and exact fractions, and cross-matched
the used fields against its unchanged independent panel. Verdict:
ACCEPT at the disjoint-source whole-trim scope. No CF panel, gate
enumeration, source/word/root census or new numerical admission test ran.
The ASH no-BA20 certificate is imported, not independently re-enumerated
by this recombination.

| Saved-data artifact | SHA-256 |
|---|---|
| recombine_cells.py | c0e25bb6e124625c60970eeff0057a654f1e40fad7fac6dcadd0c82b8ce8e5e3 |
| cell-recombination.json | 8eca9d8426a47c43638ee903d944468f11ce68c5ae625140ad23cfaf6dc30354 |
| independent-cell-recombination-review.json | 05eeef94a78c6531ff7849d2aba2a8abc838b25c6f943e1f08fb6f796f249caf |

Producer publication:d88d66b7784dfb88c0c9035baf7d88a5a4cfecef.
Fixed-formula registration:c39ab30118aae75df1139b07b02c99936e9b55e5.
Author output:4a14a428fd59d9b86635b61e760a207747462b12.
Independent saved-data review:2f0b5ff98e138df890f2ed1eab148e8c61dc67d4.
The owned work records the analytical all-length assembly and its receipt.
All jobs are complete; no ongoing process or automated continuation is implied.
