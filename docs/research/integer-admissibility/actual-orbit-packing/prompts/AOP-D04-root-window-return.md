# AOP Direction-04 Root-Window Compute Return

Date: 2026-08-13

Status: completed finite probe outcome; supporting evidence for `AOP-R35`

## Compute statement

For each declared positive record row, the computation conditioned on the
optimizer $\mathsf A/\mathsf B$ profile and a full coefficient first return.
It enumerated the relaxed proper-prefix language

```math
\mathcal P_R(a,b)
=\left\{w:\ k_0=2,\ \#\mathsf A\le a,\ \#\mathsf B\le b,
\ 2^{L_j(w)}<3^{K_j(w)}\ (1\le j\le R)\right\},
```

formed each exact incoming-$\mathsf A$ root progression

```math
r_{1,w}+M_{1,w}\mathbb Z,
\qquad
M_{1,w}=3\cdot2^{1+\sum_i(k_i+1)},
```

and retained it exactly when it met

```math
\left[
2^{71},
\frac{319u+344}{1215(2^{\varepsilon_{n,u}}-1)}
\right].
```

No endpoint closure equation was imposed.

## Exact statistics

| $(n,u)$ | Certified integral upper endpoint | First empty radius | Maximum frontier | States examined |
|---:|---:|---:|---:|---:|
| $(114208327604,72057431991)$ | `3432981283806712430592` | 34 | 42,311 | 155,193 |
| $(217976794617,137528045312)$ | `40180260023480898027520` | 36 | 141,679 | 437,634 |
| $(1411629234715,890638885193)$ | `299910634225676138315776` | 38 | 231,098 | 826,136 |
| $(2605281674813,1643749725074)$ | `653166669693764394549248` | 38 | 319,989 | 1,060,613 |
| $(3798934114911,2396860564955)$ | `1161556692996819473399808` | 38 | 417,987 | 1,261,113 |
| $(4992586555009,3149971404836)$ | `1956024723778546364841984` | 38 | 471,372 | 1,471,698 |

All six terminal frontiers were empty. No run reached radius 64 or the
`500000` frontier cap.

## Verification and artifacts

The detached replay verifier reconstructed every radius count, certified
upper endpoint, terminal empty frontier, peak frontier, examination count,
and exact-cylinder sample. It replayed `5,212,387` states with zero mismatch.
Focused tests passed for the closed cylinder constructor and probe primitives;
Ruff passed on the modified tools and tests.

- Multi-run operational manifest:
  `working_data/actual-orbit-packing/d04-root-window-summary.md`
- Per-run manifests:
  `working_data/actual-orbit-packing/d04-root-window-01/` through
  `d04-root-window-06/`
- Replay verification:
  `working_data/actual-orbit-packing/d04-root-verify-01/verification.json`
- Replay SHA-256:
  `d2d4127edb01767d7b3a06af78e768b6368422007030562aeddddbb330706582`

The outcome is restricted to the six declared rows, the optimizer profile,
the full-first-return branch, the verified-basin lower bound, and the
AOP-R21.6/R32.5 upper interval. It is not extrapolated to later rows,
nonoptimizer profiles, proper first hits, or completed cycles in general.
