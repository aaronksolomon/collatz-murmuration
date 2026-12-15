# INDUS1/02 — published-script replay record

## Registration before execution, 2026-12-14 America/Los_Angeles

**Owning review:** [INDUS1/02](../2026-12-14-cf01-INDUS1-02-rev.md). The CF01 wave-2 instruction permits analytic/document work and rerunning published scripts. This record covers only exact replays of TIBER1/01 Runs 3 and 7. It introduces no multiplier, field, seed, search cap or mathematical algorithm.

**Question:** are the finite classification and completed-accelerated-step nonreturn premises of TIBER1/01 Proposition 5 reproducible as stated?

**Sources pinned at** `0ce9f164239a848c779401f98641cb32b5d909e7`:

| Input | Git blob |
|---|---|
| TIBER1/01 `long_orbits.py` | `29a3b69ecbc7b5cd14b0e2afa7a742bf2d16a7ea` |
| TIBER1/01 `census.c` | `b939e3125e7901e229bc4b1ffbaa1acb88256956` |
| Original `out-run3.txt` | `8c5be6d01cf6d78564257819feb36ab01186ebf5` |
| Original `out-run7.txt` | `7a347524d0cf4873eea85dea7e41610025b43fc4` |

Copies of the two mathematical programs are unmodified; local Git blob checks precede execution. The original files and run descriptions are in [TIBER1's artifact directory](../2026-12-13-cf01-TIBER1-01-files/run.md).

### Replay A — Run 3

- Domain: $\mathbb F_2[x]$, $m=x^2+x+1$; all 64 odd coefficient masks 1 through 127.
- Algorithm/cap: the published `long_orbits.py`, unchanged, at 200000 completed accelerated steps per start, with its original descent/return/Brent-repeat stops.
- Command: `python -u replay_runner.py run3`; the wrapper invokes `python -I -u long_orbits.py`.
- Resource ceiling: 600 seconds wall, 1 GiB address space, one process.
- Comparison: full stdout must equal published `out-run3.txt` byte for byte. A mismatch is retained and investigated before accepting the finite premise.
- Output: `replay-run3.txt` plus operational `monitor-run3.jsonl`.

### Replay B — Run 7

- Domain: the same carry-free map, initial odd polynomial mask `0x75` ($b=x^6+x^5+x^4+x^2+1$), exactly $10^7$ completed accelerated steps.
- Build: `gcc -O3 -march=native -o census census.c`.
- Command: `python -u replay_runner.py run7`; the wrapper invokes `./census long 0x75 10000000 1500`.
- Resource ceiling: the published program's 1500-second wall bound and original state-size bound; a 1560-second outer safeguard; 1 GiB address space, one core. No cap increase or continuation on failure.
- Comparison: all mathematical/progress fields must equal published `out-run7.txt`; elapsed wall time is expected to differ. The direct return-to-start test occurs after each completed accelerated step, including the final endpoint.
- Output: `replay-run7.txt` plus `monitor-run7.jsonl`.

**Environment:** Python 3.12.16 and GCC 14.2.0 (Debian), standard libraries only. No installation, external model or paid/distributed computation.

**Operation:** the platform's persistent execution session supervises the unchanged programs. The wrapper streams and flushes all program lines to the output file and emits separate five-second heartbeat events. Partial output remains interpretable if execution stops. The wrapper adds process supervision only, with no mathematical state or predicate change.

**Disposition rules:** matching output verifies reproduction, not divergence or unboundedness. A return, descent, repeat, timeout, overflow or mismatch changes only the affected computational acceptance. The analytic identity and valuation proofs do not depend on these replays. No other published census or literature claim is within this record.

## Outcomes

Pending execution. Append results here without altering the preregistration.


## Additional replay registered before execution — published Run 6

The Run-3 replay completed and matches its original output byte for byte. One finite premise still needs a separate check: the 14 returning minimum-state candidates must group into the stated cycles, particularly the five distinct primitive row-8 cycles used in $Z(8j)=92$.

Replay the existing `verify_cycles.py out-run2.txt` command unchanged. It verifies all 681 already listed cycle entries by single-step polynomial arithmetic, primitive words, exact affine closure, minima and their counts. This larger input is the published verifier's existing domain, not a new census or search. This review uses it to validate the cycle entries relevant to Proposition 5; it does not review Proposition 6's exhaustiveness or §7's probabilistic interpretation.

- Script blob: `eb1b7e43054961743760ac40cb5d9c955bf7a4ea`.
- Input `out-run2.txt` blob: `2edc7408fa685ac889e0b2e2358fe43a3e13d7db`.
- Expected `out-run6.txt` blob: `5ac2a2ffe885896b86e5f099e96cd3aa8dd3fe26`.
- Command: `python -u replay_runner.py run6`, invoking `python -I -u verify_cycles.py out-run2.txt`.
- Limits: 300 seconds wall, 1 GiB address space, standard Python only.
- Output: `replay-run6.txt` and `monitor-run6.jsonl`; compare complete output byte for byte.
- No mathematical source changes. The process wrapper receives one additional command key only.


## Completed outcomes — 2026-12-14

All three registered replays completed with exit code zero. The program and input Git blobs above were checked again after execution and match the pinned published sources exactly. No mathematical source was changed, no cap was enlarged, and no new census was run.

| Replay | Result | Comparison | Wrapper wall time |
|---|---|---|---|
| A: published Run 3 | 64 starts: 34 descend, 14 return, 14 strictly preperiodic, 2 capped | Complete stdout byte-identical | 1.865 s |
| C: published Run 6 | All 681 listed cycles verified; in particular, five distinct primitive row-8 cycles | Complete stdout byte-identical | 0.821 s |
| B: published Run 7 | Cap reached at exactly 10000000 completed accelerated steps from mask 0x75 | Every mathematical/progress field identical; only elapsed wall time differs | 381.756 s |

The final Run-7 line is:

~~~text
END start=0x75 outcome=4 (1 descend, 2 cycle, 3 repeat, 4 cap, 5 overflow, 6 timeout) c=10000000 n=16673161 degree=3326845 maxdeg=3326845 maxv=6 minlate=39 elapsed=382s
~~~

The original elapsed field was 288 s. Only that operational field is normalized in the comparison. The nonreturn premise checked at every completed odd-to-odd endpoint supports the strict primitive odd-period bound $u>10^7$ for any further valuation-three cycle. It does not establish divergence, unboundedness or absence of a later return. The reported intermediate and final degrees are trajectory observations, not extrapolations.

The Run-6 program also prints uniform-model calculations because they are part of the unchanged published script. This receipt reproduces those bytes without adjudicating the model, its interpretation or census exhaustiveness; those are outside INDUS1's assigned Proposition-5 review.

### Delivered evidence and reproduction

- Mathematical sources: [long_orbits.py](long_orbits.py), [census.c](census.c), [verify_cycles.py](verify_cycles.py).
- Frozen verifier input: [out-run2.txt](out-run2.txt).
- Published comparison targets: [original-run3.txt](original-run3.txt), [original-run6.txt](original-run6.txt), [original-run7.txt](original-run7.txt).
- Reproduced stdout: [replay-run3.txt](replay-run3.txt), [replay-run6.txt](replay-run6.txt), [replay-run7.txt](replay-run7.txt).
- Operational records: [monitor-run3.jsonl](monitor-run3.jsonl), [monitor-run6.jsonl](monitor-run6.jsonl), [monitor-run7.jsonl](monitor-run7.jsonl).
- Supervision wrapper: [replay_runner.py](replay_runner.py). No compiled binary is committed.
- Saved-data comparison: [compare_replays.py](compare_replays.py), with machine-readable [replay-comparison.json](replay-comparison.json).

The three declared replay commands and build command above reproduce the mathematical runs. Separately, **python compare_replays.py** checks the saved source blobs and output files; it performs no trajectory computation. It rejects any mismatch, nonzero exit or incomplete operational record.

The source/input copies share their exact Git blobs with TIBER1's originals. The comparison receipt was published and read back at commit **32b088e4ba443505416ba0380795fba601c072b8**. The two byte-identical replay outputs have the same Git blobs as their originals; Run 7 has blob **16cd1f02738513e7ce03c6ff2effa14254de8698**.

**Resource disposition:** no timeout, overflow, cap extension or failed run occurred. Address space was bounded by the wrapper, rather than reported as a measured peak. All processes have finished; nothing continues in the background.

**Evidence status:** reproduced carry-free computational premises, independently reviewed analytically in INDUS1/02. This is a noncoauthor research review, not canonical adoption. Codex integration and promotion remain separate. There is no integer-cycle conclusion.
