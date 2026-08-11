# SSR QF0--QF1 Exact-Atlas Preregistration

Date: 2026-08-09

Status: active exact finite probe; no theorem claim

Governing program:
[`SSR Directions 01`](./directions/ssr-directions-01.md)

## Computation

For every common-context coprime row

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^{u+z}-3^u>1,
\qquad
u+z\le18,
```

enumerate every nonzero legal chain
$\mathbf e^\bullet\in\mathscr E_{u,z}$ and reconstruct its canonical tower
by `SSR-R1`--`SSR-R3`. The scheduled $(u,z,D)$ rows are

```math
\begin{gathered}
(3,2,5),(4,3,47),(5,3,13),(5,4,269),(6,5,1319),\\
(7,5,1909),(7,6,6005),(8,5,1631),(8,7,26207),\\
(9,7,45853),(9,8,111389),(10,7,72023),(11,7,84997).
\end{gathered}
```

For each baseline activity in `SSR-D01.9`, compute its complete ordered
indicator word $F_{\mathfrak A}$ and event count
$A_{\mathfrak A}:=|X_{\mathfrak A}|$.

### QF0

Partition the legal chains by
$\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)\in G$. For each
activity, count endpoint fibers on which $F_{\mathfrak A}$ is nonconstant and
record the first exact pair satisfying `SSR-D01.5`.

### QF1

Give every boundary event unit capacity and permit unrestricted charging.
Compute

```math
\Delta_{\mathfrak A}
:=
A_{\mathfrak A}
-
|\mathcal B(\mathbf e^\bullet)|.
```

Record every chain with $\Delta_{\mathfrak A}>0$ and a rowwise maximum-deficit
witness. One positive deficit kills that unit-capacity baseline. A surviving
baseline does not advance to QF2 until a theory proposal supplies its exact
allowed charge graph.

## Exact Verification

For every accepted chain verify:

- the rational-Catalan row population;
- legal bridge inequalities and $1\le H\le z$;
- weighted mask source reconstruction;
- the affine cokernel walk and endpoint expansion;
- the canonical residual representative at every height;
- carry reconstruction through transfer inversion;
- terminal residual zero if and only if endpoint class zero; and
- $|\mathcal B|=2\operatorname{rise}(L)\le2z$.

## Launch Record

- session: `ssr_qf01_n18`
- launch: `screen -dmS ssr_qf01_n18 /bin/zsh USER_HOME/Desktop/Projects/collatz/tools/run_ssr_quick_fail_20260809.zsh`
- probe command: `uv run python tools/probe_ssr_quick_fail.py --max-n 18 --output-prefix working_data/space-scale-rigidity/ssr_qf01_n18_20260809 --heartbeat-seconds 2 --checkpoint-every 100 --session-name ssr_qf01_n18 --log-path working_data/space-scale-rigidity/ssr_qf01_n18_20260809.log`
- raw prefix: `working_data/space-scale-rigidity/ssr_qf01_n18_20260809`
- log: `working_data/space-scale-rigidity/ssr_qf01_n18_20260809.log`
- status: `screen -ls | rg ssr_qf01_n18`
- checkpoint: `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_checkpoint.json`
- partial summary: `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_summary.md`

## Scope Firewall

This is an exhaustive finite probe on the declared rows. QF0 nonconstancy
refutes endpoint factorization on a row; constancy does not prove general
factorization. QF1 refutes only unrestricted unit boundary capacity for the
declared baseline activity. No nonterminal chain is terminal evidence.
