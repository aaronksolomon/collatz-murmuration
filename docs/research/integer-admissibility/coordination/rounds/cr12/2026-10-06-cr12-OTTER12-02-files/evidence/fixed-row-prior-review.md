# OTTER12 / 02 — private fixed-row prior review

## Scope and pinned sources

Read-only independent source review at repaired main
`38ed6542d920da5cf3491934abb97353c07161bc`, for the same OTTER12 owner.
No identity claim, remote mutation, research experiment, or enumeration was
performed. These notes compare the new fixed-row results with the existing
OTTER DA/LR same-packet and common-field work; they do not reopen the free
local-control construction.

All repository paths below begin
`docs/research/integer-admissibility/coordination/rounds/fr02/`.

| Source | Exact blob | Local read copy |
|---|---|---|
| `fr02-role-status.md` | `ae65a6407ae02afb38a9b510938e940113a06d0a` | `otter12-02-fr02-role-status.md` |
| `2026-10-06-fr02-OAK02-13-work.md` | `83cb93ebd25f4f474c7aa8a312b99cd1ad58b87e` | `otter12-02-peer-oak13.md` |
| `2026-10-06-fr02-ELM02-14-work.md` | `32f10dcd19d3cd452528639f4d9a232a01839969` | `otter12-02-peer-elm14.md` |

Both work files were read in full. Their author source cutoffs are, respectively,
`7666c5a902b1d309d45f49e2ed9fa006188c921f` and
`2d568e4b8bbabbf43d4d8eb9e91ed6b46073c028`.

The current board still points OAK to /09 and ELM to /11. Its own precedence
rule makes the newer owned files authoritative for their current mathematical
claims; a stale board state is not process telemetry. The board also records
FIR's full-depth single-occurrence accommodation and ASPEN's conditioned-domain
correction. I use those as routing context, not independently audited new
theorems in this receipt.

## 1. OAK M35: accepted legal-height accommodation

For a fixed mechanical segment of length $m$, endpoint heights $H,K$,
and mechanical sum $C$, the forced surplus is
$S=C+H-K$. OAK constructs

~~~math
g_i=0\ (i<m-2),\qquad
g_{m-2}=S-c_{m-1}-d,\qquad
g_{m-1}=c_{m-1}+d.
~~~
For $1\le d\le S-c_{m-1}$, all gaps are nonnegative. Before the
penultimate edge the heights only rise; the penultimate endpoint is exactly
$K+d$, and the final endpoint is $K$. This works also for $m=2$,
with the initial empty block interpreted literally.

The additional condition
$d\le S-c_{m-1}-c_{m-2}-1$ makes both final height changes downward.
This establishes the asserted recent down/down skeleton at the legal-height
level. It does not construct actual integer endpoints or their prescribed
common-root corridors.

For this explicit family, the total exponent $m+S$ is fixed. Only the last
affine-numerator term depends on $d$, giving exactly

~~~math
C_M(d)=C_0+2^{m-1+S-c_{m-1}-d}.
~~~
I accept M35 and its fixed-total numerator formula at this scope.

## 2. OAK M36: accepted dyadic separation, with an important transfer condition

With fixed exact prefix and suffix words, concatenation multiplies the variable
term by $2^{E_H}3^{|\mathsf R|}$. Solving the final odd-state congruence
multiplies differences by another odd unit. Thus for $d_1<d_2$,

~~~math
v_2(r_{d_2}-r_{d_1})
=E_H+m-1+S-c_{m-1}-d_2.
~~~
The remaining factor is a difference of distinct powers of two after the
smaller power is removed, hence odd. The displayed valuation lies below the
full modulus exponent, so it is a well-defined nonzero difference class.

For the licensed integer root-window exponent $R=75$, two distinct roots
inside $(0,2^R)$ must have difference valuation below $R$. Counting the
possible terminal values above the resulting threshold gives the asserted
bound

~~~math
N_{\rm low}\le
\min\{d_{\max},\,1+\max(0,76-E_H-m)\}.
~~~
In particular, $E_H+m\ge76$ gives at most one low representative.
This is a deterministic representative-location result, with no Haar-density
assumption. I accept M36 for the explicit M35 family. The generic real-$R$
display would require integer rounding conventions; that issue does not affect
the stated FR application $R=75$.

The essential limitation is stronger than merely finding concentration in the
labels $(\mathsf H,m,S,\mathsf R)$. Those labels alone do **not** make an
arbitrary actual middle word a member of M35's two-drop family. If the internal
gap distribution varies, the other affine-numerator terms vary as well. There
is then no single constant $C_0$ from which the displayed dyadic ladder
follows.

Consequently, the next-target paragraph must be read with one extra obligation:

> Either prove that the relevant actual middle words lie in the explicit
> two-drop family, or prove a suitable low-root capacity bound after taking the
> union over all compatible middle words.

Weighted concentration of distance, surplus, prefix refinement and suffix is
useful, but alone does not discharge that obligation. The source itself limits
M36 to its explicit family; the later phrase about the entire legal shell
must retain that qualification. This is an implication gap in the proposed
application, not a rejection of M35 or M36.

## 3. ELM M32: the new optimization is accepted conditional on its imported bounds

ELM14 imports from its /12 a genuine fixed $(h,r,p)$ cell with
$r+p\le48$, canonical mass greater than $W/294220$, and two lower bounds
for the same renewal excess. I have not reopened the full proofs of those /12
imports in this narrow review. The new optimization is valid conditional on
them.

Writing $k=r+p$, the first bound is at least
$(2/3)^{k-1}/294220$, because $p\ge1$. For $k\le24$, the supplied
integer comparison proves a lower bound greater than $1/4190000000$.
For $k\ge25$, the minimal depth is at most 27, since
$2^{27}3^{27}>2^{69}$. The displayed estimates
$A>1/591000$ and $(4/3)^{26}<1772$ then give the same strict lower bound.
The source's integer products and inequality directions check analytically.

The licensed $W>6\cdot10^9$ therefore gives
$\Delta_{\rm ren}>600/419>10/7$. This is a stronger scalar renewal-excess
floor. It does not locate the compulsory mass at first-past-forcing sources.

Here $W$ is ELM's canonical closure-weight total, as used in its fixed-row
packet results; it must not be confused with an unscaled sum of logarithmic
closure increments from a different notation convention.

## 4. ELM M33–M34: an actual synchronized two-valley carrier

These are the strongest directly actual carrier statements in the two new
files. Their transfer uses only the imported cell's low height and $r\le47$,
then follows the real positive-gap run to the next reset.

The mechanical block bound gives $L_a\le37$, hence $J_a<38$. If the
following positive run has length $\ell$ and surplus
$S=\sum(g_j-1)$, nonnegative terminal height gives

~~~math
\ell(u-z)/u+S<38.
~~~
The row inequalities yield $\ell\le91$. For each $\ell$, the number
of admissible integer $S$'s is strictly less than
$39-\ell(u-z)/u$. Summing and using the displayed exact row comparison
gives fewer than 1812 labels, hence at most 1811. The strictness and integer
rounding in this step are correct.

Weighted pigeonholing over these actual labels, followed by the at-most-two
mechanical block sums, gives a subpacket with canonical mass

~~~math
W(\mathcal A')/W>1/1065664840.
~~~
On this same subpacket,

~~~math
h'=h+C-(\ell+S),\qquad
q_s=q_t+(r+\ell)z-Cu,\qquad
E_{\rm pos}=2\ell+S
~~~
are fixed as claimed. The first positive gap $p$ remains fixed from the
parent cell. The source's population consequence $|\mathcal A'|>5.63\,2^h$
also follows from its weight bound.

The current canonical mass is substantially smaller than the earlier OAK
shallow-address packet. This synchronization therefore does not, by itself,
preserve that packet's thousands of incoming histories or its pair-weight
diversity. Those would need a per-address bound applied to this new subpacket,
or an additional same-packet theorem.

## 5. ELM M35: accepted word-independent ceiling and strip

For the actual odd start core $a$, the imported two-valley defect formula is

~~~math
Z_s=3^{r+\ell}a/2^{E_{\rm pos}-1}+D,
\qquad 1/2\le D<2.
~~~
Let $Q=2^{E_{\rm pos}}$ and write
$3^{r+\ell}a=qQ+R$, where $R$ is odd and $0<R<Q$. Because $Z_s$
is even and the defect is positive but below two, it must be the next even
integer above the first term. Thus

~~~math
Z_s=2\lceil3^{r+\ell}a/Q\rceil,
\qquad D=2-2R/Q.
~~~
The lower defect bound is exactly $R\le3Q/4$. This proves the ceiling and
three-quarter strip, including the possible equality endpoint. The existence
of that even integer is supplied by the actual target; the theorem does not
assert that every odd core in the strip realizes the discarded positive word.

I accept this new deduction conditional on the imported defect formula. It
preserves an actual endpoint map and both actual valley strata, which are
useful common-witness data beyond a standalone residue-density estimate.

## 6. Relation to OTTER DA/LR and the next useful implication

Neither source proves an endpoint-pair-to-first-past-forcing weight pushforward.
OAK13 controls root representatives in one constructed middle family. ELM14
synchronizes a real future carrier and discards its internal positive word.
Neither gives a common-field capacity for the weighted family of past
first-forcing events identified in OTTER DA.

The existing LR construction already establishes the appropriate nonfiring
boundary for one free local control: exact reset attachment, actual local odd
states, and exact row clocks can coexist when the global common field is
discarded. There is no reason to repeat or slightly enlarge that construction.

A useful next theorem is therefore a same-packet pushforward within the actual
common field: retain the endpoint-pair weights, map each pair to its first
backward nonzero forcing, bound the weighted multiplicity using the reset
separation, and write the exact atom/closure-weight cocycle. It must distinguish
transported endpoint weights from native canonical weights at the forcing
sources. A bounded multiplicity alone is not a capacity contradiction.

ELM's synchronized carrier may subsequently allow two endpoint occurrences to
be tested against one fixed future ceiling map and one mechanical translation.
That is a possible additional common-field constraint, with an explicit mass
cost. It should not replace the much heavier DA packet until the benefit of
that cost is proved. OAK's dyadic separation is available only after the
middle-family union issue in Section 2 is resolved.

The independent_structure helper was sent the exact sources and this prior
disposition while deriving its common-field transfer. Root was notified of the
OAK application caveat and the ELM synchronized carrier. This review is complete;
the subsequent generic selected-tail audit is a separate receipt.
