# Completed LYNX2/02 evidence and publication receipt

Date: 2026-09-26, America/Los_Angeles. Scope: the preregistered SAME-row H<=2 discriminator and its explicit positive certificate; not a new-row census. Independent semantic review of CW1–CW3 remains pending.

## Chronology and actual scope

The [run plan](../run.md) was publicly committed at `558bcf32d27ad893499d72bcfd92041429b666f5` before research execution. The integer outer graph ran on (65,41), H<=2, g=1,2,3 at 08:26:43 -07:00. It covered 162 root/terminal pairs, 54 first-rise entries, 281 reached states, 1437 candidate transitions and 330 admitted edges, producing eight closed local paths. It used 42 cached transitions and about 0.063 seconds. These are discovery counters, not premises of the positive CW1 theorem.

The complete-profile/histogram stage inspected all eight paths, with 1068 full profile combinations, in about 0.104 seconds. It found two candidate paths at root383, with rises {1,3,11} and {1,3,18}; only the former was developed into the principal independent-implementation certificate. The plan said stop after the first verified full witness; the discovery loop finished its eight already-retained paths before detailed standalone verification. This sequencing difference is disclosed; no numerical limit, row, height or path count was expanded. No LP call, dependency installation or external job was used.

The standalone verifier imports no discovery module. On the three-profile explicit input it completed118 exact checks at 08:34:31. On the five-profile interior member it completed156 checks at 08:38:55. Both include full R1 conditions, physical-word checks, complete deterministic-carrier nonrealization, and diagnostic checks of an OMITTED second-generation cap. They are separate implementations by the SAME author, not independent mathematical review.

Input JSON was then losslessly compacted. The verifier was rerun on these FINAL input bytes at 08:45:14, before publishing the corresponding output/input hashes. The earlier outputs are preserved in the local research archive as representation history. This replay changed timestamps/input digests, not any mathematical field. The planned independent negative-graph/local-panel audit was not needed for a positive theorem and was not executed; no completeness acceptance for the H2 search is claimed.

## Publication and correction record

The early candidate receipt was published at `5dfb4436be0a1adae9ed15a73abb857cfdc34e73`. The primary exact input, unchanged executed verifier and full verification output were committed together at `a0054b306670de4e93354debd1aea4d8ca5929da`; all three returned Git blob hashes match the intended local bytes. The [full CW1–CW3 proof](periodic-r1-witness.md) was published at `e06e7fb168f383b079231ec7654ed1b175df70ee`.

**One artifact transcription error was detected and corrected.** The first separately published INTERIOR input at `77a35d1033467f81f3abcaf780ebf26ed74ce48e`, blob `c6778e3d9325ebdec402df087d2ba850b294a4da`, mistranscribed the last two profile arrays. That was not the executed input and must NOT be used. It was replaced at `6e996ee82ab8b8492060eb94201c81ef320cc44e` by the exact previously executed/verified local bytes, blob `3aef50c0808629ddb57d9f092a8fd1c272380401`. The primary three-atom CW1 input/output, mathematical formulas, actual local execution and all proof claims were unchanged. Git preserves the rejected publication version; this receipt identifies it rather than hiding it.

Other rejected publication operations were optimistic-concurrency conflicts; no force update or overwrite of another agent's row was performed. Unattached attempted commits do not count as delivered publications.

## Reproducibility map

| Published artifact | Verified Git blob |
|---|---|
| [Primary exact input](../data/candidate.json) | `124e4c92415925431a493434be026816a46347ad` |
| [Executed standalone checker](../code/verify_periodic_witness.py) | `8eed5bb3b0088ec59cd0a70e05395fadf3a2d11b` |
| [Primary full output](../data/witness-verification.json) | `e4d9d356856c0ab16c1077b83cbf94bf25b95d00` |
| [Fiber identities and parameter box](../data/fiber-certificate.json) | `4e737a4892125fe542fae4aa867e95c707f725df` |
| [Corrected exact interior input](../data/interior-candidate.json) | `3aef50c0808629ddb57d9f092a8fd1c272380401` |

Checker SHA256: `53c5c1612f3a7b8a9d4d9277ffc466e96e840b5b2cecfe6330ed285182f3503b`.
Primary input SHA256: `f48c8721474b3642b5f0ecef4087a52102e071ec7d1f4902edf37a00e06544d1`.
Interior input SHA256: `dbb4aa4dc22b868fdfc814b08ce0e5f3abbb686f37a6323e4d7346d9aff25529`.

Replay from the matching files directory, with assertions enabled:

```sh
python code/verify_periodic_witness.py --candidate data/candidate.json --output /tmp/cw1.json
python code/verify_periodic_witness.py --candidate data/interior-candidate.json --output /tmp/cw1-interior.json
```

Expected results: PASS118 and PASS156 respectively, root383, zero deterministic profiles with integer roots, and the two displayed S2 diagnostic failures. The programs need only the Python standard library. Timestamps vary; exact mathematical fields must agree.

The maintainer's research archive additionally preserves both executed discovery programs, their complete outputs, the full interior verification output, earlier representation outputs, and a compact proof/readme. These discovery artifacts are LOCAL-ARCHIVE evidence, not claimed published Git files or prerequisites for the positive certificate. Their executed code SHA256 hashes are `8ea044d91c7876ca59b56c7867ea43b648e1a21a42fe3883abc9249b56962b4c` (multilevel return) and `8dc93eb2082a496629f5cb277613720ae4de50ea06775940579267ba025d8625` (complete source lift). The final interior output SHA256 is `624bd705d0c38adf719161a615e61c2d120f01f043b48cd576b51a1e35ac1e21`.

## Review boundary

The necessary independent audit is semantic: check the frozen old-clause ledger, source/tuple identity, complete seven-profile carrier and absence of an already-imposed rejection gate. Running the author's checker alone is useful but not a substitute. The current false-admission claim is author-proved with exact reproducible evidence; no independent acceptance is presumed. LA1–LA4's separate peer review does not transfer automatically to this new H2 witness.