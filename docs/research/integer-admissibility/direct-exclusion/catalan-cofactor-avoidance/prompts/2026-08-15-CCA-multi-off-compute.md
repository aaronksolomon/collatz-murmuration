# CCA Multi-Off Construction — Compute Return

Date: 2026-08-15

Status: completed exact selected-factor probe outcome; supporting evidence only

## Exact Computation

On

```math
u=27,\qquad z=26,\qquad n=53,\qquad
D=2^{53}-3^{27}=5\cdot47\cdot38296058115983,
```

the probe selected, over each of $\mathbb F_5$ and $\mathbb F_{47}$, the
irreducible factor pair

```math
\Phi(X)=X^2+X+1\mid U_{27}(X),
\qquad
\Psi(X)=X+1\mid U_{26}(X).
```

The exact Łukasiewicz-path dynamic program used the additive product

```math
\mathbb F_5^3\times\mathbb F_{47}^3,
\qquad
5^3 47^3=12{,}977{,}875
```

residue states. It completed all $26$ preterminal layers and $377$ height
transitions. The first reconstructed synchronized path was

```math
(h_r)_{r=0}^{26}
=
(0,4,3,4,3,2,4,5,4,3,2,1,2,2,2,1,0,0,0,0,0,0,0,0,0,0,0),
```

equivalently

```math
(L_t)_{t=0}^{27}
=
(0,0,0,0,0,0,0,0,0,0,0,0,1,2,2,2,1,2,3,4,5,4,2,3,4,3,4,0).
```

Its scalar lift is

```math
\mathcal B_{27}(L)=6178745217482821,
\qquad
\gcd(D,\mathcal B_{27}(L))=1.
```

Independent exact polynomial-gcd classification gave

| $p$ | $\mathcal B_{27}(L)\bmod p$ | binary gcd degree | ternary gcd degree | local state |
|---:|---:|---:|---:|---|
| $5$ | $1$ | $2$ | $1$ | `O` |
| $47$ | $7$ | $2$ | $1$ | `O` |
| $38296058115983$ | $13079860809558$ | $0$ | $0$ | `0` |

Thus

```math
H_{\mathrm{diag}}^{\mathrm{Ap}}(L)=1,
\qquad
H_{\mathrm{pair}}^{\mathrm{Ap}}(L)=5\cdot47=235,
```

and the exact full signature is
`5:O|47:O|38296058115983:0`.

## Artifacts And Scope Boundary

- operational manifest:
  `working_data/catalan_cofactor_avoidance/cca-multi-u27-01_summary.md`
- exact witness:
  `working_data/catalan_cofactor_avoidance/cca-multi-u27-01_hits.jsonl`
- checkpoint and counters:
  `working_data/catalan_cofactor_avoidance/cca-multi-u27-01_checkpoint.json`
- event stream and combined log:
  `working_data/catalan_cofactor_avoidance/cca-multi-u27-01_events.jsonl`,
  `working_data/catalan_cofactor_avoidance/cca-multi-u27-01.log`
- implementation and focused regression test:
  `tools/probe_cca_multi_off.py`, `tests/test_probe_cca_multi_off.py`

The computation is exact for the displayed row and selected irreducible
factor pairs. It establishes two distinct off-diagonal paired primes for this
profile. It does not establish minimality in $u$, does not test every factor
pair on the row, and is not a complete false cover because the third prime is
unpaired.
