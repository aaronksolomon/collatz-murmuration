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
