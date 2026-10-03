# QUAIL/04 bounded run — repeated-class three-defect phase chords

Preregistered 2026-10-03 08:18 -0700 (America/Los_Angeles).
Owner: QUAIL, claim token `QUAIL-20261002T2138-A6D39F72`.
Research question: for the frontier row
[
(n,u,z)=(217976794617,137528045312,80448749305),
]
test the exact finite phase-order consequence of the analytic corridor bound
for a repeated depth-60 ((1,1,-2)) three-defect control.

## Analytic predicate supplied before execution

Put (M=2cdot3^{60}), (q_t=[tn]_u), and
(B_t=uL_t+q_t). If three increasing AP states
(R,R+M,R+2M) with target heights at least 61 lie in three distinct frozen
R1 corridors, the intended analytic estimate gives
[
0<B_b-B_a,quad 0<B_c-B_b,quad B_c-B_ale32.
]
Modulo (u), (B_tequiv tnpmod u). Thus for
(K_1=B_b-B_a), (K_2=B_c-B_b),
[
b-aequiv K_1n^{-1}pmod u,qquad
c-aequiv(K_1+K_2)n^{-1}pmod u.
]

The K9 single-cycle topology requires (a,b,c) in the corresponding cyclic
phase order for the (+,+,-) orientation; the global sign reverse requires
the opposite numerical/corridor order and is checked separately by reversing
the ordered chord.

## Exact computation

Python standard library integer arithmetic only:
1. compute (h=n^{-1}mod u);
2. enumerate all positive ((K_1,K_2)) with (K_1+K_2le32) (496 cases);
3. compute (d_1=K_1hmod u), (d_2=(K_1+K_2)hmod u);
4. classify whether (0<d_1<d_2<u) (same cyclic order) or
   (0<d_2<d_1<u) (opposite order);
5. report exact counts and extremal/sample pairs. No adaptive enlargement.

Limits: 496 candidate pairs, integers below (u^2), one CPU process, Python
standard library only, negligible memory, no network/dependencies/paid calls.
Abort on any unexpected gcd failure. Intended evidence is only the finite
orientation classification; it is not an R1 witness or row exclusion.

## Outcome

Executed exactly the preregistered 496 integer cases with Python standard
library arithmetic. The row gcd assertion passed.

- \(h=n^{-1}\bmod u=65{,}470{,}613{,}321\).
- Same K9 cyclic orientation: 214 pairs.
- Opposite orientation: 282 pairs.
- Total: 496 pairs, exactly the preregistered domain.
- The lexicographically first same-orientation pair is \((1,1)\), with
  \(d_1=65{,}470{,}613{,}321\) and
  \(d_2=130{,}941{,}226{,}642\).
- The lexicographically first opposite-orientation pair is \((1,2)\), with
  \(d_1=65{,}470{,}613{,}321\) and
  \(d_2=58{,}883{,}794{,}651\).

No case was adaptively added. The finite outcome therefore rejects a pure
phase-order exclusion: both sign/orientation branches remain nonempty at this
projection. The result supplies only the phase-chord classification used in
QUAIL-Q5.

