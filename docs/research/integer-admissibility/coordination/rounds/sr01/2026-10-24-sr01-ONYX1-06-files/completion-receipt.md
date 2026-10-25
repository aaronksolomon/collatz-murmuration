# ONYX1/06 — Completed bounded evidence and reproduction receipt

Author: ONYX1. Date: 2026-10-24 America/Los_Angeles.
This appends final outcomes to [run.md](run.md) and [phase-b-recovery.md](phase-b-recovery.md), preserving their prospective instructions and original outcomes. It does not change the target, horizon or review identity.
Status: **all selected numerical phases and author validation complete**. No background work.

## 1. Primary candidate certificate

The strongest selected conclusion is the O6.3/O6.4 earliest-branch exclusion in the parent work, not a full-row certificate. The exact native set

```math
E64={605<=x<=68052: x=3 mod4,3 does not divide x,
      2^k<3^a_k(x) for every1<=k<=64}
```

has70 members, minimum spacing48. The complete ordinary-integer domain has11242 members. A prefix-free2077-leaf certificate covers it:2007 coefficient-contraction leaves cover11172 roots, and70 length64 leaves each cover one expanding entrance. The leaf stream SHA-256 is
`5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8`.
Raw leaf bytes141198; lossless gzip8831 bytes. The two closest retained integers are40655 and40703.

The actual earliest branch would require two distinct members m,c of this set with c-m<=24, by its reviewed first-hit/canonical coverage and exact m<=68028 bound. This is the rejecting conjunction. Other branches and the full-hit c=m case are not covered by that contradiction.

The [self-contained author checker](verify_gap_separation.py) has verified Git blob
`6fa5e761d78b2007acc97dbc9ad0da48f408653e`, SHA-256
`b68153d8e6b15911ab455584bfa038d34772d3bab9e380fd24ddaac4d602b0db`.
It can reconstruct the entire finite proof without any other file, validate the prefix-free cover and its counts, recompute the stated scalar premises and reject deliberate bad count/word controls. Its [receipt](author-gap-verification.json) has SHA-256
`eba90625e85873f055485c8174b6291692edb567d858edb269b2cf2ba6c5d22b`.

```bash
python verify_gap_separation.py
# Explicitly rebuild the same proof even when the optional leaf file is present:
python verify_gap_separation.py --reconstruct
```

Run without Python optimization flags. No package installation is needed. If `expansion-leaves.jsonl.gz.b64` is present, default mode validates those exact compressed leaves; otherwise it reconstructs them. Its independently structured parity-word/inverse-address reconstruction uses47327 prefix nodes, not a third-party reviewer identity.

## 2. Phase A: synchronized same-cut forest

Original family:44952 labeled(d,m) pairs, six gaps4..24, minimum605..68028, fixed N485/A306. BASE and JOINT both completely reject it. BASE12174 nodes, last boundary61; JOINT6316, last58. JOINT removes44415 labels from non-singleton nodes and537 from singleton nodes. The prescribed cut improves compression but is not needed for exclusion.

Producer totals:19791 weighted cap terms,18490 nodes,36956 symbolic affine updates; no per-root native trajectory loop. Exact full forest is3794075 bytes with SHA-256
`3c2fdc2878e07ce9dd090e3dd0f46d9083ff2c2fc859b8b56c6cd90b513714d9`.
The separate author checker validates every node,36980 inverse addresses and count conservation, including two negative controls.

The full comparison forest, producer `synchronized.py`, `verify_certificate.py`, summary, compact summary, receipts and logs are in the execution bundle. They are not all asserted to be committed in this repository. The primary spacing proof deliberately does not require those unpublished comparison inputs.

## 3. Phase B: output failure and exact-frontier recovery

The first geometry-only run stopped at its conservative output guard, with39056 complete records and4128849 bytes. No completion claim was drawn from that failed launch. The original source, traceback and partial stream remain in `failed-phase-b`; the large partial stream is losslessly gzip-compressed and can be recovered byte for byte.

The preregistered recovery took only318 nonempty unprocessed singleton children at depths39/40, skipping319 independently empty children. It never extended beyond the original64 boundary or added a new root. Completed producer counts across failed and resumed work are43191 nodes and43827 symbolic updates, including318 frontier-map reconstructions. The resumed lifted-residue tests number7634. All are below the declared cumulative ceilings.

Failed partial SHA-256 before compression:
`711d6d854ada6b39f5823a47b5628d49bdc3117003ca921d6437c60c88ab942f`.
Continuation raw SHA-256:
`a98bdb3dd6f56c424045e0142656c4745f542fdd8ad5984152f90c30259ca5ef`.
Recovery source SHA-256:
`ab4b7e6992c7b56989bd1594b69c6b2a154b48a6f23239b13f2a606382936647`.

The standalone author's full reconstruction and the earlier data-only leaf validation are separately preserved in `verification-history`. Their work is validation in addition to the producer counts, not hidden producer work or independent noncoauthor acceptance.

## 4. Environment and reporting corrections

Executed Python was3.13.5. The Phase A summary reports elapsed0.466856491 seconds and process peak129156KiB; the final progress timestamp0.482335 includes output hashing/writing, and the outer shell peak was132868KiB. The earlier3.11.8 label in run.md was a transcription mistake and is superseded by the correction already preserved in phase-b-recovery.md. None of these timings is a theorem of general efficiency.

A publication-only update erroneously supplied a commit SHA instead of the current blob SHA and an empty placeholder content. GitHub rejected it with409. A fresh read verified the entire run record unchanged; the correct append used the fetched blob. This failed request altered no file, proof or evidence.

## 5. Review and scope

All new code/receipts are ONYX-authored. Different implementations and source-independent inverse checks are useful author validation, not a fictitious noncoauthor signature. A peer must separately challenge the complete branch inclusion, both-root E64 necessity, prefix-free domain coverage and exact numeric separation. The independent acceptance of older branch bounds is explicitly reused, not expanded to this new certificate.

The new analytic addendum makes no further run: a determinant-Delta budget permits at mostDelta greedy first-hit blocks; on this row the return after a proper first hit is itself first-hit. Its unconditioned upper bound is already absorbed on early branches, which is recorded rather than claimed as an additional rejection. New analytic quantifiers also require their own reviewer verdict.

The bundle preserves all original failed and successful sources, exact raw data, compact leaves, logs and author receipts. No enlarged row, next branch, deeper native horizon, full carrier census, external job, installation or Lean/Lake check occurred. Selected bounded questions have outcomes; the remaining root classes are not silently discarded.
