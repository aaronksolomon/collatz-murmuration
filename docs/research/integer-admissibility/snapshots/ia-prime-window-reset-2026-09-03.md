# IA Prime-Window Worst-Case Reset

Date: 2026-09-03

Status: accepted strategy reconciliation snapshot; no new cycle-exclusion
theorem and no computation authorization

## 1. Accepted Reset

The active adversarial branch is restricted simultaneously by

```math
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D=2^n-3^u\text{ prime},
```

and the exact row-level cycle-survivor condition

```math
0<\varepsilon(n,u):=n-u\log_2 3
\le \frac{z}{2^{71}}.
\tag{PW-RESET.1}
```

Any concrete zero query must additionally lie in the imported actual-cycle
quotient interval

```math
2^{71}\le x\le
U(n,u):=\left\lfloor m_{\mathrm{mech}}(n,u)\right\rfloor.
\tag{PW-RESET.2}
```

Prime $D$ is a conditional worst-case scope, not an assertion that infinitely
many such rows exist. Composite determinant-carry work is preserved but
paused rather than discarded.

## 2. Exact Immediate Consequences

If $D$ is prime, it has no proper nontrivial determinant factor. Hence the
proper-factor carry state of Direction 14.6 is unavailable and every exact
arithmetic decision is a full-$D$ decision.

Moreover, for every homomorphism

```math
\pi:\mathbb Z/D\mathbb Z\longrightarrow H,
```

the kernel is either all of $\mathbb Z/D\mathbb Z$ or zero. Thus a
homomorphic phase quotient on a prime row is either constant or injective.
This is an exact full-phase boundary for homomorphic summaries only; it is not
a no-go theorem for every nonlinear or target-specialized statistic.

The two scalable method-limit families imported by Direction 14.6 do not meet
(PW-RESET.1). For `XRS-R41`,

```math
(n,u,z)=(4m,2m+1,2m-1),
```

and $\log_2 3<8/5$ gives

```math
\varepsilon(n,u)>
\frac{4m-8}{5}>
\frac{2m-1}{2^{71}}
\qquad(m\ge7).
```

For `XRS-R42`, $(n,u,z)=(2u-1,u,u-1)$ and

```math
\varepsilon(n,u)>
\frac{2u}{5}-1>
\frac{u-1}{2^{71}}
\qquad(u\ge7).
```

They therefore remain valid ambient method boundaries but do not establish
complexity on the cycle-facing prime branch.

## 3. Scale And Existence Boundary

The existing exact Layer 0/Layer 1 queue census through $n<10^{23}$ has 58
strict survivor rows in its theorem-handoff catalog. Its first row is

```math
(n,u)=(114208327604,72057431991).
```

Accordingly, computations at $n\sim10^2$--$10^3$ cannot directly sample the
intersection (PW-RESET.1)--(PW-RESET.2). They remain the intended local
discovery scale for the onset of legal rigidity, but any discovered mechanism
must pass a separate prime plus exact-window transfer gate before it supports
a generic cycle claim.

No imported theorem proves that

```math
2^{u+z}-3^u
```

is prime for infinitely many coprime pairs in (PW-RESET.1). The active program
therefore treats prime rows conditionally: a theorem may quantify over every
prime row in the window without first proving that infinitely many exist.
An asymptotic counterfamily or complexity lower bound, however, must either
prove an infinite prime-row supply or state that supply as an explicit
conditional hypothesis.

## 4. Strategic Disposition

Direction 14.6 and its compute companion are frozen after `CG-0` and the local
`CG-1` audit. Their composite carry mechanism is not transferred into the
prime branch.

The successor uses two scales. First, exact prime-$D$ rows at manageable
$n\sim10^2$--$10^3$ are a theory laboratory for finding the earliest
target-anchored legal obstruction and its failure witnesses. Second, the
surviving mechanism must be reformulated on the prime, cycle-window class and
pushed at full adversarial scale. A bounded local success is a connector
candidate, not a substitute for the transfer gate.
