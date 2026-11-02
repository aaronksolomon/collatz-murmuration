# QUARTZ2/04 — Fixed-scalar verification registration

Date: 2026-11-01, America/Los_Angeles. Actual maintainer invocation under direction03 authorizes bounded proof-directed arithmetic. This record is to be published before either research execution. No execution has occurred at registration.

## Scientific purpose and frozen scope

Verify the exact scalar specializations of the numerical-band/canonical-deficit proofs. The analytic results and predicted bounds were already derived before this check; this is independent proof-constant verification, not a blinded discovery experiment. The complete mathematical sources are band-source-v2.md (SHA256 2aa69f491b7c0f804b07d9aacb517fc457517d51e3f8d2476b1cbe081b530b1b), band-source-v3.md (e8168df271a0e781e82177a72c08a55d095d8a7f2721675e4fbfbd4afee40bcd), and compression-source.md (78685250cf64c0f8bdddcb277a0bc4b3cbdb0291ebf127762f0687975e10bef8). The one explicit logical-feedback corollary is in main Entry5.3; its exact formulas are also fixed below.

This domain contains ONE row (n,u,z)=(10456,6597,3859), old caps960407 and933143, and only the explicitly specified intermediate caps915479 and915263. There is no root population, native word population, orbit execution, depth search, or adaptive height/horizon expansion.

### Fixed predicates and outputs

1. Row content/coprimality; exact D=2^n-3^u; canonical C=sum_{j=0}^{u-1}3^(u-1-j)2^floor(nj/u). Reproduce C/D<960484 and ceil((3^u-2^u)/D)=605, hence eta<1/604. Record bit lengths and SHA256 of exact C,D,3^u (decimal digits followed by LF); no float is a proof input.
2. Short-hit comparisons: 2^19<3^12, 80*3^12>81*2^19, 40*2^46>41*3^29, 2^64<3^41, 1160/3<400, 128000/363<400; and 29*n-46*u=-238, 227*(46,29)+14*(1,1)=(n,u).
3. Adopted Q=2^485/3^306 satisfies (Q-1)960407<983. The old-cap comparison 983*933143<956*960407 and four-unit floor give d<=952. The final-cap comparison 983*915263<940*960407 gives d<=936 and y<=916199. These use the displayed conservative Q comparison; do not search for a tighter gap.
4. Revision2: b7 dyadic modulus4096, K228, T152, h673; threshold c925000 with gap980 gives fewer than33 exceptional ranks. Price A_641=641/12+7*641*706/(243*6597); verify its stated rational excess over33457/604 and the native residue ceiling927023.
5. Revision3 intermediate source-cell check ONLY at b6: bound1894958/3072<617 gives L<=616,h>=855. This is not an additional loss.
6. Revision3 selected shared-image check ONLY at b5: 933143/729+8 gives L<=1288,h>=885. Threshold c914000 with gap952 gives fewer than33 exceptional ranks. Price A_853=853/12+7*853*918/(243*6597); verify 604*A_853-44999=2835162/4809213 and native ceiling915479.
7. ONE logical feedback at the SAME b5: using cap915479 gives L<=1263,h>=889. Price A_857=857/12+7*857*922/(243*6597); verify 604*A_857-45219=3119586/4809213 and native ceiling915263. Evaluate the same displayed L bound at915263 only to confirm no additional integer h change; do not iterate other tests or extend a domain.
8. Nonfiring companion: with h889 the incoming-gap/product ceiling has positive coefficients z=3859 and u-z-h=1849. Verify [3*3859+2*1849]*604>9000009. This checks the already derived conservative all-height nonfiring comparison; it does not claim exact-product or native-cycle feasibility.

Only these inputs, formulas and comparisons are in scope. A source may group elementary subcomparisons into its own receipt structure. The common comparison objects are exact integers/fractions, booleans, the native residue ceilings, and the canonical hashes; implementation timings and source hashes need not match.

## Commands, independent implementations and limits

Primary command, executed once after publication of this registration and both sources:

```text
timeout 30s python /workspace/scratch/760141ad51ea/sr02-quartz2/repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/check_band_scalars.py --output /workspace/scratch/760141ad51ea/sr02-quartz2/repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/scalar-primary.json
```

Independent command, also once, released explicitly after its source is frozen/published:

```text
timeout 30s python /workspace/scratch/760141ad51ea/sr02-quartz2/repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/verify_band_scalars_independent.py --output /workspace/scratch/760141ad51ea/sr02-quartz2/repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-04-files/scalar-independent.json
```

The primary implementation forms C by forward Horner accumulation. The independent author should use a separately written direct-term construction or another independently justified algorithm, without reading primary source/results before its own source is frozen. Python standard library only; exact integers and fractions; no installs, network jobs, Lean, Lake or formal compilation.

Per implementation: at most6597 canonical summands, one fixed row, at most100 scalar boolean checks, integer magnitudes below32768 bits, at most15 seconds measured compute time and external30-second hard timeout. Each starts once; the combined planned execution has at most13194 canonical summands and zero native Collatz updates. No automatic rerun on failure. Routine file/hash/readback and saved-output comparison do not create a new scientific domain.

## Predictions, adverse outcomes and preservation

Predicted result: all specified predicates pass, both implementations agree on exact proof constants and hashes, and the final logical-feedback ceiling is915263 with h>=889 and proper y<=916199. This would verify arithmetic only; it does not replace the independent semantic proofs or claim row exclusion.

Adverse outcomes: any false predicate, disagreement, timeout, bit-limit breach or malformed output suspends ONLY its dependent scalar conclusion pending diagnosis. Preserve partial outputs and logs. No automatic changed depth, cap, numerical population or rerun is authorized by a failure. A corrected program requires an explicit appended correction and bounded new registration before further execution.

Preserve both source files, stdout/stderr logs, full compact exact receipts, source hashes, counters, exit statuses and a saved-output comparison. Integer fingerprints are reproducible from the fixed formulas and encoding above. Append actual outcomes here after the two executions; do not overwrite this registration.

## Outcome — both registered executions complete

The registration was published and read back before either execution: commit `4bf1dc9f1cb8b0ca65da82df4cc9b449fc2c914c`, blob `ac389f89e344f0051782b7343cb61ca8ab7ed17f`, initial registration SHA-256 `15e381a1c6e92c34b4af464fa794a25f88329da959541d4086c995aca8429fda`. The exact commands above each ran once after both sources were published. There was no failed, censored, corrected or repeated research execution and no change of domain.

| Recorded quantity | Primary Horner implementation | Independent direct-term implementation |
|---|---:|---:|
| Exit status / result | 0 / PASS | 0 / PASS |
| Canonical summands | 6597 | 6597 |
| Scalar Boolean checks | 40 | 60 |
| Maximum integer magnitude | 10467 bits | 10467 bits |
| Native updates / roots / words enumerated | 0 / 0 / 0 | 0 / 0 / 0 |
| Measured wall time | 0.010189013999479357 seconds | 0.06297696199908387 seconds |

The combined executions used13194 canonical summands and remained within every registered limit. The independent source was frozen without access to the primary source or results; its receipt and log were saved before the primary saved receipt was inspected. The different check counts reflect different predicate grouping and extra implementation safeguards, not disagreement.

The saved-data-only comparison passed: all70 common exact fields and all40 primary predicate groups agree. It imported neither research checker and evaluated no new canonical summands, native path, capacity domain or cap iteration. The exact final bounds are h>=889, m<=c<=915263, proper d<=936 and y<=916199. The one registered plateau check retains L_5<=1263 and h>=889; no further pricing pass was performed. The source-cell depth6 bound is an intermediate comparison and is never added to the selected depth5 deficit.

The complete independent reproduction and comparison disposition is [scalar-review-qznum2.md](scalar-review-qznum2.md). These checks verify arithmetic; the separate band, compression and gap/feedback reviews establish the semantic scope. No result is claimed to supply a native cycle or exclude the full row.

### Preserved sources and raw evidence

| Artifact | SHA-256 |
|---|---|
| [check_band_scalars.py](check_band_scalars.py) | `b31ecd88f9c1323e4472e778e98fa24424000ef6ea2f6936f45f89bb5963861b` |
| [verify_band_scalars_independent.py](verify_band_scalars_independent.py) | `09403cc9b1afbb08f6420e082fc16bb29abb8ad17a92245fed4d33d579e10f13` |
| [scalar-primary.json](scalar-primary.json) | `f8b58c481e2ab4b0ddff0e6ac5603afdeedec29536db44e465336263dcf87018` |
| [scalar-primary.log](scalar-primary.log) | `d4a838ba4e54ba48668ee9bedc5bdd34b015c81b5441a9a3ea4b74b64f276bb0` |
| [scalar-independent.json](scalar-independent.json) | `6bdbd2b760515efc7a9d7d89b4c98b865d6155f9672b5d51a537f9addd0fc8ea` |
| [scalar-independent.log](scalar-independent.log) | `83d6001e068dae083409d8b0ace1d57acdb2796b44ee88ff0523c65c7fd0bca0` |
| [compare_band_scalar_receipts.py](compare_band_scalar_receipts.py) | `34bff5f806557b9e2d46a39493723406abda411e42af92fe37feb6022553e028` |
| [scalar-comparison.json](scalar-comparison.json) | `323d14816a6874ff02dfa20843c32b6a26fb60a0a67b499f675748045b663c50` |
| [scalar-comparison.log](scalar-comparison.log) | `2e4cf1d919cf58bbbb993d34f84f0b094bc024f779aa1e3e04acf7b686a0fec7` |
| [scalar-review-qznum2.md](scalar-review-qznum2.md) | `4c549e54c5418f048eed4e3913db3bc3ce7dad3f6e0448f85db2d32fc3aee7f2` |

The primary source publication is commit `3c1a89f0133b270ad9aaf4cc908683102e0bc6bd`, blob `7992786c416fed2fd7caed2e328bcd8a2870e86f`. The independent source publication is commit `b8394e8a1ea0f9d8b12395e0e3be81e7985b9a93`, blob `ef46f946eb34a1eb79b164a8c01c62e50eb2d2b9`. Both were read back exactly before release.

Canonical integers use decimal ASCII plus one LF. Both outputs agree on C SHA-256 `add426b1d114570c959dd1a2c9711389f120f3ac7fed9c01abc933664d466d66`, D SHA-256 `3dac38d46bdd7b8e2eeafc86f44c8622582c65fda55f8c13f7017af15c4ba171`, and 3^u SHA-256 `d1ee4fa4d9a5862497c9a84f83f3ce9df1a2cdb8f302906324a2481364b90005`.

This closes the registered numerical work. Subsequent source, hash, document, link and publication checks are not research re-execution. No further numerical run or automatic domain extension is planned.
