# RWZ K2 Boundary 01 Compute Return

Date: 2026-08-19

Status: completed exact probe outcome; boundary retained; supporting
evidence, not an empirical or theoretical result

## Compute Statement

The adaptive continuation reconstructed the exact $17{,}530$-tuple
residual-$Q=20$ frontier from `RWZ K2 Prefix 01`, ignoring the four
provisional eliminations from its stopped $Q=24$ pass. It then evaluated the
highest surviving ternary-edge slice at residual depth $Q=24$:

```math
\operatorname{edge}_3=21,
\qquad
N_{\mathrm{input}}=2,
\qquad
N_{\mathrm{surv}}=1.
```

The exact tuple outcomes were

```math
\begin{array}{c|c|c|c|c}
(\operatorname{edge}_2,t_1,p_{t_1},a_1)
&\widehat m&\text{status}&(t_2,a_2)&\text{mode}\\ \hline
(5,5,0,2)&5&\text{survived}&(16,7)&\text{bitset witness}\\
(7,7,0,4)&1&\text{eliminated}&-&-
\end{array}
```

Here

```math
m=2^{\operatorname{edge}_2-2}3^{21}\widehat m.
```

The retained prefix is

```math
(p_5,\ldots,p_{28})
=(0,0,0,0,1,1,2,2,2,2,2,3,
4,4,4,4,4,4,6,6,6,6,6,6).
```

Its independently reconstructed congruence values are

```math
G_{24}=14{,}319{,}961
\equiv-5\cdot3^{27}
\pmod{2^{24}},
```

and, in the direct residual coordinates,

```math
2{,}502{,}273
\equiv3^{21}\widehat mD
\pmod{2^{24}}.
```

The complete slice searched $196$ cap schedules and $4$ compatible
multiplier targets in $45.549942$ seconds. It stopped after this first
nonempty descending slice, as preregistered; no lower-$r$ slice was tested in
this continuation.

## Artifacts

- Operational manifest:
  [`RWZ-k2-bdry-01-summary.md`](../../../../../working_data/root-word-zero-exclusion/RWZ-k2-bdry-01-summary.md)
- Slice, tuple, witness, event, checkpoint, and log artifacts:
  [`working_data/root-word-zero-exclusion/`](../../../../../working_data/root-word-zero-exclusion/)
- Preregistration:
  [`rwz-k2-boundary-01.md`](../preregistrations/rwz-k2-boundary-01.md)
- Implementation and focused tests:
  [`tools/probe_rwz_k2_boundary.py`](../../../../../tools/probe_rwz_k2_boundary.py),
  [`tests/test_probe_rwz_k2_boundary.py`](../../../../../tests/test_probe_rwz_k2_boundary.py)

Pinned completed-artifact SHA-256 values are

```text
slices      1ca09146b2565e7b35604b8369ece2ab139dfb36af823986cd94749ffc03ec36
tuples      257f33aad9ddc07377e9dfd9eb50665d90ddf0b1ac8e4fd56463252ea36ac151
witnesses   973ef331474f7788a800c668f33ae622ab1795e79a986ac9e414015a627122b9
checkpoint  4484a4a771170ca81500009728ded2be5e2873b276dfe4a3b05139979d31a575
events      6391c7c52fb2082a371a1300927b2f988c880c48b0d32665316751513408077f
log         604d815007e18f3450f2a7d77de3bf826a53783e34770efc586f6b5e04a0a8bd
```

## Counter Erratum

The raw slice row reports `maximum_residue_count=1947336`; that field was
summed over the two tuple evaluations. The checkpoint's authoritative maximum
is `1674827`. The source reducer and its focused regression test were
corrected after completion. This display-counter defect does not affect any
tuple decision, reconstructed path, congruence value, or stopping condition.

## Scope Boundary

The survivor satisfies only the exact two-cap prefix relaxation through
residual depth $Q=24$. It is not a neutral filter, full-$D$ zero, legal
cycle, or Collatz cycle. The eliminated tuple fails only this necessary
prefix congruence. No conclusion uses verification through $2^{75}$.
