# Independent static review — E64 run-parity intersections

Date: 2026-10-30, America/Los_Angeles.
Reviewer: internal noncoauthor task `/root/repair_certificate`.
Scope: the second discriminator preregistered in [run.md](run.md), using only
the same 70 accepted E64 integers and eight fixed endpoint scalars.
No new Collatz trajectory, root range, horizon, row, or E64 certificate
reconstruction was performed.

**Verdict: ACCEPT both static emptiness claims and the supplied scalar
arithmetic. RESTRICT the source-copy provenance as explained below.**
Any cycle or grammar exclusion still requires the separately reviewed
analytic same-cycle transfer into these predicates.

## 1. Source verification and the one-byte provenance correction

The immutable accepted receipt was directly read from Git blob

`9472ec3c754365fe9c0eee1031b03d1dbf0d1868`

at
[AGATE1's independent E64 receipt](../../sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json).
Its raw UTF-8 bytes have length 1921 and SHA-256

`7806679411c5342266346260079a8f4f8d40169911f3107cf512773e865ffacd`.

The local [source copy](e64-input.json) has one additional final newline:
length 1922 and SHA-256

`ad6a071f90536fbf7fc69f91bf1e522190ab5dafc49ab374f995e33772341c01`.

It is therefore **JSON-identical, but not byte-identical**, to the immutable
receipt. The independent checker requires exactly this one-byte difference,
then verifies both the original Git blob hash and original SHA-256 after
removing that extra newline. Every other byte agrees. No input or producer
evidence was edited to conceal the difference.

The embedded accepted certificate identity is

`5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8`.

The 70 supplied integers are sorted and distinct, each in $[605,68052]$,
each $3\bmod4$, and each prime to three. These are static checks of the
supplied list. This review **reuses** the accepted E64 coverage theorem;
it does not independently prove that the list covers every expanding
native entrance.

## 2. Independently checked intersections

A single pass through the same 70 values gives

```math
E_{64}\cap\{m:m\equiv1351\pmod{1440}\}=\varnothing,
\tag{RP-1}
```

```math
E_{64}\cap
\{m:m\equiv1\pmod{30},\ \nu_2(m+1)\text{ odd}\}
=\varnothing.
\tag{RP-2}
```

The entire $1\bmod30$ subset is:

| $m$ | $\nu_2(m+1)$ | Odd part of $m+1$ |
|---:|---:|---:|
| 4591 | 4 | 287 |
| 24091 | 2 | 6023 |
| 41791 | 6 | 653 |
| 50971 | 2 | 12743 |
| 54271 | 10 | 53 |
| 54511 | 4 | 3407 |

The independent implementation obtains each valuation by repeated integer
division by two, then reconstructs $m+1=2^{\nu_2(m+1)}q$ with $q$ odd.
All six valuations are even, proving the second static intersection empty.

The first predicate is contained in the second one: if
$m=1351+1440k$, then $m\equiv1\bmod30$ and

```math
m+1=8(169+180k),
```

whose parenthesized factor is odd. Thus $\nu_2(m+1)=3$.
The checker verifies both intersections, but they should not be credited
as independent obstructions.

For continuity with the preceding class review, the same unchanged source
also gives
$E_{64}\cap[605,5456]=\{703,1055,1583,2111,4255,4591\}$.

## 3. Fixed terminal scalars

For each $1\le s\le8$, the independent implementation checks all
$t\in\{1,\ldots,16\}$ and selects the unique solution of
$3^st\equiv13\bmod16$. It uses no modular-inverse formula from the producer.

| Terminal $B$ blocks $s$ | Least $t$ | $1+30\cdot3^st$ |
|---:|---:|---:|
| 1 | 15 | 1351 |
| 2 | 5 | 1351 |
| 3 | 7 | 5671 |
| 4 | 13 | 31591 |
| 5 | 15 | 109351 |
| 6 | 5 | 109351 |
| 7 | 7 | 459271 |
| 8 | 13 | 2558791 |

These exact arithmetic values agree with the producer. The interpretation
as a necessary native terminal-run bound belongs to the separate analytic
conjugacy/endpoint proof.

For four initial $A$ blocks at the existing global cap, the exact scalar
calculation gives

```math
v_{\max}=\left\lfloor\frac{960407-1}{30}\right\rfloor=32013,
\qquad
1\le k\le
\left\lfloor\frac{11v_{\max}+1}{16^4}\right\rfloor=5.
```

The only $k$ in this five-value set with $16^4k-1$ divisible by 11 is
$k=5$, giving $v=29789\equiv2\bmod3$.
This agrees with the supplied arithmetic exclusion after its separately
proved requirement $3\mid v$ is imposed.

## 4. Independent evidence

The checker imports no producer and does not execute its code.

| Artifact | SHA-256 |
|---|---|
| [Independent checker](independent_run_parity.py) | `3bff5704f5de842a8273d659c05f4c4da568abec9130651ab9b94efc0084cd9c` |
| [Independent receipt](independent-run-parity.json) | `c53133ca703d86a61635bd981cb9d6ad617f66e71697164250f60f95ab7d1910` |

Execution: Python 3.12.14, standard library only, exit 0,
approximately 0.00074 s.
Receipt status: `PASS_INDEPENDENT_STATIC_PREDICATES`.
The output preserves both source hashes, the newline qualification,
all six valuation controls, both empty intersections, the six-root prefix,
and all eight endpoint scalars. The number of new trajectory updates is zero.

## 5. Domain boundary and disposition

| Unit | Disposition |
|---|---|
| Static $1351\bmod1440$ intersection | ACCEPT; absorbed by the stronger static parity predicate |
| Static $1\bmod30$ and odd-valuation intersection | ACCEPT on the complete supplied 70-entry list |
| Eight terminal bounds and four-initial-$A$ arithmetic | ACCEPT as fixed integer arithmetic |
| Local source-copy identity | RESTRICT: one extra final newline; parsed JSON and all scientific data unchanged |
| Transfer from a native cyclic grammar to these predicates | Separate analytic review required |
| E64 ambient coverage | Reuse accepted canonical theorem and certificate; no new reproduction |
| Higher-minimum roots above 68052 | Outside this list and this review |
| General SR02 target / canonical promotion | Not established or performed |

In particular, empty intersection with E64 does not itself put a hypothetical
cycle minimum in E64. The application must retain its actual interval,
residue, and native expanding-history premises. Nor does this static review
show that every target has the proposed odd-run grammar.

