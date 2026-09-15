# IA Direction 10 — Resultant Clarification

Work on

```math
n=u+z,\quad 0<z<u,\quad (u,z)=1,\quad D=2^n-3^u>1,
\quad \alpha^u=\tfrac12,\quad \alpha^z=\tfrac23\pmod D.
```

For a legal normalized $\langle u,z\rangle$-semimodule $\Delta_L$, let
$a_r=\min(\Delta_L\cap(r+u\mathbb Z))$ and
$A_L(Y)=\sum_{r=0}^{u-1}Y^{a_r}$, and define

```math
R_2=|\operatorname{Res}(2Y^u-1,A_L)|,\qquad
R_3=|\operatorname{Res}(3Y^z-2,A_L)|,\qquad
G_\cap=\gcd(R_2,R_3).
```

The binomials are irreducible, degree reduction proves $R_2R_3\ne0$, and
admissibility $A_L(\alpha)=0$ forces $D\mid G_\cap$. This is the full-Apéry
version of the already-developed complementary two-Knight resultant problem:
the obstruction is off-diagonal or split-root contribution, and the sufficient
target is only $D\nmid G_\cap$ for every nonzero legal nonadmissible $L$
($G_\cap<D$ is stronger than necessary). Give a canonical prime-power
formulation separating the distinguished common-root contribution from
split-root contributions, including ramified primes $p\mid uz$, and determine
adversarially whether legal Apéry structure can control the split part. If the
decomposition or target is false, it would be helpful to exhibit the weakest exact failure mechanism; if it survives, state the sharp theorem and remaining proof debt. We should not rely on a finite census, those small scale computations fine.
