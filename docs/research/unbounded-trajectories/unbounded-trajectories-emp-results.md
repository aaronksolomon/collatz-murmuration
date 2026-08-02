# Unbounded Trajectories — Empirical Results

Date: 2026-08-01

Status: active empirical-results file; no infinite-domain trajectory claim is
made

This file follows
[`docs/research/results-file-standard.md`](../results-file-standard.md),
including its stable-label, status, scope, method, raw-artifact,
reproducibility, and finite-boundary rules. Exact theorems and finite
certificates that discharge an analytic reduction remain in
[`unbounded-trajectories-results.md`](./unbounded-trajectories-results.md).
Chronology and interpretation remain in the active
[`work ledger`](./unbounded-trajectories-work-02.md).

Namespace: new empirical entries use `UT-E*`. Historical computation codes
have migrated by namespace only from `U-C*` to `UT-C*`; the former codes remain
legacy aliases.

## UT-E1 — Two-Panel Positive-Syracuse First-Descent Census

**Status: Empirical — exhaustive on the two stated finite domains.**

### Question And Definitions

For a positive odd state $r$, write

```math
r+1=2^pM,
\qquad
h=\nu_2(3^pM-1),
\qquad
\Psi_+(r)=\frac{3^pM-1}{2^h}.
```

Starting from $r_0$, the probe iterates $\Psi_+$ until it first reaches
$r_k<r_0$. A nonempty prefix at step $i\ge1$ is **no-drop** when
$r_i\ge r_0$. If
$P_i=\sum_{j<i}p_j$ and $H_i=\sum_{j<i}h_j$, its bare skeleton expands when

```math
3^{P_i}>2^{P_i+H_i}.
```

A **rescued prefix** is no-drop although this strict bare-expansion inequality
fails. It would exhibit a finite instance in which the additive endpoint
correction, rather than the bare multiplier, sustains the prefix.

### Domain

Both panels enumerate every odd integer in their inclusive intervals.

| Panel | Odd-start interval | Starts |
|---|---:|---:|
| Low | $3\le r\le2^{22}-1$ | $2{,}097{,}151$ |
| Above-basin | $2^{71}+1\le r\le2^{71}+2^{22}-1$ | $2{,}097{,}152$ |

Each start had a limit of $20{,}000$ exact $\Psi_+$ transitions and a state
bit-length limit of $200{,}000$. No start reached either limit. There was no
random sampling and therefore no random seed.

External calibration: David Bařina, “Improved Verification Limit for the
Convergence of the Collatz Conjecture,” *Journal of Supercomputing* **81**
(2025), Article 810,
[DOI 10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0),
Table 10, printed p. 12; see [UT-S5](./sources.md) for the lawful full text and
strict-boundary locator.

### Method

The tool
[`tools/probe_syracuse_first_descent.py`](../../../tools/probe_syracuse_first_descent.py)
uses Python arbitrary-precision integer arithmetic. It computes every
valuation, transition, state comparison, and skeleton comparison exactly. It
streams one terminal row per start, event JSONL, checkpoints, metadata,
heartbeats, and a live status artifact.

Reproducibility commands:

```bash
uv run python tools/probe_syracuse_first_descent.py --min-start 3 --max-start 4194303 --step-limit 20000 --bit-limit 200000 --checkpoint-steps 250 --checkpoint-starts 1000 --heartbeat-seconds 2 --output-prefix working_data/unbounded_trajectories/syracuse_first_descent_2p22_20260801
```

```bash
uv run python tools/probe_syracuse_first_descent.py --min-start 2361183241434822606849 --max-start 2361183241434826801151 --step-limit 20000 --bit-limit 200000 --checkpoint-steps 250 --checkpoint-starts 1000 --heartbeat-seconds 2 --output-prefix working_data/unbounded_trajectories/syracuse_first_descent_above_2p71_2p22_20260801
```

The detached launchers and session names were:

- [`run_syracuse_first_descent_2p22_20260801.zsh`](../../../working_data/unbounded_trajectories/run_syracuse_first_descent_2p22_20260801.zsh),
  session `collatz_ut_psi_2p22`;
- [`run_syracuse_first_descent_above_2p71_2p22_20260801.zsh`](../../../working_data/unbounded_trajectories/run_syracuse_first_descent_above_2p71_2p22_20260801.zsh),
  session `collatz_ut_psi_hi`.

### Artifacts

The consolidated factual report is
[`syracuse_first_descent_20260801_summary.md`](../../../working_data/unbounded_trajectories/syracuse_first_descent_20260801_summary.md).

| Panel | Raw rows | Log | Streaming status artifact |
|---|---|---|---|
| Low | [`CSV`](../../../working_data/unbounded_trajectories/syracuse_first_descent_2p22_20260801.csv) | [`log`](../../../working_data/unbounded_trajectories/syracuse_first_descent_2p22_20260801.log) | [`live status`](../../../working_data/unbounded_trajectories/syracuse_first_descent_2p22_20260801_status.md) |
| Above-basin | [`CSV`](../../../working_data/unbounded_trajectories/syracuse_first_descent_above_2p71_2p22_20260801.csv) | [`log`](../../../working_data/unbounded_trajectories/syracuse_first_descent_above_2p71_2p22_20260801.log) | [`live status`](../../../working_data/unbounded_trajectories/syracuse_first_descent_above_2p71_2p22_20260801_status.md) |

SHA-256 checksums:

```text
e8f899268bf89681d504b2919827b61c082ceb8bbac8a378078be034cfbc7f23  syracuse_first_descent_2p22_20260801.csv
dd18a73a1a63a1ac13bc70de169f5b2742723856d892b62488ddf4c1af5954c1  syracuse_first_descent_2p22_20260801.log
4d30d22130829df791b29a9f04344d61ce3aaa64bf7a3353ffae39b2edd6942c  syracuse_first_descent_above_2p71_2p22_20260801.csv
07d705e486e264a495294ff283fa9de6453fdc2083fb527e126d81ff68af775b  syracuse_first_descent_above_2p71_2p22_20260801.log
```

### Finding

| Quantity | Low panel | Above-basin panel |
|---|---:|---:|
| Exact transitions | $3{,}657{,}677$ | $3{,}658{,}350$ |
| Starts reaching a strict descent | all $2{,}097{,}151$ | all $2{,}097{,}152$ |
| Cycle or limit outcomes | $0$ | $0$ |
| No-drop prefixes | $1{,}560{,}526$ | $1{,}561{,}198$ |
| Bare-expanding no-drop prefixes | $1{,}560{,}526$ | $1{,}561{,}198$ |
| Rescued prefixes | $0$ | $0$ |

The low-panel longest first descent used $52$ transitions from $4{,}053{,}039$;
its maximum was $1{,}711{,}229{,}773$. The largest low-panel state was
$155{,}679{,}475{,}405$ from start $3{,}041{,}127$.

The above-basin longest first descent used $61$ transitions from
$2{,}361{,}183{,}241{,}434{,}826{,}214{,}171$ and reached a maximum of
$1{,}010{,}513{,}287{,}810{,}765{,}046{,}683{,}795$. The largest state in
that panel was
$377{,}661{,}727{,}190{,}860{,}783{,}362{,}585{,}463$ (89 bits), from
$2{,}361{,}183{,}241{,}434{,}823{,}272{,}063$.

### Research Significance

The census directly separates the bare multiplicative drift from the exact
state-dependent correction in UT-R10. Across two panels totaling more than
four million odd starts, including one wholly above the published $2^{71}$
verification boundary recorded as [UT-S5](./sources.md), every no-drop prefix
was still bare expanding. This makes a uniform “correction rescue” mechanism
a sharply falsifiable residual rather than an unmeasured explanation of
finite climbs.

### Boundary

This is not a first-descent theorem. The above-basin panel is one contiguous
interval of width $2^{22}$, not a representative sample of arbitrarily large
starts. Zero rescued prefixes on these domains does not prove that every
no-drop $\Psi_+$ prefix has positive bare drift. The computation also says
nothing by itself about an infinite all-supercritical ballot tail.

## Historical July Diagnostics

These entries preserve the July probe record under namespaced codes. They are
not dependencies of UT-R6--UT-R12, and the old effective-window program has
been superseded theorem-facing by the rational-shadow comparison in UT-R8.

| Code (legacy alias) | Status and exact retained finding | Current boundary | Source |
|---|---|---|---|
| UT-C1 (`U-C1`) | **Falsified by exact finite computation:** the raw endpoint ceiling is not AB-extremal in the first declared small panels. | Boundary zeros and front-loaded one-bits dominate the raw endpoint statistic. | [`report`](../../../working_data/unbounded_trajectories/prefix_no_drop_ceiling_ab_panel_20260707.md) |
| UT-C2 (`U-C2`) | **Exact finite diagnostic:** among $349$ ending-zero rows with $n\le32$, $43$ rows fit the million-word exhaustive cap and had no strict non-AB maximizer of the declared $F_{\mathrm{eff}}$. | The other $306$ rows were skipped; a strict-winner test does not exclude non-AB co-maximizers. | [`report`](../../../working_data/unbounded_trajectories/prefix_ab_extremality_falsifier_n32_20260707.md) |
| UT-C3 (`U-C3`) | **Exact sampled diagnostic:** five declared starts above $10^{15}$ crossed all four declared relative-loss thresholds. | All starts lie below $2^{71}$, and the selected windows were not a theorem-certified future-minimum/no-drop family. | [`report`](../../../working_data/unbounded_trajectories/prefix_ab_loss_avoidance_1e15_fastfail_20260707.md) |
| UT-C4 (`U-C4`) | **Sampled diagnostic:** $223$ adjacent repeated shallow certificate-key pairs occurred among $600$ retained windows, but no start value repeated. | Agreement reached only eight or nine low bits; it was not a global CRT or state-recurrence certificate. | [`report`](../../../working_data/unbounded_trajectories/prefix_ab_handoff_falsifier_smoke_screen_20260707.md) |
| UT-C5 (`U-C5`) | **Exact finite sign calibration:** on four valid shared-domain records the mean active fraction was negative and limiter migration exceeded one. | This corrects the sign interpretation; it does not define a monotone loss obstruction. | [`report`](../../../working_data/unbounded_trajectories/prefix_ab_active_limiter_defect_min20_calibration_20260707.md) |
