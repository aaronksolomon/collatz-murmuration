# SSR QF0--QF1 Compute Return

Date: 2026-08-10

## Computation

For every

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^{u+z}-3^u>1,
\qquad
u+z\le18,
```

every nonzero legal chain
$\mathbf e^\bullet\in\mathscr E_{u,z}$ was enumerated. The canonical tower
was reconstructed by

```math
\kappa_h=[\mathbf e^{[h]}]+2\kappa_{h-1},
\qquad
\mathbf q^{[h]}=\sigma(\kappa_h),
```

```math
\mathbf s^{[h]}
=
\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]}).
```

The four activity words were

```math
\begin{aligned}
X_{\mathrm{class}}&=\{h:[\mathbf e^{[h]}]\ne0\},\\
X_{\mathrm{full}}&=\{h:\operatorname{ord}(\kappa_h)=D\},\\
X_{\mathrm{res}}&=\{h:\mathbf q^{[h]}\ne2\mathbf q^{[h-1]}\},\\
X_{\mathrm{carry}}&=\{(h,t):s_t^{[h]}\ne0\}.
\end{aligned}
```

QF0 partitioned chains by
$\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)$. QF1 used unit
activity weights, unit boundary capacities, unrestricted charging, and

```math
\Delta_{\mathfrak A}
=
|X_{\mathfrak A}|-|\mathcal B(\mathbf e^\bullet)|.
```

Every accepted chain passed the legal-population, mask-source, cokernel-walk,
canonical-residual, carry-reconstruction, terminal-equivalence, and exact
coarea checks.

## Statistics

- rows: `13`
- legal bridges including zero: `5,853`
- positive bridges: `5,840`
- terminal hits: `0`
- distinct rowwise endpoint classes: `5,789`
- endpoint collision pairs: `51`
- maximum endpoint-fiber size: `2`
- intermediate levels: `14,640`
- full-order intermediate levels: `13,496` (`0.921857923497`)

```text
height: 1:763, 2:2375, 3:1863, 4:676, 5:145, 6:17, 7:1
boundary: 2:195, 4:997, 6:2081, 8:1839, 10:652, 12:75, 14:1
```

| Candidate | variable endpoint fibers | different-signature pairs | same-height collision pairs | activity total | mean | min | max | deficit min | deficit max | $\Delta>0$ | $\Delta=0$ | $\Delta<0$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| class | 51 | 51 | 0 | 14640 | 2.506849315068 | 1 | 7 | -10 | -1 | 0 | 0 | 5840 |
| full | 51 | 51 | 0 | 13496 | 2.310958904110 | 0 | 7 | -10 | -1 | 0 | 0 | 5840 |
| residual | 51 | 51 | 0 | 14640 | 2.506849315068 | 1 | 7 | -10 | -1 | 0 | 0 | 5840 |
| carry | 51 | 51 | 0 | 109383 | 18.729965753425 | 1 | 62 | -5 | 50 | 5572 | 101 | 167 |

Activity histograms:

```text
class=residual: 1:763, 2:2375, 3:1863, 4:676, 5:145, 6:17, 7:1
full: 0:73, 1:1107, 2:2389, 3:1618, 4:524, 5:114, 6:14, 7:1
carry: 1:2, 2:51, 3:127, 4:84, 5:63, 6:61, 7:126, 8:190,
9:213, 10:237, 11:412, 12:134, 13:175, 14:259, 15:281,
16:267, 17:213, 18:228, 19:238, 20:216, 21:181, 22:538,
23:87, 24:123, 25:105, 26:77, 27:80, 28:71, 29:95, 30:120,
31:112, 32:96, 33:269, 34:15, 35:15, 36:13, 37:12, 38:13,
39:23, 40:19, 41:36, 42:36, 43:34, 44:54, 45:2, 46:1,
47:2, 50:2, 51:5, 52:11, 53:4, 54:4, 55:7, 62:1
```

Deficit histograms:

```text
class=residual: -10:3, -9:15, -8:91, -7:275, -6:774, -5:1143,
-4:1583, -3:1144, -2:617, -1:195
full: -10:13, -9:38, -8:150, -7:386, -6:824, -5:1198,
-4:1447, -3:1034, -2:566, -1:184
carry: -5:1, -4:9, -3:25, -2:44, -1:88, 0:101, 1:152,
2:149, 3:234, 4:234, 5:319, 6:292, 7:382, 8:257, 9:308,
10:296, 11:239, 12:279, 13:201, 14:337, 15:162, 16:311,
17:113, 18:168, 19:87, 20:78, 21:91, 22:98, 23:151, 24:81,
25:147, 26:39, 27:100, 28:17, 29:16, 30:20, 31:33, 32:23,
33:31, 34:36, 35:21, 36:34, 37:2, 38:2, 39:1, 40:2, 41:5,
42:10, 43:4, 44:3, 45:6, 50:1
```

Intermediate additive-order histogram:

```text
5:1, 13:7, 29:1, 47:5, 73:1, 83:2, 167:2, 233:20, 269:20,
359:28, 667:14, 1201:42, 1319:76, 1631:160, 1909:115,
3841:122, 4843:153, 6005:243, 7727:373, 10289:386,
26207:1037, 45853:1738, 72023:2376, 84997:4019, 111389:3699
```

## Interesting Cases

First endpoint collision, $(u,z,D)=(5,3,13)$ and endpoint class $12$:

```math
L=(0,0,1,1,1,0),
\qquad
L'=(0,0,1,1,2,0).
```

The `class`, `full`, and `residual` words are $(1)$ and $(1,1)$. The carry
words have lengths $5$ and $10$ and are identically one.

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
\Delta_{\mathrm{carry}}=50,
```

with endpoint class $71729$ and all six intermediate classes of additive
order $84997$.

No same-height endpoint collision and no terminal hit occurred in the panel.

## Artifacts

- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_bridges.csv`
- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_rows.csv`
- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_qf0_witnesses.csv`
- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_qf1_worst.csv`
- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_events.jsonl`
- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_checkpoint.json`
- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809.log`
- `working_data/space-scale-rigidity/ssr_qf01_n18_20260809_summary.md`

```text
92241e32ee56ce88b2bdff05c37e6af19413124406a22107253d0ae62ccc1dae  bridges.csv
e837e19f3637294ce09d31560e3e60c5375c5a9d2fb3634ec0e7dec3434f94b4  rows.csv
b4bf0ab1e4b63e8b24bf17946c7e7c3f8d1f718fef24dd789b2536a84334bead  qf0_witnesses.csv
8b0471d79ae1837e1690ecf5e5ee5e9d0d355d86b264bd0e50eb0f7dbf403517  qf1_worst.csv
```
