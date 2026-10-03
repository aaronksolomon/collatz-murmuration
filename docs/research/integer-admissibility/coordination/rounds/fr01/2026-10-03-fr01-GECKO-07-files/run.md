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


## Outcome

Executed once after preregistration with Python built-in integer arithmetic.

Exact replay code:

\`\`\`python
u = 137_528_045_312
n = 217_976_794_617
h = 65_470_613_321

assert (n*h) % u == 1

pairs = []
same = []
opposite = []
for k1 in range(1, 32):
    for k2 in range(1, 33-k1):
        d1 = (k1*h) % u
        d2 = ((k1+k2)*h) % u
        row = (k1, k2, d1, d2)
        pairs.append(row)
        if 0 < d1 < d2 < u:
            same.append(row)
        else:
            opposite.append(row)
\`\`\`

Recorded output:

\`\`\`text
inverse_check = 1
visited_pairs = 496
same_orientation = 214
opposite_orientation = 282
first_same = (1, 1, 65470613321, 130941226642)
\`\`\`

Disposition: PASS. This exactly reproduces QUAIL-Q5's stated finite
phase-order counts and first same-orientation survivor. No other \(K\)-domain,
root or bridge candidates were evaluated.
