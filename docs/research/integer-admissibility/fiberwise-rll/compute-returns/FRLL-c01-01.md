# FRLL-C0/C1 Prime Endpoint-Return Audit 01

Date: 2026-09-05

Status: completed exact probe outcome; unpromoted

## Compute Statement

On the complete prime coprime row

```math
(n,u,z,D)=(21,13,8,502829),\qquad |V|=9690,\qquad |E_{\mathrm{RLL}}|=41546,
```

all $50388$ legal oriented transfers passed the `RLL-R3` preflight, and the
RLL DAG has one mechanical sink. Of the four directed queries from the two
certified endpoint-collision pairs, exactly one is reachable:

```math
[w_{902}]\longrightarrow_{\mathrm{RLL}}^{15}[w_{5900}],
\qquad
I_{902}\nsubseteq I_{5900},\quad I_{5900}\nsubseteq I_{902}.
```

Its exact endpoint data are

```math
\begin{aligned}
\rho(w_{902})&=2823167,&
\rho(w_{5900})&=4834483,\\
\rho(w_{5900})-\rho(w_{902})&=4D=2011316,&
\operatorname{EndRes}_D(L_{902})
&=\operatorname{EndRes}_D(L_{5900})=309022,\\
E_D(I_{902})&=E_D(I_{5900})=1898,&
(\operatorname{depth}_{\mathrm{RLL}}(w_{902}),
\operatorname{depth}_{\mathrm{RLL}}(w_{5900}))&=(21,6).
\end{aligned}
```

The path saturates the depth difference. Its profile-index sequence is

```math
(902,426,373,297,198,99,98,94,85,69,46,45,42,37,30,5900).
```

The other collision pair is unreachable in both directions:

```math
\{1919,6376\},\qquad
\rho(w_{6376})-\rho(w_{1919})=4D,\qquad
E_D=20036,\qquad
(\operatorname{depth}_{\mathrm{RLL}}(w_{1919}),
\operatorname{depth}_{\mathrm{RLL}}(w_{6376}))=(27,10).
```

The $48$ longest-depth fibers are indexed by $0\le d\le47$. Exactly $45$
contain more than one endpoint label; the three singleton word fibers are
$d\in\{0,46,47\}$. Every depth slice has zero internal endpoint-collision
excess. The canonical zero fiber is empty on this row.

Terminal dispositions:

```math
\mathrm{FRLL\text{-}C0P},\qquad
\mathrm{FRLL\text{-}C1R},\qquad
\mathrm{FRLL\text{-}C1DX},\qquad
\mathrm{FRLL\text{-}C1GA}.
```

## Artifacts

- [multi-run manifest](../../../../../working_data/fiberwise-rll/FRLL-c01-summary.md)
- [pair queries](../../../../../working_data/fiberwise-rll/FRLL-c01-01r1-pairs.csv)
- [shortest return witness](../../../../../working_data/fiberwise-rll/FRLL-c01-01r1-witnesses.jsonl)
- [depth fibers](../../../../../working_data/fiberwise-rll/FRLL-c01-01r1-depths.csv)
- [independent audit](../../../../../working_data/fiberwise-rll/FRLL-c01-01r1-audit.json)
- [symbolic cocycle audit](../../../../../working_data/fiberwise-rll/FRLL-c01-01r1-cocycle-audit.json)

Subsequent exact symbolic classification:
[`fiberwise-rll-cocycle-proof.md`](../fiberwise-rll-cocycle-proof.md).

The first launch stopped after graph and rank completion because of a witness
serialization defect. Its artifacts remain under prefix `FRLL-c01-01`; the
unchanged-domain rerun is `FRLL-c01-01r1`.

## Scope Boundary

This is an exact finite-row probe outcome. It proves no uniform return law,
zero exclusion, severity bound, legal descent, genealogy statement, or cycle
exclusion.
