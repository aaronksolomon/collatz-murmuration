# OTTER12 candidate: factorwise pair transport for arbitrary exponent alphabets

Date: 2026-10-06 (America/Los_Angeles).
Private theory support for OTTER12; no identity claim, remote write, or research computation.

## Object and prior boundary

This develops the root's proposed general-alphabet extension after inspecting
PUMA12/04 at main `f5b692663f1b22023ba5de0f646145611b1eb164`, blob
`14b5caaae595a051824af1388c9ce2746bbc5833` (`otter-peer-puma4.md`).

**Prior credit:** PUMA12/03 already proves the general VDH product and summed
valuation identities. PUMA12/04 BAD1/BAD2 and BAE already prove the binary
genealogy formulas and cyclic autocorrelation absorption. Those are prior,
not new OTTER discoveries. The present addition is an explicit all-alphabet
bijection between cross-outgoing and cross-incoming pairs, the corresponding
factorwise difference transport, the all-alphabet pairwise dyadic formula,
and the exact permutation of triadic residuals after common context is removed.

Status: analytic root/helper derivation, with proofs below; send the additions
for an independent noncoauthor check before promoting them. No global external
novelty claim is made.

## Domain

Use one primitive positive-exponent word `e_t>=1` with `u` odd-state phases;
the integer `u` may be even. Let
`n=sum e_t`, `D=2^n-3^u>0`, and let `X_t=rho_t/D` be its positive rational
odd-state cycle. An actual least-period positive integer cycle is a special
case. Every reduced state denominator is a unit at two and three, every state
is a two-adic unit, and its incoming recurrence makes it a three-adic unit.
The prescribed exponents are exact valuations `v2(3X_t+1)=e_t`.

Primitivity ensures distinct phase states and a finite exponent mismatch
between every two different cyclic phase shifts. Repeated words must first be
reduced to their least period. The results below are vacuous for `u=1`.

## PT1: an exact word-defined bijection of boundary pairs

Let `Pset` be the set of unordered pairs of distinct phases. Define its
successor permutation


```math
F(\{i,j\})=\{i+1,j+1\},
```


with indices modulo `u`, and let


```math
\mathcal O=\{\{i,j\}:e_i\ne e_j\},\qquad
\mathcal I=\{\{i,j\}:e_{i-1}\ne e_{j-1}\}=F(\mathcal O).
\tag{PT1}
```


Every `F`-orbit meets `O`: otherwise the two corresponding cyclic shifts of
the exponent word would agree everywhere, contrary to primitiveness.

For `P={i,j}` in `O`, pull backward through its maximal common preceding
exponent block. Let its length be `ell(P)` and total exponent weight be
`E(P)`. Put


```math
Q(P)=\{i-\ell(P),j-\ell(P)\}\in\mathcal I.
\tag{PT2}
```


Then `Q:O -> I` is a bijection. Its inverse begins at an incoming mismatch
pair and follows `F` through its maximal common forward exponent block until
the first outgoing mismatch. This treats consecutive mismatch sites correctly:
the common block may have length and weight zero.

For `d(P)=|X_i-X_j|`, common-branch subtraction gives the factorwise identity


```math
\boxed{d(P)=\frac{3^{\ell(P)}}{2^{E(P)}}\,d(Q(P)).}
\tag{PT3}
```


This is a statement about the same actual pair transported along common
successor branches, not an independently chosen matching.

## PT2: exact all-alphabet dyadic decoder and energy absorption

At the outgoing mismatch `P={i,j}`,


```math
v_2(d(P))=\min(e_i,e_j).
```


Consequently PT3 gives


```math
\boxed{v_2(d(Q(P)))=E(P)+\min(e_i,e_j).}
\tag{PT4}
```


More generally, for any distinct phases `i,j`, let `ell_F` be their maximal
common forward exponent-prefix length, let `E_F` be its weight, and let
`b=e_(i+ell_F)`, `c=e_(j+ell_F)` be the first differing exponents. Then


```math
\boxed{v_2(X_i-X_j)=E_F+\min(b,c).}
\tag{PT5}
```


The proof is exactly the unequal-valuation endpoint followed backward through
the common branches. It works for every positive exponent alphabet. PUMA12/04
BAD2 is the binary case, where the endpoint minimum is always one.

Thus all dyadic pair valuations, not just their VDH sum, are fixed by the
primitive exponent word on its rational orbit. The denominator-one predicate
has not been used.

## PT3: exact transport of the triadic alias residual

At a general incoming mismatch, different exact exponents may have the same
parity. Its triadic valuation is therefore not in general determined by the
mere fact of a mismatch. Retain that valuation; do not set it to zero.

Taking `v3` of PT3 gives


```math
\boxed{v_3(d(P))-\ell(P)=v_3(d(Q(P))).}
\tag{PT6}
```


Since `Q` is a bijection,


```math
\boxed{
\{v_3(d(P))-\ell(P):P\in\mathcal O\}_{\rm multi}
=
\{v_3(d(Q)):Q\in\mathcal I\}_{\rm multi}.
}
\tag{PT7}
```


This is stronger than a zero sum: the residual multiset is exactly transported.
At incoming pairs with opposite-parity predecessor exponents the residual is
zero. At same-parity predecessor mismatches it is at least one and may carry
higher state-dependent alias depth. The theorem does not remove that freedom.

In the binary alphabet, every incoming mismatch has opposite parity, so all
residuals vanish and PT6 reduces to PUMA12/04 BAD1. With a general alphabet,
there is no positive net residual created by common-context transport to
charge again. A separate upper bound on the transported residuals, their
locations, or their allowed genealogy can still be meaningful.

## PT4: product recovery and exact common-block accounting

The paths from `I` to the next `O` partition all equal-outgoing-exponent pair
vertices: each such vertex is traversed exactly once before its next mismatch.
Therefore, with `n_b=#\{t:e_t=b\}`,


```math
\sum_{P\in\mathcal O}\ell(P)=\sum_b\binom{n_b}{2}=:M,
\qquad
\sum_{P\in\mathcal O}E(P)=\sum_b b\binom{n_b}{2}=:B.
\tag{PT8}
```


Multiplying PT3 and using the bijection recovers exactly


```math
2^B\Gamma_{\rm out}=3^M\Gamma_{\rm in}.
\tag{PT9}
```


This is the already proved PUMA12/03 VDH identity, now with an explicit
factorwise transport underlying the product cancellation. It is not an
additional budget. Summing PT4 and PT6 recovers its dyadic and triadic
valuation balances, including the general-alphabet formulas.

## Equivalent lag cohomology, with orientation fixed

Fix a nonzero cyclic lag `d`, and write


```math
\delta_t=[e_t\ne e_{t+d}],\qquad
v_t^{(p)}=v_p(X_t-X_{t+d}),\qquad
\mathcal A=\{t:\delta_t=1\}.
```


On a match,


```math
v_{t+1}^{(3)}-v_t^{(3)}=1,\qquad
v_{t+1}^{(2)}-v_t^{(2)}=-e_t.
```


On a mismatch, `v_t^(2)=min(e_t,e_(t+d))`. Telescoping around the entire lag
cycle gives


```math
\boxed{
\sum_{t\in\mathcal A}v_{t+1}^{(2)}
=\sum_{t\in\mathcal A}\min(e_t,e_{t+d})
 +\sum_{t\notin\mathcal A}e_t,
}
\tag{PT10}
```



```math
\boxed{
\sum_{t\in\mathcal A}
\bigl(v_t^{(3)}-v_{t+1}^{(3)}\bigr)
=u-|\mathcal A|.
}
\tag{PT11}
```


List consecutive mismatch sites cyclically. If `a_prev` precedes `a`, let
`s=a_prev+1` and let `ell` count the zero sites from `s` through `a-1`.
Then `v_a^(3)=ell+v_s^(3)`. The map `a -> s` is a bijection from mismatch
sites to their shifted incoming sites, proving the fixed-lag version of the
residual multiset identity PT7. Wraparound and zero-length match runs are
included.

Summing nonzero lags counts every unordered pair twice, including the
antipodal lag when `u` is even. Dividing by two gives PT8 and the global VDH
balances. No parity restriction on `u` is present.

## Exact consequence for PUMA12/04's remaining question

The requested all-alphabet dyadic context absorption is complete: PT5 determines
each pair valuation from the word. The triadic statement has a narrower but
exact answer: after subtracting common-branch lengths, the outgoing residuals
are a bijective transport of the incoming alias residuals. Their net extra
energy is zero; treating the same transported quantity as newly generated
pressure would double-count it.

It remains possible for a genuine-target theorem to cap, localize or otherwise
restrict those residuals. Same-parity alias values are not asserted to be
arbitrary, impossible, or purely word-combinatorial by this transport proof.
Nor are they additional independent witnesses: PT2 specifies their common
actual pair genealogy.

The rational-cycle scope proves that the transport identity alone cannot
separate denominator one. An integer difference bound, a licensed common
window, a selective ancestry condition, or another global predicate must
supply the extra restriction. No claim is made that rational controls retain
the full TRA target, fixed-row head restrictions, integer moment lattices or
MR's integer-offset rules.
