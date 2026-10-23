"""Trusted Lean lane assignments; loaded only from the infrastructure checkout.

Insertion order supplies dependency build order. New rounds add assignments here;
candidate manifests cannot alter ownership or branch identity.
"""

SOURCE = "lean/CollatzCandidates/Words.lean"
OWNERS = {
    "LWORD1": (SOURCE,),
    "LCYCLE1": ("lean/CollatzCandidates/Cycles.lean", "lean/CollatzCandidates/Rooting.lean"),
    "LARCH1": tuple(f"lean/CollatzCandidates/{name}.lean" for name in ("Profiles", "Quotient", "Endpoint")),
    "LREUSE1": tuple(
        f"lean/CollatzCandidates/{name}.lean" for name in ("Incoming", "IncomingAudit", "IncomingFixtures")
    ),
    "LCHECK1": (
        "lean/CollatzCandidates/Validation/WordsFixtures.lean",
        "lean/CollatzCandidates/Validation/ProfileFixtures.lean",
        "tools/check_acceptance.py",
        "tests/test_check_acceptance.py",
    ),
}
REQUIRED_PEERS = {
    "LWORD1": (),
    "LCYCLE1": ("LWORD1",),
    "LARCH1": ("LWORD1",),
    "LREUSE1": ("LWORD1",),
    "LCHECK1": ("LWORD1", "LARCH1"),
}
ALLOWED_PEERS = {agent: required for agent, required in REQUIRED_PEERS.items()}
ALLOWED_PEERS["LARCH1"] = ("LWORD1", "LCYCLE1")
ALLOWED_PEERS["LCHECK1"] = ("LWORD1", "LCYCLE1", "LARCH1", "LREUSE1")


OWNERS.update(
    {
        "LCYCLE2": OWNERS["LCYCLE1"],
        "LARCH2": OWNERS["LARCH1"],
        "LVERIFY2": ("lean/CollatzCandidates/Validation/EndpointFixtures.lean",),
    }
)
REQUIRED_PEERS.update(
    {
        "LCYCLE2": ("LWORD1",),
        "LARCH2": ("LWORD1",),
        "LVERIFY2": ("LWORD1", "LCYCLE2", "LARCH2"),
    }
)
ALLOWED_PEERS.update(
    {
        "LCYCLE2": ("LWORD1",),
        "LARCH2": ("LWORD1", "LCYCLE1", "LCYCLE2"),
        "LVERIFY2": ("LWORD1", "LCYCLE2", "LARCH2"),
    }
)
BRANCHES = {
    agent: f"{'lean02' if agent in {'LCYCLE2', 'LARCH2', 'LVERIFY2'} else 'lean01'}/{agent.lower()}" for agent in OWNERS
}
BUILD_ORDER = tuple(OWNERS)


def resolve_agent(value: str) -> str:
    """Accept a registered ID or its exact round/branch; reject wrong-round aliases."""
    normalized = value.lower()
    for agent, branch in BRANCHES.items():
        if normalized in (agent.lower(), branch):
            return agent
    raise ValueError("candidate init requires a registered agent or exact assigned branch")
