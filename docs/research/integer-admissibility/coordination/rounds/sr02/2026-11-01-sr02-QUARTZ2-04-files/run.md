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
