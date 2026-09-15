# SSR QF0--QF1 Data Snapshot

Date: 2026-08-10

Status: complete exact finite probe outcome; no extrapolation

## Computed Domain

Every nonzero legal mask chain was enumerated on all $13$ rows satisfying

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^{u+z}-3^u>1,
\qquad
u+z\le18.
```

For each chain, the `SSR-R1`--`SSR-R3` cokernel walk, canonical residuals,
carries, endpoint class, and exact boundary budget were reconstructed and
verified. The four activity sets were

```math
\begin{aligned}
X_{\mathrm{class}}&=\{h:[\mathbf e^{[h]}]\ne0\},\\
X_{\mathrm{full}}&=\{h:\operatorname{ord}(\kappa_h)=D\},\\
X_{\mathrm{res}}&=\{h:\mathbf q^{[h]}\ne2\mathbf q^{[h-1]}\},\\
X_{\mathrm{carry}}&=\{(h,t):s_t^{[h]}\ne0\}.
\end{aligned}
```

QF0 grouped chains by
$\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)$. QF1 used unit
weights, unit boundary capacities, unrestricted charging, and

```math
\Delta_X:=|X|-|\mathcal B(\mathbf e^\bullet)|.
```

## Statistics

- legal bridges including zero: `5,853`
- positive chains analyzed: `5,840`
- terminal hits: `0`
- distinct rowwise endpoint classes: `5,789`
- endpoint collision pairs: `51`
- maximum endpoint-fiber size: `2`
- same-height endpoint collision pairs: `0`
- intermediate levels: `14,640`
- full-order intermediate levels: `13,496` (`92.1857923497%`)

| Activity | endpoint fibers with differing words | total events | mean events | range | deficit range | $\Delta_X>0$ | $\Delta_X=0$ | $\Delta_X<0$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| class | 51 | 14,640 | 2.506849315068 | 1--7 | $-10$ to $-1$ | 0 | 0 | 5,840 |
| full order | 51 | 13,496 | 2.310958904110 | 0--7 | $-10$ to $-1$ | 0 | 0 | 5,840 |
| residual change | 51 | 14,640 | 2.506849315068 | 1--7 | $-10$ to $-1$ | 0 | 0 | 5,840 |
| carry support | 51 | 109,383 | 18.729965753425 | 1--62 | $-5$ to $50$ | 5,572 | 101 | 167 |

```text
height:   1:763, 2:2375, 3:1863, 4:676, 5:145, 6:17, 7:1
boundary: 2:195, 4:997, 6:2081, 8:1839, 10:652, 12:75, 14:1
```

All $51$ endpoint collisions joined chains of different heights and produced
different words for all four activities.

## Exact Cases

First endpoint collision:

```math
(u,z,D)=(5,3,13),
\qquad
\operatorname{Obs}_{\mathrm{mask}}=12,
```

```math
L=(0,0,1,1,1,0),
\qquad
L'=(0,0,1,1,2,0).
```

The first three activity words are $(1)$ and $(1,1)$; the carry words have
lengths $5$ and $10$ and are identically one.

Maximum carry deficit:

```math
(u,z,D)=(11,7,84997),
\qquad
L=(0,0,1,1,2,3,3,4,5,5,6,0),
```

```math
H=6,
\qquad
|\mathcal B|=12,
\qquad
|X_{\mathrm{carry}}|=62,
\qquad
\Delta_{X_{\mathrm{carry}}}=50.
```

Its endpoint class is $71729$ and all six intermediate classes have additive
order $84997$.

## Finite-Scope Boundary

The panel contains no terminal hit and no same-height endpoint collision.
Carry overload is established only for unrestricted unit-capacity charging on
the full legal-chain domain. No terminal-conditioned charging law, QF2
locality graph, recurrence state, or reduction constructor was tested.

Full report and raw paths:
[`ssr-qf01-compute-return-2026-08-10.md`](./ssr-qf01-compute-return-2026-08-10.md).
