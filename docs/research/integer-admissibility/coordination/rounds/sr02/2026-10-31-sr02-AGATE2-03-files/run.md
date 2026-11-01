# AGATE2/03 — preregistered connected-window discriminator

Date: 2026-10-31, America/Los_Angeles. Owner AGATE2.
Status: **not run at publication**. Authority: active connected-demand wave;
no new interval, row, root population or native horizon.

## Named question and exact domain

Do actual native-history overlaps reduce the previously proved E64 window
capacities (2,2,2,3,3), once all selected entrances must occur on ONE
least-period 10456 cycle at determinant levels 0,-1,-2,-3,-4?

Input: exactly the 70 integers in AGATE2/01 e64-input.json, blob
1ad48fd8f215bde3d521776d5ebf199e9cf26394, importing canonical SRNP-R3's
coverage rather than reconstructing it. The underlying adopted receipt is
blob 9472ec3c754365fe9c0eee1031b03d1dbf0d1868. Exact byte capture of the
AGATE2/01 input will be Git-blob-hash checked before use.

For each input x evaluate exactly T^a(x), 0<=a<=64, with the native shortcut
map. This is **4480 native transitions on a previously fixed certified set**,
not a new root census and not a longer-horizon search. Preserve all 65-state
histories. Check their stated 64-prefix coefficient expansion as a regression
check, not independent proof of ambient completeness.

For b=0,1,2,3,4 and every supplied source x, form exactly
W_b(x)={y in E64: y>=x and y^665 < 2^(b+2) x^665}.
The old static capacity says these windows have size at most three; an
unexpected larger size is a failed premise to report, not authority for a
larger search. Give a conflict edge between distinct roots whose 65-state
histories share any state. Preserve an exact (a,b,state) witness per edge.
For each window find the largest edge-free subset CONTAINING its source x;
exhaust all subsets of that window only (at most 8 subsets). Report the five
uniform maxima, all maximizing subsets, all window conflict witnesses, and
the old capacities alongside the new ones.

The analytic transfer obligation is separate: the actual possible shallow
boundary times, including source 0, have cyclic separation at least 84.
Verify this fixed arithmetic using the already published five progressions
(0:1054k, k=1..9; -1:569+1054k; -2:84+1054k; -3:653+1054k;
-4:168+1054k, k=0..9), and n=10456. A shared state within 64 steps
would force a cycle-time difference at most 64 modulo n, contradicting
that time separation. No occurrence of a shallow boundary is assumed.

## Outcomes and limits

Favorable: at least one connected capacity is strictly lower; retain the
same-cycle strengthened bound with the exact conflict evidence and imported
coverage assumption. Adverse: a premise/hash/expansion/time arithmetic fails;
preserve the smallest witness and suspend only dependent claims. Null: all
capacities remain unchanged; preserve the maximizing conflict-free subsets,
state that these 64-step overlaps do not improve this observation class, and
change analytic route. No outcome authorizes a longer horizon, new row,
larger interval or another trajectory population.

## Command, resources, preservation

Command from this directory: python verify_connected_windows.py.
Python standard library only, no installation, paid service, external-model
call or Lean check. One execution, 20-second wall/CPU ceiling and 256 MiB
address-space ceiling, plus one correction rerun only for an implementation
error. Preserve checker, exact source input, flushed progress.jsonl, complete
native-histories.json, and connected-receipt.json with code/input hashes,
counts, witnesses, maxima, elapsed time and outcome. Failure output is retained.
Document hashing and repository read-back are not research execution.

Independent semantic/computational review is **pending**; author execution
and self-checking will not be labeled independent review. Codex adoption and
promotion-critical reproduction remain separate.

## Execution outcome

Pending. Append actual result without changing this preregistered domain.

### Completed outcome — appended after execution

**Null improvement:** connected capacities remained (2,2,2,3,3); none of the
old narrow windows contained an intersecting pair of 64-step histories.
The fixed50 source/strip positions had minimum circular separation84.
There were89 intersecting pairs in the full70-set, outside the tested windows.
The initial ordinary-Python launch aborted at serialization after4480 native
transitions because its inherited virtual address space exceeded256 MiB.
The unchanged checker succeeded under `python -I -S -u`, retaining the same
limits and inputs, in0.023563887 seconds. That used the one allowed correction
rerun; total native transitions across both attempts were8960. No longer
horizon or changed root population was executed.

The [evidence receipt](evidence-receipt.md) records the exact failure/correction,
complete flushed log, code/input/output hashes, repository-versus-archive
availability and reproduction commands. The original raw outputs and failed
attempt files are preserved in AGATE2-03-complete-evidence.zip attached to the
conversation. All window conflict lists are empty; full histories suffice to
reconstruct any of the globally observed intersections. This result supplies
no stronger strip theorem or independent E64 coverage proof.
