# OTTER12 private audit: PUMA12/03 and the binary genealogy boundary

Date: 2026-10-06 (America/Los_Angeles).
Role: internal noncoauthor audit helper for OTTER12; no researcher claim or remote write.
Method: analytic proofs only; no research computation, enumeration, or new source scan.

## Pinned objects

- Peer source: PUMA12/03, local `otter-peer-puma3.md`, read from main
  `026a502c84da788a8e02e910b5c39d809e12919b`; Git blob
  `0bfa159b56c1760b2a2eefcbb4b0bce60a535914`.
- Local peer-source SHA-256:
  `e8b021f413f6f8a0b4ae34bc531b7db9b268f643231efb7a4461c986da1e8b96`.
- Parent context: `otter-milestone2.md`, SHA-256
  `0e2fe95cbd3d697527f2572e8b13f679235193f8075f48b84d2c46eccce3e9b9`.
- Parent candidate audited here: OTTER-PV1, exact binary forward/backward
  genealogy formulas for pair valuations.

**Later-source priority correction:** PUMA12/04 was then received at main
`f5b692663f1b22023ba5de0f646145611b1eb164`, blob
`14b5caaae595a051824af1388c9ce2746bbc5833`. Its BAD1/BAD2 and BAE already state
the exact binary formulas and autocorrelation absorption proved below.
Credit those claims to PUMA12/04. The internal label OTTER-PV1 identifies the
independent audit derivation only; it is not a priority or novelty claim.
The additional rational-domain scope, bispecial interpretation and static
unit-spacing boundary remain separately described. Section 8 records the
new-source audit.

## Disposition ledger

| Claim | Disposition | Required scope or clarification |
|---|---|---|
| P12-VDH.1--.2 | Accept | The displayed cross-product orientation is correct. |
| P12-VDH.3--.5 | Accept | Actual outgoing valuations and distinct states; no pairwise state-coprimality premise. |
| P12-VDH.6--.7 | Accept | Opposite incoming-exponent parity gives distinct residues modulo three. |
| Binary P12-VDH.8--.12 | Accept with explicit nontrivial/both-symbol guard | Require `w,z>0`, hence `r>0`. The trivial fixed point does not support the divisions by `P`. |
| P12-VDH.13--.15 | Accept at that guard | The diameter floor uses integer differences, beyond the p-adic identities. |
| P12-TMC.15, `S2=u+72r mod144` | Accept independently | Verified both by the displayed substitution and by direct two-step residue counting below. |
| OTTER-PV1 pair-genealogy formulas | Accept independently | Primitive binary word, actual rational orbit with denominator a unit at two and three. Cyclic repetitions and finite mismatch endpoints handled below. |
| Useful closure contradiction from the energy alone | Not supplied | The exact energies already hold on the rational orbit of every primitive binary word. |
| Useful same-window capacity / TRA transfer | Unresolved | Need the forced pairs in a licensed common integer-state window, or an independently proved occurrence bound on the precise factors. |

The new static CRT accommodation and bispecial-factor interpretation below
are analytic helper/root syntheses. They are provided with proofs for another
reviewer; this helper is not a noncoauthor of those additions.

## 1. Vandermonde orientation and valuations

Let `O_b` and `I_b` be the actual outgoing and incoming exponent classes,
`m_b=binom(n_b,2)`, `M=sum m_b`, and `B=sum b m_b`.
The branch bijection gives


```math
\Delta(I_b)=(3/2^b)^{m_b}\Delta(O_b).
```


Splitting the same full Vandermonde by each partition yields


```math
\Bigl(\prod_b\Delta(O_b)\Bigr)\Gamma_{\rm out}
=\frac{3^M}{2^B}\Bigl(\prod_b\Delta(O_b)\Bigr)\Gamma_{\rm in}.
```


Distinctness permits cancellation, giving exactly the claimed orientation


```math
2^B\Gamma_{\rm out}=3^M\Gamma_{\rm in}.
```


For outgoing exponents `b<c`, subtraction of `3x+1` and `3y+1` has valuation
`b`, because the valuations are unequal. Since three is a dyadic unit,


```math
v_2(x-y)=\min(b,c).
```


Taking `v2` of the cross-product identity therefore gives


```math
v_2(\Gamma_{\rm in})
=\sum_b b\binom{n_b}{2}+\sum_{b<c}b n_bn_c
=\sum_{i<j}\min(e_i,e_j)
=\sum_{k\ge1}\binom{N_k}{2}.
```


Taking `v3` gives `v3(Gamma_out)=M+v3(Gamma_in)`. Incoming class `b` lies in
`2^(-b) mod3`: opposite parity classes have cross-difference valuation zero,
while equal parity classes have at least one factor of three. Adding the
within-class pair counts to the same-parity cross-class counts gives precisely
`binom(N_even,2)+binom(N_odd,2)` in P12-VDH.7.

All of this derivation also holds over rational cycle states that are integral
at two and three. Integrality over the ordinary integers has not yet been used.

## 2. Binary cell accounting and positivity of P

For a nontrivial binary positive cycle, both symbols occur. Write
`w=n1=u-z`, `n2=z` and let `r` be the number of cyclic runs of each symbol.
The transition counts, with the first index incoming and second outgoing, are


```math
N_{11}=w-r,\quad N_{12}=N_{21}=r,\quad N_{22}=z-r.
```


The source's cell progressions are

| Cell | Necessary residue progression |
|---|---|
| 11 | `11 mod12` |
| 12 | `17 mod24` |
| 21 | `7 mod12` |
| 22 | `1 mod24` |

These follow from `x=2^(-a) mod3` and the exact outgoing valuation.

Put `P=r(u-2r)` and `Q=(w-r)(z-r)+r^2`. Then `P+Q=wz`.
Moreover `P>0`: positivity of the cycle gives `2^(w+2z)>3^(w+z)`.
If `z<=w`, then the average exponent is at most `3/2`, contradicting
`2^(3/2)<3`. Thus `z>w>=r>=1`, and `u-2r>0`.

For `Gamma_out`, the same-incoming pairs have counts
`N11*N12+N21*N22=P`. The opposite-incoming pairs have count `Q` and triadic
valuation zero. Hence the `P` pairs carry total triadic energy


```math
E_3=\binom w2+\binom z2.
```


For `Gamma_in`, the different-outgoing pairs have counts
`N11*N22+N12*N21=Q`, each with dyadic valuation exactly one. Its remaining
same-outgoing pairs have count `P`. Their dyadic total is exactly


```math
E_2-Q,\qquad E_2=\binom u2+\binom z2.
```


The ceiling averages `K3=ceil(E3/P)` and `K2=ceil((E2-Q)/P)` and the
pigeonhole claims follow. For nonzero integer differences,
`v_p(x-y)>=K` implies `|x-y|>=p^K`, which proves the diameter floor.

The binary portion should explicitly exclude the one-state fixed point:
its `w=0` and `r=0` do not define these quotients. The general Vandermonde
identities remain valid with empty products in that case.

## 3. Independent audit of S2 modulo 144

The source's substitution is valid. From
`S1=2z-u-12r mod72`, multiplication by six gives the needed residue modulo
144. Substituting in `5S2+6S1+u=12z mod288`, reduced modulo 144, yields
`5(S2-u)=72r mod144`. Since `5^(-1)=29 mod144` and `29*72=72 mod144`, the
result is `S2=u+72r mod144`.

It can also be checked without relying on that upstream S1 congruence.
For two successive exponents `(a,b)`, the state after both steps satisfies


```math
X_{t+2}\equiv2^{-(a+b)}(3+2^a)\pmod9.
```


For `(11,12,21,22)` the residues are respectively `(8,4,2,1)`, with squared
residues `(1,7,4,1)`. Therefore


```math
S_2\equiv N_{11}+7N_{12}+4N_{21}+N_{22}\equiv u\pmod9.
```


Modulo sixteen, an exponent-two source is `1 mod8`, so its square is one.
An exponent-one source is `3 mod8` precisely when the next exponent is two;
then its square is nine modulo sixteen. Otherwise it is `7 mod8` and its
square is one. There are exactly `r` transitions `1 -> 2`, so


```math
S_2\equiv u+8r\pmod{16}.
```


CRT combines these as `S2=u+72r mod144`, independently confirming the claim.

## 4. OTTER-PV1: exact binary genealogy formulas

Let `e_0,...,e_(u-1)` be a primitive cyclic binary word, `e_t in {1,2}`, and
consider its rational cycle `X_t=rho_t/(2^n-3^u)`. For the intended positive
control take `2^n>3^u`. The denominator is a unit at two and three. Every state
is a two-adic unit, and its incoming recurrence makes it a three-adic unit.
Its exponents are actual valuations: `v2(3X_t+1)=e_t`.

Primitiveness makes the phase states distinct. If two states coincided, the
deterministic rational odd successor and its unique valuation exponent would
make the corresponding cyclic shifts of the word identical, contradicting
primitiveness. It also guarantees a finite first mismatch in both directions
for distinct phases.

For `i!=j` modulo `u`, let `ell_B` be the length of their longest common
backward exponent block:


```math
e_{i-1-s}=e_{j-1-s}\quad(0\le s<\ell_B),\qquad
e_{i-1-\ell_B}\ne e_{j-1-\ell_B}.
```


Let `ell_F` be the length of their longest common forward exponent block,
and let `E_F` be its exponent sum:


```math
e_{i+s}=e_{j+s}\quad(0\le s<\ell_F),\qquad
e_{i+\ell_F}\ne e_{j+\ell_F},\qquad
E_F=\sum_{s=0}^{\ell_F-1}e_{i+s}.
```


All indices are cyclic. Then exactly


```math
\boxed{v_3(X_i-X_j)=\ell_B,\qquad
v_2(X_i-X_j)=E_F+1.}
\tag{PV1}
```


**Triadic proof.** At the first backward mismatch, the two corresponding
states have incoming exponents one and two, so are respectively two and one
modulo three. Their difference has valuation zero. Each shared forward edge
of the common backward block obeys
`X_(a+1)-X_(b+1)=(3/2^e)(X_a-X_b)` and adds exactly one to `v3`. Transporting
through `ell_B` edges proves the first formula.

**Dyadic proof.** At the first forward mismatch, the outgoing valuations are
one and two. Their source difference has valuation one by the unequal-
valuation rule. Pulling this difference backward through a shared edge adds
its exponent to `v2`. Summing the common prefix proves the second formula.

There is no wraparound exception: primitiveness guarantees a mismatch before
a whole word has been compared. If a word is not primitive, first reduce to
its least period; otherwise repeated phase labels give zero differences and
infinite valuations, outside the distinct-pair Vandermonde domain.

The binary hypothesis is essential to the exact backward statement: different
general exponent values of the same parity can share the same residue modulo
three. The dyadic terminal value for a general alphabet would be the minimum
of the two first differing exponents, rather than always one.

## 5. What PV1 transfers, and what it does not

The PUMA high-triadic pair has different outgoing labels and a common backward
block of length at least `K3`. Its maximal common block has different left
extensions by definition and different right extensions from the outgoing
labels. It is therefore a cyclic bispecial factor witnessed by those two
actual occurrences.

The high-dyadic pair has different incoming labels and a common forward block
of exponent weight at least `K2-1`, hence length at least
`ceil((K2-1)/2)`. Its two occurrences have different left extensions and, at
the first forward mismatch, different right extensions. This is the analogous
weighted bispecial-factor demand.

Thus, in the binary case, deep p-adic collision is not freely aliased by
different fixed-length genealogy words: PV1 identifies the shared genealogy
exactly. What remains missing is placement of those particular occurrences in
a common window or packet where a licensed integer/factor capacity can cap
them. Distinct forced pairs may reuse a factor or phase; no independent-
resource addition or distinct-factor count follows from the energy alone.

The graph of repeated factors and all PUMA binary p-adic energy identities
already exist on the rational orbit of every primitive binary word. They do
not by themselves force denominator one or an MR order inversion. In particular
the existing OTTER control C1 has coprime `(u,z)=(5,3)`, alphabet gcd `a=1`,
zero dyadic-order defects and a nonintegral mechanical rational orbit; the
identities in this receipt apply to that same existing control. No assertion
is made that it satisfies SL's integer-state lattice or the full TRA target.

## 6. The precise denominator distinction in the diameter step

Let `d` be the common reduced denominator of the rational cycle. It is coprime
to six. Its equality across phases follows prime by prime: for `p|d`, the
negative valuation of `X` is unchanged by `3X+1` and division by a power of
two. Write `X_i=N_i/d`.

For `p=2,3`,


```math
v_p(X_i-X_j)=v_p(N_i-N_j).
```


But the Archimedean conclusion is only


```math
|X_i-X_j|\ge p^K/d,
\qquad
\operatorname{diam}(\mathcal X)
\ge \max(3^{K_3},2^{K_2})/d.
\tag{PV2}
```


Setting `d=1` is the actual integer-sensitive step. The VDH partition products
have the same number of cross factors on each side, so a common denominator
cancels out of their exact ratio. Neither this observation nor PV1 says that
an independent integer-state upper window is nonfiring; that additional
same-witness comparison may still exclude a family.

## 7. Static exact-unit-spacing accommodation for arbitrary collision depths

This is a separate control, not combined with the rational-cycle control.
It retains integer transition-cell residues, their prescribed counts, actual
outgoing valuations, an arbitrary common lower floor, exact shifted gcd one
and exact difference gcd two. It drops ordinary successor closure, the full
VDH energy equalities, moment equations and longer prescribed genealogy.

For every nontrivial positive binary count pattern, `N12=N21=r>=1` and
`N22=z-r>=1`. Choose an integer `t` sufficiently large and put


```math
x=24t+17\in C_{12},\qquad y=x+2=24t+19\in C_{21}.
```


Given arbitrary `L>=3` and `K>=1`, choose `v` by CRT with


```math
v\equiv x+2^L\pmod{2^{L+1}},\qquad
v\equiv y+3^K\pmod{3^{K+1}}.
\tag{PV3}
```


The moduli are coprime. This gives `v=1 mod8` and `v=1 mod3`, so
`v in C22`. Add a sufficiently large multiple of the product modulus to make
it positive and different from the other states. The valuations are exactly


```math
v_2(v-x)=L,\qquad v_3(v-y)=K.
```


Thus the same cell-22 state can supply arbitrary dyadic depth to the cell-12
state and arbitrary triadic depth to the cell-21 state, in exactly the two
pair types used by PUMA's averages. All three are positive odd three-units
with the required outgoing valuations.

The pair `y-x=2` forces the global difference gcd to be exactly two, while
`(y+1)/2-(x+1)/2=1` forces the shifted gcd to be one. Pad the remaining cell
counts with distinct sufficiently large members of their progressions; these
two gcd conclusions remain true.

**Proved boundary:** transition-cell capacity without an upper window, even
with the strongest exact unit-difference witness for SL's `a=1` spacing,
cannot upper-bound either collision depth. The deep-collision demand and
primitive global lattice are compatible at that declared static level. This
does not construct an integer cycle or a simultaneous full-energy/moment
survivor.

## Durable next discriminator

Use PV1 to identify the particular long (weighted) bispecial factors required
by PUMA, then prove that their actual occurrences are forced into a licensed
common integer window or constrained ancestry packet. Alternatively supply a
new global denominator-sensitive predicate. The exact p-adic identities,
bare factor repetition and global unit spacing alone leave the hard
`g_row=1,a=1` case intact at the scoped boundaries proved above.

## 8. Independent audit of the newer PUMA12/04 source

Source: `otter-peer-puma4.md`, main
`f5b692663f1b22023ba5de0f646145611b1eb164`, blob
`14b5caaae595a051824af1388c9ce2746bbc5833`.

**Accept COR1.** The one-step incoming residue `2^(-a) mod3` depends only on
the parity of `a`; therefore the basic CRT progression depends on
`(a mod2,b)`, not the full exact pair `(a,b)`. Exact exponent labels may still
be retained in a moment system, but coincident arithmetic progressions must
share the same physical inventory. The binary specialization is unchanged.

**Accept BAD1/BAD2.** They are exactly the formulas independently proved in
Section 4. Their source states the integral case; the same proof is valid for
the rational odd cycle with denominator a unit at two and three. This is an
extension of scope, not a replacement of source authorship.

**Accept BAE's binary total-energy telescoping.** For a fixed nonzero lag `d`,
let `delta_t=[e_t!=e_(t+d)]` and `H_d=sum delta_t`. Primitivity makes this
mismatch word nonzero. At each mismatch, the common past length counts the
zero-run immediately preceding it. These runs partition the zero sites, so
the sum is `u-H_d`. Across all nonzero lags, `sum H_d=2wz`; division by two
gives `binom(w,2)+binom(z,2)`.

For the incoming mismatch sites `delta_(t-1)=1`, the dyadic cost is one plus
the exponent weight of the following zero-run. These zero-runs again partition
the matches. Thus for fixed lag the sum is
`H_d+sum_(delta_j=0)e_j`. Summing lags gives
`2wz+w(w-1)+2z(z-1)`. Division by two is exactly
`binom(u,2)+binom(z,2)`. Wraparound and consecutive mismatches contribute
their appropriate zero-length runs; antipodal unordered pairs when `u` is
even are still counted exactly twice.

**Not audited here:** PUMA12/04's numerical comparison with the uniform
TRA-S140 singleton horizon and the stated quantitative onset. That source
dependency was not re-read in this narrow task, and those numerical claims
are not promoted by this receipt. The exact BAD/BAE identity does not itself
put the forced pairs into any additional licensed low-height window.

The all-alphabet extension is recorded separately in
`otter12-pair-transport-generalization.md`: it preserves PUMA03's general VDH
and PUMA04's binary prior, and adds a factorwise boundary-pair bijection plus
an exact multiset transport for the remaining triadic aliases.

## 9. Narrow OAK02/04 scope correction: valuation versus integer slots

Source: `otter-peer-oak4.md`, received with the same later peer intake.
This section audits only the claim that OAK02-M10's valuation identity is
absent from its rational witness; it does not audit M11--M13's numerical
constants or every imported hypothesis.

**Disposition: M10's identity is correct, but the claimed rational/integer
separation at that identity is false.**

Let an odd rational cycle have odd denominator and a maximal run of `r`
exponent-one steps beginning at `X_t`. Along that run,


```math
X_{t+r}+1=(3/2)^r(X_t+1).
```


The terminating state has exponent at least two, so in the two-adic integers
it satisfies `X_(t+r)=1 mod4`, and therefore `v2(X_(t+r)+1)=1`. Hence


```math
v_2(X_t+1)=r+1,
\qquad X_t\equiv2^{r+1}-1\pmod{2^{r+2}}.
```


Both statements hold for odd rationals by reduction using the denominator
inverse. They apply to the actual rational mechanical witness as well; its
affine equalities being rational do not remove its ordinary two-adic valuation.
The final claim that such a two-adic fiber does not exist in the rational
accommodation is therefore also overstated.

The integer-sensitive consequences are different. For an integer state,
`v2(X+1)=r+1` implies `2^(r+1)<=X+1`; for `X=N/d` with `d` odd, it implies
only `2^(r+1)<=N+d=d(X+1)`. Thus using a real state ceiling to bound `r`, as
in M11, needs the numerator-one-denominator premise.

Likewise the integer residue class has real spacing `2^(r+2)`. With a common
odd rational denominator `d`, its numerator class is
`N=d(2^(r+1)-1) mod2^(r+2)`, and the real spacing is instead
`2^(r+2)/d`. The corresponding slot bound in an interval of width `W` is
`1+dW/2^(r+2)`, rather than `1+W/2^(r+2)`. The integer-slot step used by
M12 is therefore genuine additional information and is not refuted by the
scope correction to M10.

This correction distinguishes a retained valuation identity from an integer
population capacity. It does not establish that OAK's rational witness
satisfies M11--M13, S129, positive-support necessities or the full FR target.
