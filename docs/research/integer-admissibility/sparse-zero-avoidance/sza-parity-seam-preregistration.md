# SZA Parity-Survivor Seam Classification — Preregistration

Date: 2026-08-08

Status: preregistered bounded fourth computation round; APS mismatch data not
inspected at registration

Input outcome:
[`sza-residual-tower-preregistration.md`](./sza-residual-tower-preregistration.md)

## 1. Exact Population

The population is exactly the three nonterminal legal bridges emitted by the
staged tower round with dyadic survival depth one. No additional bridge or row
is searched in this round.

The tower terminal residual $\mathbf q^{[H]}$ is not itself the canonical APS
parent seam mismatch. The first purpose of this round is therefore to prevent
an identification error by computing, for each parent $L$, its forced
top-clipped child $K$, forced top mask $\mathbf e^J$, and

```math
\Delta\mathbf q
:=\mathbf q^{\mathrm{snap}}(K)
-\mathbf q^{\mathrm{par}}(\mathbf e^J)
```

from `APS-R20` and `APS-R23`.

## 2. Required Exact Checks

For every object, verify:

1. the input bridge is legal and its recomputed tower residual equals the
   streamed residual;
2. top clipping and the parent-depth mask satisfy `APS-R23.4`--`APS-R23.5`;
3. both snap and parity residuals lie in their exact centered cells;
4. the coupled pseudo-parent identity
   ```math
   \mathsf A\mathbf U^\sharp
   =2^{\mathbf r^{\mathrm{dep}}}+2\Delta\mathbf q
   ```
   holds coordinatewise; and
5. $\Delta\mathbf q=0$ agrees with the exact rooted-loss target condition.

## 3. Terminal-Parity Boundary Certificate

Write $\boldsymbol\delta=\mathbf q^{[H]}/2$. Record whether there is a rooted
binary word $b_0=0$ satisfying

```math
\delta_t=b_t-b_{t+1}
\qquad(t\bmod u).
```

When it exists, record its number of cyclic components, legality as a
height-one bridge, containment in $L$, overlap with the forced top mask, and
all cyclic zero-corridor lengths. This is a certificate for the observed
parity signature, not an APS seam theorem.

## 4. APS Seam Certificates

For every maximal cyclic zero corridor $I=[p,q)$ of
$\Delta\mathbf q$, compute exactly:

```math
N_I=\sum_{t\in I}(a_t+1),
\quad
C_t=\operatorname{Char}_{a,t}(\Delta\mathbf q),
\quad
C_p=2^{N_I}h_I,
\quad
C_q=3^{|I|}h_I,
```

and independently check

```math
\Theta_{I^c}(\Delta\mathbf q)=h_I.
```

Record the exact cokernel order

```math
\frac{D}{\gcd(D,h_I)},
```

the `APS-R24` inequalities, seam support and length, and longest corridor.
Within the interval-contraction expansion of $\Theta_{I^c}$, enumerate exact
nonempty proper zero subsums of the supported terms. This last statistic is a
finite classifier only; no theorem currently assigns closure consequences to
it.

## 5. Decision Rule

The tower exceptions define a reusable APS exceptional family only if their
actual $\Delta\mathbf q$ objects share a nontrivial exact certificate: the
same normalized local seam word up to sign/rotation, a common bounded seam
charge/order pattern, or a common proper-zero-subsum decomposition coupled to
the forced top mask.

If their APS mismatches diverge, the terminal parity signature is only a
coarse projection and further computation on it is stopped. The next task is
then theoretical: derive a ternary tower gate directly from the closure
hypothesis.

If a common APS seam family exists, formulate the ternary-interface debt on
that typed family. Do not apply `CRF-R20` or `CTF-R3b` outside their proved
hypotheses, and do not treat maximal cokernel order, primitive charge, or
absence of proper zero subsums as exclusion by itself.
