"""Editable example hypotheses for the MCC notebook and detached runner.

These are TEST CLAIMS, not asserted theorems. Pass this module's dotted name
as ProbeConfig(claims_module="tools.mcc_example_claims"). Preparation pins
this file's hash; prepare a fresh run after modifying predicates.
"""

from collatz.mcc import Claim

CLAIMS = (
    Claim(
        "Height-one exposure forces neutrality",
        premise=lambda ideal: ideal.exposed and max(ideal.H) == 1,
        allowed=lambda F: True,
    ),
    Claim(
        "Unit-carry control (excluded in the OAC-R13 strip)",
        premise=lambda ideal: ideal.phase == 0 and ideal.exposed,
        allowed=lambda F: F.mass == F.parent.row.D,
    ),
)
