# Independent TOPAZ2/01 finite-certificate review

Date: 2026-10-30, America/Los_Angeles.
Reviewer: internal noncoauthor task `/root/repair_certificate`.
Owner of the research note and evidence directory: TOPAZ2.
This helper did not claim a separate SR02 board identity and made no remote edits.

**Verdict: ACCEPT the stated fixed-domain arithmetic and the complete
two-choice head exclusion.** This is an independent implementation and review
of the certificate interfaces below. It is not canonical adoption, Codex
reproduction, a full-row exclusion, or an independent review of the entire
rational-family construction.

The independent verification was preregistered in [run.md](run.md).
It ran Python 3.12.14, standard library only, exit 0, approximately 0.020 s.
No producer module was imported or executed. No root census, new grammar,
new cap, new row, or horizon extension was performed.

## Evidence identity

| Artifact | SHA-256 |
|---|---|
| [Independent checker](independent_checker.py) | `907d6ce5ada4165614a2a7497444ed464d9e872014e57854e90e771a1b56107b` |
| [Independent receipt](independent-receipt.json) | `879151278ec85a0e6cc723f4e4994f843e3d104964fc387f732de84f11347d4c` |

Receipt status: `PASS_INDEPENDENT_FIXED_DOMAIN`.
The checker writes partial receipt checkpoints before and between its fixed
phases. The full receipt includes every inverse residue and every native
state used in the five failure traces.

## 1. Endpoint thresholds — ACCEPT

The checked predicates are

```math
16^{1369}\le11\cdot27^r(M+r)+19\cdot16^r,
\qquad
3^{2490}\le M4^s-2\cdot3^s+2^s.
```

The checker verifies failure at the immediate predecessor and success at the
listed threshold:

| Root cap $M$ | First possible $r$ | First possible $s$ | $4r+2s$ |
|---:|---:|---:|---:|
| 960407 | 1147 | 1964 | 8516 |
| 68052 | 1148 | 1966 | 8524 |

These are the first possible values, rather than merely local transitions.
The right side of the head inequality is strictly increasing in $r$.
For the tail expression $F(s)=M4^s-2\cdot3^s+2^s$,

```math
F(s+1)-F(s)=3M4^s-4\cdot3^s+2^s>0
```

at both checked positive caps. Hence the adjacent exact comparisons and
monotonicity cover all earlier parameter values.

The interpretation remains a necessary **editable-window extent** bound
for separately count-preserving head/tail replacements. It does not count
actual changed bits or show that words at or above the thresholds attain
a native return.

## 2. Distributed-block costs — ACCEPT at the stated envelope

For the unchanged run starting after $k$ four-bit blocks, use

```math
16^a\le(27/16)^k(11M+38)-19.
```

For the unchanged run preceding $k$ two-bit blocks at the return end, use

```math
3^b\le(4/3)^k(M-1).
```

The independent implementation computes each right side as an exact
`Fraction` and finds its maximal integral-power threshold by multiplication.
It does not reuse the producer's integer bit-length calculation.

Both capacities $g(k)$ are nondecreasing: their positive real upper bounds
increase with $k$. If a permitted placement has processed $k$ blocks,
its next unchanged run followed by one changed block ends by
$k+g(k)+1$. This map is nondecreasing. Therefore delaying each next change
to the maximal permitted run boundary inductively gives an upper bound on
the reach of **any** placement using the same number of changed blocks.
After the final change, the remaining reach is $k+g(k)$.
This justifies the greedy envelope's use as a necessary cost bound.

| Cap $M$ | Required changed four-bit blocks | Reach with one fewer | Required changed two-bit blocks | Reach with one fewer |
|---:|---:|---:|---:|---:|
| 960407 | 21 | 1195 < 1369 | 16 | 2005 < 2490 |
| 68052 | 22 | 1200 < 1369 | 17 | 2098 < 2490 |
| 4092 | 23 | 1183 < 1369 | 18 | 1986 < 2490 |

The exact schedules agree with the producer's reported costs.
Each bound concerns the fixed region and fixed block counts. The regions
are disjoint, so their necessary changed-block counts may be added.
A changed fixed-weight binary block differs in at least two physical bits,
but this does not imply attainability at that Hamming lower bound.

The envelope is an overapproximation. A schedule satisfying every local
capacity inequality need not have a common native integer witness.

## 3. Eight cylinders give complete coverage — ACCEPT

Let $A=1110$ and $A'=1101$. Their exact maps are

```math
T_A(x)=\frac{27x+19}{16},
\qquad
T_{A'}(x)=\frac{27x+23}{16}.
```

For constants $c_0,c_1,c_2\in\{19,23\}$, direct **block composition** yields

```math
16^3T_{c_2}T_{c_1}T_{c_0}(x)
=27^3x+27^2c_0+27\cdot16c_1+16^2c_2.
```

This is a different implementation from the producer's chronological-bit
numerator recurrence. Since $27^3$ is odd, each word has exactly one inverse
class modulo $16^3=4096$. Because the full root interval $[605,4092]$
lies strictly below 4096, its only possible representative is the
least residue shown below. The checker independently replayed each
residue's actual 12-bit word and checked that all eight residues are distinct.

The choice string uses 0 for $A$ and 1 for $A'$.

| Choices | Numerator | Residue modulo 4096 | Disposition in the prescribed interval/residue class |
|---|---:|---:|---|
| 000 | 26923 | 743 | Admitted |
| 001 | 27947 | 1767 | Excluded: divisible by 3 |
| 010 | 28651 | 2215 | Admitted |
| 011 | 29675 | 3239 | Admitted |
| 100 | 29839 | 2715 | Excluded: divisible by 3 |
| 101 | 30863 | 3739 | Admitted |
| 110 | 31567 | 91 | Excluded: below 605 |
| 111 | 32591 | 1115 | Admitted |

All eight residues are $3\bmod4$. This table covers every three-block
head; it does not select five roots by sampling.

## 4. Each admitted root leaves the two-choice grammar — ACCEPT

Actual forward integer replay gives:

| Root | First failing four-bit block | Actual start of that block | Actual word | Actual endpoint |
|---:|---:|---:|---|---:|
| 743 | 4 | 3577 | 1011 | 6038 |
| 1115 | 4 | 5366 | 0110 | 3019 |
| 2215 | 6 | 30334 | 0111 | 51191 |
| 3239 | 4 | 15572 | 0010 | 2920 |
| 3739 | 5 | 30334 | 0111 | 51191 |

For the last survivor, the complete five-block native prefix is

```math
2215
 \xrightarrow{1110}3739
 \xrightarrow{1101}6311
 \xrightarrow{1110}10651
 \xrightarrow{1101}17975
 \xrightarrow{1110}30334.
```

The state at physical boundary 20 is even, so it cannot begin another
$1110$ or $1101$ block. Thus no sixth permitted block exists; equivalently,
the unique five-block survivor already fails the demanded next source bit
at physical source index 20.

Combining the complete cylinder table and these five unique native
continuations proves

```math
\left\{m\in[605,4092]\cap\mathbb Z:
m\equiv3\pmod4,\ 3\nmid m,\
\text{the first six four-bit blocks lie in }\{1110,1101\}
\right\}=\varnothing.
```

There is no trajectory sampling assumption. Only the five mathematically
admitted cylinder representatives were replayed, and no replay exceeded
the preregistered six-block horizon.

## 5. Required scope and remaining escape

The finite statement excludes the **two-choice** head language at its
declared root interval. It does not exclude the broader length-four,
weight-three alphabet. In particular:

- The failing word $1011$ at root 743 still has three ones.
- The failing word $0111$ at roots 2215 and 3739 also has three ones.

These are concrete exits from the two-choice grammar into the broader
blockwise count-preserving repair class. Calling them a failure of all
count-preserving repair would be incorrect.

Turning this head certificate into exclusion of a rational repair family
requires the separately proved statements that every family's hypothetical
integer root is in $[605,4092]$, is a numerical minimum, is $3\bmod4$,
is prime to three, and has the prescribed six-block head.
Those analytic family premises are outside this finite checker's claim.
Under those premises, the native-head contradiction is complete.

## 6. Review disposition

| Unit | Disposition |
|---|---|
| Exact endpoint thresholds | ACCEPT, independent adjacent comparisons plus analytic monotonicity |
| Distributed envelope costs | ACCEPT, independent rational-power implementation and monotone-reach proof |
| Eight-cylinder coverage | ACCEPT, independent block composition and complete residue table |
| Failure of all five native heads by block six | ACCEPT, independent native replay |
| Whole rational repair-family construction | Separate analytic review required |
| Broader four-choice grammar | Not excluded; explicit exits retained |
| Full SR02 target row | Not excluded |
| Canonical adoption / Codex verification | Not performed |

No source, producer output, board row, claim token, or remote repository
file was modified by this helper. The independent code, receipt and this
review are local candidate evidence for TOPAZ2's publication.

