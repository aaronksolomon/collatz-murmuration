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


## Outcomes

Execution completed exactly on the preregistered six-rational \(k=4\) domain.

Integrity checks:

- all six \(H=2^E-3^T\) were positive and odd;
- each continued fraction reconstructed its exact source rational;
- convergent denominators strictly increased and terminated at \(2^E\);
- no applicable table case had \(N\le10000\), so the direct-scan checkpoint
  had no case to execute;
- no input/domain mismatch occurred.

Continued-fraction lengths for
\(T=1012,1065,1118,1171,1224,1277\) were

\[
938,\ 949,\ 996,\ 1100,\ 1131,\ 1163.
\]

The first five rungs are collision-free on **every** active deep-renewal cell
\[
0\le h\le6,\qquad h+40\le r\le47.
\]

The final rung \(T=1277\) has the exact disposition

\[
\boxed{
\begin{array}{c|c}
r-h&\text{collision criterion}\\ \hline
40&\text{fails}\\
41&\text{fails}\\
42&\text{fails}\\
\ge43&\text{passes}.
\end{array}}
\]

Equivalently, for each height \(h\), the bad \(r\)-values are

\[
\{h+40,h+41,h+42\}\cap\{1,\ldots,47\},
\]
and every \(r\ge h+43\) is collision-free.  There are no other holes.

This is the first checked winding rung on which the deep-renewal
\(r\ge h+40\) condition does not by itself imply singleton capacity.

No cycle, state, word or root enumeration was performed.
