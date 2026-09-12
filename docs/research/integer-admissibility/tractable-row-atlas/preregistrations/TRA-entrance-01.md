# TRA Entrance 01

Date: 2026-09-08. Status: preregistered before evaluating entrance trajectories.
Authorization: user's four-step continuation; TRA-05/E1–E2.

## Locked Domain And Predicate

Primary cases $(n,u,x_*)$: $(100,63,x_*)$ for
$x_*\in\{31,47,71,91,103\}$ and $(149,94,x_*)$ for
$x_*\in\{703,1055,1583,2111\}$. Import their saved first-critical
prefixes, singleton state and universal window from the horizon source.
Controls: the known complete singleton cases $(46,29,167),(65,41,703)$.

For $N=n-q$, $U=u-A$, enumerate every integer $v$ in

```math
\max\left(1,\left\lceil\frac{2^Nx_*-
2^{N-U}(3^U-2^U)}{3^U}\right\rceil\right)
\le v\le
\left\lfloor\frac{2^Nx_*-(3^U-2^U)}{3^U}\right\rfloor.
```

The entrance modulus is one here. The primary interval sizes, computed
previously without trajectory evaluation, are
$(1427,2165,3271,697,130,22448,33688,50549,33704)$, totaling $148079$.
Retain actual length-$N$, weight-$U$ histories ending at $x_*$, then apply
the fixed canonical prior $n b_j-u j\ge0$ to $QH$. Do not window-filter
or use the target's known forward failure during physical generation.

For every accepted canonical word record its entrance, full hidden states,
$\rho(QH)\bmod D$, window status and $v-y_*$. Distinct canonical words
give distinct necklaces; equality classes of canonical numerator residues
coincide with canonical endpoint phase classes, not necessarily their values.
Compare full and window-valid entrance hulls with $y_*$; distinguish empty,
outside, internal missing and exact match. A match pauses for independent
audit. Empty/nonproper outcomes route old physical controls at E3 then E4;
proper outcomes route E3. No old forward rejection is a new prediction win.

Near-worst forecast: inverse-tree cost need not imply retained physical
ambiguity. The primary discriminator is whether any of the nine cases is
proper after exact completion; no frequency or scaling-law claim is tested.
The two known singletons must replay exactly. Small exhaustive unit domains
compare forward enumeration with inverse generation, including modulus
greater than one and zero/all-one weights.

## Operation

Tool: `tools/probe_tra_entrance.py`; deterministic, no sampling or seed.
Source `TRA-horizon-01-candidates.jsonl` SHA256
`c9e547c4c9daa248f3d9d3195a1222819b401c95cf913867f3edb088d72de096`.
Known words: `TRA-realize-02-words.jsonl`; record its hash before evaluation.
Replay singleton root states, every accepted numerator/closure identity and
known controls. Candidate CSV streams each attempted integer and its
terminal disposition; word JSONL preserves accepted paths; case CSV records
complete counts/geometry. Events/checkpoint retain last attempted entrance,
case, cumulative counters and elapsed/resources, flushed at most 1.5 seconds
apart. Cap: 120 seconds, 128 MiB output, 3 GiB RSS. On cap, completed cases
remain complete and the current case remains partial; no absence inference.

Launch: `screen -dmS tra-entrance-01 /bin/zsh tools/run_tra_entrance.zsh`.
All outputs/logs use `working_data/tractable-row-atlas/TRA-entrance-01-*`
(log `TRA-entrance-01.log`), exclusive creation. Status:
`tail -n 3 working_data/tractable-row-atlas/TRA-entrance-01.log`.
Shared operational manifest: `TRA-c01-01-summary.md` in that output folder.
