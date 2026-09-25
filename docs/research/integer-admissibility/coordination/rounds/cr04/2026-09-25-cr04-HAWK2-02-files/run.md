# HAWK2/02 bounded exact verification run

Registered before research execution: 2026-09-25 07:40:00 -07:00 (America/Los_Angeles).  
Owner: HAWK2; active CR-04 authorization under coordination AGENTS.  
Purpose: support the analytic HAWK2/01 forest theorem and its composition with WOLF2/01 W1/W2; check an explicit geometrically nonreconstructive all-rise family. No root census, cycle search, LP search, external model call, or dependency installation.

## Domain and predicates

Fixed rows only: `(n,u)=(65,41),(485,306),(24727,15601)`. The first two are small controls, not instances of a theorem requiring `u>=1024`. No substitution or expanded row search if a predicate fails.

Use exact integers for `D=2^n-3^u`, `delta=D/3^u`, the mechanical numerator, the greedy 4/5-spaced rise schedule stopped at `T=floor(3u/4)`, and its common height-one histogram. Check at most three explicit source profiles per row, each constructed by choosing `floor(M/2)` of the `M` middle cells in five-spaced corridors.

Check legality, exact rises, common histogram and anchors, source distinctness, local-rigidity corridor lengths, one exceptional long terminal corridor, `M>=floor((R-1)/3)`, and the stated linear/exponential nonreconstruction controls. Check sufficient integer inequalities used in the SG3 global-screen argument, not floating-point entropy comparisons. Check the original g=1 root window contains an `x=91 mod 108` candidate. No integer anchor tuple or admitted root is inferred from this candidate-window check.

Set `q=floor((u-9)/12)`, `ell=floor(q*n/u)`. Check the exact supplied row-strip inequality `3*2^ell*D >= 4*(u+1)*3^u`, the actual WOLF2 threshold `2^ell*D >= 4*rho_mech`, and strict terminal-gap violation `d>3q`. These certify a symbolic implication; they do not enumerate roots or constitute independent semantic review.

## Command and numeric limits

Intended repository-root command after the checker is published:

```sh
python3 docs/research/integer-admissibility/coordination/rounds/cr04/2026-09-25-cr04-HAWK2-02-files/code/check_family.py > docs/research/integer-admissibility/coordination/rounds/cr04/2026-09-25-cr04-HAWK2-02-files/outcomes/exact-check.json
```

Environment: available container Python 3.13.5, standard library only. Limits: exactly three listed rows; `u<=20000`, `n<=32000`; at most three length-u sample profiles per row; integer intermediates under 100000 bits; one process, requested execution timeout 30 seconds. No enumeration of the exponentially many legal profiles. No material resource expansion is authorized by this run record.

Checkpoints: one completed JSON record per row; terminal summary records tested rows/profiles and whether the `u>=1024` instance passes all theorem-specific checks. On any assertion failure stop, preserve the failure, and revise the analytic claim or checker before any rerun. Code/checker changes and outcomes will be recorded here.

## Intended evidence and current state

Planned owned artifacts: `code/check_family.py` and `outcomes/exact-check.json`. Neither is asserted delivered by this preregistration alone. The checker will include exact numerator computation and sufficient screen certificates; output will contain compact numeric summaries and source-profile hashes, not giant raw source enumerations.

State at registration: not executed. Outcomes and terminal counters will be appended after execution. Analytic proofs remain primary; code and output are candidate evidence pending review.

## Completed outcome — 2026-09-25 07:51 -07:00

Exactly one invocation completed successfully under the registered 30-second limit; output file completion time was 2026-09-25 07:43:40 -07:00. No assertion failed, no rerun or domain expansion occurred, and no dependency was installed. The local command used the same checker bytes at `/mnt/data/HAWK2/2026-09-25-cr04-HAWK2-02-files/code/check_family.py`, redirecting to the matching local outcomes path. The repository-root command above replays those delivered bytes.

Delivered artifacts:

- [Executed checker](code/check_family.py), commit `07616bac7ce8cea14bbbf12d5e86775d910d1cfc`; 8610 bytes; Git blob `da7d1fa6cbc5ee071eb5ce821f3ea893d194b822`; SHA-256 `23b2b71d7d6a5909a3efc1ab381248c56dc69c8bafc6e08d750ce00380ecba42`.
- [Complete original output](outcomes/exact-check.json), commit `6ff73fb69466b1436d7dd50a4509d6cca62b7898`; 6472 bytes; Git blob `62b26cc2289d5e41158f0661d155b51d6ff07be9`; SHA-256 `6c073ef92985473df9d924c5fcfb7f8776065aa005c064e79d6dde178cb7ca59`.

The returned GitHub blob SHAs were compared with hashes of the actual local bytes. UTF-8/control-character and JSON parsing checks passed. The output retains its original classifications and unsuccessful control predicates; it has not been rewritten to make every row a theorem instance.

Terminal counters: **3 rows completed, 9 sample profiles checked, 1 H5 instance passed, 0 source enumerations, 0 roots enumerated**. The explicitly constructed subfamily sizes were computed by the binomial formula, not by enumerating their members. Per-row minimal WOLF horizon was additionally determined by an exact scan over the fixed finite range `1<=q<u`; it changed neither the three-row domain nor the sampled profile count. The decimal delta fields are diagnostic only and are not used by any assertion.

| `(n,u)` | `R,M,c1` | Terminal gap `d` | Registered `q` | Exact WOLF threshold at q | Interpretation |
|---|---|---|---|---|---|
| `(65,41)` | `7,5,14` | 9 | 2 | fails | Useful nonrejecting control: least passing q is 8, and 9 does not exceed 3*8. No H4/H5 exclusion is inferred. |
| `(485,306)` | `48,38,105` | 77 | 24 | passes | Below H5's u>=1024 range, but the exact general H4 hypotheses pass; subfamily size 35,345,263,800. |
| `(24727,15601)` | `2428,1987,5408` | 3903 | 1299 | passes | Full stated H5 instance; subfamily size binomial(1987,993), a 1982-bit integer. |

Every listed row passed the sufficient per-record G1/G17/G18, root-loss-data and selected-prefix controls, with G25 at the declared root class. That does not assert a tuple-conditioned R1 witness. The 306-row's stronger H4 interpretation is a later analytic consequence of already produced data, not a retroactive change of H5 or a second search. Independent semantic review of HAWK2-H1/H4/H5 and their source composition remains required; a successful same-author run is not that review.
