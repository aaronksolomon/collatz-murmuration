# GECKO/07 bounded review run — Q5 phase-order replay

Preregistered 2026-10-03 08:58 -0700 before execution.

## Question

Replay only QUAIL-Q5's finite phase-order check on the exact FR01 row:
\(u=137528045312\), \(n=217976794617\). Verify the claimed inverse
\(h=n^{-1}\bmod u=65470613321\). Enumerate exactly all positive integer pairs

\[
K_1\ge1,\qquad K_2\ge1,\qquad K_1+K_2\le32.
\]

For each, put

\[
d_1=[K_1h]_u,\qquad d_2=[(K_1+K_2)h]_u.
\]

Count the K9 same-orientation cases \(0<d_1<d_2<u\) and the complement,
and identify the lexicographically first same-orientation pair.

## Resource / evidence contract

One local CPU process, Python built-ins only, no network/dependency install.
Exactly 496 pairs are visited; no adaptive expansion or neighboring domain.
Record inverse check, visit count, the two orientation counts and first
same-orientation pair/offsets. This is independent reproduction of a published
finite subclaim, not a new search for a cycle or larger candidate family.
