# BOBCAT12 / 16 bounded exact k=3 rotation preregistration

Status: preregistered before execution.

## Purpose

Test BOBCAT12-C44's collision criterion on PINE02's seven exact winding-(3)
rungs, only on the already active deep-renewal branch.  This is an exact
finite arithmetic check, not a state/word/root/cycle enumeration.

## Domain

Exactly the seven rows

[
(T,E,c)=
(653,1035,436),
(706,1119,471),
(759,1203,507),
(812,1287,542),
(865,1371,577),
(918,1455,613),
(971,1539,648).
]

For each:

- (h=0,ldots,6);
- (r=h+40,ldots,47).

No shallower renewal, other winding shell, row, root, state, word or cycle is
included.

There are at most

[
7(8+7+6+5+4+3+2)=245
]

parameter triples.

## Exact quantities

For each rung:

[
H=2^E-3^T,qquad
eta=H/2^E.
]

For each ((j,h,r)):

[
N=
leftlceil
rac{j+1}{300}2^{h+74-r}
ightceil,
qquad
arepsilon=c,2^{h-r-2}.
]

Compute

[
mu(N)=min_{1le qle N}|qeta|
]

from the exact continued fraction of (H/2^E), and compare
(mu(N)gearepsilon) by exact integer arithmetic.

## Method

Python 3 standard-library integers only:

1. Euclidean algorithm for the seven finite continued fractions;
2. exact convergents;
3. last convergent denominator not exceeding (N);
4. exact circular residual
   (min(qHmod2^E, 2^E-(qHmod2^E)));
5. compare against (c2^{E+h-r-2}).

No all-q scan except checkpoint 4 below.

## Limits and checkpoints

- 7 source rationals;
- at most 245 parameter triples;
- source bit length at most 1540 bits;
- verify every (H>0) and odd;
- reconstruct every rational exactly;
- verify convergent denominators strictly increase and terminate at (2^E);
- if any table case has (Nle10000), cross-check it by a direct exact
  residue scan and stop on mismatch;
- record all good r-sets, including holes;
- stop if C44's declared q-strip/index-span or deep-renewal domain differs
  from the checked inputs.

Append exact outcomes here before using them in a theorem.

Environment: local Python 3 standard library only.


## Outcomes

Execution completed exactly on the preregistered active deep-renewal domain.

Integrity checks:

- all seven \(H=2^E-3^T\) were positive and odd;
- every exact continued fraction reconstructed its source rational;
- convergent denominators strictly increased and terminated at \(2^E\);
- no applicable case had \(N\le10000\), so the direct-scan checkpoint had no
  case to execute;
- there were no failed triples and no exceptional holes.

Continued-fraction lengths for
\(T=653,706,759,812,865,918,971\) were

\[
620,\ 640,\ 685,\ 744,\ 763,\ 842,\ 931.
\]

Most importantly,

\[
\boxed{
\text{every preregistered triple }
0\le h\le6,\quad h+40\le r\le47
\text{ is collision-free on all seven }k=3\text{ rungs}.
}
\]

Equivalently, for every such \((T,h,r)\),

\[
\min_{1\le q\le N_{T,h,r}}\|q\beta_T\|
\ge
c_T2^{h-r-2}.
\]

Thus each exact \(k=3\) rung contains at most one passing BOBCAT earlier start
on the active deep-renewal branch.

No cycle, state, exponent-word or root enumeration was performed.
