# BOBCAT12 / 17 bounded exact k=4 rotation preregistration

Status: preregistered before execution.

## Domain

Exactly the six winding-(4) rows

[
(T,E,c)=
(1012,1604,675),
(1065,1688,711),
(1118,1772,746),
(1171,1856,781),
(1224,1940,817),
(1277,2024,852),
]

with

[
h=0,ldots,6,qquad r=h+40,ldots,47.
]

At most (6cdot35=210) parameter triples are included.  No other shell,
row, root, state, word or cycle is checked.

## Predicate and method

For rung (j=0,ldots,5),

[
H=2^E-3^T,quadeta=H/2^E,
]

[
N=leftlceilrac{j+1}{300}2^{h+74-r}ightceil,
quad
arepsilon=c2^{h-r-2}.
]

Use Python 3 standard-library integer arithmetic only:

1. exact Euclidean continued fraction of (H/2^E);
2. exact convergents;
3. select the record convergent denominator not exceeding (N);
4. compare the exact circular residual with (c2^{E+h-r-2}).

## Checkpoints

- every (H>0) and odd;
- exact reconstruction of every source rational;
- strictly increasing convergent denominators terminating at (2^E);
- record every good r-set, including holes;
- direct exact residue scan for any declared case with (Nle10{,}000);
- stop on a mismatch or if C47's domain/index span differs.

Source bit length at most 2025 bits.  No all-q loop except the small-N
checkpoint, no network/package/external job.

Append outcomes here before theorem use.
