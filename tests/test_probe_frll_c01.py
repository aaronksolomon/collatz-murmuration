"""Focused tests for the FRLL-C0/C1 endpoint-return probe."""

from tools.audit_frll_c01 import direct_rho_profile, frobenius_coordinate, positive_cell_mass
from tools.probe_constrained_rho_floor_loss import canonical_ab_bridge, rooted_from_bridge
from tools.probe_eis_collision_circuits import iter_legal_bridges
from tools.probe_frll_c01 import (
    Vertex,
    _path_witness,
    audit_transfer,
    compute_sink_ranks,
    ideal_relation,
    root_transport_unit,
    shortest_path,
)
from tools.probe_ia11_endpoint_audit import flat_endpoint, ideal_from_bridge, inverse_knight_unit
from tools.probe_local_ladder_chain_charging import balanced_canonical
from tools.probe_rll_exchange_convexity import rho_profile_gap


def _small_graph() -> tuple[tuple[Vertex, ...], tuple[tuple[int, ...], ...], int]:
    u, z, modulus = 4, 3, 47
    alpha = inverse_knight_unit(u, z, modulus)
    row_unit = -6 * (alpha - 1) * pow(2, -(u + z), modulus) % modulus
    vertices: list[Vertex] = []
    for profile_index, bridge in enumerate(iter_legal_bridges(u, z), start=1):
        rooted = rooted_from_bridge(bridge, z)
        canonical = canonical_ab_bridge(rooted)
        ideal = ideal_from_bridge(u, z, bridge)
        endpoint = flat_endpoint(ideal, alpha=alpha, modulus=modulus)
        rho_values = rho_profile_gap(canonical.necklace)
        assert canonical.rho_min == min(rho_values)
        rho_canonical = rho_values[canonical.root_index]
        assert row_unit * rho_canonical % modulus == endpoint
        vertices.append(
            Vertex(
                vertex_id=len(vertices),
                profile_index=profile_index,
                necklace=canonical.necklace,
                root_index=canonical.root_index,
                rooted_g=rooted,
                bridge=bridge,
                ideal=ideal,
                rho_values=rho_values,
                rho_min=min(rho_values),
                rho_canonical=rho_canonical,
                end_residue=rho_canonical % modulus,
                flat_endpoint=endpoint,
            )
        )
    by_necklace = {vertex.necklace: vertex.vertex_id for vertex in vertices}
    adjacency: list[set[int]] = [set() for _ in vertices]
    for vertex in vertices:
        for donor, gap in enumerate(vertex.necklace):
            if gap == 0:
                continue
            audit = audit_transfer(vertex.necklace, donor, modulus)
            if audit.improves:
                adjacency[vertex.vertex_id].add(by_necklace[audit.target])
    sink_id = by_necklace[balanced_canonical(u, z)]
    return tuple(vertices), tuple(tuple(sorted(children)) for children in adjacency), sink_id


def test_root_transport_and_rll_transfer_identities() -> None:
    gaps = (0, 2, 1, 0)
    modulus = 47

    values = rho_profile_gap(gaps)
    assert direct_rho_profile(gaps) == values
    for source in range(len(gaps)):
        for target in range(len(gaps)):
            unit = root_transport_unit(gaps, source, target, modulus)
            assert unit * values[source] % modulus == values[target] % modulus

    for donor, gap in enumerate(gaps):
        if gap:
            audit = audit_transfer(gaps, donor, modulus)
            assert sum(audit.target) == sum(gaps)
            assert audit.local_delta % modulus != 0


def test_direct_positive_cell_mass_matches_prime_row_atoms() -> None:
    assert frobenius_coordinate(1, u=13, z=8) == (3, 8)
    assert positive_cell_mass(1, u=13, z=8) == 69_984
    assert sum(positive_cell_mass(cell, u=13, z=8) for cell in (22, 30, 33, 38, 46)) == 69_984


def test_small_coprime_graph_has_unique_sink_and_exact_ranks() -> None:
    vertices, adjacency, sink_id = _small_graph()
    sinks = tuple(index for index, children in enumerate(adjacency) if not children)

    assert len(vertices) == 5
    assert sinks == (sink_id,)
    depths, shortest = compute_sink_ranks(vertices, adjacency, sink_id)
    assert depths[sink_id] == shortest[sink_id] == 0
    assert all(depth >= shortest >= 0 for depth, shortest in zip(depths, shortest, strict=True))


def test_shortest_path_and_ideal_relation_are_typed() -> None:
    adjacency = ((1, 2), (3,), (3,), ())

    path, reached = shortest_path(adjacency, 0, 3)
    assert path in {(0, 1, 3), (0, 2, 3)}
    assert reached == 4
    assert shortest_path(adjacency, 3, 0) == (None, 1)
    assert ideal_relation(frozenset({1}), frozenset({1, 2})) == "left_proper_subset"
    assert ideal_relation(frozenset({1}), frozenset({2})) == "incomparable"


def test_multistep_return_witness_transports_every_edge() -> None:
    gaps_path = (
        (0, 0, 0, 0, 0, 4),
        (0, 0, 0, 0, 1, 3),
        (0, 0, 0, 1, 0, 3),
    )
    modulus = 5
    vertices: list[Vertex] = []
    for vertex_id, gaps in enumerate(gaps_path):
        canonical = canonical_ab_bridge(gaps)
        rho_values = rho_profile_gap(gaps)
        rho_canonical = rho_values[canonical.root_index]
        vertices.append(
            Vertex(
                vertex_id=vertex_id,
                profile_index=vertex_id + 1,
                necklace=gaps,
                root_index=canonical.root_index,
                rooted_g=canonical.rooted_g,
                bridge=canonical.bridge,
                ideal=ideal_from_bridge(6, 4, canonical.bridge),
                rho_values=rho_values,
                rho_min=min(rho_values),
                rho_canonical=rho_canonical,
                end_residue=rho_canonical % modulus,
                flat_endpoint=0,
            )
        )
    path = (0, 1, 2)
    donors: dict[tuple[int, int], tuple[int, ...]] = {}
    for source_id, target_id in zip(path, path[1:]):
        source = vertices[source_id]
        matching = tuple(
            donor
            for donor, gap in enumerate(source.necklace)
            if gap
            and audit_transfer(source.necklace, donor, modulus).improves
            and audit_transfer(source.necklace, donor, modulus).target
            == vertices[target_id].necklace
        )
        donors[(source_id, target_id)] = matching

    assert all(donors.values())
    assert vertices[path[0]].end_residue == vertices[path[-1]].end_residue
    witness = _path_witness(
        pair_index=1,
        path=path,
        vertices=vertices,
        edge_donors=donors,
        modulus=modulus,
    )

    assert witness["path_length"] == 2
    assert witness["canonical_delta_sum_mod_d"] == 0
    assert len(witness["edge_ledger"]) == 2
