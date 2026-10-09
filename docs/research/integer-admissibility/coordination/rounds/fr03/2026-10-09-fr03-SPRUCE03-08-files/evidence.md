# SPRUCE03 / 08-files — evidence of the preregistered JD1 forward and exact-gap probe

**Provenance/ownership note (2026-10-09 America/Los_Angeles):** This file belongs to the separately published [run prerecord](run.md) and [script](probe.py) authored in the current SPRUCE03 execution. A **different, concurrently published** [SPRUCE03/08-work](../2026-10-09-fr03-SPRUCE03-08-work.md) develops JD2 analytic mathematics; its text, authorship, and review status are **not** modified or independently reviewed by this probe. The duplicate iteration number is a provenance/lineage concurrency issue requiring maintainer reconciliation. The probe is about the earlier JD1 control, **not** a run testing JD2's improved alphabet. Nothing below should be silently attributed to JD2.

## Execution record and output integrity

- Python standard library, exact integer odd-step and dyadic-decoder operations, real JD1 scalar source placement with \`decimal\` at 110 digits.
- First attempt \`python3 probe.py\` under 256 MiB virtual-memory ceiling timed out on startup without output. Pre-registered correction \`python3 -S probe.py\` disables the site's automatic import and completed without altering any search parameters; see [run.md](run.md).
- Executed file SHA-256: \`2557b10f315d324801152298827e506dfaf42cee3587f320e0f7424d4b5a3d14\`.
- Full raw \`results.json\` (48,659 bytes) remains **container-only** at \`/mnt/data/spruce03_probe08/results.json\`; SHA-256 \`db535c56bf18d818b51d9846e307bacd5968d19ac8ec9de6847c623e2b6da6fa\`. It was not uploaded to the repository. Every root/packet's baseline and exact gap outcomes and aggregate nearby-source outcome are copied here. The linked script and checksums permit an independent bounded rerun.
- Domain: exactly three **scalar non-S129-certified reference roots**, eight JD1 source phases \`t=2048i\` each, first 64 JD1-admissible source integers per phase, and at most 256 extra odd steps per candidate. **No actual ARR selection** was tested.

## Aggregate finite observations

\`3*8*64=1536\` prescribed synthetic source candidates were checked. Number of candidates with at least 16, 32, 64, 128, 256 **additional** legal edges after the original JD1 five-edge packet:

| Minimum extra legal edges | 16 | 32 | 64 | 128 | 256 |
|---|---:|---:|---:|---:|---:|
| Candidate count | 106 | 35 | 5 | 0 | 0 |

Every one of 24 deterministic least sources failed in at most 87 extra edges (median 2). The maximum among the 64 tested alternatives in each cell ranged from 26 to 102 (median of 24 local maxima: 39). All 21 tested exact JG1 interpacket endpoint gaps failed at the first negative-height edge; their first failure depth agreed with the direct baseline forward prefix at the same left endpoint. None reached the right endpoint. **These are exact finite tests after selecting the displayed approximate scalar root thresholds—not a cycle exclusion or a sampling-based probability.**

| Root | Phase t | Deterministic least JD1 source X | Baseline extra edges before failure | Exact forced exponent / available height budget | Best extra edges among 64 | Next fixed-gap failure position |
|---|---:|---:|---:|---|---:|---|
| R1 | 2048 | 2366428748652272216155 | 11 | 5 / 2 | 27 | 11 |
| R1 | 4096 | 2371685909072016957563 | 0 | 3 / 1 | 26 | 0 |
| R1 | 6144 | 2376954748582329995611 | 1 | 5 / 2 | 34 | 1 |
| R1 | 8192 | 2382235293128996813659 | 2 | 4 / 2 | 45 | 2 |
| R1 | 10240 | 2387527568715442981019 | 2 | 4 / 3 | 40 | 2 |
| R1 | 12288 | 2392831601402862203899 | 2 | 4 / 2 | 33 | 2 |
| R1 | 14336 | 2398147417310344660571 | 4 | 6 / 2 | 38 | 4 |
| R1 | 16384 | 2403475042615005621787 | 6 | 7 / 3 | 40 | tail untested |
| R2 | 2048 | 2958035935815340270171 | 4 | 9 / 3 | 64 | 4 |
| R2 | 4096 | 2964607386340021196891 | 87 | 2 / 1 | 87 | 87 |
| R2 | 6144 | 2971193435727912494363 | 14 | 5 / 4 | 65 | 14 |
| R2 | 8192 | 2977794116411246016859 | 1 | 4 / 2 | 32 | 1 |
| R2 | 10240 | 2984409460894303726043 | 0 | 5 / 2 | 37 | 0 |
| R2 | 12288 | 2991039501753577754651 | 4 | 8 / 3 | 34 | 4 |
| R2 | 14336 | 2997684271637930825467 | 2 | 5 / 3 | 42 | 2 |
| R2 | 16384 | 3004343803268757027035 | 0 | 3 / 2 | 32 | tail untested |
| R3 | 2048 | 3549643122978408324187 | 3 | 4 / 3 | 42 | 3 |
| R3 | 4096 | 3557528863608025436251 | 5 | 2 / 1 | 27 | 5 |
| R3 | 6144 | 3565432122873494993243 | 1 | 4 / 2 | 29 | 1 |
| R3 | 8192 | 3573352939693495220219 | 4 | 5 / 3 | 32 | 4 |
| R3 | 10240 | 3581291353073164471259 | 0 | 4 / 2 | 102 | 0 |
| R3 | 12288 | 3589247402104293305563 | 0 | 3 / 2 | 45 | 0 |
| R3 | 14336 | 3597221125965516990587 | 0 | 3 / 1 | 84 | 0 |
| R3 | 16384 | 3605212563922508432411 | 17 | 4 / 2 | 49 | tail untested |

Reference scalar roots (no certified licensed head):
- R1 \`2^71+101 = 2361183241434822606949\`
- R2 \`2^71+2^69+101 = 2951479051793528258661\`
- R3 \`2^71+2^70+101 = 3541774862152233910373\`.

### Small exact source/height falsifier

At R1, phase \(t=4096\), source
\[
X_t=2371685909072016957563
\]
has the certified local JD1 positive-odd packet ending at
\(t+4=4100\) with
\[
X_{4100}=3001664978669271461917,\qquad L_{4100}=0.
\]
The *one* uniquely forced next exponent is
\[
\nu_2(3X_{4100}+1)=3,
\quad L_{4100}+1+(U_{4101}-U_{4100})=1.
\]
It forces \(L_{4101}=-2\), so **that fixed integer/phase packet cannot attach even one extra legal outgoing edge**. The certificate is pure integer arithmetic once the packet source is specified. The claim that this is the least source at the displayed root is numerical/precision-dependent and not a separately audited exact analytic threshold certificate.

## Meaning and required transport

This is a **failed transfer from a specific convex-gap model**, not a failure of the published JD1 theorem, which expressly omitted all actual integer edges across its gaps. A first-edge veto is the established bridge legality condition \(v_2(3X_s+1)\le L_s+1+(U_{s+1}-U_s)\). No new independent zero obstruction follows from its early appearance here. Later JD2/JD3 revisions use a **different source alphabet** and cannot be judged by these tests of JD1.

The original compulsory ARR reset population, all licensed roots and sixteen heads, complete selected \(\ell_*\in[1,63]\), shared long paths and cyclic closure remain **unverified** in this synthetic probe. The finite 0/1536 survival past 128 steps cannot be extrapolated to any of those hard predicates. A meaningful next test would use an actual original-ARR carrier such as the recent SJC1 or TS47 conditional upper-branch constraints, with an independent review before any promotion.


## Second preregistered run — source-first original-ARR SJC1 cross-check

**Identity and independence scope (2026-10-09):** This experiment was preregistered in [run.md](run.md) *before* the exact [dual_sjc1.py](dual_sjc1.py) script was published and executed. It checks the **genuine original ARR-selected reset-block necessary conditions**, not the preceding synthetic JD1 control. SJC1 belongs to the concurrently published [SPRUCE03/11](../2026-10-09-fr03-SPRUCE03-11-work.md); the checker is a separately coded, algebraically distinct **cross-implementation consistency test**. Because both records carry the SPRUCE03 identifier, it is **not an independent noncoauthor semantic/code review**. SJC1 remains an unpromoted, audit-pending computational candidate.

### A direct source-first modular criterion

Take a genuine selected start \(X_v\) with its actual initial \(r\) exponent-one edges. Necessarily
\[
X_v+1=2^r j,\qquad
X_{v+r}=3^r j-1,\qquad j\in\mathbb Z_{>0}.
\tag{DS.1}
\]
This is a shared *physical integer* \(j\), not a separately invented endpoint witness. The accepted source ceiling yields
\[
0<X_v< U_0:=2^{85}+2^{45},
\qquad 1\le j\le\left\lfloor U_0/2^r\right\rfloor .
\tag{DS.2}
\]
At the following complete positive run take \(e_i=2+d_i\), \(d_i\ge0\), \(\sum_i d_i=Q\), \(\ell\) letters, \(E=2\ell+Q\), and prefix totals \(p_i=\sum_{a<i}e_a\). The ordinary whole-word affine numerator is
\[
\rho(e)=\sum_{i=0}^{\ell-1}3^{\ell-1-i}2^{p_i}.
\]
The exact common integer successor equality is
\[
2^E X_w=3^\ell(3^rj-1)+\rho(e).
\]
Because \(w\) is the *actual next reset*, its following exponent is one, giving \(X_w\equiv3\pmod4\). Thus
\[
\boxed{
j\equiv j_0(e,r):=
(3\cdot2^E+3^\ell-\rho(e))\,
3^{-(r+\ell)}
\pmod{2^{E+2}} .
}
\tag{DS.3}
\]
Here the inverse of the odd power is taken in \(\mathbb Z/2^{E+2}\mathbb Z\). No separate source, endpoint or phase is optimized. On the tested domain \(\ell\ge52\), \(Q\le2\), the modulus \(2^{E+2}\) exceeds the upper bound \(\lfloor U_0/2^r\rfloor\), hence **one prescribed actual complete word and renewal \(r\) admit at most one physically bounded \(j\)**, namely the least nonnegative residue if it lies in the range (DS.2). This is a necessary local cylinder on the original ARR hypothesis, valid across root seams; it does **not** reconstruct every global predecessor/path.

### Exact bounded enumeration outcome

The separate implementation computes \(\rho(e)\) *directly* from its ordinary word definition for every weak composition \(d_0+\cdots+d_{\ell-1}=Q\), using \`itertools.combinations_with_replacement\`. It inverts \(3^{r+\ell}\) modulo \(2^{E+2}\) and tests \(j_0\) against (DS.2). Unlike the previously published SJC1 code, it does **not** compute SJC1's sparse defect \(H_d\), invert modulo \(3^r\), or construct the two-sided CRT lift. It does reuse the same *mathematical* necessary reset consequences, so agreement does not establish an additional independent obstruction.

Exactly the full cone
\[
52\le\ell\le63,\quad Q\in\{0,1,2\},\quad
\max(1,\lceil(2\ell+5Q-29)/3\rceil)\le r\le47
\]
was tested. **Result: zero bounded physical source residues across 323,954 complete \((\ell,Q,r,d)\) cases, in all 36 \((\ell,Q)\) groups**, independently reproducing the reported SJC1/11 disposition. The exact [grouped log](dual_sjc1_results.txt) and [source code](dual_sjc1.py) are committed in this artifact directory.

- Execution: \`ulimit -v 262144; timeout 60s python3 -S -u /mnt/data/spruce03_probe08/dual_sjc1.py\`, Python 3 standard library and *exact integers only*, exit code 0; within preregistered 400,000-case, 60-second, 256-MiB limits.
- Executed script SHA-256: \`853d4073a22bed81dfb366fc813edc0d8f4b8ff40dc377e319925c76fc736d30\`.
- Local verbatim log SHA-256: \`71cd365fc90788e91fac023f7e0824353e70409e20b9b69f40c687d941a4e1df\`; every group and total is included in the committed compact log.
- Failure/negative branch: no positive candidate exists for these **necessary** filters in this finite domain, subject to implementation/premise audit. An independently audited zero result would therefore prohibit actual \(\ell_*=52,\ldots,63\) original selected reset blocks with \(Q\le2\), uniformly in licensed roots/heads. It does **not** prove \(\ell_*\ge52\), eliminate the original \(1\le\ell_*\le51\) branch, remove \(Q\ge3\), or supply a full cycle exclusion.

### Hardest survivor and next required connection

The first genuinely difficult survivor is the *same genuine root* with \(Q\ge3\) on long blocks or unrestricted \(\ell\le51\), carrying its actual PI phase, full exponent word, common R5 reset image, prescribed incoming genealogy and the compulsory original ARR weight. The current finite zero result tests a **strong subtype** and cannot be separately charged against the independently proved stopping-code or late-suffix counts. A closing theorem needs a sound source-weight bound against the original ARR selected carrier **over all surviving \(\ell\)**, or a rigorous same-witness constructive method limit specifying every omitted gate.

The repository also contains parallel SPRUCE03 sequence authorships, including a separate \`08-work.md\` on JD2. These artifacts deliberately remain in the owned \`08-files\` directory and do not overwrite that work. **Maintainer reconciliation of concurrent SPRUCE03 lineage/numbering is needed before describing this test as a new agent-independent audit or promoting it.**


## Third/fourth runs — contiguous original-ARR low-excess boundary (computational candidate)

**Status 2026-10-09:** exact necessary arithmetic lemma proved here; its finite exhaustion is supported by three preregistered standard-library scripts, committed code and complete grouped logs, **independent noncoauthor mathematical/code review pending**. Concurrent [SPRUCE03/14 HC85](../2026-10-09-fr03-SPRUCE03-14-work.md) claims a different *whole-selected-length* capacity bound for \(\ell=51,\ldots,59\); this does not independently review or import that candidate. The new claim below addresses original genuine reset **subtypes** at \(Q\le2\), and does not replace HC85's stronger whole-length question.

### Candidate FR03-SPRUCE-LOWQ37 (target-including local arithmetic exclusion)

On any hypothetical **genuine** fixed frontier-row positive least-odd-period cycle, let a member \(v\) of the actual compulsory ARR10/ARR11-selected reset population have following complete positive-run length \(37\le\ell\le63\), initial zero-run length \(1\le r\le47\), positive excess \(Q=\sum d_i\), and the accepted cone
\[
2\ell+5Q\le3r+29.
\]
Then the candidate computational conclusion is
\[
\boxed{\quad 37\le\ell\le63\quad\Longrightarrow\quad Q\ge3
\quad\text{for each actual selected reset block.}\quad}
\tag{DS.4}
\]
**It is not independently audited and is not claimed a promoted theorem.**

**Complete mathematical reduction.** Accepted FR02 source scale on the *same selected integer* gives \(0<X_v<U_0:=2^{85}+2^{45}\). Its genuine first \(r\) exponent-one odd steps force \(X_v+1=2^rj\), \(X_{v+r}=3^rj-1\) with \(j>0\). For a full positive exponent word \(e_i=2+d_i\) with total \(E=2\ell+Q\), the next actual reset parity \(X_w\equiv3\pmod4\) forces precisely the dyadic residue (DS.3). Its positive representatives within the physical size bound are
\[
j=j_0+k2^{E+2}\in
[1,\lfloor U_0/2^r\rfloor] .
\tag{DS.5}
\]
Every genuine selected block in the displayed subtype must occur among these source-first cases; head, exact PI phase, mechanical endpoint height, internal genealogy and seam constraints can only **remove** candidates. Each ordered excess word is among the weak compositions with \(\sum d_i=Q\). Hence exhaustive zero over those word/r cases yields the boxed statement *if* mathematical hypotheses and the finite certificate receive independent audit. No artificial determinant prime, minimum root or binary exponent alphabet is assumed.

**Full finite coverage, including the honest boundary:**

| Original selected length \(\ell\) | Q tested | Complete \((\ell,Q,r,\mathbf d)\) cases | Possible physical \(j\) lifts | Evidence |
|---|---|---:|---:|---|
| \(36\) (control) | 0,1,2 | 21,165 | **6** (Q=0:2; Q=1:0; Q=2:4) | [short-length log](dual_lowell_results.txt) |
| \(37\)–\(50\) | 0,1,2 | 351,470 | **0** | [short-length log](dual_lowell_results.txt) |
| \(51\) | 0,1,2 | 27,665 | **0** | [bridge log](dual_bridge51_results.txt) |
| \(52\)–\(63\) | 0,1,2 | 323,954 | **0** | [source-first log](dual_sjc1_results.txt) |
| **\(37\)–\(63\)** | **0,1,2** | **703,089** | **0** | Three source-first exact integer scripts |

The 36-row source-independent physical test does not stop at 36 due to an assumed constant: it actually **admits** positive local integer words there. The two exact audited-by-author examples in the short-length log preserve all odd integer edges, including initial r=15 or18 zero-run edges, full \(\ell=36\) positive letters, terminal next-reset parity \(X_w\equiv3\pmod4\), and the actual local integer state floor. For the \(r=15,Q=0\) example,
\[
X_v=19723030120411378923798527,\quad
X_{v+15}=8636594389525808041972203521,\quad
X_{v+51}=274503575655622782423271.
\]
The second example \(r=18,Q=2\) has excess placements \([2,4]\), source
\(31735450925065713392025599\) and endpoint
\(372677202934389602550271\). The complete local trajectories were checked by iterated exact \(v_2(3X+1)\). They are **not** attached to licensed S129 roots, correct PI phase, canonical heights, prescribed ARR ancestry, one global shared reset path or a cycle. Consequently they delimit the **source-bound/full-word/terminal-reset test**, not full genuine selected compatibility.

**Execution and reproducibility:**

- Preregistered [run.md](run.md) before every program, with unchanged fixed cone, full word universe, bounded resources and both positive/negative evidence requirements.
- [dual_lowell.py](dual_lowell.py): Git blob \`413dc65fc006287af38fb8b2f707a1f2cee50e47\`, executed SHA-256 \`62953172a902d6b28e871211cec41b19f2ce6dcdeefe03fe0ae99f5caa4adf32\`. 372,635 cases, 45 Q/length groups, 6 positive source classes, exit 0; full raw log SHA-256 \`c48182f0efdfb9e651e215b3a542a18e2865dcbc12fb5811a93052d0519814ef\`.
- [dual_bridge51.py](dual_bridge51.py): Git blob \`de891da548d26b992440a89bf15dbc4df4cb6203\`, executed SHA-256 \`b30ebadd90bbef5fecae617f6f6314332c2635ec51340497647aa40b05f1eb23\`. 27,665 cases, 3 Q groups, zero candidates, exit 0; raw log SHA-256 \`17bab3bec5bd23764220a1bcd28c07dda97e40647536ffdffbdb99c7e0ef1bb3\`.
- [dual_sjc1.py](dual_sjc1.py): source-first cross-implementation of preceding SJC1 over \(52\)–\(63\), 323,954 cases, 36 Q groups, zero candidates, exit 0. Its committed log and limitations appear in the preceding section.
- All three were exact integer enumerations (no statistical frequencies, floating-point outcome gates, unbounded jobs or installations), with the preregistered command using \`python3 -S\`, 256-MiB virtual-memory and 60-second wall-time ceilings. Source-first residue arithmetic is deliberately a different implementation of the earlier sparse-defect SJC1 code, **not a second mathematical exclusion to add**.

### Relation to the hard original target

DS.4 alone never supplies a contradiction: the actual selected length could be \(\ell\le36\) with \(Q\) arbitrary, or \(37\le\ell\le63\) with **\(Q\ge3\)**. Every surviving case still must attach its complete actual word to its own exact phase, input/output R5 reset map, historical reset ancestry, actual ARR membership, shared paths and cyclic root. The accepted FR02 source/cell/stopping bounds and concurrent HC85 give other possibly stronger restrictions; those **must not** be multiplied as independent charges if they describe the same source information.

**First genuinely necessary successor:** derive a nonautomatic same-root weighted incidence upper bound on *this high-Q survivor* for \(37\le\ell\le63\), or prove the compulsory ARR selection forces \(\ell\le36\) and then attack that branch with a richer source/phase/word/path connector. The explicit \(\ell=36\) local integer witnesses show why no theorem following solely from (DS.3)+(DS.2) can exclude every Q≤2 block at all lengths: stronger genuine phase/height/genealogy or absolute head constraints are indispensable. Nothing here establishes a probability of integer cycles, fixed-row global exclusion or universal method complexity.
