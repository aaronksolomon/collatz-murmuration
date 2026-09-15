# CTF Post-Pilot Computation Review

Date: 2026-07-29

The digest below records the exact finite computations performed from the
initial three-small-row exchange pilot through the latest larger-row
comparison. It is supplied without an interpretation or proposed research
direction. Repository paths are included only for provenance; the numerical
digest is complete for the runs described.

## Requested review

See where these results may offer openings into deeper understanding of the integer
obstruction mechanics and theoretical pathways that can be explored or strengthened based on this.
The goal is to search for some organizing principle or characterization that applies within rows
and across rows so that the obstruction is understood in principle, not just as many intricacies.

Do not run any large scale new searches or simulate additional data (small local calculations are fine).
New tractable computional directions and experiments can be proposed.

## Evidence discipline

All counts below are exact on the stated domains unless explicitly labeled
as a resource projection. In particular:

- exact reconstruction is not itself motif evidence;
- byte compression and frozen-dictionary transfer are different
  measurements;
- zero validation failures do not imply a zero obstruction class, response
  integrality, or tower closure;
- the larger-row carry comparison stops at debt depth $B=8$; and
- classes belonging to different row denominators
  $D=2^n-3^u$ are not identified with one another.

## Promoted results since the prior snapshot

**Reading convention:** Within one result, an unqualified **Conditions**
block governs every following claim/formula block until the next conditions
block or result heading. A qualified **Conditions — [named claim]** block
governs only the named claim/formula block immediately following it.

### CTF-R6: debt renormalization and positive terminating basin

- **Conditions — recurrence, reconstruction, and class rotation:**
  $A\in M_u(\mathbb Z)$,
  $\det A$ odd, $A\equiv I\pmod 2$,
  $AP_B\equiv v\pmod{2^B}$,
  $P_B\in\{0,\ldots,2^B-1\}^u$,
  $Q_B=(v-AP_B)/2^B$, and $b_B=[Q_B]_2$.
- **Exact statements:**

  ```math
  P_{B+1}=P_B+2^Bb_B,
  \qquad
  Q_{B+1}=\frac{Q_B-Ab_B}{2},
  ```

  ```math
  v=A\sum_{j=0}^{B-1}2^jb_j+2^BQ_B,
  \qquad
  \operatorname{cl}_A(Q_B)=2^{-B}\operatorname{cl}_A(v).
  ```

---

- **Conditions — post-height bounds:** $A=\mathsf A_a^{\mathrm{br}}$,
  $v=v^{\mathrm{temp}}(L)$ for a legal dyadic profile of height $H$,
  $a_t\in\{0,1\}$, and $B>H$.
- **Exact statements:**

  ```math
  -3\le Q_{B,t}\le3,
  \qquad
  a_t=0\Longrightarrow Q_{B,t}\ge-1,
  ```

---

- **Conditions — causal support:** $A=\mathsf A_a^{\mathrm{br}}$ and two debt
  states on the same indexed row, with
  $\operatorname{supp}(\Delta Q_B)\subseteq S$.
- **Exact statement:**

  ```math
  \operatorname{supp}(\Delta Q_{B+1})
  \subseteq
  S\cup(S-1).
  ```

---

- **Conditions — zero-class termination:** $A=\mathsf A_a^{\mathrm{br}}$ and
  $y=A^{-1}v\in\mathbb Q_{>0}^u$.
- **Exact statement:**

  ```math
  \operatorname{cl}_A(v)=0
  \iff
  \exists B:\ Q_B=0,
  ```

---

- **Conditions — lattice terminating basin:**
  $A=\mathsf A_a^{\mathrm{br}}$, $z\in\mathbb Z^u$, and
  $\operatorname{Step}(q)=(q-A[q]_2)/2$.
- **Exact statements:**

  ```math
  \operatorname{Step}(Az)
  =
  A\left\lfloor\frac z2\right\rfloor,
  ```

  ```math
  \operatorname{Step}^{k}(Az)=0
  \text{ for some }k
  \iff
  z\in\mathbb Z_{\ge0}^u.
  ```

### CTF-R6a: dual-orbit synchronization

- **Conditions:** fixed indexed row, $y=A^{-1}v\in\mathbb Q_{>0}^u$, with
  $Z_B=\lfloor y/2^B\rfloor$,
  $\operatorname{Carry}_B=AZ_B$, and
  $\beta_B=Z_B-2Z_{B+1}$.
- **Exact statements:**

  ```math
  \operatorname{Carry}_{B+1}
  =
  \frac{\operatorname{Carry}_B-A\beta_B}{2},
  ```

  ```math
  Q_B=\operatorname{Carry}_B
  \text{ for one }B
  \iff
  y\in\mathbb Z_{>0}^u
  \iff
  Q_B=\operatorname{Carry}_B
  \text{ for every }B,
  ```

  ```math
  \operatorname{Sync}_{B+1}
  =
  \frac{
  \operatorname{Sync}_B-A(b_B-\beta_B)
  }2.
  ```

### CTF-R7: same-class scale coalescence

- **Conditions:** $y=A^{-1}v,\widetilde y=A^{-1}\widetilde v
  \in\mathbb Q_{>0}^u$ on one fixed indexed odd-determinant row, with
  $\widetilde y-y\in\mathbb Z^u$.
- **Scale coalescence:**

  ```math
  \exists B_0\ \forall B\ge B_0:
  \qquad
  \Delta P_B=\Delta y,
  \quad
  \Delta Q_B=0,
  \quad
  \Delta b_B=0.
  ```

### CTF-R7a: interval boundary contraction

- **Conditions:** nonempty cyclic interval $I=[s,t)$ on one indexed row,
  with $A_I$, $B_I$, and $\Theta_I$ the interval contraction data.
- **Boundary recurrence:** for
  $(F_B,c_B)\in
  \{(Q_B,b_B),(\operatorname{Carry}_B,\beta_B),
  (\operatorname{Sync}_B,b_B-\beta_B)\}$,

  ```math
  \Theta_I(F_{B+1})
  =
  \frac{
  \Theta_I(F_B)-A_Ic_{B,t}+B_Ic_{B,s}
  }2.
  ```

### CTF-R7b: rational cap-deletion contraction

- **Conditions:** positive-height legal $L$ of height $H$ on a fixed
  positive-$D$ binary indexed row; $1\le h\le H$,
  $v=v^{\mathrm{temp}}(L)$, $y=A^{-1}v$,
  $e^{(h)}=\mathbf1_{\{L\ge h\}}$,
  $s^{(h)}=ve^{(h)}$, and $\widetilde L=L-e^{(h)}$.
- **Cap deletion:**

  ```math
  v(\widetilde L)=\frac{v+s^{(h)}}2,
  \qquad
  y(\widetilde L)=\frac{y+A^{-1}s^{(h)}}2,
  \qquad
  0<y(\widetilde L)<y.
  ```

### CTF-R7c: rational first-return contraction

- **Conditions:** positive-height legal profile on a fixed positive-$D$
  binary indexed row; $I_i$ are its native top-to-top intervals, with
  positive peeled entrances $x_i$.
- **First return:**

  ```math
  A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
  \qquad
  \frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19,
  ```

  ```math
  \prod_i
  \left(
  1+\frac{q_i^{\mathrm{FR}}}{B_ix_i}
  \right)
  =
  \frac{2^n}{3^u}.
  ```

### CTF-R8: indexed phase conjugacy and unit character transport

- **Conditions:** fixed positive-$D$ binary indexed row and
  $(\mathcal R_sx)_t=x_{t+s}$.
- **Indexed transport:**

  ```math
  A_{\mathcal R_sa}\mathcal R_s
  =
  \mathcal R_sA_a,
  \qquad
  A_{\mathcal R_sa}^{-1}(\mathcal R_sq)
  =
  \mathcal R_s(A_a^{-1}q),
  ```

  ```math
  \operatorname{Char}_{\mathcal R_sa}(\mathcal R_sq)
  \equiv
  3^s2^{-E_s(a)}
  \operatorname{Char}_a(q)
  \pmod D.
  ```

### CTF-R8a: fixed-clock canonical rerooting and physical class unit

- **Conditions:** normalized legal $L$ on the fixed coprime
  lower-mechanical clock $a^{\mathrm{ref}}$,
  $\gamma_t=a_t^{\mathrm{ref}}+L_t-L_{t+1}$, and

  ```math
  s_*=
  \operatorname*{arg\,max}_{0\le k<u}
  \left(
  u\sum_{t=0}^{k-1}\gamma_t-kz
  \right).
  ```

- **Physical rerooting:**

  ```math
  \gamma_t^{\mathrm{root}}=\gamma_{t+s_*},
  \qquad
  L_t^{\mathrm{root}}
  =
  \left\lfloor\frac{tz}{u}\right\rfloor
  -
  \sum_{r=0}^{t-1}\gamma_{r+s_*},
  ```

  ```math
  p\equiv-s_*\pmod u,
  ```

  ```math
  \chi^{\mathrm{src}}(L^{\mathrm{root}})
  \equiv
  2^{H'-H+L_{s_*}}
  3^{s_*}2^{-E_{s_*}(a^{\mathrm{ref}})}
  \chi^{\mathrm{src}}(L)
  \pmod D.
  ```

### CTF-R9: cap-layer face algebra

- **Conditions:** normalized legal $L$ of height $H$ on a fixed
  binary-increment indexed row;
  $S\subseteq\{1,\ldots,H\}$;
  $\mathcal D_hL=L-\mathbf1_{\{L\ge h\}}$;
  telescoping is along an adjusted deletion path;
  source, response, and class identities use the corresponding fixed
  odd-determinant bridge.
- **Face and subset laws:**

  ```math
  \mathcal D_{k-1}\circ\mathcal D_j
  =
  \mathcal D_j\circ\mathcal D_k
  \qquad
  (1\le j<k\le H),
  ```

  ```math
  L_t^S
  =
  L_t-\left|S\cap\{1,\ldots,L_t\}\right|,
  ```

  ```math
  v(L^S)_t
  =
  2^{|S\cap\{1,\ldots,L_t\}|-|S|}
  v(L)_t,
  ```

  ```math
  \sum_i\Delta v_i=v(L^S)-v(L),
  \qquad
  \sum_i\Delta N_i=N(L^S)-N(L),
  ```

  ```math
  \sum_i\kappa_i
  =
  \operatorname{cl}_A(v(L^S)-v(L)).
  ```

### CTF-R10: weighted common-refinement return calculus

- **Conditions:** two positive-height legal profiles on one fixed positive-$D$
  binary indexed row; $\Delta=$ target minus source;
  $I=J_1\cdots J_r$ and

  ```math
  W_k=
  \left(\prod_{j<k}A_{J_j}\right)
  \left(\prod_{j>k}B_{J_j}\right).
  ```

- **Common refinement and dense holonomy:** $I_i$ are the cyclic
  common-refinement intervals starting at $t_0$.

  ```math
  \Theta_I(w)=\sum_kW_k\Theta_{J_k}(w),
  ```

  ```math
  \Delta M_{t_0}
  =
  \sum_iW_i\Delta\Theta_{I_i}(v).
  ```

- **Peeled correction and holonomy:**

  ```math
  2\Delta\Theta_I(p)
  =
  \Delta\Theta_I(v)
  -
  \left(
  A_I\Delta e_t-B_I\Delta e_s
  \right),
  ```

  ```math
  \Delta M_{t_0}^{\mathrm p}
  =
  \sum_iW_i\Delta\Theta_{I_i}(p).
  ```

- **Divided closure:**

  ```math
  \prod_i
  \frac{
  B_iM_i^{\mathrm p}+Dq_i^{\mathrm{FR}}
  }{
  B_iM_i^{\mathrm p}
  }
  =
  \frac{2^n}{3^u}.
  ```

---

- **Conditions — adjacent congruences:** $M\in D\mathbb Z^u$ and
  $x_i=M_i^{\mathrm p}/D$.
- **Adjacent congruences:**

  ```math
  B_ix_i\equiv-q_i^{\mathrm{FR}}\pmod{A_i},
  \qquad
  A_ix_{i+1}\equiv q_i^{\mathrm{FR}}\pmod{B_i}.
  ```

### CTF-R11: rooted unit-cell prefix-extrema decoder

- **Conditions:** $u\ge2$, $0<z<u$, $\gcd(u,z)=1$, fixed
  lower-mechanical clock, and accepted edit
  $L'=L+\sigma\mathbf1_{\{j\}}$, $\sigma\in\{-1,+1\}$,
  with both $L$ and $L'$ normalized and legal.
- **Gap edit and target root:**

  ```math
  \gamma'_t
  =
  \gamma_t
  +
  \sigma
  \left(
  \mathbf1_{\{t=j\}}
  -
  \mathbf1_{\{t=j-1\}}
  \right),
  ```

  ```math
  s'
  =
  \operatorname*{arg\,max}_{0\le k<u}
  \left(
  u\sum_{t=0}^{k-1}\gamma'_t-kz
  \right),
  \qquad
  \bar{\boldsymbol\gamma}'=\mathcal R_{s'}\boldsymbol\gamma',
  \qquad
  p'=-s'\pmod u.
  ```

- **Prefix summary:** for
  $E_i=(\ell_i,T_i,m_i,M_i,r_i)$,

  ```math
  E_1\otimes E_2
  =
  \left(
  \ell_1+\ell_2,\
  T_1+T_2,\
  \min\{m_1,T_1+m_2\},\
  \max\{M_1,T_1+M_2\},\
  r
  \right),
  ```

  ```math
  r=
  \begin{cases}
  r_1,&M_1\ge T_1+M_2,\\
  \ell_1+r_2,&M_1<T_1+M_2.
  \end{cases}
  ```

- **Complexity:** canonical rooted gap word plus inverse phase stored with a
  balanced tree of prefix summaries.

  ```math
  \text{build/storage}=O(u),
  \qquad
  \text{two-leaf update and root query}=O(\log u),
  \qquad
  \text{explicit full output}=O(u).
  ```

| Empirical promotions | Computation |
|---|---|
| CTF-E7--CTF-E8 | M3 exchange census; M1--M2 scale-orbit pilot |
| CTF-E9--CTF-E12 | M4a root transport; M4b deletion; M4c cell graph; M4d refinement |
| CTF-E13--CTF-E14 | frozen flat replay; rooted hierarchical replay |

- Larger-row genealogy and bounded carry: unpromoted finite computation.

## Computation snapshot

### CTF-E7: complete same-class exchange anatomy

- **Computed:** exact fibers $(n,u,\operatorname{cl}_A(v))$ and every
  unordered positive pair on the complete CTF-E1 rows
  $(5,3),(7,4),(8,5),(12,7),(13,8),(18,11),(21,13),(23,14),(27,17),(29,18)$;
  separate height-zero controls.
- **Summary:**

  | quantity | count |
  |---|---:|
  | profiles | 1,552,622 |
  | obstruction classes | 1,541,084 |
  | singleton / repeated classes | 1,529,673 / 11,411 |
  | positive pairs | 11,667 |
  | unique exchanges modulo sign | 7,193 |
  | support-minimal / row-minimum-support | 399 / 13 |
  | realized conformally indecomposable | 6,339 |
  | ambient-$\mathbb Z^u$ conformally indecomposable | 0 |
  | structural signatures, including two controls | 11,660 |

- **Cases:**
  - Three-row pilot $(5,3),(7,4),(8,5)$:
    11 profiles, 10 classes, one positive pair.
  - Pair counts: $(27,17)$ had 8,219; $(29,18)$ had 3,232.
  - Repeated-class sizes: 11,286 of size 2; 123 of size 3; two of size 4.

### CTF-E8: shared scale-orbit pilot and literal-atlas resource gate

- **Computed:** exact modular debt, Archimedean carry, and synchronization
  orbits for 11 positive legal profiles plus U0--U4 controls on
  $(5,3),(7,4),(8,5)$; 1,402 distinct indexed sources.
- **Summary:**

  | row | profiles | max transient | vector / class period |
  |---|---:|---:|---:|
  | $(5,3)$ | 1 | 6 | 4 / 4 |
  | $(7,4)$ | 4 | 8 | 23 / 23 |
  | $(8,5)$ | 6 | 10 | 12 / 12 |

  - Legal visits: 324 logical / 193 distinct debt states;
    255 logical / 147 distinct paired states.
  - Full pilot database: 4,972 debt states; 5,159 paired states;
    seven vector cycles; seven paired cycles.

- **Cases:**
  - Full-input preflight: 1,545,942 of 1,552,622 profiles had
    class-shadow period $>100{,}000$.
  - Maximum class-shadow period: 12,363,284.
  - Literal-atlas projections: 9.82 GB with observed sharing;
    16.51 GB without cross-profile sharing.

### CTF-E9: indexed-phase and physical-root transport

- **Computed:** every cyclic shift of all 1,402 M1 objects; indexed
  conjugacy and fixed-clock physical rerooting stored separately.
- **Summary:**

  | row | typed profiles | physical roots | already canonical | root to height 0 |
  |---|---:|---:|---:|---:|
  | $(5,3)$ | 6 | 2 | 2 | 3 |
  | $(7,4)$ | 19 | 5 | 5 | 4 |
  | $(8,5)$ | 33 | 7 | 7 | 5 |

  - 6,593 object/shift checks; 12 row/shift checks; zero failures.

- **Cases:** 58 typed profile objects mapped to 14 physical roots;
  1,344 source-only controls retained typed root N/A.

### CTF-E10: fixed-index cap-deletion and diamond pilot

- **Computed:** every cap-layer deletion and every two-layer deletion order
  on positive-height typed profiles.
- **Summary:**

  | row | starts | nodes | edges | diamonds | neutral edges |
  |---|---:|---:|---:|---:|---:|
  | $(5,3)$ | 5 | 6 | 6 | 1 | 2 |
  | $(7,4)$ | 18 | 19 | 26 | 8 | 0 |
  | $(8,5)$ | 32 | 33 | 48 | 16 | 3 |
  | **total** | **55** | **58** | **80** | **25** | **5** |

- **Cases:** all 58 node responses were nonintegral; every deletion target
  was already in the M1 object set.

### CTF-E11: normalized and rooted cell-edit charge landscape

- **Computed:** every legal directed unit edit on 58 normalized profiles and
  its occurrence-preserving physically rooted multigraph image.
- **Summary:**

  | row | attempts | accepted | normalized edges | rooted vertices / occurrences |
  |---|---:|---:|---:|---:|
  | $(5,3)$ | 36 | 12 | 6 | 2 / 6 |
  | $(7,4)$ | 152 | 58 | 29 | 5 / 29 |
  | $(8,5)$ | 330 | 116 | 58 | 7 / 58 |
  | **total** | **518** | **186** | **93** | **14 / 93** |

  - Rooted image: nine loops; 23 parallel endpoint classes.
  - Exact checks: 120 fundamental cycles; 42 same-residue paths.

- **Cases:**
  - Normalized neutral paths: five edges and 34 composites; maximum length 7
    on $(8,5)$.
  - Algebraically reachable but legally absent residues: 82; legal
    realizations: 0.
  - Zero-residue graph vertices: 0.

### CTF-E12: three-row first-return common-refinement atlas

- **Computed:** exact common refinements for all positive M4b/M4c endpoint
  pairs; height-zero typed N/A; 332 rejected cell attempts as controls.
- **Summary:**

  | namespace | accepted | positive refinements | height-zero N/A | intervals |
  |---|---:|---:|---:|---:|
  | cap deletion | 80 | 50 | 30 | 78 |
  | normalized cell | 93 | 85 | 8 | 136 |
  | rooted occurrence | 93 | 54 | 39 | 92 |
  | **total** | **266** | **189** | **77** | **306** |

  - 598 transition/control records; 423 reconstruction checks; zero failures.
  - Partition edits: 79 unchanged; 76 mixed split/merge;
    18 concatenate source arcs; 16 subdivide source arcs.
  - Refinement sizes: 76 of size 1; 109 of size 2; four of size 3.

- **Cases:** nine height-zero endpoints; 121 positive endpoints, all
  nonintegral; no integral adjacent-congruence or proper-CRT data.

### CTF-E13: frozen three-row return-patch replay

- **Computed:** fit $(5,3)$, score $(7,4)$, freeze, score $(8,5)$;
  source-only cap and normalized-cell rules; empty rooted flat dictionary.
- **Summary:**

  | row | family | positive | residual | charged / raw bytes |
  |---|---|---:|---:|---:|
  | $(7,4)$ | cap | 16 | 0 | 1,957 / 13,298 |
  | $(7,4)$ | normalized | 26 | 0 | 2,765 / 22,012 |
  | $(7,4)$ | rooted | 15 | 15 | 12,670 / 12,670 |
  | $(8,5)$ | cap | 32 | 0 | 3,141 / 27,565 |
  | $(8,5)$ | normalized | 55 | 0 | 4,992 / 48,253 |
  | $(8,5)$ | rooted | 39 | 39 | 33,972 / 33,972 |

  - Stream: 1,111 records; 787 operations; zero failures.
  - Exact source-only reconstruction: 50/50 cap; 85/85 normalized.
  - Rooted flat residuals: 54/54.

- **Cases:** every activated motif had end-to-end width $u$; no
  row-$(7,4)$ residual activated another declared family.

### CTF-E14: frozen rooted prefix-extrema block replay

- **Computed:** inverse fixed-clock lift, normalized edit, physical reroot,
  and prefix-extrema reconstruction for all 93 rooted occurrences;
  calibration on $(5,3)+(7,4)$, frozen replay on $(8,5)$.
- **Summary:**

  | stage | transitions | exact | charged / raw bytes | ratio |
  |---|---:|---:|---:|---:|
  | calibration | 35 | 35 | 18,168 / 37,847 | 0.480038 |
  | frozen $(8,5)$ replay | 58 | 58 | 36,644 / 76,304 | 0.480237 |

  - Structural and return exact: 93/93; failures/fallbacks: 0/0.
  - Frozen dictionary: 31 nodes; 10,832 bytes.
  - Complete streams: 43,980 compressed bytes / 114,151 raw bytes.

- **Cases:**
  - Within-stage nontrivial branch reuse:
    calibration 18/27, replay 26/44.
  - Row $(8,5)$ target-specific digests: 47; frozen coverage: 1;
    new residual digests: 46.
  - Replay transitions referencing residual nodes: 58/58.

### Unpromoted: larger-row genealogy and bounded carry

- **Computed:** genealogy and child-rescored prefix summaries for
  $(65,41)$ and $(100,63)$; all height-zero and legal singleton profiles on
  the six child/parent rows; all 65 parent-child lifts; indexed debt through
  $B=8$.
- **Genealogy summary:**

  | child | ordered parents | parent $D$ signs | word | ordered block totals | cancellation ratio |
  |---|---|---|---|---|---:|
  | $(65,41)$ | $(19,12)+(46,29)$ | $(-,+)$ | exact | $(-1,+1)$ | 3.3940902662878951 |
  | $(100,63)$ | $(73,46)+(27,17)$ | $(+,+)$ | exact | $(-1,+1)$ | 1 |

  ```math
  D_{\mathrm{child}}
  =
  2^{n_{\mathrm{upper}}}D_{\mathrm{lower}}
  +
  3^{u_{\mathrm{lower}}}D_{\mathrm{upper}}.
  ```

- **Profile summary:**

  | child | singletons | inherited accepted | rooted height 0 | zero class |
  |---|---:|---:|---:|---:|
  | $(65,41)$ | 24 | 24 | 1 | 0 |
  | $(100,63)$ | 37 | 37 | 1 | 0 |

  - Records: 195; validations: 569; failures: 0.
  - Direct/block-composed summaries: exact on 63/63 child profiles.
  - Class orders on $(65,41)$: 22 full $D$; phase 26 had $D/29$;
    phase 28 had $D/19$.
  - Class orders on $(100,63)$: 37/37 full $D$.

- **Carry summary:**
  - Comparisons: 585 state; 520 emitted-bit; out-of-cone: 0.
  - Identical full traces: 53/65 state; 57/65 bit.
  - Nonzero residuals: local parent phases $0,2,4$; first state differences
    at depths $1,4,7$.
  - Per-block state mismatches at $B=0,\ldots,8$:
    `0, 1, 1, 2, 3, 4, 4, 6, 8`.
  - Per-block bit mismatches at $B=0,\ldots,7$:
    `0, 0, 1, 0, 1, 4, 1, 3`.
  - Seam-aligned state and emitted-bit difference vectors: identical for
    local parent phases $0,2,4$ across all four blocks
    (12 translated comparisons), through $B=8$.

- **Cases:**
  - Phase-zero ordered block totals:
    $(40,-40)$ on $(65,41)$ and $(62,-62)$ on $(100,63)$;
    roots moved to phases 12 and 46 and rooted height became zero.
  - Internal-seam ordered block totals:
    $(-42,42)$ and $(-64,64)$; root phase remained zero.
  - Boundary: height-zero/singleton family only; no full legal-population
    enumeration or modular-cycle closure.

## Authoritative result and factual summaries

- [promoted CTF results](../cap-tower-first-return-results.md)
- [promoted CTF empirical results](../cap-tower-first-return-emp-results.md)
- [M3 exchange-pair census](../../../../../working_data/cap_tower_first_return/ctf_m3_exchange_pair_round_20260728.md)
- [M1--M2 shared scale-orbit pilot](../../../../../working_data/cap_tower_first_return/ctf_scale_orbits_pilot_20260728_summary.md)
- [M4a root/phase transport](../../../../../working_data/cap_tower_first_return/ctf_m4a_root_phase_pilot_20260728_summary.md)
- [M4b cap deletion](../../../../../working_data/cap_tower_first_return/ctf_m4b_cap_deletion_round_20260728.md)
- [M4c cell-edit charge](../../../../../working_data/cap_tower_first_return/ctf_m4c_cell_edit_charge_round_20260728.md)
- [M4d first-return refinement](../../../../../working_data/cap_tower_first_return/ctf_m4d_first_return_refinement_round_20260728.md)
- [flat return-patch replay](../../../../../working_data/cap_tower_first_return/ctf_step5_return_patch_round_20260728.md)
- [rooted hierarchical replay](../../../../../working_data/cap_tower_first_return/ctf_step5_rooted_edit_blocks_round_20260728.md)
- [larger-row genealogy comparison](../../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_round_20260729.md)
