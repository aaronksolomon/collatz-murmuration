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
