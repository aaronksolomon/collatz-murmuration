# PACG1 fixed-fixture and integration-validation receipt

Identity PACG1; token `PACG1-7b17961d-4e8c-4a61-96a6-b0e54d9b8cc8`.
Source baseline `69b2f398e7404b25520fcb32ecdde15b2452ebca`.
Authority: maintainer-requested CR11 prune/audit/consolidate/generalize phase. This is a fixed validation, not a research search or replay of the source panels.

## Preregistered before execution

Original preregistration commit: `8bbf7761ad1e1cd9e4fed3057409b155fdbe831a`.

Environment: local Python standard library only, exact integers/Fraction/gcd, no network, package installation, factorization service, workers or background job. No repository clone is available in this runtime. Repository provenance checks are supplied for Codex's local checkout and distinguished from checks run here.

Command:

```sh
python3 audit_checks.py --mode fixtures
```

Hard bounds: seven listed word fixtures (largest odd length65), seven listed run-parameter fixtures, three synthetic rational endpoint fixtures, under10000 individual arithmetic assertions, 30 seconds, one process. No parameter expansion, random generation, census, theorem search or prime factorization. On failure, retain the failing row and correct only an identified implementation/transcription error; do not replace the fixture with an easier one. Record any repair/re-execution explicitly.

### Fixed word inputs and required verdicts

| ID | Input | Expected verdict |
|---|---|---|
| ORCA23 | exponents (3,1,1,1,3,2,1), p=23 | D=1909; rho=8993; primitive; all42 proper numerators nonzero mod23; k=1 (S,T,Theta)=(14,19,19); local root0; B=43289/1909<23; global CIS difference1564 mod1909 and70 mod83; reverse rho6023. LOCAL CONTROL, FAILS GLOBAL CIS AND ROOT WINDOW. |
| WAC1 | gaps 110101100011011, k=5 | D=2428309; rho=81810613; remainder1676416; all15 k-factors unique; all15 complementary gcds1. WORD CONTROL ONLY. |
| WAC2 | gaps 1110101011110110111001011, k=8 | D=3550757901661; rho=21440335903453; remainder135788493487; all25 k-factors unique; all25 complementary gcds1. WORD CONTROL ONLY. Primality is a source claim, not tested here. |
| REV47 | exponents (1,1,2,3) | D=47; forward/reverse sums608/47; second moments104788/2209 and110260/2209; REV cleared identity holds. |
| NCD13 | exponents (1,1,2,2,2), p=13 | Direct unit-scope coefficient sums satisfy NCD k=2 relation and REV coefficient; evaluate k=3 identity only when its A=0 premise holds. |
| NCD13R | exponents (1,1,2,2,2) repeated13 times, p=13 | A=0 mod13; NCD k=1/2 singularity, weighted adjacent-pair balance and k=3 identity hold. Nonprimitive calibration, not a target survivor. |
| NCD11 | exponents (2,2,2,2,2), p=11 | A=0 mod11; same NCD identities hold; one-letter/repeated calibration only. |

### Fixed AFAR inputs

(A,B,C) = (0,1,4), (1,1,4), (2,2,4), (3,1,4), (1,3,5), (0,2,5), (0,1,1).
For every row, compare the directly composed numerator with AFAR.3 and AFAR.4 and verify rho congruent to 3^(C+1) R_(A,B) modulo D. The first six have D>0 and 0<R_(A,B)<D, hence fail integer admissibility. The last has D<0 and tests only the algebra; no positive-target conclusion is permitted.

### Synthetic endpoint inputs (NOT Collatz word controls)

1. P=11,Q=5,A=11,B=11/5: P=BQ, x=B is nonintegral, canonical R=0 and m=-1. Expected: the weak reconstruction threshold does NOT by itself imply the strict residual range. This challenges only the abstract equality-endpoint inference.
2. P=5,Q=1,A=5,B=5: integer x=5, canonical R=0, m=-1. Expected: weak P=BQ does NOT by itself give the canonical-representative converse x integral =>1<=R<=B. The forward implication remains sound.
3. x=3/2, y=4, interval[3/2,4], modulus5: denominator-times-width=5 and q*y-a=5. Expected: equality at the general CLOSED-interval uniqueness threshold permits distinct rational/integer representatives. The proposed general theorem uses a strict inequality.

## Repository-side validation, not executed here

```sh
python3 audit_checks.py --mode repo --repo /path/to/Collatz_Project
```

The read-only checker verifies pinned source blobs/tree, enumerates every baseline CR11 file, labels unmapped files unassessed, and reports changed sources and new post-cutoff files. Claim blockers reside in the manifest. It does not edit canonical files, declare mathematical promotion from a successful hash check, or fetch from the network.

## Completed outcome

**One fixed-fixture execution; 77 assertions, zero failures, zero search nodes.** All seven word rows, seven parameter rows and three synthetic rows passed their registered checks. There was no repair, retry, input substitution or expanded search. The registered resource envelope was respected.

The NCD13 centroid is1, so its k=3 A=0 implication is not exercised; the report marks that premise false rather than inventing a passed implication. NCD13R and NCD11 exercise the zero-centroid formulas. No generic nonvanishing statement follows from these fixtures.

Artifacts:

- [audit_checks.py](audit_checks.py), Git blob `e3777e17d5cf727bdf7bd6e466e8ebde3e53bc8b`; SHA-256 `6455004d5d02be76f9a71816d47d3fddca301281d3c88ff56b12e08252c283d9`.
- [fixed-fixture-results.json](fixed-fixture-results.json), Git blob `83624c1a49ce133fd704ed4ff9309ba684c32126`.
- [integration-manifest.json](integration-manifest.json), Git blob `bc60b3f699177aa1cab608c5064d007bfcac2319`.

The repository copies of the script and both JSON artifacts were checked against locally generated Git blob hashes. The retained JSON is compactly serialized; its parsed contents are identical to the local evidence/manifest. Compare rerun JSON semantically, not by whitespace.

The full repository mode was not run because this runtime has no local repository checkout. That limitation is not a claim that the source checks passed. Codex must run that mode in its actual checkout and reconcile every reported source delta before canonical integration.

DMF/G01 in PACG1/02 was developed analytically and is not a new computational result of this run. Its author proof and the scope of its classwise example remain subject to independent review.

State: **completed fixed validation / awaiting-resume with the parent handoff**. No process continues after this receipt.
