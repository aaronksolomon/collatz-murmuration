# IA thrust workspace relocation 01

Date: 2026-09-15. Status: implemented structural reorganization, authorized by the user request to place research workspaces under the three adopted thrusts or a general group.

## Scope and ownership

The [adopted coverage map](IA-thrust-coverage.md) supplies the primary assignments. This continuation supersedes its initial physical-move deferral. Whole workspaces move together: theorem codes, mixed result files, proofs and local research contracts retain their identities. Placement is organizational; it neither adopts a new direction epoch nor splits theorem ownership.

`general/` holds cross-thrust laboratories, shared structures and independent signed-domain streams. Space-scale rigidity and adversarial pseudocycles belong here because their retained contracts have D/X/C consumers; their placement does not choose a new proof route. The plateau atlas uses its documented primary direct-exclusion consumer.

## Reviewed directory and dependency map

Paths below are relative to the IA root. Each row includes all descendants; nested ABC and selector workspaces retain their hierarchy.

| Former workspace | Current workspace |
|---|---|
| `order-apery-carry/` | `descent-completion/order-apery-carry/` |
| `relative-response/` | `descent-completion/relative-response/` |
| `signed-descent-polygon/` | `descent-completion/signed-descent-polygon/` |
| `cap-tower-first-return/` | `descent-completion/cap-tower-first-return/` |
| `green-envelope-shadowing/` | `descent-completion/green-envelope-shadowing/` |
| `root-word-zero-exclusion/` | `direct-exclusion/root-word-zero-exclusion/` |
| `actual-orbit-packing/` | `direct-exclusion/actual-orbit-packing/` |
| `word-floor-exclusion/` | `direct-exclusion/word-floor-exclusion/` |
| `central-bridge/` | `direct-exclusion/central-bridge/` |
| `constrained-rho-families/` | `direct-exclusion/constrained-rho-families/` |
| `catalan-cofactor-avoidance/` | `direct-exclusion/catalan-cofactor-avoidance/` |
| `prime-local-coordination/` | `direct-exclusion/prime-local-coordination/` |
| `wall-unification/` | `direct-exclusion/wall-unification/` |
| `reciprocal-band-norm/` | `direct-exclusion/reciprocal-band-norm/` |
| `abc/` | `direct-exclusion/abc/` |
| `ab-mechanical-obstruction-proof/` | `direct-exclusion/ab-mechanical-obstruction-proof/` |
| `selector-phase/` | `direct-exclusion/selector-phase/` |
| `sparse-zero-avoidance/` | `direct-exclusion/sparse-zero-avoidance/` |
| `fiberwise-rll/` | `direct-exclusion/fiberwise-rll/` |
| `plateau-polynomial-atlas/` | `direct-exclusion/plateau-polynomial-atlas/` |
| `target-fiber-testing/` | `certificate-closure/target-fiber-testing/` |
| `endpoint-image-tractability/` | `certificate-closure/endpoint-image-tractability/` |
| `cross-row-structure/` | `certificate-closure/cross-row-structure/` |
| `tractability-boundary/` | `certificate-closure/tractability-boundary/` |
| `borel-hall-categorification/` | `certificate-closure/borel-hall-categorification/` |
| `fixed-row-noncompression/` | `certificate-closure/fixed-row-noncompression/` |
| `resonant-extension/` | `general/resonant-extension/` |
| `resonant-transfer/` | `general/resonant-transfer/` |
| `space-scale-rigidity/` | `general/space-scale-rigidity/` |
| `adversarial-pseudocycle/` | `general/adversarial-pseudocycle/` |
| `tractable-row-atlas/` | `general/tractable-row-atlas/` |
| `negative-determinant-cycles/` | `general/negative-determinant-cycles/` |
| `signed-descent-noncoprime/` | `general/signed-descent-noncoprime/` |
| `cycle-10pow20-bound-proof/` | `general/cycle-10pow20-bound-proof/` |

The existing direct-exclusion `preimage-cover/` and `geometric-complexity/` workspaces remain intact, including the pre-existing uncommitted work. Descent and certificate intake ledgers retain their locations.

Program governance, canonical-results consolidation, common results/reference material, state packets, manuscript/release infrastructure and historical program archives remain at program level. These are shared infrastructure, not unassigned specialist research workspaces. Operational outputs stay under their existing `working_data/` owners.

## Preservation and consumers

- 34 top-level specialist workspaces and 643 files relocated; all seven nested ABC/selector roots move with their parent. The registry now contains 51 directory-only workspace roots, including the new general container.
- Existing protected hashes and append-only prefix checks are retained. Newly encountered frozen ledgers, packets and historical records receive baseline hashes and original-source locations. Their text is preserved, including historical links.
- Existing relocation destinations are flattened to their new homes; exact file moves and directory moves also resolve paths from immediately before this continuation. No redirect files or duplicate theorem sources are created.
- Maintained relative links, result-index targets, program/group navigation and literal paths in affected tools/tests are updated. Historical CSV identities and operational output paths remain unchanged.
- Shared imports stay explicit. Constituent workspace navigation receives no new IA epoch, priority or compute-gate dependencies.
- Manuscript source, release metadata, notebooks and raw outputs are unchanged. No PDF was rebuilt or newly tracked.

## Historical references

Use `tools/ia_layout.py --resolve OLD_PATH` for a historical repository path. For an unchanged historical Markdown source, use `tools/ia_layout.py --resolve SOURCE --link RELATIVE_TARGET`; the registry preserves its original parent. Historical links need the resolver when their original relative locations no longer match the current hierarchy.

## Verification

The local migration inventory and baseline are under `working_data/ia-reorg/thrust-move/`; its verification report records file preservation, link and resolver checks, and focused tests. The tracked [layout registry](IA-layout.json) supplies the durable move map without requiring that backup.

The pre-move layout check already reported a protected-hash mismatch for `manuscript-v5/source/manuscript-review.md`. This reorganization preserves that file exactly as received; it does not accept a new hash or revert the user file. No research probe, full test suite, external model, commit or publication is part of this operation.

Completed checks: zero migration-specific file/link/resolver issues; all 1,006 frozen files present in the pre-move repository inventory match their received bytes, and the registry checks the remaining local-only records where present. All mathematical display blocks in existing research documents are unchanged. The 38 focused test files produced 185 passes and one failure: Packet 11 deterministic-build equality. That same failure was reproduced in the untouched pre-move baseline. Python consumer parsing and `git diff --check` pass. The only layout violation remains the pre-existing manuscript-review hash mismatch noted above.

## Group name clarification — 2026-09-15

The group originally created as `general/` is now `shared-research/`. It holds cross-thrust structures and laboratories, shared bounds, and independent signed-domain research. The three closure-thrust names remain `descent-completion/`, `direct-exclusion/` and `certificate-closure/`. This is a naming refinement; the ownership map and research scope above are unchanged. Maintained links and path consumers use the new name; the layout registry resolves both earlier path generations. Frozen records retain their received bytes.
