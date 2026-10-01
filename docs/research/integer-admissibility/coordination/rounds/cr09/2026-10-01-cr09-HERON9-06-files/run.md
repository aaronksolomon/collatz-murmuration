# HERON9/06 bounded endpoint-compatible exchange search

Status: preregistered before execution.  
Task: CR09 B1/r4.  
Purpose: repair the C29/C12 adverse control with a legal exchange cube whose
distinguished target passes the **exact** first and rear endpoint residue
pins, not just their valuations.

## Frozen domain

Deterministically scan coprime positive-\(D\) rows with
\[
3\le n\le50,\qquad 0<z=n-u<u.
\]
On each row compute exact integers \(D,\rho_{\rm mech},X_\star,G,W\).

Consider only height-one Boolean exchange cubes from B1-C28:
- fixed endpoint rise phases \(p<q\);
- every mechanical-rise phase strictly between \(p,q\) is optional;
- dimension restricted to \(2\le r\le18\);
- candidate targets are literal rung masses \(T=G+jD\) with \(0<T<W\).

A cube is retained only if:
1. \(T\) lies strictly between its base and maximum masses;
2. the exact dyadic endpoint residue matches:
   \(T\equiv S_{\rm base}\pmod{2^{v+1}}\), with
   \(v=\lfloor pn/u\rfloor-3=\nu_2(T)\);
3. the exact height-one rear residue matches:
   \(T\equiv S_{\rm base}\pmod{3^{h+1}}\), with
   \(h=u-q-1=\nu_3(T)\).

For each retained cube, solve the positive subset-sum exactly. A witness is
accepted only if:
- the target is not attained;
- the mass-maximal cube member below \(T\) has at least two remaining legal
  covers.

The search stops at the first witness in lexicographic loop order. If none
exists, report the exact terminal counters; do not widen this domain without
a new preregistration.

## Evidence and controls

Implementation:
[code/find_endpoint_cube.py](code/find_endpoint_cube.py).

The script uses Python integers only. On a hit it prints the complete row,
target, endpoints, optional phases, maximal-below member, cover weights,
defect, rank and gcd. The returned witness will be replayed algebraically in
HERON9/06 before any claim.

No E1/E2 execution, paid call, network service or external model is used.


## Completion and outcome

Executed the preregistered deterministic predicate on Python 3.13.5,
Linux x86_64. The search stopped at the first lexicographic witness, as
preregistered.

~~~text
FOUND
n=27 u=17 z=10 D=5077565 G=1285204 W=104857795 j=3 T=16517899 xstar=107
p=2 q=16 optional=[4, 6, 7, 9, 11, 12, 14] dim=7
base=8977273 maxmass=40534081 v2=0 v3=0
bestmass=14285689 e=2232210 chosen=[12]
remaining=[4, 6, 7, 9, 11, 14]
remaining_weights=[4251528, 3779136, 5038848, 4478976, 3981312, 4718592]
r=6 gcd=72
rows_checked=9 cubes_checked=154 pin_compatible=1
~~~

Saved compact evidence:
[results/endpoint_cube_witness.txt](results/endpoint_cube_witness.txt).

No search widening occurred. The mathematical claim is replayed from exact
row arithmetic in HERON9/06 rather than treating the search output as proof.
