# QZNUM2 — independent fixed-scalar reproduction and saved-evidence comparison

Date: 2026-11-02 UTC. Reviewer and independent implementation author: internal QZNUM2, `/root/fixed_control_verifier`.

**Disposition: ACCEPT the registered fixed arithmetic.** The independently executed direct-term implementation passed all 60 of its scalar checks. Its frozen receipt agrees with the primary receipt on all 70 common exact fields and all 40 primary predicate groups. No discrepancy, program failure, changed domain, or research rerun occurred.

This disposition verifies proof constants. The mathematical applicability of the numerical-band map and canonical-rank transfer remains governed by their separate semantic reviews. No full-row exclusion, native witness, or all-state height cap is asserted.

## 1. Registration, source freeze and independence

The parent published and read back the registration at commit `4bf1dc9f1cb8b0ca65da82df4cc9b449fc2c914c`, blob `ac389f89e344f0051782b7343cb61ca8ab7ed17f`, before either research execution. The exact registration read by this run has SHA-256:

`15e381a1c6e92c34b4af464fa794a25f88329da959541d4086c995aca8429fda`.

The parent then confirmed publication and exact readback of the primary source at commit `3c1a89f0133b270ad9aaf4cc908683102e0bc6bd` and the independent source at commit `b8394e8a1ea0f9d8b12395e0e3be81e7985b9a93`, and explicitly released this one independent execution.

I authored and froze `verify_band_scalars_independent.py` without reading the primary implementation or results. Its canonical numerator is a direct sum of 6597 separately formed terms, unlike the registered primary Horner construction. I inspected the primary saved receipt only after the independent receipt and log were complete and hashed. I did not import either research checker for the subsequent comparison, and did not inspect the primary code.

The script pinned these analytic source hashes at execution:

| Source | SHA-256 |
|---|---|
| band-source-v2.md | `2aa69f491b7c0f804b07d9aacb517fc457517d51e3f8d2476b1cbe081b530b1b` |
| band-source-v3.md | `e8168df271a0e781e82177a72c08a55d095d8a7f2721675e4fbfbd4afee40bcd` |
| compression-source.md | `78685250cf64c0f8bdddcb277a0bc4b3cbdb0291ebf127762f0687975e10bef8` |

## 2. One execution and its resource record

The independent command was the registered `timeout 30s python .../verify_band_scalars_independent.py --output .../scalar-independent.json`, with stdout and stderr preserved together in `scalar-independent.log`.

| Item | Observed result |
|---|---:|
| Process exit status | 0 |
| Receipt status | PASS |
| Canonical summands | 6597 |
| Scalar Boolean checks | 60 |
| Native Collatz updates | 0 |
| Native roots enumerated | 0 |
| Native words enumerated | 0 |
| Maximum recorded integer magnitude | 10467 bits |
| Measured wall time | 0.06297696199908387 seconds |
| Measured CPU time | 0.059676366 seconds |
| Peak resident set | 12416 KiB |

The source enforced the registered 6597-summand, 100-check, less-than-32768-bit and 15-second compute limits. It also imposed a conservative 256 MiB address-space limit. Every checkpoint completed. There was one research start and no restart or corrected execution.

## 3. Verified constants

On the one registered row \((n,u,z)=(10456,6597,3859)\), both implementations agree on the canonical integer fingerprints and bit lengths. Encoding is SHA-256 of ASCII decimal digits followed by one LF.

| Integer | Bits | SHA-256 |
|---|---:|---|
| \(C\) | 10467 | `add426b1d114570c959dd1a2c9711389f120f3ac7fed9c01abc933664d466d66` |
| \(D=2^n-3^u\) | 10447 | `3dac38d46bdd7b8e2eeafc86f44c8622582c65fda55f8c13f7017af15c4ba171` |
| \(3^u\) | 10456 | `d1ee4fa4d9a5862497c9a84f83f3ce9df1a2cdb8f302906324a2481364b90005` |

The exact comparisons reproduce \(D>0\), coprimality, \(C/D<960484\),
\(\lceil(3^u-2^u)/D\rceil=605\), and \(\eta<1/604\). No floating logarithm is used as a proof input.

The C1 integer comparisons and both rational ceilings below 400 pass. The C4 identities give the count determinant \(-238\) and

\[
227(46,29)+14(1,1)=(10456,6597).
\]

The selected band specializations are:

| Registered stage | Input cap | Depth | Capacity used | High-visit floor | Advanced slots priced | Canonical cap |
|---|---:|---:|---:|---:|---:|---:|
| Revision 2 | 933143 | 7 | Per-word \(K=228,T=152\) | 673 | 641 | 927023 |
| Revision 3, source cells only | 933143 | 6 | 616 | 855 | — | — |
| Revision 3, shared images | 933143 | 5 | 1288 | 885 | 853 | 915479 |
| One explicit feedback | 915479 | 5 | 1263 | 889 | 857 | 915263 |
| Registered plateau check only | 915263 | 5 | 1263 | 889 | No further pricing pass | No further cap pass |

The depth-6 comparison is an intermediate bound and is not added to the selected depth-5 defect. The feedback was evaluated exactly once. The final plateau check evaluates only the already specified window inequality; it is not an iterative search.

All three price margins are strictly positive and agree exactly with the source:

\[
604A_{641}-33457=\frac{1099284}{4809213},
\]

\[
604A_{853}-44999=\frac{2835162}{4809213},
\]

\[
604A_{857}-45219=\frac{3119586}{4809213}.
\]

The feedback's 857 slots have minimum distinct-rank sum \(857\cdot922/2=395077\). The final exact strict root upper bound recorded by both receipts is

\[
\frac{1467233738953}{1603071},
\]

whose largest permitted integer in the native classes 7 and 11 modulo 12 is 915263.

The conservative proper-gap comparisons give \(d\le952\) from the old cap and \(d\le936\) from the final cap. The uniform actual proper endpoint cap is \(y\le916199\). These are proper-split conclusions; they do not create a second entrance in the full-first-hit alternative.

The registered nonfiring companion also passes:

\[
u-z-889=1849>0,
\qquad
(3\cdot3859+2\cdot1849)604
=9226100>9000009.
\]

This is an arithmetic check of the declared conservative nonfiring comparison, not an assertion of an attainable product inventory or native cycle. Its algebraic mechanism overlaps my separately authored capacity draft; this reproduction must not be cited as a noncoauthor semantic review of that mechanism.

## 4. Saved-data-only comparison

After freezing the independent result, `compare_band_scalar_receipts.py` read only the saved receipts. It compared all 70 common exact scalar, fraction, fingerprint and counter fields, and mapped all 40 primary Boolean predicate groups to the corresponding independent checks. The independent implementation records 60 checks because it separates several grouped predicates and adds explicit implementation and intermediate safeguards.

The two saved program records give:

| Counter | Primary, registered Horner construction | Independent direct-term construction |
|---|---:|---:|
| Canonical summands | 6597 | 6597 |
| Scalar Boolean checks | 40 | 60 |
| Maximum recorded integer bits | 10467 | 10467 |
| Native updates | 0 | 0 |
| Native root candidates | 0 | 0 |
| Native word candidates | 0 | 0 |

The two research executions therefore use the planned total of 13194 canonical summands. The saved-output comparison evaluates no additional canonical summands.

Exact fraction normalization also identifies equivalent presentations: for example, the feedback margin is stored reduced as \(1039862/1603071\), equal to the source's \(3119586/4809213\). The comparison reconstructs the primary's stored threshold ratios only from the independent receipt's saved cross-products and the already declared thresholds. It does not reconstruct \(C\), \(D\), a new capacity, or a native path.

**Comparison result: PASS; zero disagreements.** Timings, source hashes and implementation-specific check grouping are not required to match. Canonical integer encodings match in this wave; no representation exception is needed.

## 5. Frozen evidence

All paths below are in this owned QUARTZ2/04 files directory.

| Artifact | SHA-256 |
|---|---|
| verify_band_scalars_independent.py | `09403cc9b1afbb08f6420e082fc16bb29abb8ad17a92245fed4d33d579e10f13` |
| scalar-independent.json | `6bdbd2b760515efc7a9d7d89b4c98b865d6155f9672b5d51a537f9addd0fc8ea` |
| scalar-independent.log | `83d6001e068dae083409d8b0ace1d57acdb2796b44ee88ff0523c65c7fd0bca0` |
| scalar-primary.json | `f8b58c481e2ab4b0ddff0e6ac5603afdeedec29536db44e465336263dcf87018` |
| scalar-primary.log | `d4a838ba4e54ba48668ee9bedc5bdd34b015c81b5441a9a3ea4b74b64f276bb0` |
| compare_band_scalar_receipts.py | `34bff5f806557b9e2d46a39493723406abda411e42af92fe37feb6022553e028` |
| scalar-comparison.json | `323d14816a6874ff02dfa20843c32b6a26fb60a0a67b499f675748045b663c50` |
| scalar-comparison.log | `2e4cf1d919cf58bbbb993d34f84f0b094bc024f779aa1e3e04acf7b686a0fec7` |

The frozen semantic gap/feedback review is separately recorded in scratch as `qz04-gap-feedback-review.md`, SHA-256 `074aa19b8fd76fa75acd516dd171033222754c273ba514958778fc80a89e50ab`. The compression review is `qz04-compression-review.md`, SHA-256 `3056cc8787842cd1435c159902916b540493ef166d05d593ea7cd1d666fe0f7f`.

The registered numerical work is complete. No additional research execution is needed or authorized by this disposition.
