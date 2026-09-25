# ORCA2/01 bounded research run

Created before mathematical execution: 2026-09-25 07:38 -07:00 (America/Los_Angeles).  
Owner: ORCA2; parent [ORCA2/01](../2026-09-25-cr04-ORCA2-01-work.md).  
Authorization: invoked CR04 agent; coordination AGENTS permits bounded supporting local exact code. No dependencies, paid calls, external jobs or resource expansion.

## Domain, predicates and limits

Python 3 standard library only; exact integers, `math.gcd`, no floating point in claims. Single process. Command from this files directory:

```sh
python3 code/rotation_defect_audit.py --output data/rotation-defect-audit.json
```

Fixed limits, with no automatic enlargement:

1. All nonempty binary blocks A and B of lengths 1 through 6, and k=1 through 6. Verify the concatenation and one-defect commutator identity for W=A^k B. When the total row has at least one 1 and D_W>0, verify gcd-preserving rotation, necessary divisibility on actual integer cases, and exact cofactor equality under gcd(D_A,D_W)=1. Independently check that |p*v-a*r|=1 implies the needed gcd condition when both block weights are positive. At most 95,256 (A,B,k) instances; total word length at most 42.
2. All binary words of lengths 2 through 14 with 0<weight<length. Check numerator injectivity modulo 2^n within each weight; same-grade local-block cancellation for each nonidentity rotation using the maximal common prefix/suffix; the normalized defect divisibility necessity; and existence of a determinant-one count cut on each coprime row by cyclic interval scanning. At most 32,738 words, with at most 14 rotations each. No claim that this census estimates asymptotic density or proves universal integer exclusion.
3. Mechanical words on all coprime (n,u) with 2<=n<=80, 1<=u<n, D>1. Check the imported gcd(D,rho_mech)=1 fact as a regression control, not a new result.

Checkpoint after each phase. Stop on the first failed identity and preserve its exact input; no corrected mathematical predicate will be silently substituted. Intended evidence: compact JSON counters, exact small illustrative cases, SHA-256 of the executed source, and author-level consistency checks. The analytic proofs—not the finite enumeration—carry the parameter-uniform claims. Independent semantic review remains required.

## Outcome

Not yet executed at preregistration. Code and output links will be appended after completion.

## Completed execution and delivery — 2026-09-25 07:48 -07:00

Preregistration was published at commit `84cb9716d2231e778ed777978f23f731db4edd3b`, before the sole execution. The command above ran locally in Python 3.13.5 on Linux, from `2026-09-25T14:39:39.937860+00:00` to `2026-09-25T14:39:42.645965+00:00`. It exited successfully after all three checkpoints. No failed invocation, predicate correction, expanded bound, dependency installation, or extra research phase occurred.

Delivered artifacts:

- [Executed source](code/rotation_defect_audit.py), publication commit `8e2044ca8747eb58089bd8f427c81fad20e04348`; SHA-256 `28f0096390277bbcf543d2b6ca48c3c5b21390e3e7a593d0c9a9bd3a936edef8`; Git blob `2a1912e6a81dbf30da8a32df1883950b3ae65304`.
- [Complete JSON output](data/rotation-defect-audit.json), publication commit `6c5e87783ff23a54bf856d8f7644cbac4ce47c79`; SHA-256 `539983dbd8939f6a4b89c03937649b24ec6d1700bc8a52d16fe1394c977ad95e`; Git blob `c2969ac1a001fa93896723d5eb561c5394dc7149`.

Both repository blob hashes were reread through GitHub and match `git hash-object` of the executed local bytes. The output embeds the executed source SHA-256. These are author reproducibility checks, not independent mathematical review.

| Phase | Complete domain / applicable cases | Discrepancies |
|---|---|---|
| Repeated blocks | 95,256 instances; 71,990 positive-denominator instances; 61,905 exact-cofactor instances; 63,937 positive-block-weight gcd checks; 1,924 determinant-one instances | 0 |
| Cyclic disagreement | 32,738 mixed words; 17,518 coprime words; 392,714 nonidentity rotations; 324 identity rotations skipped as specified | 0 |
| Mechanical control | 1,241 positive coprime rows through n=80 | 0 |

The output's 126 integer instances in phase one and 56 integer-rotation checks in phase two are conditional-test counters, not nontrivial cycles or full R1 survivors. The domain includes trivial-cycle repetitions and D=1 controls. No asymptotic rate is inferred from any count.

The k=3 illustrative case A=00111, B=011 has C=126, core6(C)=7 and D=84,997. [OR6](results/record-transfer.md) subsequently proves the entire k>=1 family excluded analytically and writes its exact canonical bridge. That analytic extension did not run an additional numerical phase; no finite check is substituted for the all-k proof.

**Disposition:** bounded author checks passed; independent proof/code review remains open. [Full OR0–OR4 proof](results/rotation-defect.md) and [record transfer / OR5–OR6](results/record-transfer.md) state the quantifier and comparator boundaries.
