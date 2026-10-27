# ONYX1/08 analytic follow-through — What the spacing statistics omit

Author: ONYX1. Date: 2026-10-26 America/Los_Angeles.
Parent: [ONYX1/08](../2026-10-26-sr01-ONYX1-08-work.md), Sections1–4.
Status: candidate analytic interpretations, with exact saved-data checks; noncoauthor delta review requested. This supplements the one parent contribution, not a second lead map. No new native histories, height, horizon or target row is generated.

## A. The exact remaining information is higher-bit placement

For r in R={7,15,27,31}, let

```math
Q_(h,r)={q:r+32q belongs to E_h},
Q^-_(h,r)={q:r+32q belongs to E_h and r+32q<=68028}.
```

For every h>=5 and permitted difference d, put r'=(r+d) mod32 and t=(r+d-r')/32. Then the exact original branch-pair count is

```math
P_h(d)=sum_(r in R, r' in R) card(Q^-_(h,r) intersect (Q_(h,r')-t)).
```

**Proof.** Write the lower entrance uniquely as m=r+32q. Its upper partner is m+d=r'+32(q+t). Membership, native residues and the original first-coordinate ceiling are exactly the two displayed conditions. The residue cases are disjoint. Square.

This is a carry-aware four-cell representation, not a new rejecting identity. It exposes the information absent from residue cardinalities: whether the actual higher-bit addresses agree, or differ by the required carry. For gap24,

```math
P_h(24)=card(Q^-_(h,7) intersect Q_(h,31))
       +card(Q^-_(h,15) intersect (Q_(h,7)-1)).
```

At horizon60 both last pairs belong to the first intersection, at q=1071 and2007:

```math
34279=32*1071+7, 34303=32*1071+31,
64231=32*2007+7, 64255=32*2007+31.
```

At61 the r31 endpoint at1071 disappears and the r7 endpoint at2007 disappears. Both residue populations remain nonempty, of sizes37 and12. Their two common higher-bit addresses disappear. The carry-one intersection is already empty. This identifies the exact final pair loss rather than describing it as an empty residue cell or a generic cardinality threshold.

Both pairs have the SAME five-bit ordered heads11101/11111, yet their later odd-count balance differs:

| Pair | Odd counts after60 inputs | Source bits at60 | Odd counts after61 inputs | First lost endpoint |
|---|---|---|---|---|
|(34279,34303)|(40,38)|(1,0)|(41,38)|34303|
|(64231,64255)|(38,42)|(0,1)|(38,43)|64231|

The exact coefficient threshold is2^60<3^38<2^61. Their actual61st states are respectively(542285,20098) and(37630,9147491). The failing endpoint therefore also descends. These values were evaluated from the already saved word's affine formula, not by generating another trajectory. The shared first fork only saw27>16 and permitted both; it does not predict the later failing endpoint from the five-bit heads alone.

## B. O8.4 — Exact opposite labels at fixed height and fixed residue populations

Define the permitted observation about a selected set S to be:

- S is a subset of the EXACT already known E60;
- its size;
- its count in every residue class modulo96.

The queried label is existence of an original pair at d in{4,8,12,16,20,24}, with lower endpoint at most68028. Set

```math
S=E61,
S'=(E61 minus {703}) union {34303}.
```

The accepted saved cover and this invocation's direct check give:

1. 703 lies in E64;34303 lies in E60 but not E61;34279 lies in E61.
2. 703 and34303 are both31 modulo96.
3. S and S' both have83 members, are subsets of E60 and have identical counts in all96 residue classes.
4. S has no original permitted pair. S' has exactly one: (34279,34303), gap24.

Thus the short-gap label is not a function of the declared observations. All objects are actual ordinary integers in the original height interval with genuinely expanding native histories through60. No larger height or rational mean is being used for this counterexample.

**Boundary:** S' is NOT the actual E61; its inserted root has the known first contraction at(61,38). This is not a pair of complete candidate populations both passing all61 tests, not a countercycle, and not a claim that native histories or analytic proofs are intrinsically incompressible. Retaining the individual next-bit/first-contraction labels immediately distinguishes the objects. The result concerns only size/residue statistics plus previous-horizon inclusion.

The common nonzero residue counts modulo96 are {7:5,31:20,47:9,59:8,71:7,79:8,91:9,95:17}; every other count is zero. Their sum is83. This compact witness is independently checkable against the accepted saved leaves without extending a history.

## C. More informative thinning controls still do not determine the intersections

Let N_r be the E5 population in residue r modulo32, and n_(h,r) the observed E_h population. Here (N_7,N_15,N_27,N_31)=(1405,1406,1405,1405). Let B_(d,r) be the number of originally eligible E5 edges of gap d from residue r, including both modulo-three restrictions and the m<=68028 ceiling.

Choose, independently within each E5 residue cell, a uniformly random subset of its observed size n_(h,r). Since the six permitted gaps always join distinct cells, the exact model expectation is

```math
sum_r B_(d,r) * n_(h,r)/N_r * n_(h,r')/N_r',
r'=(r+d) mod32.
```

This is an explicitly defined comparison model, not a stochastic hypothesis for Collatz or a proof from an expected count. Exact rational values are preserved in results.json; displayed decimals are descriptive.

| h | Eligible | Actual allowed pairs | Uniform subset of E5 at same size | Fixed mod32 cell sizes |
|---:|---:|---:|---:|---:|
|5|5621|10535|10535.000000|10535.000000|
|8|3337|3072|3712.503636|3422.688123|
|16|1438|532|689.128630|594.015907|
|24|742|127|183.360909|151.345261|
|35|351|22|40.969419|33.221777|
|40|269|14|24.042062|18.986972|
|45|197|9|12.876770|10.093901|
|51|139|4|6.397032|5.134754|
|58|97|2|3.105472|2.557417|
|60|88|2|2.553210|2.134920|
|61|83|0|2.269742|1.888460|
|64|70|0|1.610763|1.341108|

At61 the original unconditioned size-only expectation was about2.421; conditioning on E5 reduces it to2.270, then preserving the actual residue-cell sizes reduces it to1.888. The all-five-odd residue31 holds37 of83 survivors at61, versus1405 of5621 at5. None of the selected gaps joins that cell to itself. This observed composition accounts for part of the difference between comparison baselines; it is not a causal or statistical significance claim. The exact higher-bit intersections remain additional information, as Part B proves.

In particular, 'zero rather than a small positive expected count' cannot replace the accepted finite coverage argument. No general pair-repulsion or row-scale monotonicity follows from these numbers.

## D. O8.5 — A height-free depth law would be false

For every integer H>=2 set

```math
x_H=3*2^H-5, y_H=3*2^H-1.
```

These are positive integers with difference4, both3 modulo4 and both prime to3. Their first H native source bits equal those of -5 and -1, by the ordinary dyadic-prefix congruence. Explicitly -5 -> -7 -> -10 -> -5 has repeated word110, and -1 is fixed with word1.

For k=3q+r,0<=r<=2, the coefficient of the repeated110 prefix is

```math
(9/8)^q*(3/2)^r>1 for k>=1,
```

while the all-one prefix coefficient is(3/2)^k>1. Consequently BOTH positive lifts expand at every boundary through H. Their actual positive native prefixes remain above their own entrances, since the affine offset is nonnegative and the coefficient exceeds1.

This proves a precise limit: positive ordinary-integer admission, native3mod4/three-unit residues, a fixed gap4 and arbitrarily long coefficient-expanding prefixes do not imply a HEIGHT-FREE pair exclusion. The growing entrances are the unpaid condition. This construction exceeds the old upper bound68052 already at H>=15, and supplies no10456/6597 return, target odd count or prescribed canonical offset. It does not contradict any fixed-height SR theorem or the possibility of enough incompatibility at a fixed target height.

The signed three-state cycle is merely an explicit source word for ordinary positive finite shadows; no signed result is transferred into a positive cycle-exclusion theorem. No larger-height start or different target row was computed. The underlying shadowing principle is prior finite-cylinder arithmetic; this simultaneous fixed-gap specialization illustrates the exact role of the numerical allowance.

## E. What earns retention and what is absorbed

O8.1/O8.2 give a short native pairing mechanism. O8.3 is a stronger gap-specific consequence than the earlier valuation-only loss, but is absorbed once exact five-bit conditioned segment hulls are already present. Part A's quotient-intersection formula identifies missing placement, not a new obstruction. O8.4 is a fixed-height counterexample to an expressly weak observation model. O8.5 is a different, growing-height boundary and must not be called a fixed-height survivor.

These conclusions preserve all original histories and their domains. They do not exclude another full branch, infer a global Collatz result, or show that every analytic proof needs reconstruction. The next real target-facing step would constrain the actual higher-bit intersections or jointly force additional native repairs on the same original word, beyond its already observed prefix. Merely deepening the old panel, changing its height, recharging known repairs or reporting another expectation is not selected.

New proofs and diagnostics remain ONYX-authored pending a noncoauthor delta. The independently accepted /06 certificate and now AGATE-reviewed /07 diagnostic remain separate source receipts. The separate [R07 peer review](peer-ratio-review.md) accepts AGATE's new multiplicative-sector application; it is not an independent signature on this addendum.
