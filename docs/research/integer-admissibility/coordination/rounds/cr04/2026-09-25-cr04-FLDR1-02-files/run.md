# FLDR1/02 bounded verification record

Prepared before research execution, 2026-09-25 (America/Los_Angeles).
Authority: maintainer requested CR-04 verification and selective integration preparation.
Baseline: 80af0183e1b98b7a34823ff3cc6d5a71084d4449.

## Fixed verification scope

1. Replay RAVN2/04's independently authored TC/TP4/TP5 checker, preserving its exact bytes and source Git blob 39c2dc014390ffb1661872f2d865ea1617824e96. No TIGR2 implementation imported.
2. Domain unchanged: first period 3*2^20, head classes 7 and 23 modulo 24, root ceiling 2^30, five rise corridors (1,10,17,25,34,41), and row (24727,15601). Cap 1,100,000 lifted candidates; no root or row extension.
3. Preserve full JSON and stdout/stderr. Compare deterministic fields and residue hash with delivered source evidence. A matching replay verifies that executable's output, not formal proof-assistant certification or every R1 record.
4. Any additional exact checks must be specified here before execution; they are checks of selected derivations, not a new search. No dependencies, external models, services, or paid calls.

Command: python code/independent_prefix_audit.py --output evidence/prefix-replay.json
Environment: existing container Python and standard library; record exact version and hashes in evidence.
Limits: one bounded replay, 45-second process timeout, no optimized Python (-O); fail rather than expand if a discrepancy occurs.
Outcomes: success -> record equality and proof-scope audit; discrepancy -> preserve minimal failing output and withhold dependent promotion; timeout -> retain partial log and mark replay incomplete.

## Execution receipts

Initial registration state: not yet executed; completed receipts follow.

### Prefix replay completed

The unchanged RAVN2 code hash matched before execution. Python 3.13.5 standard-library replay completed successfully: 262144 first-period inputs, 2952 accepted pairs, lifted stage counts 1007616/10848/214/5/0, residue hash 9705bddc934b40ef1cad1798a4c5f2519152c340fa7b3177a64626fd7193ed86, and floor(m_mech)=206178386 at (24727,15601). Zero assertion failures. See evidence/prefix-replay.json and .log. This is FLDR1's replay of RAVN2's independently written implementation, not a third independently written implementation.

### Additional preregistered scope: released-boundary certificate

Before execution, add FLDR1's independently written list-of-K decoder for FOX2-F1. It builds Green coefficients directly at slope 317/200 and verifies the 42-edge shifted word; it imports neither FOX2 nor TIGR2 executable code. Fixed first-rise state period 3*2^19, positive r=3 mod 4 and 3 not dividing r, ceiling 2^30, five corridors only. Final successor condition is f<=1, rather than f in {0,1}; other stages retain f in {0,1}. Cap 2,100,000 lifted candidates. Preserve penultimate traces and exact period-pair digest. Expected counts are an audit target, not an input used to prune the search. One 45-second bounded execution; no expanded motif, row, or root range. A mismatch with FOX2's stated 2015234/21638/418/8/0 withholds dependent acceptance and preserves the evidence.

Command: python code/released_prefix_audit.py --output evidence/released-prefix-replay.json

### Released-boundary execution completed

FLDR1's independent list-of-K implementation completed with 262144 first-period inputs, 2952 accepted pairs, counts 2015234/21638/418/8/0 and no survivors. Its pair digest is d9200e60beaeaca2ee182f1cf35aa2279f37128f4bb2e84dd820b8560954d6ac. The full eight penultimate traces and generated coefficient tables are retained in evidence/released-prefix-replay.json. No FOX2 executable module was imported.

### Fixed analytic-certificate checks, registered before execution

Check only the exact integer inequalities 2^19<3^12, 100*2^65>101*3^41, and 3^5<2^8 used in the selected analytic implications. Check the interval-graph rank identity and the bound on potentially variable corridors on all lists of at most three nonempty intervals in heights 0..4 (3616 ordered interval lists including the empty list). This is a small independent regression of H9's algebra, not proof by finite sampling or a search for R1 witnesses. Do not extend either domain on success/failure. Preserve counts and any discrepancy. No numeric check is a substitute for the analytic proofs in the review.

### Fixed checks completed and delivery boundary

The three named integer inequalities hold. The independent interval-list regression
checked all 3616 registered lists with zero discrepancies. See evidence/fixed-checks.json.
No additional graph size, root range or witness search was performed.

All research checks used Python 3.13.5 and the standard library. The repository's
Python 3.12 environment can run the same compatible code. Nine separate synthetic
installer tests passed (evidence/installer-tests.log); these were mechanical checks,
not research computations or a full repository suite.

GitHub source retrieval succeeded; current tool discovery provided read actions only,
and the container had no usable authenticated Git transport. The completed owned
review and evidence are delivered in a repository-shaped archive, not published by
this invocation. Preregistrations were written locally before execution; no prior
Git commit of those registrations is claimed.
