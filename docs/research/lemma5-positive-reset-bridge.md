# Lemma 5 Positive-Reset Bridge

Status note, 2026-06-23.

## Purpose

This note records the current L5-main routing after the signed-kernel and
last-reset reviews.  The previous informal slogan, "the singleton low-entry
residue cannot align with the active AB window," was ambiguous.  In the
selector notation below, alignment is exactly the harmful-middle case.

## Selector Orientation

For an active cap cell $t$, write the integer interval

```math
I_t=[\alpha_t,\beta_t],
\qquad
W_t=\beta_t-\alpha_t+1.
```

Write a point in the interval as $Q_b=\beta_t-j$, where
$0\le j<W_t$.  With

```math
B_t=3^{o_t},\qquad d_t=D2^{\ell_t},
```

and reduced residue $r_t$, define

```math
\tau_t=[-d_t^{-1}r_t]_{B_t}.
```

Then

```math
Q_b\in H_t
\iff
\exists j\in[0,W_t-1]\quad j\equiv \tau_t\pmod {B_t}.
```

In the single-residue active-window regime this is:

```math
\tau_t<W_t \iff Q_b\in H_t,
```

and therefore

```math
\tau_t\ge W_t \iff H_t=\varnothing.
```

So $\tau_t<W_t$ is **alignment / harmful-middle**, not nonalignment.  The
empty-selector primary route is $\tau_t\ge W_t$.

## Signed-Kernel Variables

Let

```math
S_i=\rho_i^A-Dq_i,
\qquad
\sigma_i=S_i/D=X_A(i)-q_i.
```

The active bad L5 window is

```math
0<\sigma_t\le \kappa\frac{m_A}{n}.
```

For AB bit $a_i$ and survivor bit $w_i$,

```math
\sigma_{i+1}
=
\frac{1+2w_i}{2}\sigma_i
+\frac{a_i-w_i}{2}(2X_A(i)+1).
```

## Negative Reset

If the last mismatch before $t$ is a negative reset $(a_p,w_p)=(0,1)$ and the
segment from $p+1$ to $t$ is same-branch, then $\sigma_{p+1}>0$ follows from
$\sigma_t>0$.  The reset identity is

```math
\sigma_p=\frac23\sigma_{p+1}+\frac13(2X_A(p)+1).
```

With hard-branch floor control

```math
\Delta=m_A-m(w)\le K_\Delta\frac{m_A}{n},
```

this gives

```math
G_A^-(w)>\frac23-\frac{K_\Delta}{n}.
```

Thus the negative-reset branch exits any $O(1/n)$ dangerous set for large $n$.

## Positive Reset

If the last mismatch before $t$ is a positive reset $(a_p,w_p)=(1,0)$ and the
segment from $p+1$ to $t$ is same-branch, define

```math
\Lambda_{p+1,t}
=
\prod_{i=p+1}^{t-1}\frac{1+2w_i}{2}.
```

Then

```math
\sigma_t=\Lambda_{p+1,t}\sigma_{p+1}
```

and

```math
\sigma_p
=
2\frac{\sigma_t}{\Lambda_{p+1,t}}-(2X_A(p)+1).
```

Equivalently,

```math
q_p-X_A(p)
=
2X_A(p)+1-2\frac{\sigma_t}{\Lambda_{p+1,t}}.
```

Therefore a positive reset supplies an above-AB shield only after a multiplier
noncollapse bound.  A convenient conditional version is:

```math
\Lambda_{p+1,t}\ge \lambda_0
\quad\Longrightarrow\quad
q_p-X_A(p)
\ge
\left(2(1+r_p)-\frac{2\kappa}{n\lambda_0}\right)m_A+1,
```

where $r_p=h_A(p)/m_A$.  In particular, $\lambda_0=4\kappa/n$ gives

```math
q_p-X_A(p)
\ge
\left(\frac32+2r_p\right)m_A+1.
```

This is not direct $G_A^-$ damage at $p$.  Since

```math
h_A(i)-h_w(i)=\sigma_i-\Delta,
```

a genuine above-AB shield has the wrong sign for centered damage at the reset
point.  The positive-reset branch must be routed through repayment,
harmful-middle, D3/L5B, or another later contact.

## Current Bridge Target

The theorem-facing positive-reset target should be stated conditionally:

If a positive-reset survivor reaches a small positive active contact and

1. $\Lambda_{p+1,t}\ge 4\kappa/n$,
2. cap membership holds at the active index:
   ```math
   \sigma_t\ge h_A(t)
   \quad\text{equivalently}\quad
   q_t\le m_A,
   ```
3. D1 endpoint dominance holds for the cap endpoint,
4. D3.3 endpoint margins hold,
5. the suffix is not a finite/front or unresolved length-one exception,

then the aligned case $\tau_t<W_t$ should route to D3/L5B upper-contact, and
the nonaligned case $\tau_t\ge W_t$ is the empty-selector route.

## Data Status

The row 1024 and row 4096 positive-reset bridge audits show:

- no multiplier-collapse counterexamples among active positive-reset records;
- all active positive-reset records have positive above-AB shield;
- none of the sampled active records are cap members.

The current data therefore supports the shield lemma but does not yet test the
true L5 bad window.  The next computational target is a cap-membership /
positive-$\kappa$ generator or audit:

```math
0<\kappa_{\mathrm{floor}}\le K,
\qquad
\sigma_t\ge h_A(t).
```

Only such records can test the endpoint/D3 part of the positive-reset bridge.
