# AOP Direction-04 Root-Window Proof Audit

Date: 2026-08-13

Status: claim-level audit and promotion record for `AOP-R35`

## 1. Disposition

| Claim | Audit status | Disposition |
|---|---|---|
| Every optimizer radius-$R$ word has one exact root cylinder | proved by backward affine lifting and CRT | `AOP-R35.1`--`AOP-R35.5` |
| Radius-$R$ independent matching factors through $(R+1)$-gram counts | proved from cylinder/weight locality | `AOP-R35.6` |
| A full-first-return optimizer root has incoming $\mathsf A$, initial $\mathsf B$, and $x_{\min}\equiv43\pmod{48}$ | proved from coefficient-first-return order and global minimality | `AOP-R35.8`--`AOP-R35.9` |
| Root-cylinder nonintersection with the verified return interval excludes the branch | proved as a necessary-condition exhaustion | `AOP-R35.10`--`AOP-R35.11` |
| Critical-scale independent exclusion requires logarithmic radius | proved from `AOP-R26` and `AOP-R32` | `AOP-R35.12`--`AOP-R35.13` |
| Required growing radius remains sub-recurrence | proved using the registered Laurent bound | `AOP-R35.14` |
| Six record rows have empty exact frontiers | replay-verified finite computation | compute support only |

## 2. Exact cylinder audit

For one optimizer excursion,

```math
F_k(x)=\frac{3^kx+3^k-2^k}{2^{k+1}}.
```

If the downstream state is $q'\pmod{m'}$, inversion gives

```math
x\equiv
3^{-k}(2^{k+1}q'-3^k+2^k)
\pmod{2^{k+1}m'}.
```

Starting from the terminal odd class $1\pmod2$ and iterating backwards
proves the dyadic modulus exactly. The predecessor constraint
$2x+1\equiv0\pmod{3^h}$ is coprime to that dyadic class, so the combined
modulus is the product. Exhaustive verifier tests cover every binary word
through radius six and recover

```math
x\equiv43\pmod{192}
\quad\text{and}\quad
x\equiv379\pmod{384}
```

for the reported radius-two examples.

## 3. Full-return root audit

At excursion boundaries, coefficient-first-return minimality is

```math
L_j-K_j\lambda_3<0
\iff
2^{L_j}<3^{K_j}.
```

The first excursion cannot be $\mathsf A$ because
$2-\lambda_3>0$. If the predecessor were $\mathsf B$, then
$x_{\min}=\mathsf B(y)>y\ge x_{\min}$, impossible; hence it is
$\mathsf A$. Combining $x\equiv1\pmod3$ with the initial-$\mathsf B$ class
$x\equiv11\pmod{16}$ gives $x\equiv43\pmod{48}$.

The interval upper endpoint follows without recurrence reconstruction:
`AOP-R32.5` and nonnegative mechanical defect give
$x_{\min}\le\mathcal M_u/(2^\varepsilon-1)$, and `AOP-R21.6` supplies the
declared rational numerator. Therefore empty intersection for every relaxed
proper prefix is a sufficient branch exclusion. The relaxation may contain
prefixes with no full completion; this weakens the test but cannot create a
false exclusion.

## 4. Scale audit

For $x_\star=\vartheta u/\varepsilon$ with
$\vartheta<\vartheta_{\mathrm{pair}}$, `AOP-R32` gives a positive
$\Theta(\varepsilon)$ raw surplus. `AOP-R26` bounds the independent matching
loss by

```math
O(M_R\varepsilon^2)
=O(8^R\varepsilon^2).
```

Thus $8^R\varepsilon=o(1)$ preserves the survivor, and an eventually
excluding gate requires $8^R\gg1/\varepsilon$, equivalently
$R\ge\log_8(1/\varepsilon)-O(1)$. Upper convergents give the stated
$\frac13\log_2u$ floor. `AOP-R31` independently supplies the mandatory
transition complexity. Laurent gives
$\log(1/\varepsilon)=O((\log u)^2)=o(z)$, so this growing window is still
strictly shorter than full recurrence.

## 5. Compute audit

Six detached runs exhausted the declared root languages. A separate detached
replay reconstructed `5,212,387` states, every radius count, each directed
upper endpoint, peak frontiers, and terminal emptiness with zero mismatch.
The compute remains support rather than an empirical or theoretical result;
`AOP-R35` is analytic and does not depend on it.

Validation commands:

```text
uv run pytest tests/test_verify_aop_dir04.py -v
uv run pytest tests/test_probe_aop_d04_root_window.py -v
uv run ruff check tools/verify_aop_dir04.py \
  tools/probe_aop_d04_root_window.py \
  tools/verify_aop_d04_root_outputs.py \
  tests/test_verify_aop_dir04.py \
  tests/test_probe_aop_d04_root_window.py
```

No full repository test suite was run.
