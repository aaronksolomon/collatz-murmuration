# ELM7/01 bounded native B-admission run record

Date: 2026-10-24 (America/Los_Angeles).
Owner: ELM7, active FR07 invocation.
Status: PREREGISTERED; no outcome claimed in this entry.
Authority: the maintainer's active ELM7 invocation and FR07's standing bounded
connected-GPT theory-support allowance. No installation, external job,
Lean/Lake operation, additional row or additional selected length is authorized.

## Named mathematical question and exact domain

ELM7/01 (E7.17–20) supplies positive whole-trim partition-exit lower bounds
through the global captured-B budget except selected lengths 12 and 13.
Replace the formal B-word repertoire there by the number of captured residues
that actually fall below the inherited numerical source ceiling.

Only ell=12 and ell=13 are evaluated. At each length B has r_B=41-ell,
R=41, E=65 and positive-gap composition of 24 into ell positive parts.
There are exactly binom(23,ell-1)=1,352,078 literal words per length,
2,704,156 total. The actual following A has maximal initial one-run
r_A=53-ell. For each complete literal B word w compute exactly

    gamma = [3^(-41) * (2^65*(2^(54-ell)-1) - rho(w))] mod 2^(120-ell).

The predicate is 0 < gamma < 2^85. This larger necessary word class retains
every actual nonterminal B source in any original trimmed height/cell group.
A surviving local residue is not an original selected source or a full A tail.

Baseline: ELM7 work first publication 582640d534312233df4e224210a836807cf51330;
FR03 d8d37cefd34418db592c8c6b9101618cac0e3e46;
FR04 7a71a7c90c2973d10769afacb71fe3ffbb05c642;
MAPLE7 initial d7d9ce284aa50f19313593a5abb438586aa57af1;
ASH7 inspected 45768046d615725c20cfb725608539c571064e9b,
its exact next-run formula only. Its selected20 enumeration is neither rerun
nor imported as evidence for these two lengths.

## Controls and evidence

The producer enumerates all cut subsets of {1,...,23} of size ell-1,
in lexicographic order, using a closed affine numerator formula.
An independent checker will enumerate the same two composition domains by
recursive gap composition and a direct affine recurrence. These are two
implementations on the identical preregistered domain.

Required controls: complete count equals the binomial count; prefix exponents
sum to65 over41 edges; the stated source congruence holds; exact native replay
of every subcap candidate and each new minimum, plus first/last controls,
checks all B valuations and the maximal following A one-run. The independent
checker verifies its own minima/candidates by exact native replay and compares
complete counts, minima and the complete admitted-source records. No random
sampling or probabilistic numerical arithmetic is used. Integers are arbitrary
precision. The compact reproducible code, all surviving source records,
extremal witness words, checksums, streamed counters and final output are kept.

The producer streams progress/checkpoints every25,000 words, before the next
chunk, with elapsed time, current count, best residue and retained-candidate
count; output is flushed. Every admitted candidate is appended/flushed as it
is found. A crash/timeout preserves those files and gives no exhaustive claim.
The checker must provide comparable progress and partial preservation.

## Resource ceilings and commands

Runtime: Python 3.12.14 in the supplied environment; standard library only.
Per implementation: at most300 seconds elapsed,256MiB address-space limit,
exactly the two listed lengths, and at most2,704,156 complete words.
No automatic retry or domain expansion. If a code bug is identified, preserve
the failed artifacts, document the correction here and rerun the same domain
only after checking that it remains inside the total600-second series budget.

Working directory:

    /workspace/scratch/6893355da569/elm7/2026-10-24-fr07-ELM7-01-files

Producer command:

    python -u native_b_probe.py --out producer

Independent checker command:

    python -u native_b_check.py --out checker --producer producer/native_b_summary.json

Connected-platform detachment equivalent: launch each command with
subprocess.Popen(..., start_new_session=True), redirect stdout/stderr to
its own launch.log, record PID, and retain streamed JSONL files. Inspect
checkpoints with read-only commands while work continues. No attached-only
or silent probe is used. The script's own elapsed ceiling bounds the run.

## Outcome routing

1. Few or zero admitted residues: retain every candidate and the exact
   minimum, then substitute the admitted count for C_B in the already
   proved path inequalities. Any finite theorem awaits independent
   implementation agreement and exact-destination review.
2. Too many admitted residues: preserve the full necessary candidate set
   and report that the numerical screen fails this named discriminator;
   the next condition is its actual A tail/common-root/ARR attachment.
   Do not enlarge the length panel.
3. Failed completeness, congruence, native control or implementation agreement:
   preserve partial/failed outputs, state the exact mismatch and claim no
   finite result. Analytic E7-B/C/D results remain separate.
4. Resource limit before completion: retain completed counts, candidates,
   minima and code, mark partial and make no exhaustive inference.

## Publication and preservation

This matching directory is the sole run record and artifact home for ELM7/01.
Publish exact producer/checker code and compact final JSON/JSONL/log evidence
needed for reproduction through the permitted GitHub Contents route.
No output is discarded as “uninteresting.” No raw-code artifact is treated as
independent canonical adoption; Codex integration/reproduction remains separate.

Actual commands, PIDs, hashes, counters, outcomes and publication receipts
will be appended below. This preregistration entry remains unchanged.


## Launch adjustment — no research evidence from the first launch

The published producer was launched through subprocess.Popen with
start_new_session=True, reporting PID6. The initial producer/launch.log remains
empty and no events, checkpoints or data were created. The attempted process
check was unavailable ("fatal library error, lookup self"). No continued
execution of that child was verified. This attempt supplies **no mathematical
evidence**, consumed no recorded enumeration, and its launch.json/empty log
are preserved.

Use the platform-managed exec session as the connected detachment equivalent:
launch the unchanged producer with an early tool yield while the process
continues under its returned session ID. Streamed files and logs remain
mandatory. The same domain and300-second producer ceiling remain unchanged.

Adjusted producer command:

    python -u native_b_probe.py --out producer_retry

Redirect to producer_retry/launch.log. The independent checker receives
--producer producer_retry/native_b_summary.json. This is an execution-route
repair, not a mathematical code or domain change, and remains inside the
600-second total series ceiling.


## Producer completion — independent check pending

Published preregistration blob08c62492c2fe0ef4b999bd15a61b1df4bdd07d1b;
published producer blobeea7d8eea3b5f8cd0ea22b1ed92dfb02f3ea2784,
SHA-256ae2b10c4cb19e4097ff39b75ca1108afe22ba06133c67daa4f8dcf1d83ec9efa.
The platform-managed session57998 completed with exit code0 in4.12seconds.
It evaluated1,352,078 words at each of12 and13,2,704,156 total.
Both admitted counts were zero. This is author-computed evidence pending
the separate checker; the source minima, attaining words, exact native
controls and complete residue-sequence hashes are in the summary.

The initial producer/launch.json and empty producer/launch.log are retained
as the unverified first-launch record. The successful output directory is
producer_retry, with all events, candidates, partial checkpoint, final
summary and log preserved.

Nonauthor auxiliary /root/connector_source_audit wrote native_b_check.py
before inspecting the producer or its outputs, using recursive positive
compositions and direct affine recurrence. Checker SHA-256:
698180fef7653a27f4dd46159e105178fc3ef9ea62466db9f3fad74a7397a41c.
The checker has passed syntax inspection only at this entry. Root will publish
it, then launch the exact registered command with the adjusted producer path.
Its result will be appended separately. No expansion of the domain occurs.



