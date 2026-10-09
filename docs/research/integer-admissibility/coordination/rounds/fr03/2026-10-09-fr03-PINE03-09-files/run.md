# PINE03/09 — preregistered bounded original-row integer test

Date: 2026-10-09 (America/Los_Angeles). Agent PINE03; immutable claim PINE03-20261009-c57009c4c1040587198b599693ea9e8b.

Authority: 2026-10-09 FR03 local AGENTS resource amendment (blob bfe8acfc4808d3c6be78480e322c525c398ca2b1) and FR03 board maintainer next-resume update. This is supporting **bounded computation** for a specific theoretical joint integer/word/reset connector; frozen FR03 science and selected ARR population are unchanged.

## Theory question and exact scope

Test PINE03-S4.6's renewal-blind 3-adic terminal fingerprint on the genuine fixed frontier row, not a toy row:

(n,u,z)=(217976794617,137528045312,80448749305).

Choose one sharply delimited **candidate** actual ARR reset subtype: common following positive length ell=42, total positive excess Q=5. Enumerate **all** 42-position excess vectors with exactly one or two nonzero coordinates and total 5. This is 42+4*binom(42,2)=3486 words. For each d use the *actual complete positive-run* recurrence, and the original ARR cone's r_min=ceil((2ell+5Q-29)/3)=27. The preceding zero run may have any integer 27<=r<=47; retain the inherited ARR c=3^(r+ell)/2^(r+2ell+Q)>1/64 condition.

Define E=2ell+Q=89 and positive-word numerator rho_plus(d) from PINE03-S4.2. The necessary same-witness endpoint congruence is

2^E X_w ≡ rho_plus(d)-3^ell (mod 3^(ell+r_min)),

with strict physical endpoint size

1<X_w<1+3*2^111*(3/4)^42,

and physical floor min X_i>=2^71 on all realized edges. The modulus exceeds this endpoint upper bound, so each complete word has zero or one candidate endpoint. For surviving residues verify actual reset parity X_w≡3 mod4; integer inversion to X_s; actual r-step exponent-one predecessors; **all 42 exact positive exponent valuations and integer transitions**; source and intermediate floors; the scale c>1/64. Record a source/endpoint witness if all local gates pass.

This is a test of **actual common integer, complete word and reset endpoint attachment**. It does NOT check canonical root/head selection, exact PI fine phase, membership in the original ARR heavy selected population, required incoming multi-change genealogy, shared interpacket paths or cyclic closure. Passing the local test is not a cycle; failure of all 3486 is only a finite support<=2, Q=5, ell=42 subtype exclusion. Absence in this family cannot restrict all high-Q words or the lower-length branch.

## Command, environment and limits

Run with standard-library Python 3 available in the provided Linux container; no network, installation, external compute, paid jobs or database access:

    python3 /mnt/data/pine03_fr03_09_probe.py

Hard fixed domain: 3486 word candidates; at most 21 candidate r values each; at most 42 positive edges per candidate and r; max word length 42; no recursive/unbounded searches. Source-code environment: Python 3 standard library, integer arithmetic only. Expected runtime well below 45 seconds; if runtime or memory unexpectedly exceeds 45 seconds / 200 MB, stop and report incomplete. Deterministic index order and 500-word progress checkpoints. No randomized draws.

Local output: /mnt/data/pine03_fr03_09_result.json (summary, exact counters, any local witnesses, first failure classes). Commit equivalent source and complete result/counters into this owned -09-files directory and publish a PINE03/09-work analysis. Any strict machine-level factual conclusion remains finite computational evidence needing independent code/semantic audit.

## Predeclared outcomes and next tests

- **None survive even the endpoint congruence + physical upper bound:** exact finite necessary-gate obstruction for this 3486-word method class; broaden to 3-support excess words at same ell/Q or another ell only after a new scoped prerecord.
- **Some endpoint residues survive but no actual block:** record earliest failed parity, integer zero-run, positive valuation, state-floor or scale gate, and broaden to the first genuine missing attachment.
- **A genuine integer complete local block survives:** keep exact source/endpoint/word/r as falsifier against simplistic word-local exclusion; test source canonical root/phase and selected ancestry on the same integer, not independently chosen representatives.
- **Inconclusive execution/error:** preserve traceback, counts and exact stopping point without inventing negative evidence.

No claim of random-cycle likelihood, all-word exclusion, fixed-frontier cycle exclusion or method-class impossibility from a finite sample.
