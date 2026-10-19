# BFS1 review supplement: both endpoints fail necessary R55 screens

Reviewer: internal agent `/root/arithmetic_routes`, supporting ORCA15. Date: 2026-10-19 UTC. This is an independent analytic scope supplement, not a reserved CR15 action or publication.

The accepted source remains `/workspace/scratch/ab29802e6911/support03/product_geometry_pass03.md`, 26,576 bytes, SHA-256 `dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621`. The unchanged independent review is `/workspace/scratch/ab29802e6911/support03/arithmetic_routes_bfs1_review.md`, 12,614 bytes, SHA-256 `5af0fccc635636733d6f6533a019ee5af493f229f2753b5c64757526512dbc34`. This supplement sharpens that review's §1 and §9 scope statements. Its **ACCEPT of BFS1 §§2–7 within their declared scope is unchanged**.

The additional upper-curvature qualification was communicated by `/root/product_geometry`, crediting `/root/actual_continuation`. The reviewer independently checked it against BFS1.6 and BFS1.19. No numerical search, generated data, Lean/Lake check, installation, or external publication was performed.

## Exact necessary conditions and the two failures

Use BFS1's notation

```math
N_*=3^{K+m},\qquad B_*=2^{16}N_*,\qquad
H(x)=\sum_j\frac{x_j-q_j}{q_j(3q_j+1)}.
```

The R55 Taylor identity and BFS1's bound on this same carrier give

```math
\log\Pi(x)=-H(x)+\mathcal C(x),\qquad
0\le\mathcal C(x)\le C_{\rm upper}
:=\frac{8B_*^2}{\kappa q_{\min}^2}
<\frac{N_*}{8q_{\min}^2}.
```

Strict convexity gives \(\mathcal C(x)>0\) for every nonzero displacement. Thus a nonreference point on this carrier with exact product \(\Pi(x)=1\) must satisfy both

```math
H(x)>0,\qquad H(x)\le C_{\rm upper}.
```

For the two constructed ordinary vectors, BFS1.19 instead gives

```math
H(x^-)\le-\frac{40N_*}{q_{\min}^2}<0,
\qquad
H(x^+)\ge\frac{40N_*}{q_{\min}^2}>C_{\rm upper}.
```

Here \(x^-\) is the endpoint with product above one, and \(x^+\) is the endpoint with product below one. The first endpoint fails the positive-first-variation necessity. The second fails the upper-curvature necessity obtained from R55 and the uniform remainder bound. In fact,

```math
H(x^+)-C_{\rm upper}
>\frac{319N_*}{8q_{\min}^2}>0.
```

The earlier review correctly said that \(x^+\) passes the lower-curvature inequalities, because \(H(x^+)>\mathcal C(x^+)\). That statement must not be read as passage through all necessary R55 conditions. **Neither displayed endpoint survives the combined necessary R55 screens.**

## Scope of the accepted construction

The two vectors still simultaneously pay the stated native/PIN/moment/physical gates, R53 compensation, and product congruences, and they still have opposite exact product signs on that declared carrier. The accepted proof needs no change. It does not furnish a product straddle on a carrier additionally restricted by all these R55 necessities, an exact ordinary integer product point, or an escape from the strongest inherited product-potential screen.

These are exclusions of the two displayed endpoints. They do not show that the whole bounded carrier is empty after R55 screening, nor do they exclude a union in which the root, word, or outside history changes. This supplement also does not review BFS2/BFS3; any use of their inherited BFS1 sign mechanism must retain the appropriate necessary-screen qualification unless a separately checked change removes it.
