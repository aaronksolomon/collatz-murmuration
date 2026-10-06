# PACG1/03 validation and publication receipt

Created 2026-10-05 (America/Los_Angeles). Continuing PACG1; token `PACG1-7b17961d-4e8c-4a61-96a6-b0e54d9b8cc8`.
Parent: [PACG1/03 integration delta](../2026-10-05-cr11-PACG1-03-int.md).
Old science baseline `69b2f398e7404b25520fcb32ecdde15b2452ebca`; new science cutoff `d46debef4d1b1ef9387aba15cda32385711c1ed3`.

## Scope fixed before execution

The working checkpoint at commit `1d2daeafcede11a5636a32b9b811f1ba4e784a57` permitted local JSON/schema/path/hash checks and tests of the read-only integration checker against temporary synthetic Git histories. Standard-library Python and Git only; fewer than 100 test assertions, no installation, network, Collatz search, mathematical regression, worker launch or real-checkout mutation. The publication does not represent any process as continuing after return.

## Actual execution

The checker compiled successfully with `python3 -m py_compile integration_check.py`.
The engineering suite was executed once from the directory containing both Python files:

```sh
python3 -m unittest -v test_integration_check
```

**Result: 18 tests passed, zero failures, zero errors.** These were engineering tests, not Collatz computations. No failed test was replaced, no retry was necessary, and no source research program was executed.

The preserved terminal output is:

```text
test_added_modified_deleted (test_integration_check.IntegrationChecks.test_added_modified_deleted) ... ok
test_bad_source_pin (test_integration_check.IntegrationChecks.test_bad_source_pin) ... ok
test_cannot_exempt_frozen_source (test_integration_check.IntegrationChecks.test_cannot_exempt_frozen_source) ... ok
test_clean_and_inherited_update (test_integration_check.IntegrationChecks.test_clean_and_inherited_update) ... ok
test_complete_delta_required (test_integration_check.IntegrationChecks.test_complete_delta_required) ... ok
test_cycle_dependency (test_integration_check.IntegrationChecks.test_cycle_dependency) ... ok
test_dirty_and_untracked (test_integration_check.IntegrationChecks.test_dirty_and_untracked) ... ok
test_exact_publication_exemption (test_integration_check.IntegrationChecks.test_exact_publication_exemption) ... ok
test_frozen_tree_pin (test_integration_check.IntegrationChecks.test_frozen_tree_pin) ... ok
test_hold_requires_reason (test_integration_check.IntegrationChecks.test_hold_requires_reason) ... ok
test_hold_stays_held (test_integration_check.IntegrationChecks.test_hold_stays_held) ... ok
test_inventory_tamper (test_integration_check.IntegrationChecks.test_inventory_tamper) ... ok
test_no_wildcard_agent_exemption (test_integration_check.IntegrationChecks.test_no_wildcard_agent_exemption) ... ok
test_path_traversal (test_integration_check.IntegrationChecks.test_path_traversal) ... ok
test_staged_deletion (test_integration_check.IntegrationChecks.test_staged_deletion) ... ok
test_unknown_dependency (test_integration_check.IntegrationChecks.test_unknown_dependency) ... ok
test_unknown_route (test_integration_check.IntegrationChecks.test_unknown_route) ... ok
test_unknown_status (test_integration_check.IntegrationChecks.test_unknown_status) ... ok

----------------------------------------------------------------------
Ran 18 tests in 0.949s

OK
```

## Local structure checks

The current TSV contains 75 unique changed peer paths, each with a 40-digit blob pin, change type, reading-coverage label and packet routing. The manifest has 18 unique integration packets. Source IDs, routes and dependencies resolve; the dependency graph is acyclic; held/partial packets name their remaining gates. The inherited claim-ID set used for this local structural check was A01–A12/G01–G02 from the already read parent manifest. This local schema test is not a fresh real-repository hash validation.

The engineering suite specifically checks committed additions/modifications/deletions; dirty, staged and untracked files; exact publication exemptions without a blanket PACG-name exemption; immutable source/tree pins; complete delta coverage; unsafe paths; unresolved/cyclic dependencies; unknown dispositions; and retention of review holds. A successful report still does not prove mathematical correctness or grant canonical promotion.

## Published bytes verified

GitHub returned the following blob hashes from the newly published artifact tree. They match the Git blob hashes calculated from the actual local bytes. The compact JSON formatting is intentional.

| Artifact | Git blob | SHA-256 |
|---|---|---|
| [delta-inventory.tsv](delta-inventory.tsv) | `1a515b6f1365d87f7f0bd5e2e22223c363cc8369` | `fe530287e6d4df9d14c589cddc1cdfb097367dd9d88afe57f91f257bbc601cd5` |
| [delta-manifest.json](delta-manifest.json) | `781c879cfbbd97296f3a476307d2cddf63e80191` | `eaffaeae81da806f2e15094d4145cd43c0f48afabd7850c0018f68c177a5170e` |
| [integration_check.py](integration_check.py) | `723c7807c4caead362363a796c41134e190d650c` | `a511f458df5d841572782847520c5b551edf19c614212733724e0a4adb07e089` |
| [test_integration_check.py](test_integration_check.py) | `f55949480312eec93da2a98ca06a85c4104444f8` | `69f84d6f97aac5c838a3a47660a85d19ebe84b066799d49ee7ff34b31ce02de4` |

The proof-audit and disposition text is in the parent handoff; the exact source/review pins are in the manifest and inventory. Review acceptance is claim-scoped. Metadata-only coverage is neither acceptance nor rejection of the whole source.

## Not executed / remaining integration gate

**The real-repository checker has not run against a full Collatz checkout here.** The runtime has no local Collatz checkout. Source content and revisions were obtained through GitHub connector reads. Codex must run:

```sh
P=docs/research/integer-admissibility/coordination/rounds/cr11/2026-10-05-cr11-PACG1-03-files
python3 "$P/integration_check.py" --repo . > /tmp/cr11-pacg-integration-plan.json
```

Exit 0 means the read-only provenance/delta check passed with no new CR11 changes; exit 2 means committed or working-tree changes require intake; exit 1 means invalid or unavailable validation inputs. No exit code constitutes proof acceptance. The output retains named repairs and review holds.

The earlier PACG 77-assertion mathematical fixture receipt and the newer OTTR/FALC evidence are reused as historical source records only. **No mathematical fixture panel was rerun in this update.** No canonical file, peer source, frozen direction or board was changed by PACG1/03.

State: **completed engineering validation / awaiting-resume with the parent handoff**.
