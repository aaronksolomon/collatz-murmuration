# OAC High-Row Severity Gate 01 — Preregistration

Date: 2026-09-05

Status: authorized directed-interval certification; no new row search

## Question

Classify the established first basin-surviving strict upper-record row

```math
(n,u,z)=(217976794617,137528045312,80448749305)
```

at the exposure/generator-window gate without materializing $D$ or the full
bottom spectrum.

## Imported Exact Bounds

- The row is strict upper-record and
  $m_{\mathrm{mech}}>3.67977806587219\times10^{22}$.
- Every bottom weight satisfies $s_+(g)<2^n/24$.
- $\varepsilon_{n,u}\le\log_2(1+933/36)$ implies ER.

## Certified Comparisons

At $512$-bit directed MPFR precision:

1. enclose $\varepsilon_{n,u}=n-u\log_2 3$ and
   $\delta=2^{\varepsilon_{n,u}}-1=D/3^u$;
2. prove $(2^{71}+3)\delta>1$, so the exact quotient lower endpoint is
   $X_{\mathrm{lo}}=2^{71}+3$;
3. prove $m_{\mathrm{mech}}>X_{\mathrm{lo}}$, so the actual quotient window
   is nonempty;
4. prove the ER threshold from the upper endpoint of $\varepsilon$; and
5. compare

   ```math
   m_{\mathrm{mech}}-X_{\mathrm{lo}}
   \quad\text{with}\quad
   \frac{934}{6}\frac{2^{\varepsilon_{n,u}}}
   {2^{\varepsilon_{n,u}}-1}.
   ```

   The right side strictly bounds $4\mu_{934}/D$. A larger left side proves
   that the generator-window inequality does not fire.

## Dispositions

- `HG1-E`: nonempty actual window, ER certified, generator-window exclusion
  certified non-firing.
- `HG1-C`: generator-window exclusion certified.
- `HG1-U`: directed intervals overlap a required threshold.
- `HG1-A`: an imported premise, sign, or directed-rounding audit fails.

## Durable Artifacts

Prefix: `working_data/oac-hg1-20260905`.

```text
screen -dmS ia161-hg1 /bin/zsh working_data/run_oac_hg1_20260905.zsh
```

The run streams a one-row CSV, event JSONL, atomic checkpoint, full interval
certificate JSON, log, and operational manifest.
