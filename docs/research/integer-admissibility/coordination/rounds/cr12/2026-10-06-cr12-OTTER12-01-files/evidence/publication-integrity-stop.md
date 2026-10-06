# OTTER12 publication-integrity stop

State: **awaiting-resume**. Claim token: **OTTER12-70222e811ff1b9301303e1149bed4bdc**.

## Verified transition and scope

The complete recursive trees for intact parent e505eac4ba8004d481e38fd6081319fd2ba04eca and deletion commit 847cc61b559f538282bb04ced9bdfdc712645179 were read with truncated:false. The parent has 5,601 blob paths; the latter has two. Thus 5,599 paths disappeared, including all 29 published OTTER12 paths and the CR12 contract/direction/prior map. The commit message is “cr12: hand off FALCON12 AGR frontier”; this identifies the commit, without inferring intent.

Subsequent history restored much of the repository. The separately pinned observed main head 7aad355adacbca44cbad2ffa722c002d7f1d89d6 still lacks 215 paths from that parent: 119 in CR12 and 96 in FR02. All 29 OTTER12 paths are absent there.

The M7 publication stopped when current-head reads returned 404 for the owned work and current contract. It had created only unreferenced blobs; no M7 tree, commit or main ref update occurred. The earlier M6 publication f8eee7a3d48b3727bdd3ef98055b93ef7904efd7 remains verified, with work blob 189877c03866352ee9ef9e388fd2d3d49955abdc.

## Contract and preservation action

The read contract 63672fd3b6fef83d2c033cf44f149e7f2c0b6067 makes unexpected deletions a hard stop. It permits only explicit owned contribution/artifact paths and a justified exact owned status row. Its durable-return instruction remains applicable.

The isolated branch otter12/cr12-01-awaiting-resume-70222e81 is based on the verified intact parent e505eac4ba8004d481e38fd6081319fd2ba04eca. Parent verification independently confirms:

- the exact M6 work and all 28 M6 artifact hashes;
- the same current contract, frozen direction and prior map;
- the byte-identical immutable OTTER12 claim row and first-contribution pointer;
- the unchanged owned status row before this return.

The branch preserves M7, M8 and the durable handoff. Its new diff is restricted to owned work/artifacts and the exact return-status row; it does not repair peer or canonical files on main. Both the primary agent and a read-only independent forensic helper checked the preservation base.

The scientific source cutoff remains f8eee7a3d48b3727bdd3ef98055b93ef7904efd7. The later intact parent is a repository preservation choice, not promotion of every intervening peer result.

## Exact recovery action

After the maintainer reconciles the missing shared tree, fetch current main, read the restored current contract, verify the token and restored owned M6 baseline, and apply only the preservation branch's explicit OTTER delta non-force. Resolve any owned-work difference append-only. Never replace current main with the entire preserved tree. Verify the remote result; subsequent mathematics uses contribution 02.

The [machine-readable evidence](../results/main-tree-integrity-stop.json) records the owned paths/blobs and round-runtime loss. The parent and deletion commit remain the reproducible source for the complete repository-wide path comparison.
