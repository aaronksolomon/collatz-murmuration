# Internal independent audit: exact triadic alias update

Private noncoauthor analytic check for OTTER12. No computation, remote write,
identity claim, or additional research route. This audits only the requested
local update, uniform shifted baseline, and restricted-alphabet decoder.

## Disposition

**Accept all requested formulas at the scopes below.** The resonance condition
is exact. The shifted baseline and restricted-alphabet decoder also hold on
the rational cycle; denominator-one integrality is not used.

## 1. Unequal-exponent update

Let `x,y` be distinct rational 3-adic units, with distinct actual outgoing
exponents `b<c`, and set


```math
U=(3x+1)/2^b,\qquad V=(3y+1)/2^c,
\quad a=v_3(x-y)\ge0,\quad d=c-b>0.
```


The next states `U,V` are also 3-adic units. The identity is correct:


```math
\boxed{
2^b(U-V)=3(x-y)+(2^d-1)2^bV.
}
\tag{AU1}
```


Indeed `(2^d-1)2^bV=(3y+1)-2^bV`, leaving
`3x+1-2^bV` on the right.

If `d` is odd, `2^d-1` is a 3-adic unit. The second term of AU1 has
valuation zero, while the first has valuation at least one. Hence


```math
\boxed{d\text{ odd}\Longrightarrow v_3(U-V)=0.}
\tag{AU2}
```


If `d` is even,


```math
v_3(2^d-1)=1+v_3(d).
\tag{AU3}
```


The two terms in AU1 have valuations `1+a` and `1+v3(d)`. Therefore


```math
\boxed{
v_3(U-V)\ge1+\min(a,v_3d),
}
\tag{AU4}
```


with equality whenever `a!=v3(d)`. Extra cancellation is possible only on
the exact resonance interface `a=v3(d)`.

At resonance, writing


```math
x-y=3^a\alpha,\qquad 2^d-1=3^{a+1}\beta
```


with 3-adic units `alpha,beta` makes the condition explicit:


```math
v_3(U-V)
=a+1+v_3\bigl(\alpha+\beta2^bV\bigr).
\tag{AU5}
```


On one primitive cycle, `U!=V`, so this valuation is finite. For a merely
local pair not required to lie on an injective cycle, exact equality `U=V`
would give infinite valuation. The audit does not assert that both
cancellation branches occur on actual positive integral cycles; it states
what is and is not forced by the displayed local identity.

### Elementary verification of AU3

Put `d=2k`, `k=3^s h` with `3` not dividing `h`. Binomial expansion gives
`4^h-1=3h mod9`, so `v3(4^h-1)=1`. If `z=1 mod3`, then


```math
z^3-1=(z-1)(z^2+z+1),\qquad v_3(z^2+z+1)=1.
```


Successively cubing `s` times adds `s` to the valuation. Thus
`v3(4^k-1)=1+s=1+v3(d)`. No external LTE import is needed.

## 2. Uniform baseline from an even exponent congruence

Now use one positive rational cyclic solution of the ordinary recurrence,
with denominator a unit at 3. Suppose every exponent satisfies


```math
e_i\equiv1\pmod A,
\qquad A\ge2\text{ even},\qquad t_0=1+v_3(A).
```


Set `Y_i=(X_i+1)/2`. Its exact recurrence is


```math
2^{e_i}Y_{i+1}=3Y_i+2^{e_i-1}-1.
```


AU3 implies `3^{t0}|2^A-1`; consequently every offset
`2^{e_i-1}-1` is divisible by `3^{t0}` (including the zero offset at
`e_i=1`). Composing once around the cycle modulo `3^{t0}` gives


```math
D Y_i=0\pmod{3^{t_0}},\qquad D=2^n-3^u.
```


Since `D` is a unit at 3, every `Y_i` is zero modulo `3^{t0}`. Therefore


```math
\boxed{
X_i\equiv-1\pmod{3^{t_0}}
\quad\text{for every phase},
\qquad v_3(X_i-X_j)\ge t_0.
}
\tag{AU6}
```


This is the 3-primary nonabsorption already implicit in the shifted
recurrence. It does not require `gcd(D,2^A-1)=1`; only the automatic
`3`-coprimality of `D` is used. It holds for the rational orbit as well as
for the integer target.

## 3. Restricted alphabet with exact baseline decoding

Assume additionally that the quotients


```math
(e-1)/A
```


for DISTINCT exponent values in the alphabet are pairwise distinct modulo
3. This is a condition on symbols, not on individual phase occurrences;
it allows at most three exponent symbols.

For any distinct outgoing exponents `b,c`, their difference is even and


```math
v_3(c-b)=v_3(A)=t_0-1.
```


But AU6 gives current pair valuation `a>=t0`. The update is therefore
strictly nonresonant, and AU4 gives


```math
\boxed{b\ne c\Longrightarrow v_3(U-V)=t_0.}
\tag{AU7}
```


For distinct phases in a primitive word, pull back to the entrance of
their maximal common past exponent block. The preceding exponents differ,
so AU7 fixes the entrance difference valuation to `t0`. Each common
forward branch then adds one. Consequently


```math
\boxed{
v_3(X_i-X_j)=t_0+\ell^-_{i,j}.
}
\tag{AU8}
```


Primitivity ensures the first backward mismatch exists. The result is
vacuous for a one-state primitive cycle. There is no unconstrained triadic
alias depth beyond the fixed baseline plus the common-past length on this
restricted alphabet.

## Exact limits

- If two distinct alphabet quotients coincide modulo 3, then
  `v3(c-b)>=t0`; the nonresonance argument above no longer applies. Do not
  extend AU7/AU8 to that case without another premise.
- AU4/AU5 identify a local cancellation interface, not an extra global net
  energy. They are compatible with the already accepted pair-transport
  residual bijection.
- AU6--AU8 are rationally valid, so they do not by themselves separate
  denominator-one closure.
- No assertion is made that arbitrary resonance data can be realized, or
  that a selected target-dependent upper bound could not matter.

## Formal PT1--PT11 follow-up

I also read the complete saved
`otter12-pair-transport-generalization.md` and independently accept
PT1--PT11 at its displayed scope. The unordered-pair map from outgoing
mismatches to incoming mismatches is a bijection; zero-length common
blocks and wraparound are handled correctly; matching pair vertices are
counted once in PT8; factorwise scaling and product orientation are correct.
In the even-period antipodal lag, the two possible starting phases count
each unordered pair twice, so division by two in the lag derivation is
also correct. The stated PUMA03/PUMA04 prior credit is preserved.
