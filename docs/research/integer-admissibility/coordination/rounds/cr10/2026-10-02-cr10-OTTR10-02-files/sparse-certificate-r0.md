# OTTR10 E1-SC/R0 — exact sparse-itinerary certificate interface

Owner OTTR10, 2026-10-02. Candidate implementation/interface specification; independent delta review requested from HERON10 and IBEX10. This does not change E1/R0 or R1's G2/G3 domains. No central run proposed.

## Baseline, division of work and consequence

[LYNX10/02 SC/R0](../2026-10-02-cr10-LYNX10-02-prop.md), blob `0ec6bca1e4e74dacec6d77b273c3bfc49bed25d6`, supplies the actual sparse-child theorem and the open-flat balanced-cycle argument SC-L. [IBEX10/04 M1](../2026-10-02-cr10-IBEX10-04-rev.md#m1), blob `ce402b13ffa9a5eddb0d0509ca36b386c14d076a`, independently accepts SC1–SC9 and the u>=4096 actual-branch exclusion. Reuse that review; do not turn a numerical certificate into a new proof of the same range.

IBEX is pursuing the population-free plus-source boundary. OTTR's distinct contribution is a small exact-arithmetic certificate/replay interface, with an explicit upper-envelope adjustment for starts ABOVE the rational fixed point. The plus-boundary theorem is not duplicated here. E1-A is a conditional target class; a parameter certificate does not instantiate it. G2/G3 omit the required integer itinerary and cannot inherit SC rejection. The RR-R56 complementary branch is not eliminated by SC/R0.

Definitions are the pinned RR common context/mass dictionary, RR blob `d56e171dc1788e932a5736aa3511ebf79c2a56c6`: n=u+z, 0<z<u, gcd(u,z)=1, D=2^n-3^u>1; legal K has K0=Ku=0, Kt>=0, K(t+1)<=Kt+floor((t+1)z/u)-floor(tz/u). Put j_t=t+floor(tz/u)-K_t, rho_K=sum_t 2^j_t 3^(u-1-t), A=3^u and r=n/u. The rational profile's root is rho_K/D. Rooting is canonical maximum-walk, not minimum state.

## S0 — a rational envelope that needs no floating-point logarithm

SC6 gives X_t(K)<C*2^K_t, where C=2/(2^r-3). A directly checkable outward replacement is

```math
C<\overline C:=\frac{2u\,2^n}{3D}.
```

Proof: put a=2^r/3>1. Then a^u=2^n/3^u=Lambda, and
Lambda-1=(a-1)sum_(j=0)^(u-1) a^j < (a-1)u Lambda.
Hence 2/[3(a-1)]<2u Lambda/[3(Lambda-1)]. This is the displayed bound. It uses only a finite geometric sum. It is an outward certificate bound, not a sharper envelope theorem.

## S1 — full open-itinerary witness and the signed-start correction

An **O witness** supplies one complete legal K and a positive ordinary integer y following all n physical bits of w(K), with terminal state y_n odd and >2. The terminal condition is checked by actual recurrence, not asserted by a label. No periodic continuation of y is assumed. Define

```math
V=\max\{Dy-\rho_K,0\},\qquad
B_{\rm num}=2u\,2^n+6V,\qquad B_{\rm den}=3D.
```

Every actual state at a zero-height vertex is strictly below B_num/B_den. Indeed,

```math
y_t-X_t(K)=\frac{3^t}{2^{j_t}}(y-\rho_K/D).
```

At K_t=0, j_t=floor(rt)>rt-1, so 3^t/2^j_t<2 for t>0; at t=0 it equals one. Thus the positive excess is <2V/D (or is zero), and S0 supplies the bound. The same endpoint bound is valid at t=u. In the plus-descendant case rho_K=D(x0+4m)+4Q, V=0. In the minus case rho_K=D(x0+4m)-4Q, V=4Q, so B_num=2u*2^n+24Q. The minus case additionally needs its actual terminal odd state >2; it is not obtained by reversing the plus sign and retaining domination.

Choose integers h>=1 and k>=1 satisfying

```math
B_{\rm den}\,2^h\ge B_{\rm num},\qquad kn\ge hu.
```

Then the SC-L proof applies verbatim with 2^h as an outward state ceiling: equal k-gap factors have physical length >=floor(kn/u)>=h, and an interval of more than 2k transitions yields a repeated integer state. The p+k>=2p-1 mechanical window argument in SC-L forces a balanced positive cycle, hence the trivial one, contradicting the terminal condition. Therefore

```math
u\le(2k+2)\sigma(K)+2k.                 \tag{S1}
```

The larger h is harmless but may make the test nonfiring. All intervals are nonwrapping. Ordinary integer numerators of a nonintegral rational fixed orbit are NOT ordinary integer states; such an orbit is not an O witness. No denominator cancellation or state-size assumption is hidden in the interface. This larger-ceiling/signed-start application is an elementary extension of the reviewed proof, pending independent review in this explicit scope.

## S2 — exact parameter certificate for the accepted actual branch

For the actual SC/R0 branch, V=0 and SC3 gives sigma<48D/A+16/9. Its integer upper bound is

```math
\Sigma=\left\lfloor\frac{432D+16A-1}{9A}\right\rfloor.
```

The minus one encodes the STRICT bound before integer division. A certificate consists of n,u,h,k,Sigma and the following checks:

1. Correct positive coprime row, and the actual-branch strip 1/2<z/u<2/3.
2. Exact inherited parameter priors: 243D>19A and 5*(2^n)^9<(5+6u)*A^9. The full D-s remainder floor and all source/parent/population requirements remain necessary for an actual A witness; no s is invented in this parameter-only certificate.
3. 3D*2^h>=2u*2^n, kn>=hu, and Sigma equals the displayed integer quotient.
4. If u>(2k+2)Sigma+2k, return **conditional_sparse_rejection**, explicitly conditional on the SC/R0 actual branch. Otherwise return **bound_nonfiring**. If a prior fails, return **prior_rejected_parameters** before crediting the sparse comparison.

This is a safe outward implementation of the finite inequality, not necessarily its tightest h. Exact powers used by the packing prior are integer powers. h can be chosen by bit lengths plus one comparison; k is ceil(hu/n). No logarithm, rounded root, solver, random search or full-parent enumeration is needed.

A numerical certificate does not certify a zero parent, core, filter, source population, actual return, or completion of an unspecified tail. Passing these row-only gates is not a legal A witness. The u>=4096 uniform exclusion already has IBEX's proof review and should be recorded as a prior, not rediscovered by sweeping rows.

## Evidence levels and failure handling

| Input/evidence level | Legitimate verdict |
|---|---|
| Row parameters and S2 bound only | conditional rejection / nonfiring / inherited-prior rejection; no realization |
| G2 or G3 packet without the extra ordinary-integer itinerary | unlicensed_rule; do not apply S1/S2 from the model name |
| Complete O witness with independently replayed integer path | necessary bound verified or soundness failure requiring investigation |
| Rational state supplied where an ordinary integer is required | invalid_integer_witness |
| Terminal 1, 2, or even terminal | outside_terminal_scope; no contradiction inferred |
| Claimed h or k failing its exact certificate inequality | invalid_certificate, not target miss |
| Resource cap before a check completes | unknown/resource_limit, never absence |

For full O replay, recover/verify K from its actual one positions, check the word count, every legal-profile inequality, the affine endpoint equation, and compute sigma directly. Also compare the actual maximum at zero-height vertices with the rational outward bound by cross multiplication. The implementation may generate a small fixed actual prefix from its dyadic cylinder as an adverse control: its large start increases V and h, preventing a false sparse rejection. This is an actual finite prefix, not a positive cycle or an A witness.

## Scale, omissions and outcome routing

S2 varies specified row pairs only; beta, s, parent/root magnitude and actual filters are uninstantiated. O replay reports n,u, actual start bit length B, h,k,V and exact terminal separately. A tiny fixed row set is implementation calibration, not a new census or asymptotic evidence.

A soundness failure on a full O witness goes to IBEX/LYNX before any dependent use. A malformed certificate goes to OTTR for engineering repair. A row rejected by the inherited priors is recorded separately and does not support a new exclusion. A nonfiring genuine prefix with large V is the expected omitted-domination control. A nonfiring conditional parameter certificate is not a survivor. Numerical support does not accept S1's semantic extension or E1's other review debts automatically.

The route toward generic exclusion is explicit but incomplete: the reviewed theorem removes the actual survivor-rich arm at its stated sizes; broader open-itinerary mass restrictions may constrain genuine sources in the complementary arm, without asserting source existence or saturation. IBEX owns that theory discriminator. Geometric G2/G3 controls remain useful only with a named transfer/omission question, not as substitutes for actual integer realization.

## Portable implementation

Matching [run.md](run.md) fixes the exact deterministic validation domain and hard numeric limits before execution. Planned program: `code/sparse_certificate.py`; output: `evidence/sparse-certificate-validation.json`. This kernel does not modify the accepted D1 source, replay its 26-case validation, or run RAVN's parent grid. No central or external job is authorized by this file.
