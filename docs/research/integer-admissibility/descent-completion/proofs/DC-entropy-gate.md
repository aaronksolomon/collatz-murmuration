# Fixed-row logarithmic gate certificate

Date: 2026-09-19. Status: independently verified exact rational certificate.
This certificate supplies the fixed-row arithmetic premise of RR-R33;
its support, exposure and cheap-prefix conclusions have separate analytic
imports and hypotheses.

## Certified statement

```math
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\qquad
\Lambda_{n,u}=2^n/3^u,\\
0<\Lambda_{n,u}-1<\frac{1036079}{2^{60}}<2^{-40}.
\tag{DC-EG.1}
\end{gathered}
```

## Finite rational certificate

Define for rational $0\le y<1$:

```math
\begin{aligned}
A(y)&=2\sum_{k=0}^{63}\frac{y^{2k+1}}{2k+1},\\
B(y)&=A(y)+\frac{2y^{129}}{129(1-y^2)}.
\end{aligned}
\tag{DC-EG.2}
```

Every omitted denominator is at least $129$, so the positive series tail gives

```math
A(y)\le\ln\frac{1+y}{1-y}\le B(y).
\tag{DC-EG.3}
```

Put

```math
\begin{aligned}
t_-&=nA(1/3)-uB(1/2),\\
t_+&=nB(1/3)-uA(1/2).
\end{aligned}
\tag{DC-EG.4}
```

The complete finite arithmetic obligation is

```math
0<t_-\le t_+<1,\qquad
\frac{t_+}{1-t_+}\le\frac{1036079}{2^{60}},\qquad
1036079<2^{20}.
\tag{DC-EG.5}
```

These are rational comparisons of explicitly displayed 64-term sums;
clearing their positive denominators gives integer inequalities.
They have been independently checked. No decimal approximation or huge
integer $2^n$ or $3^u$ is a premise.

## Derivation

1. At $y=1/3$ and $y=1/2$, (DC-EG.3) bounds $\ln2$ and $\ln3$.
   Thus $t_-\le t:=n\ln2-u\ln3\le t_+$.
2. For $0<t<1$, comparison of power series gives
   $e^t<\sum_{k\ge0}t^k=1/(1-t)$; strictness holds already at
   the quadratic coefficient. Hence

   ```math
   0<\Lambda_{n,u}-1=e^t-1
   <\frac{t}{1-t}\le\frac{t_+}{1-t_+}
   \le\frac{1036079}{2^{60}}<2^{-40}.
   \tag{DC-EG.6}
   ```

This proves (DC-EG.1). The certificate is a fixed-row logarithmic gate,
not full-row integer exclusion or MCC.

## Verification and provenance

The independent saved-record checker uses a recurrence for the atanh powers
and a direct $\ln3$ enclosure at $y=1/2$. The collector used
$\ln3=\ln(3/2)+\ln2$; its interval lies inside the independent interval.
The checker also reproduces every saved rational cap and entropy margin,
verifies coverage and matching CSV/JSONL/summary/checkpoint records, and
checks source hashes. Decimal cross-checks are supplementary; (DC-EG.5)
is established by exact fractions.

Durable verification records:

- [validate_saved.py](../../../../../working_data/descent-completion/mcc-barrier/entropy-01/validate_saved.py)
- [validation.json](../../../../../working_data/descent-completion/mcc-barrier/entropy-01/validation.json)
- [validation.log](../../../../../working_data/descent-completion/mcc-barrier/entropy-01/validation.log)
- [entropy-execution.md](../../../../../working_data/descent-completion/mcc-barrier/notes/entropy-execution.md)
- [entropy-01.md](../../../../../working_data/descent-completion/mcc-barrier/compute-returns/entropy-01.md)

No new row, class, word or trajectory was generated during this validation.
