# EIS Row Transition 01 — Compute Return

Date: 2026-08-24

Status: completed exact finite RT-0 probe; supporting evidence only

Preregistration:
[`EIS Row Transition 01`](../preregistrations/2026-08-24-EIS-rowtrans-01.md)

Operational manifest:
`working_data/endpoint-image-tractability/EIS-rowtrans-01-summary.md`

## Compact Compute Statement

The run exhaustively reconciled the $22$ pinned positive coprime rows,
$216245$ canonical legal profiles, all $4800821$ rooted rotations, and all
$178$ temporal cuts. For every audited row,

```math
N^{\rm can}_{\rho,D}(0)=N^{\rm root}_{\rho,D}(0)=0,
\qquad
\max_{r\bmod D}N^{\rm root}_{\rho,D}(r)<n.
\tag{EIS-RT-C.1}
```

Across the panel,

```math
1\le \Delta_0^{\rm root}\le6,
\qquad
2\le \max_rN^{\rm root}_{\rho,D}(r)\le7,
\tag{EIS-RT-C.2}
```

where the maximum $7$ occurs only at $(n,u,D)=(8,5,13)$. For $n\ge11$ the
rooted maximum lies in $[2,5]$. Canonical endpoint residues are injective on
$21/22$ rows; at $(21,13)$ there are $9690$ profiles and $9688$ occupied
canonical fibers, with maximum multiplicity $2$.

Put

```math
G_0^{\rm root}
:=\Delta_0^{\rm root}\frac{nN_{u,z}}D.
\tag{EIS-RT-C.3}
```

The exact finite range is

```math
0.217727\ldots\le G_0^{\rm root}\le4.307692\ldots,
```

and the range on $n\ge11$ is
$0.217727\ldots\le G_0^{\rm root}\le1.473271\ldots$.

## Exact Row Table

Here $N=N_{u,z}$, $m_{\max}=\max_rN^{\rm root}_{\rho,D}(r)$,
$\Delta=\Delta_0^{\rm root}$, $R_{\max}$ is the maximum AP-run count over all
temporal channels, and $F$ is the number of false AP-hull channel/target
records.

| $(n,u)$ | $D$ | $N$ | $m_{\max}$ | $\Delta$ | $R_{\max}$ | $F$ |
|---:|---:|---:|---:|---:|---:|---:|
| $(5,3)$ | 5 | 2 | 3 | 1 | 1 | 0 |
| $(7,4)$ | 47 | 5 | 2 | 2 | 4 | 0 |
| $(8,5)$ | 13 | 7 | 7 | 1 | 6 | 2 |
| $(9,5)$ | 269 | 14 | 2 | 4 | 12 | 0 |
| $(11,6)$ | 1319 | 42 | 2 | 1 | 38 | 0 |
| $(12,7)$ | 1909 | 66 | 3 | 2 | 63 | 0 |
| $(13,7)$ | 6005 | 132 | 2 | 2 | 123 | 0 |
| $(13,8)$ | 1631 | 99 | 4 | 1 | 99 | 5 |
| $(15,8)$ | 26207 | 429 | 3 | 6 | 406 | 0 |
| $(16,9)$ | 45853 | 715 | 3 | 5 | 693 | 0 |
| $(17,9)$ | 111389 | 1430 | 3 | 2 | 1357 | 0 |
| $(17,10)$ | 72023 | 1144 | 3 | 3 | 1136 | 0 |
| $(18,11)$ | 84997 | 1768 | 4 | 1 | 1736 | 10 |
| $(19,10)$ | 465239 | 4862 | 3 | 2 | 4756 | 0 |
| $(19,11)$ | 347141 | 3978 | 4 | 1 | 3918 | 0 |
| $(20,11)$ | 871429 | 8398 | 3 | 2 | 8043 | 0 |
| $(21,11)$ | 1920005 | 16796 | 3 | 6 | 16186 | 0 |
| $(21,13)$ | 502829 | 9690 | 5 | 1 | 9657 | 30 |
| $(22,13)$ | 2599981 | 22610 | 4 | 2 | 22499 | 2 |
| $(23,12)$ | 7857167 | 58786 | 4 | 5 | 57217 | 0 |
| $(23,13)$ | 6794285 | 49742 | 4 | 3 | 48922 | 0 |
| $(23,14)$ | 3605639 | 35530 | 5 | 1 | 35331 | 26 |

Every $R_{\max}$ is attained by the right channel at $(c,h)=(1,0)$. Thus
$R_{\max}$ includes the near-full endpoint image exposed by the boundary
cut. At the middle cut $c=\lfloor u/2\rfloor$, let $S_*$ be a channel with
maximum run count at that cut. For $n\ge11$,

```math
0.854166\ldots
\le
\frac{\operatorname{Run}_{\rm AP}(S_*)}{|S_*|}
\le
0.948587\ldots;
\tag{EIS-RT-C.4}
```

on $n\ge15$ the lower endpoint is $0.905292\ldots$. The corresponding
middle-cut maximum AP inflation ranges from $3.714285\ldots$ at $(11,6)$ to
$35.333333\ldots$ at $(23,14)$; it is not monotone across the unmatched row
families.

## Relaxation Audit

The $178$ cuts contain $443$ cut/target states and no exact zero. The AP
relaxation admits $40$ false cut/target states through $75$ channel/target
records on exactly six rows:

```math
\begin{array}{c|rrrrrr}
(n,u)&(8,5)&(13,8)&(18,11)&(21,13)&(22,13)&(23,14)\\
\hline
F&2&5&10&30&2&26.
\end{array}
\tag{EIS-RT-C.5}
```

The prior $(8,5,c,h,x)=(1,0,19)$ and $(1,0,23)$ false-zero controls both
reproduced. All $75$ records retain the missing side, exact channel, AP pair,
and nearest exact combined-defect witness; $72$ distinct failing channels
are stored once.

## Exact Totals And Artifacts

- rooted records: $4800821$;
- occupied-fiber records: $4482168$;
- temporal channel records: $1560$;
- completed cuts: $178$;
- maximum resident memory: $304332800$ bytes;
- termination: `full_pinned_panel_complete`.

Principal SHA-256 identities:

- rooted words: `81593569f7d5d151eafb475a6380efe2bb7689f5893b4eeb161a36a7e088f191`;
- sparse fibers: `5519fe8771609e590d860a67aa86040520674d1a972757d4d2507bfcd4a96407`;
- channels: `f6c6fb21cc7196dfbf28cd15e89e7bd66a042bd067a2a7cbcfe227c53e46abc9`;
- cuts: `206a2beb5410d95c52ec9e64c46dd028685202a386cfc18c878367812f95e63f`;
- false zeros: `5b43911019780da4b59c48c3aab77baa384bd2de9f2cdc29e85d287da2075897`;
- exact failing channels: `f1934619eaa5f9b8b35c9b18186d5ae5bc85372c7b0ce795b670fe68000b495d`;
- row table: `80e585717a76709c1db74f129af2bcc2fc44a1ad4a93502e4501696c5d530682`.

## Scope Boundary

This is exhaustive only on the pinned $n\le23$ panel. It establishes the
finite inequalities in (EIS-RT-C.1), not an eventual multiplicity theorem,
a monotone row transition, a target-specific asymptotic law, or a cycle
exclusion outside those rows. The AP-run statistics measure exact finite
fragmentation and do not by themselves define a canonical state-complexity
invariant.
