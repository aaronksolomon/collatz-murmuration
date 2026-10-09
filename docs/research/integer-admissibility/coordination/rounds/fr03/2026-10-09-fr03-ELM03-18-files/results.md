# FR03 ELM03/18 — exact rational clock graph, compact decision record

**Identity:** ELM03, 2026-10-09, original verified claim from /01.
**Status:** Author proof plus bounded exact computation; independent peer review pending.
**Execution:** One run of [clock.py](clock.py), exact Git blob \`e1b1a2f7b422aad101d2e6a8f6780b32510704f0\` (verified byte-identical to executed local source). Source SHA256 \`1951bafd2651fe33b3d61e94747049cb6023f01a11d64dc653e85f805392e413\`. [Preregistered run](run.md) published before computation.
**Source data:** exactly 38 frozen RLC38 certified new sources and the same 3 original BIRCH03/17 sources. No additional candidate, root, positive-word or cycle-generation loop. All decisions in the graph use rigorous rational intervals for \(P_s\) and \(\delta x\), not approximate floating point.

Output full pretty JSON SHA256 \`c338aaaa020934307425aed42df6c8047aca979dfe26589cd5bc4ae548a56b67\`, compact canonical JSON SHA256 \`13d69d74eb7d9f8633281cc7ebbfe9800048535f16f776cab600e0d9a373ee66\`, stdout SHA256 \`12e2cae9b16fe2103fcad27dad957421b0488c959c1b8c7a7076f65f14ddd58c\`.

| Root | Total fixed local sources | \( \lfloor\delta x\rfloor \) | Chronological pair safely necessary-compatible | Reversed | Too fast | Stronger convex-gap pair edges |
|---|---:|---:|---:|---:|---:|---:|
| A | 13 | 14,466,722,690 | 41 | 29 | 8 | 34 |
| B | 22 | 25,874,212,406 | 88 | 108 | 35 | 62 |
| C | 6 | 7,732,349,177 | 8 | 7 | 0 | 6 |

**Exact three-packet root-to-root fractional-clock chains:**

- Root A \(x=16098196493149089077939\): source phases \(1000,38531079682,59222476010\).
- Root C \(x=8604359057155670349563\): source phases \(1000,33100047697,90798102340\).

On both cases the two long internal interpacket gaps, the original prefix to phase946, and the last gap to formal phase \(u\) each pass **strict** legal-height scalar price bracketing: true prescribed clock increment lies inside \((c_{\rm lo},c_{\rm hi})\), \(c_{\rm lo}<4/3\), \(c_{\rm hi}>(T-2001)/6\) for long gaps. Original prefix has separately proved high price \(>106/6\). The actual packet windows, including their deterministic 54-edge integer ancestry, are locally integer-realized. The gaps are **fractional price mixtures, not actual integer trajectories**.

Root B: no full root-to-root chain passes this conservative **sufficient convex-gap test**. Longest open convex chain has five packets; longest two-endpoint **necessary-clock** chain four. Not a universal or genuine-cycle impossibility claim.

**Exact missing gates:** all four integer gap endpoint equations per selected triple, S129 head licensing of these scalar roots, compulsory original ARR-selected mass/witness membership, exact \(u\)-period seam and least positive odd period, and full \(\ell\le32\) selected branch. No density/likelihood extrapolation.

The complete mathematical proof/assumptions are in [ELM03/18-work](../2026-10-09-fr03-ELM03-18-work.md). Regenerate full JSON and every source-level fraction from the pinned code and /17 inputs.
