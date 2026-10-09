# CR13 BISON13/03 — single-defect/two-arm connector bounded run

Date: 2026-10-09 America/Los_Angeles. Owner BISON13. State: **preregistered before execution**.
Active direction: frozen CR13 r3; latest maintainer board permits bounded numerical theory testing.
Question: does the following *same-word, same-root* strengthening survive simultaneously on nonzero endpoint defect, or does actual factor injection/root/phase geometry force closure early?

## Exact objects and registered predictions

For a legal rooted binary exponent word \(e_i=1+b_i\) of length \(u\) and weight \(z\), \(D=2^{u+z}-3^u>0\), \(y_0=\rho(e)/D\),
choose a **single positive integer root** \(x\) realizing exact odd local
histories of length \(s\) forward and \(t\) backward with the *same original
word*, but **not** presuming middle integrality. Define
\(N=\rho(e)-Dx\), \(E_s=\sum_{i<s}e_i\), \(W=2^{E_s}3^t\),
\(g=u-s-t\ge0\). Predictions to falsify:

1. \(W\mid N\) (and \(2W\mid N\) if both rational and integer forward
   states are odd in \(\mathbb Z_2\)); independently compute prefix and
   suffix integers, not only modular roots.
2. \(N=0\) or \(|x-y_0|\ge W/D\). Near upper-convergent rows
   \(0<\eta=n-u\log_2 3<1/u\), verify the exact scale inequality
   \(|x-y_0|\ge 3^{-g}2^{-H_s-1}2^{\eta s/u}/(2^\eta-1)\).
3. When a CRT representative with \(x\le y_0\) and \(|x-y_0|<u\)
   exists in the legal state-root window, test its **formal entire-word**
   rational shadow for positivity and phase-specific strict caps, even though
   the unobserved states are **not asserted integral**. Record any one
   simultaneously passing factor-richness, local arms, physical caps and
   full formal positive shadow with nonzero defect; its missing gate is
   **full middle integer genealogy**.
4. Strongest legal language target: compute the exact R4 depth
   \(s_h=\min\{r:3^r\ge2^{H_{\max}+1}M\}\) with
   \(M=\rho_{\rm mech}/D\); retain only samples with all cyclic
   length-\(s_h\) factors distinct when \(s_h<u\). If no such samples,
   report nonactivation instead of inferring exclusion.

No generic positive-cycle claim, prime-detector assumption or probability
is licensed by any finite sample.

## Sample domain / algorithm / explicit limits

Local Python standard library 3.x; deterministic RNG seed 1313; fixed rows
\((u,n,z)=(41,65,24),(306,485,179)\), with \(a=1\), \(Q=C=R=1\).
Generate at most 150 randomized **exact weight** binary cyclic words per row.
Rotate each at a canonical maximal centered-prefix cut, verify
\(0\le H_t\), \(H_u=0\), binary word and primitive cyclic factors
when the factor check is active. For \(s,t\in\{1,2,3,4,5\}\) with
\(s+t<u\), compute the exact local prefix/suffix CRT class using
the FALCON13-JC1 residues and select the largest positive representative
\(x\le\min(y_0,M)\). Check \(x>0\), actual integer odd histories and
their recorded exponent valuations, and the exact defect divisibility
and discrepancy inequalities. Probe optional full formal-shadow
positivity and strict \(0<Y_j<2^{H_j+1}M\) for all \(j\) using exact
integer comparisons, not floating-point estimates. Record first
smallest positive or negative witness and sample counts, including
all filtered-out conditions.

Bound: at most 300 words, 25 CRT windows each, and at most
\(300\cdot25\cdot306\) rational-state/cap checks. No exhaustive actual-cycle search,
no installs, no network or paid calls, no resource expansion. CPU target
under 25 seconds; abort on mismatch. Executable \`probe_bison13_defect.py\`
is preserved in this folder; use \`python probe_bison13_defect.py\`.
Finite rows violate the genuine \(X_t>2^{71}\) basin; transfer to
that window is **not** asserted.

## Outcome

## Completed preregistered run — 2026-10-09

Executed the exact published \`probe_bison13_defect.py\` algorithm in
local Python 3 standard library (deterministic seeds 1354/1619 for the
two rows). No installation, networking, paid call, exhaustive
cycle enumeration or parameter extension. Output stored with owner,
counts and smallest selected witnesses below.

| Outcome | (u,n,z)=(41,65,24) | (306,485,179) |
|---|---:|---:|
| Words | 150 | 150 |
| Factor-rich at computed $s_{H_{\max}}$ | 81 | 108 |
| Positive integer CRT candidates | 1104 | 2512 |
| Independently verified two exact odd arms | 1104 | 2512 |
| Endpoint defect $0\le\rho-Dx<uD$ | 428 | 1365 |
| Full forward formal positive phase-cap pass | 428 | 1365 |

Selected original-script representatives:
- Row 41: sample 27, $s=5,t=3,H_{\max}=3$, factor depth 9,
  $x=415$, CRT modulus $W=3456$, $D=420491770248316829$,
  $\rho=187900434176038906883$,
  $\Delta=\rho-Dx=13396349522987422848>0$,
  $v_2(\Delta)=7,\ v_3(\Delta)=3$.
  Word \`00001101001110100101101110111110010111011\`.
  First prescribed future-step failure follows step 5.
- Row 306: sample 126, $s=5,t=4,H_{\max}=11$, factor depth 18,
  $x=9883$, CRT modulus $W=10368$,
  $D=102065376400825306534437391838939444403106454408085639783964140880896699835673006969445010534504805079858638689074275443284439551032910142670903$,
  $\rho=1009183423864796342739555629934132171282805459046546139476557303973623622110806017424893270296950776356186448653414873097901190748366915043913341773$,
  $\Delta=471308895439838259710886389893642246904370131435761491639699647721537634849689545868231184439787751943522489293808891921074665508664103896807424>0$,
  $v_2(\Delta)=11,\ v_3(\Delta)=4$. First future-step failure
  follows step 7.

All assertions of local parity/integrality, defect divisibility
and formal forward phase caps passed. The state-root cap test
was performed with exact integers, not floating point.
The selected witnesses are **nonzero-defect** two-ended
local integer histories, not whole-cycle integral orbits.
Rows are below the actual $2^{71}$ state basin, and no
cycle-scale inference follows from these finite counts.

The full source program is the precommitted
[probe_bison13_defect.py](probe_bison13_defect.py);
its parameter and selection rules were not changed after
preregistration. A separate analytic source will address the
all-time two-sided formal cap phenomenon; the finite test
alone does not establish it.

