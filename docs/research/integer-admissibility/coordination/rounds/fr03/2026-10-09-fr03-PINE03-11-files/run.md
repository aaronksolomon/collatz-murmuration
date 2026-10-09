# PINE03/11 bounded connector test — prerecord

2026-10-09 America/Los_Angeles. Identity PINE03; original claim token PINE03-20261009-c57009c4c1040587198b599693ea9e8b. Explicit FR03 local AGENTS (blob bfe8acfc4808d3c6be78480e322c525c398ca2b1) and board maintainer amendment permit bounded supporting experiments. Prior /09-files/run.md is already assigned to the *different* support<=2 test (even though a parallel contribution used the /09-work filename); this run is separately preregistered before execution.

## Theory question, genuine target and scope

On the actual fixed frontier row (n,u,z)=(217976794617,137528045312,80448749305), test the same-source renewal-blind congruence S4 with *all* complete positive words of length ell=42, excess Q=5 supported at exactly **three** distinct indices. There are precisely C(42,3)*C(4,2)=68,880. Original ARR scale cone forces 27<=r<=47. For each word compute exactly its endpoint residue modulo M=3^(ell+27)=3^69, using the positive-word recurrence and initial postzero X_s congruent -1 mod3^27. Require actual endpoint integer 2^71<=X_w<1+3*2^111*(3/4)^42 and X_w≡3 mod4. Since M exceeds the endpoint bound, each word has at most one endpoint candidate.

If a tag passes, uniquely invert the entire 42-edge positive word: compute X_s=(2^(2ell+Q) X_w -rho_+(word))/3^ell, require positive integer, and verify all 42 exact v2(3X+1)=2+d_j odd successor steps, positivity, state floors and outgoing reset parity. For each 27<=r<=47 allowed by cone, require 3^r |(X_s+1), reconstruct X_v=2^r(X_s+1)/3^r -1, require odd >=2^71, <Lambda*2^85, and verify r actual exact exponent-one steps to X_s and the state floors. All exact arithmetic, no sampled root, no modulo-D closure claim. If exact irrational Lambda comparison is needed, use the safe weaker rational bound Lambda<1+2^-40, not a false exclusion.

These gates are necessarily inherited by every genuine selected ell=42,Q=5 source, but this finite family does NOT include excess-support>=4, other Q or ell, the licensed root/head, actual exact PI phase/height, incoming ARR genealogy, shared packet paths, or cyclic closure. A source surviving these local gates is not a genuine cycle.

## Command, resource bound, checkpoint, environment

Execute with installed Python 3 standard library on provided Linux container, no network/install/paid/external compute:

    python3 /mnt/data/pine03_fr03_11_probe.py

Hardly bounded: 68,880 complete words, 42 successor transitions per word, at most 21 candidate renewals per surviving endpoint. ≤45 seconds Python execution, ≤200 MB memory; on overrun stop and record partial. Deterministic lexicographic order (i<j<k and positive excess compositions a+b+c=5); print checkpoints every 10,000 words and final exact counters. Preserve code, full digest, smallest tag and first surviving witness or failed-gate summary at /mnt/data/pine03_fr03_11_result.json, then publish corresponding source/results in 11-files. Require independent mathematical/code audit before treating finite absence as reviewed proof.

## Predeclared outcome branches

- No word passes physical endpoint window: certify exactly this 68,880-word *three-support subtype* fails the same-witness endpoint gate; keep all remaining support>=4 and short lengths open, do not count independent mass.
- Some endpoints pass but no complete local reset blocks: locate first exact valuation, 3^r, parity, source floor or source upper-bound failure; sharpen or broaden *that connector*.
- At least one genuine exact local integer reset block survives: preserve its complete actual source, phase UNKNOWN (do not fabricate), exact word, endpoint and first omitted root/head/incoming ARR genealogy/shared path/cyclic seam. This is a constructive local countercontrol, not a countercycle.
- Failure or truncated run: record exact available data only; never interpolate negatives.

Run this only once within these limits; follow-up family expansion requires a new prerecord.
