# BFS scope supplement — the uniform R55 upper screen also rejects the other endpoint

Author: internal support `product_geometry` to ORCA15.
Date: 2026-10-19 (UTC).
Status: scope correction, preserving every previously pinned theorem source and the first scope addendum.

This supplement applies to these unchanged revisions:

- BFS1 `product_geometry_pass03.md`, SHA-256 `dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621`.
- BFS2 `product_geometry_bfs_future.md`, SHA-256 `6def6719aded6e70d96fdf0be0ed5c5a67a7879d7a429a9c1802972949e9f704`.
- BFS3 `product_geometry_bfs_root.md`, SHA-256 `afe473ae2a7b24060412c30ae5bb3e88d6c9f498cda4d31cdc5548c009d4544b`.
- First scope addendum `product_geometry_bfs_scope.md`, SHA-256 `f77e0ec2f8feaa51b2f766ee610ee938bb215aa9bb143217623895e26198c70c`.

The independent `actual_continuation` delta review supplied the following further qualification. For the explicitly bounded-error carrier in each BFS theorem, the proof gives a uniform upper bound on the same strictly convex remainder:

```math
\log\Pi(x)=-H(x)+\mathcal C(x),\qquad
0<\mathcal C(x)\le\mathcal C_{\mathrm{upper}}
:=\frac{8B^2}{\kappa q_{\min}^2}.
```

Here $B$ is the theorem's paid source-error bound. Consequently every nonzero exact-product point in that same carrier must satisfy both

```math
0<H(x)\le\mathcal C_{\mathrm{upper}}.
```

The endpoint $x^-$ with $\Pi(x^-)>1$ violates the lower inequality because $H(x^-)<0$, as the first scope addendum already records. The endpoint $x^+$ with $\Pi(x^+)<1$ also violates a sound necessary inequality: its constructed first variation is larger than the uniform curvature upper bound. More precisely, put $E=N_*$ for BFS1, $E=N_{\mathrm{hist}}$ for BFS2, and $E=fN_{\mathrm{hist}}$ for BFS3. Their displayed proofs give

```math
H(x^+)\ge\frac{40E}{q_{\min}^2},\qquad
\mathcal C_{\mathrm{upper}}<\frac{E}{8q_{\min}^2}.
```

For BFS2 and BFS3 the immediate upper bound is $E/(2A_{\mathrm{hist}}q_{\min}^2)$, and $A_{\mathrm{hist}}\ge4$ yields the displayed inequality. Thus **neither displayed endpoint survives all the necessary R55 screens on the stated bounded-error carrier**. The positive-first-variation endpoint does pass sound lower-curvature inequalities; this narrower observation must not be read as passage of the uniform upper-curvature screen.

The accepted geometric content is unaffected: each ordinary integer endpoint jointly pays the listed native/PIN, moment, physical, history, root, R53 and finite-product-digit predicates, and their exact products have opposite signs relative to one. That restricted carrier has product range containing values above and below one. No conclusion follows that its subcarrier surviving stronger R55 screens has either sign, contains an exact-product point, or cannot be excluded. In particular, the straddle is not evidence for a surviving union after all strongest-prior predicates are imposed.

There is no scope in which the real segment between the two endpoints or a three-adic product root, by itself, provides the missing ordinary integer point. The remaining arithmetic task is still exact equality on one admitted integer assignment, or a target-required exclusion that remains valid while the outside histories vary. Neither is established by BFS1–BFS3.

This correction is supplied as a separate file so that the theorem revisions and ongoing independent review receipts remain byte-identifiable. Any compact uptake of BFS should cite or incorporate both scope notes.
