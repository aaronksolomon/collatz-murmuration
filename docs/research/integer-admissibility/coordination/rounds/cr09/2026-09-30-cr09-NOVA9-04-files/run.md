# NOVA9/04 bounded thin-ground row check

Status before execution: **preregistered, not yet run**.

## Purpose

Test only whether exact **row arithmetic** can satisfy the strengthened
thin-ground necessary conditions used in F2/r2. This is not a cycle search,
ground-decoder search, E1/E2 execution, or evidence of a positive cycle.

## Domain

For each integer (5le ule2000), take the unique closest positive row
[
n=lceil ulog_2 3ceil,qquad z=n-u,
]
computed exactly as the least (n) with (2^n>3^u). Retain only
[
gcd(u,z)=1,quad 1/2<z/u<2/3,quad D=2^n-3^u>1.
]

## Exact quantities

Compute
[
ho_{m mech}=sum_{t=0}^{u-1}
2^{t+lfloor tz/ufloor}3^{u-1-t},
]
the greatest positive (X_starequiv3pmod4) with
(DX_star<ho_{m mech}), and
[
G=(ho_{m mech}-DX_star)/4.
]

For each row record a hit only if all of the following hold:

1. (8mid G);
2. (933G<mu D) for at least one
   (muin{3,5,7,8});
3. with (v=
u_2(G)), there is a phase (p) satisfying
   [
   lfloor pn/ufloor=v+3,qquad
   a_{p-1}=lfloor pz/ufloor-lfloor(p-1)z/ufloor=1.
   ]
   This is only the arithmetic form of SDP-R18j's necessary phase pin; no
   decoder is inferred.

Also classify whether (v=3), (vin{4,5}), or (vge6), because the
decoded-disjoint B6 normal form F2-C9 permits (v=3) or (vge6), but not
(4,5).

## Limits and output

- Maximum (u): 2000.
- One closest row per (u); no neighboring-row expansion.
- Exact Python integers only; no floating-point decisions.
- Stop after the declared domain; no automatic widening.
- Output: total retained rows, total thin seam-zero phase-pin hits, and the
  first 20 exact hit tuples
  ((u,z,n,mu_{min},
u_2(G),p,D,G,X_star)).

## Environment / command

CPython, standard library only.

`python thin_ground_scan.py`

The result is a relaxed row-arithmetic control. It deliberately omits a
decoded ground ideal, the decoded positive parent, common-parent incidence,
and every cycle-scale support/basin premise not encoded by the row itself.
