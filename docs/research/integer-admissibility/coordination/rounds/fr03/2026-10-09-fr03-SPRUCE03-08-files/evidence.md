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
