# Unit-Seam Compute Return

> [!CAUTION]
> **Faulty and superseded.** This prompt was passed to the theory agent before
> the 2026-08-07 validation audit. It contains an off-by-one snap-height
> definition, an under-specified inverse-top coupling condition, incorrect
> rotation and witness-norm labels, and overstates an interrupted
> $(u,z)=(29,17)$ computation
> and a projected two-phase join as exhaustive. Do not reuse it as a theory
> handoff or factual compute record. Its corrected replacement is
> [`unit-seam-compute-return-corrected-2026-08-07.md`](./unit-seam-compute-return-corrected-2026-08-07.md).
>
> This file is retained unchanged below this notice as provenance for the
> theory response that received it.

Date: 2026-08-07

Status: factual compute summary; no interpretation or strategic recommendation

## Compact notation

Fix a coprime positive row

```math
n = u + z, \qquad 0 < z < u, \qquad D = 2^n - 3^u > 1,
```

with lower-mechanical word $a$ and cyclic bridge operator

```math
(\mathsf{A}_a^{\mathrm{br}} x)_t = 2^{a_t+1} x_{t+1} - 3 x_t.
```

For a nonzero legal parent bridge $L$ of height $H$, write $J = \{t : L_t = H\}$ and $K_t = \min\{L_t, H-1\}$ (top-clipping bijection). Define the snap residual

```math
q^{\mathrm{snap}}(K)_t
= 2^{a_t+1} m^{\mathrm{snap}}_{t+1} - 3\, m^{\mathrm{snap}}_t - 2^{H - K_t},
```

where $m^{\mathrm{snap}} = \operatorname{nint}(\mathsf{A}^{-1}\mathbf{s})$ with $s_t = 2^{H-K_t}$. For a legal binary top mask $\mathbf{e} \in \{0,1\}^u$, define the parity residual $\mathbf{q}^{\mathrm{par}}(\mathbf{e})$ via the exact parity quantizer on the cycle-facing strip $\tfrac{1}{2} < z/u < \tfrac{2}{3}$.

The primitive seam template is

```math
\boldsymbol{\delta}^{\star} = (0, 1, -2, 1, 0, 1, 0, \ldots, 0),
\qquad |\operatorname{supp}\boldsymbol{\delta}^{\star}| = 4,
\qquad \text{zero-run} = u - 5.
```

The seam-realizability question is: does there exist a legal pair $(K, \mathbf{e})$ with

```math
\mathbf{q}^{\mathrm{snap}}(K) - \mathbf{q}^{\mathrm{par}}(\mathbf{e})
= \pm\operatorname{Rot}^j \boldsymbol{\delta}^{\star}
```

for some $j$? The first coprime row in the cycle-facing band has $(n, u, z) = (46, 29, 17)$, $D = 1{,}738{,}366{,}812{,}781$.

---

- **Exact quantizer-mismatch census, $u \in [3, 14]$, cycle-facing strip.**
  Exhausted every legal inverse-top lift on 5 rows; computed exact
  $\mathbf{q}^{\mathrm{snap}}(K)$, $\mathbf{q}^{\mathrm{par}}(\mathbf{e})$,
  and $\Delta\mathbf{q} = \mathbf{q}^{\mathrm{snap}} - \mathbf{q}^{\mathrm{par}}$ for each lift.

  - Outcome statistics: `5` rows; `47,095` legal bridges; `47,089` legal
    inverse-top lifts; `0` exact quantizer collisions
    ($\Delta\mathbf{q} = \mathbf{0}$); minimum mismatch support size `3`
    (first at $(u,z) = (14,9)$); minimum $\|\Delta\mathbf{q}\|_\infty = 1$.
  - Per-row minimum-support records:

    | $(n,u,z)$ | lifts | $\min\lvert\operatorname{supp}\rvert$ | zero-run | realizing $J$ |
    |---|---:|---:|---:|---|
    | $(8,5,3)$ | $6$ | $4$ | $1$ | $\{2,3\}$ |
    | $(13,8,5)$ | $98$ | $3$ | $3$ | $\{5,6,7\}$ |
    | $(18,11,7)$ | $1{,}767$ | $4$ | $6$ | $\{2,4,8,9,10\}$ |
    | $(21,13,8)$ | $9{,}689$ | $4$ | $8$ | $\{5,7,8\}$ |
    | $(23,14,9)$ | $35{,}529$ | $3$ | $6$ | $\{10\}$ |

  - Interesting case: $(u,z) = (14,9)$, lift `23796`, parent height `3`.
    $\mathbf{q}^{\mathrm{snap}} = (0,1,0,0,0,0,0,2,-2,2,-2,0,0,0)$,
    $\mathbf{q}^{\mathrm{par}} = (0,0,0,0,0,0,0,0,0,2,-2,0,0,0)$,
    $\Delta\mathbf{q} = (0,1,0,0,0,0,0,2,-2,0,0,0,0,0)$, $\lvert\operatorname{supp}\rvert = 3$.

- **Exact quantizer-mismatch census, $u = 17$, cycle-facing strip.**
  Exhausted every legal inverse-top lift on 2 rows.

  - Outcome statistics: `2` rows; `1,079,388` legal inverse-top lifts;
    `0` exact quantizer collisions; minimum mismatch support size `4`
    (both rows); minimum $\|\Delta\mathbf{q}\|_\infty = 1$.
  - Per-row minimum-support records:

    | $(n,u,z)$ | $D$ | lifts | $\min\lvert\operatorname{supp}\rvert$ | zero-run |
    |---|---:|---:|---:|---:|
    | $(27,17,10)$ | $5{,}077{,}565$ | $312{,}454$ | $4$ | $12$ |
    | $(28,17,11)$ | $139{,}295{,}293$ | $766{,}934$ | $4$ | $7$ |

  - Interesting case: $(u,z) = (17,10)$, lift `59469`.
    The minimum-support mismatch is exactly $\operatorname{Rot}^{11}\boldsymbol{\delta}^{\star}$:

    ```math
    \Delta\mathbf{q} = (0,0,0,0,0,0,0,0,0,0,0,1,-2,1,0,1,0),
    ```

    $\lvert\operatorname{supp}\rvert = 4$, zero-run $= 12 = u - 5$,
    $\|\Delta\mathbf{q}\|_\infty = 1$. Parent bridge
    $L = (0,0,1,0,0,0,0,1,1,1,1,2,2,1,1,0,1,0)$, $J = \{11,12\}$.
    First occurrence of the primitive seam template in the census.

- **Exact top-mask parity atlas, $u \in [3, 20]$, cycle-facing strip.**
  Enumerated every legal binary top mask; computed $\mathbf{q}^{\mathrm{par}}$,
  parity state, cyclic component structure, and neutral-mask tests.

  - Outcome statistics: `10` rows; `97,448` total masks;
    full binary neutral masks ($\mathbf{q}^{\mathrm{par}} = \mathbf{0}$): `0`;
    proper neutral component unions: `0`; top-atomic masks: `97,448` (`100 %`);
    positive-everywhere parity states: `96,637` (`99.2 %`).
  - Interesting case: $(n,u,z) = (29,18,11)$, $D = 149{,}450{,}423$.
    Maximum parity-state cyclic component count: `7`. Mask $e_{14} = 1$
    (single-phase top). Parity state
    $(0,2,0,2,0,0,2,0,2,0,0,2,0,2,1,0,2,2)$; longest state zero-run: `2`.
  - Interesting case: $(n,u,z) = (33,20,13)$, $D = 5{,}103{,}150{,}191$.
    Maximum parity-source zero-run: `18` $= u - 2$. Mask $e_{19} = 1$;
    residual support size `2`.

- **Unit-seam parity-decoder pilot, $(u,z) = (29,17)$, SMT backend.**
  Tested canonical template (rotation $= 0$, sign $= +1$) of
  $\boldsymbol{\delta}^{\star}$ using the SMT gate cascade, solver timeout
  60 s.

  - Outcome statistics: `1` of `58` templates attempted.
    - centered-cells: `sat` in $0.036$ s.
    - parity-decoder (SMT, timeout 60 s): `unknown` after $60.011$ s.
  - $5{,}668{,}703$ legal binary masks exist on $(29,17)$. SMT parity search
    is inconclusive at this timeout.

- **Unit-seam parity-decoder enumeration, $(u,z) = (29,17)$,
  template (rotation $= 0$, sign $= +1$).**
  Replaced SMT parity-decoder with exact enumeration over all legal binary
  masks; terminated at first centered parity candidate.

  - Outcome statistics: `1` of `58` templates attempted.
    - centered-cells: `sat` in $0.037$ s ($\mathbf{q} = \mathbf{0}$ witness).
    - parity-decoder (enumerate): `sat` in $0.048$ s; `989` masks scanned.
    - dyadic-decoder (SMT, no timeout): `unknown`; killed after ${\approx}720$ s.
  - Realized parity candidate:

    ```math
    J = \{16, 18, 24, 25, 26, 27, 28\},
    ```
    ```math
    \mathbf{q} = (-1,1,-1,0,0,3,-2,1,0,0,-1,-1,1,1,0,-2,0,1,0,0,1,-1,0,2,-1,-2,1,1,0).
    ```

  - Scan rate: $989 / 0.048\,\mathrm{s} = 20{,}600$ masks/s. Projected
    full-scan time (UNSAT template): $5{,}668{,}703 / 20{,}600 \approx 275$ s.
  - SMT dyadic-decoder is unbounded and non-progressive; probe architecture
    redesign required before the remaining `57` templates can be evaluated.

- **Bridge census, $(u,z) = (29,17)$.**
  Exhausted all legal rooted bridges; bridge height is bounded by $11 < z = 17$.

  - Distribution by height:

    | $h$ | bridges |
    |---:|---:|
    | $1$ | $104{,}975$ |
    | $2$ | $3{,}798{,}981$ |
    | $3$ | $13{,}190{,}031$ |
    | $4$ | $13{,}196{,}290$ |
    | $5$ | $7{,}014{,}174$ |
    | $6$ | $2{,}658{,}568$ |
    | $7$ | $647{,}194$ |
    | $8$ | $113{,}715$ |
    | $9$ | $13{,}086$ |
    | $10$ | $548$ |
    | $11$ | $6$ |
    | ${\geq}12$ | $0$ |

  - Total: `40,737,569` bridges; enumeration rate $679{,}000$ bridges/s;
    full census completed in ${\approx}60$ s.
  - Consequence: a two-phase join probe (Phase A — parity hash map from
    $5{,}668{,}703$ masks, ${\approx}275$ s; Phase B — snap enumeration over
    $40{,}737{,}569$ bridges checking all `58` templates simultaneously,
    ${\approx}33$ min) replaces all five SMT gates with exact deterministic
    enumeration and covers $(29,17)$ completely in ${\approx}38$ min.

All results above are exact and exhaustive within the stated domains.
No SMT `unknown` result constitutes a positive or negative claim.
