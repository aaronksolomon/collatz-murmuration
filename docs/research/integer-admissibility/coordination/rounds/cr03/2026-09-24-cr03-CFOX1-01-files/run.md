# CFOX1 CR-03 — bounded same-rise exchange replay

Status: completed; exact self-check evidence delivered, independent replay pending. Owner: cr03/CFOX1/01.  
[Primary](../2026-09-24-cr03-CFOX1-01-work.md), Entry 2, theory commit `52afec06e24f31bf15cc4f0b6962fa014cfb7d1b`.  
Shared object: CR03-R0, RABT1/01 receipt blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`.  
Authority: assigned CR-03 theory plus standing bounded supporting-code permission.

## Exact domain and discriminator

Replay ONLY the fixed rows (65,41), (485,306), (24727,15601), (301994,190537). A nonpositive determinant or failed slope/gate is an outside-domain control, not a counterexample. No generation of extra convergents, root census, random search or domain extension.

For each applicable row instantiate exactly the five height-one legal completions with falling positions d in {4,5,6,7,8} and u+3-d. Verify the three-source prefix cancellation, root-gap formula, same complete rise record/histogram, exact carrier count and fixed local P/V templates. Compute the mechanical numerator by integer Horner recurrence, then the five profile numerators by the eight zero-height positions. Construct exactly ONE root by the published CRT progression rounding formula. Check the sufficient determinant gate separately from actual interval membership; an outside-gate row can supply a finite witness only if every exact clause independently passes.

If that root lies strictly in the source interval and passes the finite-trajectory threshold, verify all original anchor integrality/unit/distinctness, observed actual segments, OddNext/T² injection, exact PRE height supports, one-generation source equalities and joint histogram/rise screens on the SAME mixed source. Verify every cyclic Green equation with a fixed integer denominator, streamed without storing the whole large state vector. Independently use the short actual prefix/suffix trajectory for the anchor values. Verify root pins, PS hull and RR-CAR.10–.12 gates. Check the extra backward-generation failure and the named old DX-R1.2 whole-profile gate separately; neither is silently part of CR03-R0.

Also audit the finite affine VP threshold and the exact local cancellation formulas. This is a fixed analytic-family replay, not a search for new legal carriers or integer cycles.

## Limits and preservation

Standard-library Python only. At most 120 CPU seconds, 256 MiB resident data, 800000-bit intermediate integers, and 500000 full-row Horner/Green iterations across the series. Local finite checks and five symbolic carrier templates are additional O(1) work per row. No dependency installation, network computation, external model, basin lookup or repository test suite.

Stream row/progress messages at least every 4096 temporal phases, checkpoint the completed row before starting the next, and preserve an exact failing clause on exceptions. Limit/exception => stop and retain partial output. Failed sufficient gate => retain control status and actual interval test. Complete witness => candidate supporting evidence, not promotion. No larger panel after either success or failure.

## Source, command and artifact plan

Planned exact source: code/same_rise_check.py. Command from this directory: `python code/same_rise_check.py --out data`.

Planned committed evidence: data/receipt.json and small checkpoints. Root/record/generator parameters are exact; very large rational numerators may be represented by bit lengths and hashes because the full deterministic generator is delivered. Timing/resource fields are operational only. Local stdout will be retained with the conversation bundle. The terminal entry will state actual counters, interpreter, hashes and paths; no uncreated artifact is claimed delivered.

Pre-write main `f4be7bc75ca252d1efeefeb1178f9fe364f6e9dd` adds RABT1's owned corridor proof, preserved. Other lanes and shared records are not edited.

## Terminal execution receipt

Preregistration commit `5d470a9e032d9d62c47b9a8971e978732836e858` preceded execution. Environment: connected Linux container, Python3.13.5, standard library. An interactive-session request failed before research execution because streaming sessions were unavailable. The actual bounded process was launched with nohup, stdout/stderr captured, periodic progress flushed and JSONL checkpoints preserved:

```bash
nohup bash -c 'python code/same_rise_check.py --out data > stdout.log 2>&1; echo $? > exit_code' </dev/null >/dev/null 2>&1 &
```

The process completed with exit code0. No work remains running. All four rows completed: 206485 Horner iterations plus190537 common Green edges, total397022. CPU56.783591805 seconds; peak RSS96164 KiB, below all declared resource limits. Zero arithmetic discrepancies or unhandled cases.

| Row (n,u) | Template | One prescribed CRT root in interval? | Full CR03-R0 witness |
|---|---|---|---|
| (65,41) | Passed | No | Not claimed |
| (485,306) | Passed | No | Not claimed |
| (24727,15601) | Passed | No | Not claimed |
| (301994,190537) | Passed | Yes | All exact clauses passed |

All four rows fail the conservative SUFFICIENT determinant-ratio gate. This does not invalidate the last finite witness: its actual interval membership, threshold and every clause were checked directly, as preregistered. It does not certify the general theorem by numerical extrapolation. The successful row has

```text
root x = 355125545839
anchors (0,1,2,8,9,190536) =
(355125545839,532688318759,799032478139,568842457583,853263686375,473500727785)
observed T^2 endpoints = (1198548717209,1279895529563)
(g,H,R,c0,c1) = (1,1,2,8,190529)
new successor heights = {3:1,10:1}
```

The one-extra-backward-step support is {1}; the common terminal-height/histogram constraints leave only completion d=5, whose root differs. Thus that proposed refinement empties the complete selected record/root fiber. Separately, the old DX-R1 test has d*=42 and rejects the record globally because n>5d*-1. Neither extra test is silently included in CR03-R0.

The later padded/growing-local-band proof in [same-rise-boundary.md](results/same-rise-boundary.md), Section4, is ANALYTIC ONLY. No additional rows, propagation scan or expanded numerical panel was run for it.

## Delivered artifacts and source identity

| Artifact | Role and availability |
|---|---|
| [code/same_rise_check.py](code/same_rise_check.py) | Exact executed source, committed at `c5fc67a2ecd4b232e05184ed96ad6759103752bb` |
| [data/receipt.json](data/receipt.json) | Compact selection of the saved original receipt, with exact row/root/generator parameters and all dispositions; committed at `2f12e190e071a9284596039a1daba06482824ea4` |
| [results/same-rise-boundary.md](results/same-rise-boundary.md) | Full analytic construction, matched failure and later propagation/rate proofs; committed at `1046352bd4c78d1d14f27b3a5c4d67bfd755bfb3` |
| Original full `data/receipt.json`, `data/checkpoints.jsonl`, `stdout.log`, `exit_code` | Preserved in the conversation replay bundle; original full receipt contains additional large-value identifiers. Not represented as tracked repo files. The committed source regenerates them. |

GitHub's fetched source blob and the Git hash of local executed bytes agree: `8dd93fbb8ae76d28f53512acb0e38759cad49b5c` (14008 bytes). Source SHA-256: `545641022fee8d267212c8c7aaa55ba88c01e2acf2cd149096fe0c932f0c2ba7`. Original full receipt SHA-256: `016e0c9c23bf04ff5109db8a7e94adb3a069d630cc2db29e5c1c8f29bbfe3df9`. The committed compact receipt is a labeled selection, not claimed byte-identical to the original or to a rerun's operational fields. Proof blob and local proof bytes also agree: `35d1974ac7d2ea4fff2bf462f275823376121704`.

The source and compact certificate suffice for an independent replay without ignored repository data. Time/RSS may change by platform; Linux `ru_maxrss` is in KiB. No proof depends on timing or hashes alone. REX1 independently confirmed the Entry2 analytic construction/failure in its review03; that is not a numerical replay or review of the later growing-depth theorem.

Pre-terminal-write main `72cf1ad86ef1852ccfb93c0cdca0a8e62e84cdd2` adds only TIGR1's owned preregistration beyond the proof publication; preserved. Only CFOX1's owned paths were written.
