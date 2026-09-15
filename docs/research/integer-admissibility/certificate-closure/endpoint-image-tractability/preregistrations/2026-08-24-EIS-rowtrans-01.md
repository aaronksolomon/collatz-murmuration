# EIS Row Transition 01

Date: 2026-08-24

Status: completed exact finite RT-0 probe

Governing compute direction:
[`IA12-CDIR-03`](../../compute-directions/IA12-CDIR-03.md), RT-0

Accepted strategy:
[`IA Row-Scale Transition`](../../snapshots/ia-row-transition-2026-08-24.md)

## Structural Question

Across the complete existing endpoint census, do exact full-$D$ target gaps,
rooted fiber multiplicity, and lossless temporal-channel complexity show a
row-scale pattern after row arithmetic and cut position are retained?

This run is a calibration and falsification round. It does not assume that
any statistic is monotone in $n$.

## Pinned Input And Exact Domain

Read only
`working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv`,
SHA-256
`eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9`,
$216246$ physical lines.

Audit exactly the $22$ pinned rows:

```math
\begin{gathered}
(5,3),(7,4),(8,5),(9,5),(11,6),(12,7),(13,7),(13,8),\\
(15,8),(16,9),(17,9),(17,10),(18,11),(19,10),(19,11),\\
(20,11),(21,11),(21,13),(22,13),(23,12),(23,13),(23,14).
\end{gathered}
\tag{EIS-RT.1}
```

For each row verify

```math
n=u+z,
\quad 0<z<u,
\quad \gcd(n,u)=1,
\quad D=2^n-3^u>1,
\quad N_{u,z}=\frac1n\binom nu,
\tag{EIS-RT.2}
```

and require exactly $N_{u,z}$ distinct pinned bridges. Directly enumerate the
legal channel and reconcile its complete bridge set, word type, numerator,
and multiplicity against the input.

No new row, sampling, or random seed is used.

## Full-$D$ Endpoint Statistics

For every canonical legal profile $L$, retain its canonical word $w(L)$,
numerator $\rho(w(L))$, residue modulo $D$, and every rooted rotation. Define

```math
\begin{aligned}
N^{\rm can}_{\rho,D}(r)
&:=\#\{L:\rho(w(L))\equiv r\pmod D\},\\
N^{\rm root}_{\rho,D}(r)
&:=\#\{(L,j):0\le j<n,\
\rho(w(L)^{(j)})\equiv r\pmod D\},\\
\Delta_0^{\rm can}
&:=\min_L\operatorname{dist}_D(\rho(w(L)),0),\\
\Delta_0^{\rm root}
&:=\min_{L,j}\operatorname{dist}_D(\rho(w(L)^{(j)}),0).
\end{aligned}
\tag{EIS-RT.3}
```

Write the complete sparse rooted fiber table. Record both target counts,
both absolute and $D$-normalized gaps, maximum canonical and rooted
multiplicity, every maximizing residue, and exact nearest witnesses. Verify

```math
\sum_rN^{\rm can}_{\rho,D}(r)=N_{u,z},
\qquad
\sum_rN^{\rm root}_{\rho,D}(r)=nN_{u,z}=\binom nu.
\tag{EIS-RT.4}
```

Also retain $u/n$, $\varepsilon=n-u\log_2 3$, $\log_2D/n$, and
$n^{-1}\log_2(N_{u,z}/D)$. These floating summaries never replace the exact
integer counts.

## Temporal-State Complexity

At every absolute cut $1\le c<u$, retain every feasible height
$h=L_c$ and enumerate the exact prefix/suffix attainable-numerator channels.
Verify `XRS-R19` with multiplicity at every cut.

For each nonempty channel value set $S$, define

```math
g(S):=\gcd\{|s-s'|:s,s'\in S\},
```

with the singleton convention $g(S)=0$, and let $\operatorname{APH}(S)$ be
the smallest bounded arithmetic progression containing $S$. Record

```math
\operatorname{Infl}_{\rm AP}(S)
=\frac{|\operatorname{APH}(S)|}{|S|},
\qquad
\operatorname{Run}_{\rm AP}(S),
\qquad
\operatorname{Hole}_{\rm AP}(S),
\tag{EIS-RT.5}
```

where $\operatorname{Run}_{\rm AP}$ is the number of maximal occupied runs
and $\operatorname{Hole}_{\rm AP}$ the largest missing run in the AP index
lattice; use values $1$ and $0$ on a singleton.

For every positive target $x$ with $xD$ between the minimum and maximum full
numerators, test the exact AP-hull weighted zero equation separately at every
$(c,h)$. Every false zero retains the exact cut/channel identifier, AP pair,
missing side, and nearest exact combined defect and words. The exact channel
numerator lists are emitted once for every failing channel.

## Controls And Stop Conditions

- Direct numerator evaluation must agree for every word and rotation.
- Every canonical word must have $n$ distinct rotations.
- Pinned and direct bridge sets and Catalan counts must agree rowwise.
- Rooted fiber totals must satisfy (EIS-RT.4).
- Every temporal cut must reconstruct the full numerator multiset exactly.
- Every AP hull must contain its source set with the recorded step and runs.
- The prior $(8,5,c,h,x)=(1,0,19)$ and $(1,0,23)$ false AP zeros must
  reproduce.
- AP failure is measured across all rows and does not stop the run.
- On a correctness failure, stop immediately and preserve the checkpoint.
- At $30$ minutes wall time or $4$ GiB resident memory, finish no new row;
  retain the last complete row and mark the outcome partial.

No pooled monotonicity, asymptotic law, transition point, target-specific
deficit, or cycle exclusion is preregistered.

## Streaming And Outputs

Output prefix:
`working_data/endpoint-image-tractability/EIS-rowtrans-01`.

Stream sparse rooted fibers, channel summaries, false-zero records, exact
failing-channel data, row/cut totals, events, and atomic checkpoints. Flush
at least once per completed cut and during rooted enumeration. Write one
operational manifest on normal or ceiling-limited completion. Refuse all
overwrites.

- session: `eis_rowtrans_01`;
- wrapper: `tools/run_eis_row_transition.zsh`;
- launch:
  `screen -dmS eis_rowtrans_01 /bin/zsh tools/run_eis_row_transition.zsh`.

## Scope Boundary

This is an exhaustive finite calibration on the existing $n\le23$ profile
census. It can falsify simple scale summaries and measure exact state loss,
but it cannot establish an eventual transition, infer from unmatched rows,
or transfer a target-blind fiber statistic to the zero target. It is not an
empirical or theoretical result and does not update State Packet 13.4.

## Completion

The detached run completed all $22$ rows, $216245$ profiles, $4800821$
rooted words, and $178$ cuts without a control or resource failure. See the
[`factual compute return`](../compute-returns/2026-08-24-EIS-rowtrans-01.md)
and
`working_data/endpoint-image-tractability/EIS-rowtrans-01-summary.md`.
