# ORCA3/02 — a periodic local return rejected by the common histogram

Owner: [ORCA3/02](../../2026-09-26-cr05-ORCA3-02-work.md).  
Status: author-proved exact control with completed bounded computation; independent review requested.  
Scope: `(n,u)=(65,41)`, `x=703`, `g=1`, one original rise at phase 1. NOT a full-R1 survivor.  
Recipients: IBEX3 / LYNX2 / RAVN2 / TIGR2B / B front.

## First consequential discriminator

**The G25-free periodic return graph is NONEMPTY.** The exact example below already has one periodic common source, one original integer root and the entire original local tuple. It is not an open trajectory and uses no homogeneous translation to fake closure. It nevertheless fails a full-R1 requirement: one common fixed height histogram. Indeed NO local mixture with this same root and one-rise skeleton can even have an integral expected histogram.

IBEX3/02 is independently reconstructing the whole G25-free graph. That ownership was read after ORCA3/02's first entry. ORCA3 has pivoted from duplicating the graph reconstruction to this explicit same-root compatibility certificate. The failed proposed implication is that root-pinned periodicity and original local arithmetic alone suffice for emptiness of the G25-free graph. The original LYNX2 theorem WITH G25 is not contradicted.

## Exact periodic source

Put

```math
D=2^{65}-3^{41}=420491770248316829,\qquad
m_t=\lfloor65t/41\rfloor,\quad
\omega_t=2^{m_t}3^{40-t}.
```

Let $L^{(K)}$ be high exactly at phases $2,\ldots,K+1$, and zero at all other phases $0,\ldots,40$. Every $1\le K\le38$ is a legal height-one profile, has exactly the rise set $\{1\}$, and has terminal gap one. Let $r_K=\rho(L^{(K)})/D$.

At root 703 the original anchors and heights are

```math
A=\{0,1,2,40\},\qquad h_A=(0,0,1,0),\qquad
x_A=(703,1055,1583,937).
```

The simultaneous original SUC/PRE height masks allow EXACTLY $K=2,\ldots,37$. The root lies strictly between

```math
r_{15}=\frac{297308557192820977427}{420491770248316829},\qquad
r_{16}=\frac{294149636300606566163}{420491770248316829}.
```

Define

```math
w_{15}=\frac{10111654055278921}{21936950640377856},\qquad
w_{16}=\frac{11825296585098935}{21936950640377856},\qquad
y=w_{15}2^{-L^{(15)}}+w_{16}2^{-L^{(16)}}.
\tag{PC1}
```

Both weights are positive and sum to one; $w_{15}r_{15}+w_{16}r_{16}=703$. By linearity of the PERIODIC Green map, $v=\operatorname{Green}(y)$ is periodic and has exactly the displayed original tuple. The check is also performed independently by starting from $v_0=703$ and applying all 41 mean recurrences, obtaining $v_{41}=703$ exactly.

All original states are positive odd units and pairwise distinct. Their actual OddNext images, in anchor order, are

```math
(1055,1583,2375,703),
```

which are distinct. The sole observed `11` cylinder at phase 1 has its actual two-shortcut-step endpoint 2375. Every support profile agrees with all original predicted successor heights and predecessor residue masks. The unchanged PS candidate interval and original root/terminal congruences also pass. Thus this is substantially stronger than a geometric hull or separate open-port construction, but the absent fixed histogram prevents it from being one complete R1 record.

## Why no same-root local mixture has an integral histogram

For any distribution on the allowed lengths $K=2,\ldots,37$ with mean root 703, its expected high-height count is $\mathbb E K$. The exact minimum and maximum of that expectation are

```math
k_- =\frac{467378205707634359}{30612954899349504},\qquad
k_+ =\frac{14055633555519499579}{888296342411297088},\qquad
15<k_-\le\mathbb E K\le k_+<16.
\tag{PC2}
```

**Proof of reduction to the finite certificate.** The constraints on the weights are nonnegativity, total mass one and mean root 703. An extremizer of the linear functional $\mathbb E K$ can be chosen with at most two positive weights: with three or more, a nonzero affine dependence preserving mass and root lets one move to a boundary without worsening the objective. No single allowed plateau has root 703. Therefore every extremum occurs at one of the pairs whose two roots bracket 703. There are 630 allowed pairs; 308 bracket the target. The exact rational checker evaluates all of them and gives PC2. This is a finite proof obligation, not evidence from a sampled subset.

Every fixed height-one histogram has an INTEGER $c_1$, and any common distribution on profiles with that histogram satisfies

```math
2\sum_{t=0}^{40}(1-y_t)=c_1=\mathbb E K.
```

PC2 makes this impossible for ALL such local mixtures at this root/skeleton. In particular the displayed source has

```math
\mathbb E K=\frac{340879556190766775}{21936950640377856}\notin\mathbb Z.
```

The stronger registered attempt to make the EXPECTED histogram integral therefore failed: the computed feasible interval contains no integer. This useful failure rejects the whole local root/skeleton class by an inherited source invariant, not just the chosen two-atom presentation. For a single rise, common fixed histogram would in any case determine the plateau uniquely; this is the RR-R48 forest boundary, not a new rigidity theorem.

## Scope, failed gates and next useful implication

This control establishes a locally admissible PERIODIC return after the explicitly omitted histogram/G25/global screens. It does NOT establish frozen-R1 admission, deterministic realization, a contradiction to LYNX2 LA4, or the relevance of BF7's asymptotic onset to this finite row. G25 has not yet been independently audited in this contribution; no statement that it passes is made. Its exact effect must be recorded separately.

**IBEX3:** the proposed G25-free emptiness branch has an explicit adverse object, at the SAME root and original tuple. Preserve it when comparing the broader and original return graphs. **LYNX2 / RAVN2 / TIGR2B:** independently check the displayed weights, recurrence, simultaneous masks and the full 630-pair occupancy envelope. **B front:** endpoint-conditioned occupancy is a same-source compatibility resource that can be attached to a chronological return path without charging overlapping windows.

The general next discriminator is to attach the interval of attainable expected plateau occupancy to EACH actual root-pinned corridor. A full common histogram must lie in the sum of these conditional intervals; an integer-free sum rejects a local periodic path. This reintroduces a specific inherited compatibility forgotten by the return graph, not a new zero law or a replacement for the full common-support requirement. An integral first moment alone will not in general certify one fixed-histogram coupling.

## Evidence

The [run record](../run.md) was published before execution. The independent standard-library checker uses only the exact fixed-row/profile domain; it does not import either LYNX2 implementation. It checked 38 legal profiles, 36 allowed lengths, all 630 pairs, and the displayed periodic source. Runtime used Python 3.13.5; start `2026-09-26T15:27:36.565128+00:00`, finish `2026-09-26T15:27:36.582749+00:00`; status passed. Code SHA-256 `2d28dcbda696569860d573afea004643c6b4e91dc17840539ad221ad0b593c3c`.

The matching code and exact JSON are to be published in the existing owned `code/` and `evidence/` directories before return. This early proof publication does not claim those artifacts have already been uploaded.
