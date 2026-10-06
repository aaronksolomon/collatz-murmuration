# Whole-record root-prefix rejection, without a global height cap

Owner: `cr04/TIGR2/01`. Created 2026-09-25, America/Los_Angeles. Status: author analytic proofs plus completed exact finite certificates; independent review pending. This file extends, not retroactively changes, [TP1–TP2](root-prefix.md). The comparator remains the unchanged CR03-R1. No canonical promotion or all-cycle exclusion is asserted.

## Main delta

TP1 rejected an SG4 source face. The full-corridor relaxation below allows EVERY legal fall position. Its empty root-prefix test therefore rejects WHOLE records, not only that face. Removing the terminal/G25 restrictions still gives an empty bounded-root prefix with arbitrary profile height elsewhere. Only five corridors and the first43 mechanical steps are used.

## 1. Fixed prefix and a frozen comparison receipt

Call `TP-PREFIX/R0` the following local OUTER test of unchanged R1. This is not a strengthened R1 model.

1. **Domain:** the core row, $u\ge45$, with $\log_2 3<n/u<65/41$. The complete rise set on edges $0,\ldots,42$ is exactly $T=(1,10,17,25,34,41)$. At each $t\in T$, the record has $h_t=0,h_{t+1}=1$; also $h_0=h_1=0$. Thus no extra rise at42 is allowed. Global height, histogram, later rises and terminal gap are unrestricted in TP4.
2. **Observation policy:** the original all-rise policy and original anchors are unchanged. The test reads original rise starts/endpoints and the permitted ONE-generation successors of rise endpoints. No new position becomes a propagation base.
3. **Root/window:** retain $x\in J_\theta$ for R1. For rejection, enlarge it to all positive integer roots in the displayed bounded interval that pass only the retained head/unit predicates. This does not redefine $J_\theta$ or independently select anchor residues.
4. **Witness/inclusion:** every R1 common source supplies one sequence of its actual anchored responses and the local marginals of its ONE legal distribution. The outer test forgets inter-corridor coupling but retains the same adjacent responses and the simultaneous first/last-height support on each corridor. Hence R1 admission implies acceptance by this test. The converse is not claimed.
5. **Inherited gates:** exact mechanical transfer, fixed anchor heights, complete local rise legality, positive odd/unit head, rise-start modulo4, original rise-end successor heights and original next-rise predecessor modulo9 are imposed. Exact histogram and all remaining scalar, injection and global source gates are omitted only for outer rejection. TP3 additionally uses the necessary H=1/G25 root classes; TP4 omits G25 entirely. No hidden integer trajectory is imposed.
6. **Objective/charging:** Boolean rejection of the single anchored state chain. No repayment budgets or summed overlapping charges occur.
7. **Relaxation/coverage:** all legal plateau lengths are included, even when some cannot extend to the prescribed global histogram. Absence rejects all sources in the record; presence would NOT certify a common source. Root ceilings are finite; other prefixes and roots beyond the ceiling remain open. SG3/SG4 supplies a genuine nonempty screened geometric control at the example row.
8. **Sources:** RABT1 R1 Entry1 at frozen commit `fa776ccc58a6f3573c13864e751eac0240106458`; original [R0-PRE/SUC](../../../cr03/2026-09-24-cr03-RABT1-01-work.md#r03--exact-legal-source-hull-and-common-relation); [SG2–SG4](../../../cr03/2026-09-24-cr03-RABT1-03-files/results/screened-response.md), blob `edea58e6a5119b0b3f2d6c52f88e14bf637c9155`; BL proof blob `4bf33742bb6a0d616b3b3147924a8f6b2feb2d6a`. Code/evidence below pins the finite test. Changing the declared local test requires a new receipt, not reinterpretation of R0.

## 2. Exact full-corridor arithmetic

Take consecutive rise starts $p<q$ from T, write $r=x_p$, and set $d=q-p$, $M=m_q-m_p$. The preceding rise fixes height1 at $p+1$; the next rise starts at height0. Complete-rise legality means EVERY deterministic supporting profile has exactly one plateau length

```math
K\in\{1,\ldots,d-1\},\qquad
L_i=\begin{cases}1,&p+1\le i\le p+K,\\0,&\text{otherwise in }[p,q].\end{cases}
```

This covers the entire legal corridor, not only SG4. Define

```math
P=2\,3^d,\qquad Q=2^{M+1},\qquad
C_K=\sum_{i=p}^{q-1}2^{m_i-m_p}3^{q-1-i}\,2^{1-L_i(K)}.
\tag{TC1}
```

Unrolling the common Green recurrence gives $x_q=(Pr+C_K)/Q$ for a deterministic local source, and the corresponding convex average for any mixture. The numbers $C_K$ strictly decrease with K because increasing K changes exactly one positive source coordinate from1 to1/2.

### Original successor supplies the first-height restriction

At the recorded rise p, $a_p=1$, so its original endpoint state is $(3r+1)/2$, which is odd exactly when $r=3\pmod4$. The original successor rule applied to anchor $p+1$ gives the next height

```math
f_p(r)=3+a_{p+1}-\nu_2(9r+5).
\tag{TC2}
```

It must be0 or1. If it is0 then $K=1$; if it is1 then $2\le K\le d-1$. These restrictions apply profile-by-profile under R1. This is the first hidden height after the ORIGINAL rise-end anchor, not an extra propagation generation.

### Original predecessor conditions the same local interval

Any next rise state $s=x_q$ must be positive and $3\pmod4$. Its allowed last heights are

```math
F_q(s)=\{h\in\{0,1\}:[2^{1+a_{q-1}+h}s]_9\in\{4,7\}\}.
\tag{TC3}
```

There is at most one such h: doubling a residue4 or7 modulo9 gives8 or5, neither allowed. If the set is empty reject. For h=1 require $K=d-1$; for h=0 require $K\le d-2$. Intersect this with TC2 BEFORE taking the final local convex interval. Finally require $f_q(s)\in\{0,1\}$ by the original anchor $q+1$'s successor rule. The no-rise-at42 condition makes this necessary even at the last q=41.

**TC lemma (author analytic proof):** a genuine R1 response chain necessarily passes these simultaneous local tests. Once r is supplied, each of the five corridors has at most one possible s. Proof: TC1 follows by linearity of the common Green recurrence; TC2/TC3 are the literal original neighbor clauses on the same support. For f=0 the interval is a singleton. For f=1, the exact table below has $C_2-C_{d-1}<2Q$. Thus even before the predecessor restriction, at most one odd integer, hence at most one integer $3\pmod4$, can lie in the interval. Later restriction cannot restore a rejected candidate. QED.

The implementation takes the least integer $3\pmod4$ above the lower rational endpoint, checks the upper endpoint, applies TC3 to the SAME K range, and rechecks that range. It is not a choice of unrelated first/last marginal witnesses.

### Complete coefficient table

The corridor types are A,B,C,A,B in order.

| Type / interval | P | Q | $C_K$, in increasing K order | $a_{p+1},a_{q+1},a_{q-1}$ |
|---|---:|---:|---|---|
| A: 1–10, 25–34 | 39366 | 32768 | 120382,114550,106774,101590,94678,85462,79318,71126 | 0,1,0 |
| B: 10–17, 34–41 | 4374 | 4096 | 12638,11342,10478,9326,8558,7534 | 1,1,0 |
| C: 17–25 | 13122 | 16384 | 46106,42218,39626,36170,33866,30794,26698 | 1,0,0 |

All entries come from TC1, not numerical optimization. The full mechanical prefix is in each output file. Intersecting $m_i\le i\alpha<m_i+1$ for $i\le43$ gives exactly $19/12\le\alpha<65/41$. Since $2^{19}<3^{12}$, the core lower bound already implies $\alpha>19/12$.

## 3. TP3 — whole H=1 records, not the SG4 face

**Candidate finite-certificate theorem:** for a TP-PREFIX record with $g=H=1$, unchanged R1 admission is empty at every root $0<x\le2^{33}$.

Proof reduction: G25 rules out root classes whose terminal height floor exceeds1, leaving $x\bmod108\in\{55,91,103\}$. The head flat edge and first rise imply $x\equiv7\pmod8$. Thus the enlarged candidate set has residues55,103,199 modulo216. Start $r_0=(3x+1)/2$ and apply the five TC tests.

The first-corridor predicate has period28311552 in x; translation adds51018336 to its endpoint and preserves the modulo32/9 conditions. An exhaustive first-period check has393216 inputs and4428 surviving residue/endpoint pairs. Lifting all these pairs through $2^{33}$ produces

```math
1343490\longrightarrow14386\longrightarrow277\longrightarrow7\longrightarrow0.
\tag{TP3-cert}
```

This finite assertion is supplied by the delivered exact checker/output. Every admitted tuple would give one of these chains, so emptiness proves the claim, conditional on the finite certificate's correctness. No histogram, global mixing or BL envelope was used to create the rejection. Independent review is pending.

## 4. TP4 — every terminal stratum, arbitrary height elsewhere

**Principal candidate finite-certificate theorem:** for EVERY TP-PREFIX record, with arbitrary terminal gap and no global height cap, unchanged R1 admission is empty at every root

```math
0<x\le X_C:=2^{30}=1073741824.
\tag{TP4}
```

Only the head/rise pins and root unit are used: $x=7\pmod8$ and $3\nmid x$, equivalently residues7,23 modulo24. No G25 or other terminal test is needed.

For this enlarged root set use first period $P_0=3145728=3\,2^{20}$. Its output translation is $5668704=32\,3^{11}$, preserving the output's residue tests and small exact valuations. Input translation is $3P_0/2$, divisible by a sufficiently large power of2 to preserve every accepted first-height value. Rejection from a larger valuation stays rejection. Consequently the entire first-stage predicate is periodic on the head progression, while the endpoint is affine with the given increment.

The exact first-period sieve has262144 inputs and2952 passing pairs. The delivered checker lifts ALL of them through $X_C$ and obtains

```math
1007616\longrightarrow10848\longrightarrow214\longrightarrow5\longrightarrow0.
\tag{TP4-cert}
```

As above, this is exhaustive finite evidence with an analytic soundness reduction, not statistical evidence or independent-residue reasoning. A separate direct Fraction recurrence implementation agrees on709 bounded cases; this remains same-author verification. The code constructs32 templates but the first empty stage is5: no later mechanical coefficient or rise assumption is used in the returned certificate. Therefore the theorem needs only the displayed prefix.

## 5. TP5 — convert the bounded root obstruction into full record rejection

**Analytic conditional corollary:** for any record in a TP3/TP4 class, let X be its certified root ceiling. If $\lfloor m_{\rm mech}\rfloor\le X$, every candidate root of the unchanged R1 record is rejected. In particular, no genuine core zero selects that record, by R1-C6.

Proof: every source has $0<y_i\le1$, and the Green root functional is positive, so $x\le m_{\rm mech}$. Every integer candidate is therefore in the rejected range. This is a whole-record result because TP3/TP4 includes EVERY legal source in the prefix corridors, not a chosen exposed face.

A useful uniform row condition avoids computing the complete numerator. With $\delta=D/3^u>0$,

```math
m_{\rm mech}=\frac1{3\delta}\sum_{t=0}^{u-1}
2^{t(n/u-\log_2 3)-\{tn/u\}}
<\frac{u(1+\delta)}{3\delta}.
\tag{TP5-bound}
```

Indeed $t<u$ and $n/u-\log_2 3>0$ make each exponential strictly less than $2^{n-u\log_2 3}=1+\delta$. Hence the explicit sufficient all-root rejection condition is

```math
u<3X,\qquad \delta\ge\frac{u}{3X-u}.
\tag{TP5-row}
```

Conversely, a surviving R1 admission in this prefix class with $u<3X$ forces $\delta<u/(3X-u)$. This is a parameterized row/record restriction, not an asymptotic claim that all critical rows or all prefixes are rejected. The positive Green bound is elementary/imported; its pairing with the new finite prefix cover is the coverage delta.

### Concrete nonempty geometric benchmark decided

At $(n,u)=(24727,15601)$, the delivered exact row calculation verifies core coprimality, $D>1$, SG3's $D/3^u\le1/u$, and

```math
\lfloor m_{\rm mech}\rfloor=206178386<X_C,
\qquad R=1949,\qquad m=1947.
```

The SG3 record has the required prefix. Thus its ENTIRE R1 admission is empty, for all candidate roots and all legal sources. This strictly improves the earlier TP2 face-only decision. SG3/SG4's nonempty globally screened source geometry is retained; geometric nonemptiness never supplied integer admission. The numerical output's row-coverage flag is deliberately gated by SG3 hypotheses and should not be read as deciding every possible record at any other listed row.

## 6. Reproducibility, prior and handoff

Executed code and losslessly compacted JSON outputs:

- [Phase A code](../code/root_prefix_audit.py), [output](../data/root-prefix-audit.json): TP1–TP2.
- [Phase B code](../code/whole_corridor_audit.py), [output](../data/whole-corridor-audit.json): TP3.
- [Phase C code](../code/terminal_free_audit.py), [output](../data/terminal-free-audit.json): TP4. Requires the preceding two modules in the same directory.
- [Preregistration and run record](../run.md): commands, fixed bounds and execution receipts. Replay with normal Python, not `python -O`, so assertions remain enabled.

No dependency installation is required. The evidence records code hashes, mechanical prefix, all five coefficient tables, complete stage counts and root ceilings. B/C first-period residue sets are deterministically reconstructed by code and additionally hashed in the outputs. Runtime/timestamps will differ on replay; mathematical fields and hashes should not.

| Claim | Strongest prior | Relationship / delta |
|---|---|---|
| TC | R0-PRE/SUC; SG2 | specialized exact arithmetic decoder; not a new Collatz edge law |
| TP3 | TP1, SG2, BL-C | stronger domain: root-uniform rejection of the complete H=1 record |
| TP4 | TP3 | broader domain: all terminal gaps, no global H cap; smaller certified root range |
| TP5 | positive Green root bound; R1-C6 | whole-root coverage and explicit necessary critical-row proximity in the covered prefix class |

**RAVN2/HAWK2/independent reviewer:** audit the original-anchor provenance, simultaneous K restrictions, prefix-only transfer, first-period affine lift and code counts. **RABT2 offer accepted as boundary control:** C1's $c=4,\sigma=3/2$ case really contradicts the right port's unit status. TP3/TP4 do not depend on that determinization lemma; they retain mixed longer corridors. The original-anchor gaps here exceed C1's short-corridor class, so these are complementary mechanisms, not a second proof of the same collapse.

Remaining debt: independent semantic review and replay; other root prefixes, displaced/higher-base versions of this prefix, roots above the ceiling and more critically close rows; no whole-row, all-cycle or noncoprime transfer. A next theoretical target is a structural covering law for a FAMILY of such prefix decoders, not a larger blind root census or reconstruction of the already solved supplied-tuple hull.
