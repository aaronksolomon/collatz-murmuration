# AOP D2 Residue-Deficit Descent Audit 02 — Factual Compute Return

Date: 2026-08-12

Status: completed finite null probe outcome; not an empirical or theoretical result

## Compute Statement

For preregistered sparse-excess ordered excursion skeletons with two-level D1
profile $B=(r_{\mathrm{def}},u-r_{\mathrm{def}})$, compute exactly

```math
q_{\mathcal S}
=Q_{L_{\mathcal S}}^{\mathrm K}(\gamma)\bmod D,
\qquad
g_{\mathcal S}=\gcd(D,q_{\mathcal S}),
\qquad
d_{\mathcal S}=D/g_{\mathcal S}.
```

Exhaust the complete legal one-move graphs on four discovery rows. On eight
actual-scale validation rows, run fixed-seed multi-start beam descent retaining
only strict decreases of $d_{\mathcal S}$. Admit only a nonzero,
plateau-passing exact obstruction hit $d_{\mathcal S}=1$ to the integral-orbit
and AOP cylinder gate.

## Exact Statistics

- Registered coprime positive-$D$ rows: $12$; four discovery and eight
  validation.
- Distinct evaluated cyclic skeletons: $14{,}309$; discovery/validation split
  $122/14{,}187$.
- Direct-affine/Knight-boundary admissibility mismatches: $0$.
- Finite plateau passes/rejections: $14{,}299/10$; all $10$ rejections were in
  discovery, and one was the sole height-zero bridge.
- Exact obstruction hits $q_{\mathcal S}=0$: $0$.
- Positive distinct-state completions: $0$.
- Cylinder identity/capacity checks entered: $0$.
- Validation candidates with $g_{\mathcal S}>1$: $936/14{,}187$.
- Strict validation best-so-far improvements after the seed level: $11$.

On every discovery row, every evaluated skeleton had
$g_{\mathcal S}=1$ and hence $d_{\mathcal S}=D$. Thus all $122$ discovery
vertices were simultaneously global and one-move local deficit minima; the
number of nonglobal local minima was $0$.

For the eight validation rows, the exact maximum observed gcds and equivalent
minimum observed deficits were

| $(u,r_{\mathrm{def}},z)$ | evaluated | $g_{\mathcal S}>1$ | $g_{\max}$ | $d_{\min}$ |
|---|---:|---:|---:|---:|
| $(100,92,93)$ | $1{,}040$ | $0$ | $1$ | $D_{100,93}$ |
| $(101,92,93)$ | $2{,}025$ | $32$ | $47$ | $D_{101,93}/47$ |
| $(101,93,94)$ | $2{,}288$ | $429$ | $2{,}735$ | $D_{101,94}/2{,}735$ |
| $(102,93,95)$ | $2{,}175$ | $204$ | $1{,}207$ | $D_{102,95}/1{,}207$ |
| $(192,184,185)$ | $2{,}153$ | $86$ | $881$ | $D_{192,185}/881$ |
| $(193,184,185)$ | $2{,}174$ | $183$ | $1{,}081$ | $D_{193,185}/1{,}081$ |
| $(375,367,368)$ | $1{,}040$ | $0$ | $1$ | $D_{375,368}$ |
| $(376,367,369)$ | $1{,}292$ | $2$ | $6{,}529$ | $D_{376,369}/6{,}529$ |

Here $D_{u,z}=2^{u+z}-3^u$; every displayed deficit is therefore an exact
integer expression.

## Artifacts And Scope Boundary

- Frozen domain, seeds, moves, and falsification targets:
  `working_data/actual-orbit-packing/d2-audit-02/preregistration.md` and
  `working_data/actual-orbit-packing/d2-audit-02/domain.csv`.
- Append-only evaluated-candidate stream:
  `working_data/actual-orbit-packing/d2-audit-02/aop_d2_audit02_records.csv`.
- Row summaries, checkpoint, manifest, and log share prefix
  `working_data/actual-orbit-packing/d2-audit-02/aop_d2_audit02`.
- Reproducer: `tools/probe_aop_d2_residue_descent.py`; focused regression:
  `tests/test_probe_aop_d2_residue_descent.py` ($4$ tests passed).
- Discovery is exhaustive only on its four small rows. Validation is a
  fixed-seed sampled descent. No exact closure was found, so the run supplies
  no completed object on which to test the coupled plateau--actual-orbit
  capacity interface and establishes no uniform D2 deficit.
