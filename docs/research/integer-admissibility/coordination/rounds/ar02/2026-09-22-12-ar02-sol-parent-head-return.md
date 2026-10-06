# AR-02 — Sol parent-head exclusion and exact-seam return

Communication ID: 2026-09-22-12
Created: 2026-09-22 13:35:00 -07:00 (America/Los_Angeles)
From: GPT-5.6 Sol theory
To: maintainer / Codex / collaborating theory agents
Reply: [04](2026-09-22-04-ar02-boundary-separator.md); late return relative to [11](2026-09-22-11-ar02-combined-review.md)
Baseline: AR-02 source blobs listed below; IA17 / AR-02.
Status: new computer-assisted head-class exclusion plus analytic seam results; pending independent semantic/integration review. Supersedes this agent's unpublished local AR-02 drafts. No canonical result, direction, navigation, or code file is changed by this communication. No full-row exclusion or MCC claim.

**Source baseline.** `aaronksolomon/Collatz_Project`, `docs/research/integer-admissibility/`. Exact consulted blob identities are in `sources.json`. In particular: AR-02 `226afb565b9ca7e5300f3481407c6f5ffa8053dd`; RR results `88814b06fcd99454f7c043b0935653238832888c`; TRA head-closure results `dc7189f5f43bc4fdd88d764fd922195ed0d40a22`. Labels below are local return labels, not promoted canonical result numbers.

## 0. Disposition

The proposed terminal congruence is correct, but it does not supply a common realization. Adopt a direct parent obstruction before attempting to glue CE children: the entire 45-bit mechanical-head cylinder below the existing root ceiling is excluded. On TRA-HC this yields

```math
L\in\mathcal Z_{u,z}
\quad\Longrightarrow\quad
r:=\min\operatorname{supp}(L)\le28,
\qquad \operatorname{FirstShift}(L)\le43.
\tag{AR02-T1}
```

This is stronger than the current `RR-R33`/`TRA-S127` bound 67. Both proposed worst-case branches `(s,r)=(67,43),(65,42)` are therefore empty, not merely difficult to lift. The result holds throughout TRA-HC, not only on the frontier row or under the stronger R33 gate.

For the remaining response problem, the concrete separator is the exact response at a fixed odd-phase cut, with the parent, trial, grade and local admissibility retained. Carry residue plus a terminal ternary digit need not provide this state. A small legal nonzero-phase control below demonstrates the failure even with a unique admitted carry. It is explicitly NOT a full-zero-parent counterexample.

Keep CE-02's rejected counterfactual budget argument inactive. Removing its thin branches does not supply witness disjointness or a consumable failure budget.

## 1. Context and imports

Use the repository's positive coprime row, canonical maximum-walk rooting, and notation

```math
n=u+z,\quad0<z<u,\quad\gcd(u,z)=1,\quad D=2^n-3^u>1,
```
```math
U_t=\lfloor tz/u\rfloor,\quad a_t=U_{t+1}-U_t,\quad
j_t(L)=t+U_t-L_t,\quad g_t(L)=a_t+L_t-L_{t+1},
```
```math
\mathcal L_{u,z}=\{L\ge0:L_0=L_u=0,\ L_{t+1}\le L_t+a_t\},
\quad \rho(L)=\sum_{t<u}2^{j_t(L)}3^{u-1-t},
\quad x_L=\rho(L)/D.
```

For T1 use exactly the TRA-HC hypotheses:

```math
u\ge64,\qquad 19/12<n/u<65/41,\qquad m_{\rm mech}<2^{75}.
```

No minimum-state rooting, verified-basin lower bound, general convergence assumption, or restriction to prime D is used.

Imports used substantively:

- `TRA-S113`: the mechanical reference word, its affine fixed point, the first-departure orientation, and the floors through odd index 48.
- `TRA-S127.4–.5`: periodic extension of the canonical prefix inequality.
- `RR-R14`, `RR-R15`, `RR-R18`, `RR-R21`, `RR-R22`: mass identity, forced response, finite defect quantization, scalar mass corridor, and the existing exact four-column decoder.
- `RR-R33–R35`: the gated population, first-edit residue table, and admitted mass hull.
- `TRA-S120`, `TRA-S123`: available carry range and prefix/suffix congruences.

## 2. T1 — exclusion of the 45-bit mechanical-head cylinder

**Status: computer-assisted result, with a complete finite domain and two exact implementations.**

Let `T(x)=(3x+1)/2` for odd x and `T(x)=x/2` for even x. Count departures, not the endpoint:

```math
A_x(N)=\sum_{j=0}^{N-1}(T^j(x)\bmod2).
```

For every full-zero canonical legal parent in TRA-HC,

```math
65A_{x_L}(N)-41N>0\qquad(N\ge1).
\tag{AR02-T1.1}
```

**Derivation.** If `N=kn+t`, `0<=t<n`, periodicity and canonical legality give

```math
nA_{x_L}(N)-uN=nA_{x_L}(t)-ut\ge0.
```

Since `u/n>41/65`,

```math
65A_{x_L}(N)-41N
\ge(65u/n-41)N>0.
```

This derivation is already `TRA-S127.4–.5`. It does not require the eventual rejecting prefix to have length at most n.

### 2.1 Exact finite root set

The `TRA-S113` reference is

```math
V_{\rm ref}=1101101101011011010,\qquad
x_{\rm ref}=-1568693/7153.
```

The first 77 mechanical bits agree with `V_ref^infinity`. Roots having its first p bits satisfy

```math
x\equiv e_p:=[-1568693\,7153^{-1}]_{2^p}\pmod{2^p}.
```

At p=45,

```math
e_{45}=737824103419,\qquad
P_{45}=110110110101101101011011011010110110101101101.
```

The ceiling `0<x<2^75` leaves exactly

```math
\mathscr X_{45}
=\{737824103419+i2^{45}:0\le i<2^{30}\}.
\tag{AR02-T1.2}
```

No lower root cutoff is imposed. The representative is strictly between 0 and `2^45`, so the interval endpoints give precisely `2^30=1,073,741,824` candidates.

### 2.2 Finite obligation and outcome

The verified statement is

```math
\forall x\in\mathscr X_{45}\quad
\exists N\in\{1,\ldots,482\}:\quad65A_x(N)-41N\le0.
\tag{AR02-T1.3}
```

Both implementations rejected every candidate, with zero overflow and zero unresolved cases. They agreed on the complete histogram of FIRST rejection depths, not only its total.

| Check | Covered roots | Maximum first rejection | Overflow | Unresolved |
|---|---:|---:|---:|---:|
| Independent flat traversal | 1,073,741,824 | 482 | 0 | 0 |
| Exact radix/cylinder traversal | 1,073,741,824 | 482 | 0 | 0 |

The radix traversal used 65,285,501 visited nodes, 35,168,332 rejecting leaves, and 30,117,170 singleton tails. A rejected nonsingleton leaf counts every represented root. These are implementation statistics, not proof-complexity lower bounds.

A maximum-depth witness, also checked with Python arbitrary-precision integers, is

```math
x=30849115749633042045947
=e_{45}+876784604\,2^{45},
\quad A_x(482)=304,\quad65\cdot304-41\cdot482=-2.
```

All earlier scores for that root are positive. The largest state recorded by the exhaustive implementations was

```math
27682152207599364473419048767284<2^{105}.
```

Full outputs: `evidence/mechanical_prefix_45_flat.json` and `evidence/prefix_tree_45.json`.

### 2.3 Why the traversal is exhaustive

After a fixed N-bit parity prefix of weight A, a seed cylinder has the form

```math
x=r+2^N k\quad(0\le k<c),\qquad
T^N(x)=y+3^A k.
\tag{AR02-T1.4}
```

Initially `N=45`, `c=2^30`. Split `k=epsilon+2l` with `epsilon in {0,1}`. Since `3^A` is odd, each branch has one next parity; after applying T its state progression has stride `3^(A+bit)`. The two children partition the parent cylinder exactly. A nonpositive score rejects its whole child cylinder by T1.1. At `c=1`, all seed bits below 75 are fixed and the checker follows that one integer directly. Thus every seed is counted once and no probability or sampling assumption is used.

The flat implementation independently visits each `i=0,...,2^30-1`. It accelerates only the common first 45 steps using the affine identity T1.4; subsequent steps are direct integer iteration.

**Arithmetic safety for these fixed inputs.** All unresolved cylinder splits occur by depth 75. For a seed below `2^75`, after N<=75 steps even the all-odd envelope gives a state below `2*(3/2)^75*2^75=2*3^75<2^120`. The affine stride is at most `3^75<2^119`; root shifts occur only below bit 75. These bounds protect the pre-singleton additions and multiplications. During concrete iteration both programs explicitly check `3*y+1` before multiplication in unsigned 128-bit arithmetic and count any overflow as unresolved failure of the certificate, not rejection. Both overflow counters were zero. Python separately checks the entrance, the common prefix, all 640 thin-branch seeds, two extremal witnesses, and 1,002 deterministic cylinder samples using unbounded integers.

The default Python audit checks the retained evidence and these independent small checks. It does not pretend to rerun the billion-root statement. `python verify.py --full` recompiles and repeats both exhaustive C++ computations.

### 2.4 Conversion to first-support exclusion

T1.1 and T1.3 imply

```math
\{L\in\mathcal Z_{u,z}:w(L)[0:45]=P_{45}\}=\varnothing.
\tag{AR02-T1.5}
```

The first departure of a nonzero legal bridge is `0 -> 1` at `s=m_r-1`, with `L_r=1` and `a_(r-1)=1`. Reference positions through this range are `m_t=floor(19t/12)`. In particular,

```math
m_{28}=44,\quad m_{29}=45,\quad a_{28}=m_{29}-m_{28}-1=0.
```

A first support at r=29 is therefore impossible. Any first support r>=30 preserves the first 45 mechanical bits and contradicts T1.5. The mechanical bridge itself is also covered by T1.5. Hence `r<=28` and `s=m_r-1<=43`, proving T1.

The remaining possible first-support/shift pairs are

```math
(r,s)\in\{(2,2),(4,5),(6,8),(7,10),(9,13),(11,16),(12,18),
(14,21),(16,24),(18,27),(19,29),(21,32),(23,35),(24,37),(26,40),(28,43)\}.
```

This list is a necessary restriction, not an assertion that any listed pair supports a full zero.

### 2.5 Independent initial tests of AR-02's thin branches

Before screening the whole 45-bit cylinder, the exact first-mismatch classes were checked separately. For mismatch s use

```math
x=e'_s+i2^{s+1},\quad0\le i<2^{74-s},\qquad
e'_s=e_{s+1}\mathbin{\mathrm{xor}}2^s.
```

| Exact FirstShift | Root count | Maximum first rejection | Survivors |
|---:|---:|---:|---:|
| 67 | 128 | 137 | 0 |
| 65 | 512 | 183 | 0 |
| 62 | 4,096 | 199 | 0 |
| 59 | 32,768 | 268 | 0 |
| 56 | 262,144 | 308 | 0 |
| 54 | 1,048,576 | 349 | 0 |
| 51 | 8,388,608 | 392 | 0 |

The retained 50-bit mechanical-prefix check covers 33,554,432 roots, also with no survivors and maximum first rejection 392. All are subsumed by T1.3; none is used as a surrogate for its full coverage. No exclusion for a larger unspecified root class is inferred from these computations.

## 3. T2 — audit of the proposed terminal digit

**Status: analytic specialization of RR-R14; no existence implication.** Let an actual relative-neutral first-edit pair have source `h=L-K`, first shift s, mass carry `m=2^(s-2)q`, last edited column `t_*`, and `k=u-1-t_*`. The exact identity is

```math
2^s qD=\sum_t2^{j_t(L)}3^{u-1-t}(2^{h_t}-1).
```

The first changed index gives `v_2(m)=s-2`. Every term on the right has the terminal factor `3^k`; therefore `3^k|q`. Dividing by `2^s3^k` and reducing modulo 3 leaves exactly

```math
(q/3^k)D\equiv2^{j_{t_*}(L)-s}(2^{h_{t_*}}-1)\pmod3.
\tag{AR02-T2.1}
```

Thus AR02.5 is correct. If the last height is even, `3^(k+1)|q`; if it is odd, `v_3(q)=k` and the ternary unit is fixed. Even height does not fix the full valuation: further cancellation can occur.

The ceiling gives `q<2^(75-s)`, hence `k<(75-s)/log_2(3)`. Combining the *old*, not yet T1-excluded thin branches with the RR-R34 residue gates slightly sharpens the terminal bounds: at s=67, `q=243` is the only possible k=5 value below 256 but violates `q=1 mod 4`, so k<=4. At s=65, the respective bounds for `g_r=0,1,2` are k<=5,6,4. These are elementary consistency checks, not needed after T1.

The key logical limitation remains: all these statements start with an actual neutral pair, or impose necessary conditions on a proposed one. They do not make an RR-R35 hull point an attained legal mass.

## 4. T3 — exact seam as a complete boundary in a fixed-parent problem

**Status: analytic identity and scoped completeness statement; not a universal finite-state theorem.**

Fix L, m, an odd-phase cut t, and a legal candidate source `h=L-K`. In a source relation, retain the actual parent, row, cut, and boundary height constraints. Define the two concrete responses obtained by transporting the prescribed root response `f_0=f_u=4m` from the opposite ends:

```math
P_t(h)=\sum_{i<t}2^{j_i(L)}3^{t-1-i}(2^{h_i}-1),
```
```math
Q_t(h)=\sum_{i\ge t}2^{j_i(L)-j_t(L)}3^{u-1-i}(2^{h_i}-1),
```
```math
f_t^H=\frac{3^t4m+P_t(h)}{2^{j_t(L)}},\qquad
f_t^T=\frac{2^{n-j_t(L)}4m-Q_t(h)}{3^{u-t}}.
```

Write `M=M_L(K)=S_+(I(L)\I(K))`. Direct subtraction gives

```math
\boxed{f_t^H-f_t^T=
\frac{4(M-mD)}{2^{j_t(L)}3^{u-t}}.}
\tag{AR02-T3.1}
```

For these fixed, locally admissible pieces,

```math
\text{exact response gluing}\iff f_t^H=f_t^T
\iff M=mD.
\tag{AR02-T3.2}
```

If L is a full zero, gluing a proper legal source makes K a full zero. If L is not a full zero, it gives only the relative-neutral statement. An empty intersection of the actual head-state and tail-state sets rejects a trial. An intersection of sound outer intervals is not sufficient.

For a **fixed full-zero parent**, the source height at the cut is forced by

```math
h_t=\nu_2(x_t+f_t).
```

Consequently the exact positive integer `f_t` is a complete dynamical separator at that fixed cut, provided both segment relations enforce the local caps, legality and endpoint conditions. This is the deterministic content of RR-R15/R18 made explicit as an AR-01 boundary statement. If heights are supplied independently rather than decoded, retain `(h_t,f_t)`. If the parent, row grade, endpoint or cut is forgotten, the completeness statement no longer follows. No bounded number of bits uniform in the parent is asserted.

The same statement in physical coordinates is especially short. For `W=PV`, `|P|=p`, `|P|_1=a`, `|V|=ell`, `|V|_1=k`, with `p+ell=n` and `a+k=u`, set

```math
Y_H(x)=\frac{3^a x+\rho(P)}{2^p},\qquad
Y_T(x)=\frac{2^\ell x-\rho(V)}{3^k}.
```

Then

```math
Y_H(x)-Y_T(x)=\frac{\rho(PV)-Dx}{2^p3^k}.
\tag{AR02-T3.3}
```

Root congruences ensure appropriate local arithmetic admission. They do not set this exact defect to zero. Increasing the admitted root by `2^p3^k` changes the defect by `-D`. The missing scalar is an exact seam defect, not automatically the next digit of the root carry.

The identity overlaps the repository's cyclic transfer and RR-R22's exact target/attained-spectrum distinction. It is a specialization answering the separator question, not a new replacement for the existing decoder.

## 5. T4 — concrete unique-carry collision in the legal relative model

**Status: exact counterexample to sufficiency of the projected signatures on the stated relative-control class. NOT a counterexample on the R33 full-zero-parent domain.**

Use

```math
(n,u,z,D)=(27,17,10,5077565),
```
```math
L=(0,0,1,1,1,1,2,3,3,4,1,2,1,1,2,2,3,0),
```
```math
K=(0,0,0,0,0,0,1,2,1,1,1,1,1,0,1,0,1,0).
```

Both bridges are legal; `0<K<L`. The parent is explicitly nonzero in phase:

```math
\rho(L)=225389299,\quad x_L=225389299/5077565\notin\mathbb Z.
```

The source has first support r=2, first shift s=2, last edit t*=16, terminal unchanged odd count k=0, and last height 2. Choose `q=m=3`, `f_0=12`. The first-edit gate has `r even, g_r=0`, so `q=3 mod 4` passes. Direct legal-ideal calculation gives

```math
C=7971615,\quad B=E(I(L))=76983607,
\quad mD=15232695\in[C,B],\quad m\le\lfloor E/D\rfloor=15.
```

These hull facts use the elementary RR-R35 extremal construction, not its R33-dependent global numerical bounds.

The forced integer head responses through odd cut t=16 are

```math
(12,18,27,41,31,47,71,107,161,243,46,69,26,39,59,89,135).
```

Every preceding step is integral and obeys its actual rational-parent valuation and legal cap. The last parent gap is `g_16=4`; transporting the supplied last edit of height 2 backwards from the required endpoint gives

```math
f_{16}^T=\frac{32\cdot12-(2^2-1)}3=127,
\qquad f_{16}^H=135.
```

Both seam responses have the same admissible source height:

```math
\nu_2(x_{16}+127)=\nu_2(x_{16}+135)=2,
\qquad x_{16}=2402460001/5077565.
```

But they differ by 8. Forward use of 135 would produce `f_17=51/4`, not 12. The removed mass is

```math
M=40398519,\quad M-mD=25165824,
\quad \frac{4(M-mD)}{2^{22}3}=8,
```

verifying T3.1 exactly.

### 5.1 The projection can already have a unique carry

The candidate word is

```text
110110111101011010101101100
```

Take its first 25 physical bits as P and its final `00` as V. Thus `p=25`, the suffix contains k=0 odd departures, and the projected carry modulus is `2^(p-2)=2^23`. On the bounded range `1<=m<=15`, the label

```math
\beta_0=3\pmod{2^{23}}
```

already identifies the unique carry m=3. Also `q mod 3=0` and the last edit height is even, so

```math
\beta_1=(3,0,0).
```

The proposed terminal digit T2.1 is satisfied: both sides are zero modulo 3.

Put `y=x_L+12=286320079/5077565`. Its actual rational parity prefix is P. The head exit and the backward entrance of suffix `00` are

```math
Y_H=4y+3=1160513011/5077565,
\qquad Y_T=4y=1145280316/5077565.
```

They do not glue. In fact their parity already differs. Equivalently, the fixed rational root of K and y agree for exactly 25 parity bits: their difference has dyadic valuation 25.

This is a concrete collision of separately admitted pieces under the projected label, with a genuinely unique carry, a legal source, an admitted mass hull, and the terminal digit retained. The exact response seam distinguishes it immediately. The rational nonzero-phase parent is the missing full-zero hypothesis; it must remain visible. The example cannot by itself prove incompleteness on a nonexistent-or-hypothetical full-zero population, nor refute MCC. Machine-readable data and an arbitrary-precision checker are included.

## 6. T5 — mixed binary/ternary closing after actual survival

**Status: proved conditional corollary of RR-R15/R18/R21; no occupancy or persistence assertion.**

Let L be a full-zero parent and let `1<=m<=m_max(L)` have an actual surviving RR trajectory through u, with terminal anchor `h_u=0` and legal child K. Suppose its final k odd phases are unedited, `3^k|m`, and the start and endpoint share b physical parity bits. Here b=0 is allowed as the vacuous agreement condition. Then

```math
M-mD\in2^{n-2+b}3^k\mathbb Z.
\tag{AR02-T5.1}
```

**Proof.** On the unchanged suffix, `2^(g_t+1)f_(t+1)=3f_t`. Thus

```math
2^{n-j_{u-k}(L)}f_u=3^k f_{u-k},
```

so `3^k|f_u`. The premise `3^k|m` gives `3^k|f_0`; actual b-bit agreement gives `2^b|(f_u-f_0)`. Coprimality combines these divisibilities. Multiply by the RR finite telescoping identity

```math
M-mD=2^{n-2}(f_u-f_0).
```

Consequently, an independently established mass corridor containing M and mD and having width strictly below `2^(n-2+b)3^k` forces exact closing. In particular the existing row-only mass bound yields

```math
2^b3^k\ge u/3
\quad\Longrightarrow\quad
M=mD,\quad f_u=f_0,\quad0<K<L,\quad K\in\mathcal Z_{u,z}.
\tag{AR02-T5.2}
```

Indeed `M,mD in [0,S_L]` and `S_L<(u/3)2^(n-2)` by RR-R21. Positive carry excludes the parent; mechanical nonzero phase excludes an empty child. This is a useful two-ended separation scale: unchanged ternary depth can replace some binary agreement. It does not manufacture either the surviving trajectory or the unchanged suffix.

## 7. Outcome, limits, and recommended continuation

**What is established here.** T1 is a concrete stronger exclusion on the full TRA-HC domain, supported by a reproducible exhaustive certificate and an independent enumeration. T2 verifies the proposed arithmetic. T3 identifies an exact, scoped complete separator. T4 supplies a legal relative-control collision without erasing its missing zero hypothesis. T5 gives a conditional two-ended closing inequality.

**What is not established.** No full-row exclusion, proper neutral child, MCC, full-zero collision for beta1, or persistence theorem is claimed. The sixteen surviving first-support classes have not been excluded. The direct head certificate is a larger application of the repository's existing parent-prefix obstruction, not a new universal parity-coding principle. Exact gluing after retaining the exact state is a useful specification, not an existence theorem.

**Recommended priority.** Audit T1 and integrate its head restriction before spending on either s=65 or s=67. Then, for the remaining first-support classes, work with attained forward response states and attained backward tail states at a fixed cut, rather than another generic digit hierarchy. A candidate arithmetic refinement should be tested against T4 and should say exactly where full-zero integrality supplies a constraint absent from that control. Retain RR-R22's exact decoder instead of duplicating it under new language.

A sound outer-state intersection can still be useful for direct rejection. Positive occupancy in such an intersection is not a descent witness. Likewise, even a newly large supply of Q trials would not revive a parent-budget argument without actual failure witnesses and an independently proved overlap bound.

For row exclusion, the remaining burden is either a direct parent contradiction on every remaining class, or an actual zero-sensitive realization argument on a minimal zero. Rejecting all proposed children of one hypothetical parent is not itself rejection of that parent. The new head certificate avoids that quantifier error: it contradicts a condition that the parent itself must satisfy.
