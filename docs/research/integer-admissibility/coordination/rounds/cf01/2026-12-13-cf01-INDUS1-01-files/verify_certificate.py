"""Verify compact partial evidence without assuming candidate orbits terminate."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def polynomial_step(f: int) -> int:
    exponents = {i for i in range(f.bit_length()) if f & (1 << i)}
    if 0 not in exponents:
        return sum(1 << (i - 1) for i in exponents)
    product: set[int] = set()
    for i in exponents:
        for j in (0, 1, 2):
            power = i + j
            if power in product:
                product.remove(power)
            else:
                product.add(power)
    if 0 in product:
        product.remove(0)
    else:
        product.add(0)
    require(0 not in product, "Odd numerator not divisible by x")
    return sum(1 << (i - 1) for i in product)


def compact(raw: dict) -> dict:
    edges = dict(raw["edges"])
    cycle_states = {f for c in raw["cycles"] for f in c["states"]}
    kept = set(cycle_states)
    failures = []
    for outcome in raw["outcomes"]:
        f = outcome["seed"]
        visited: set[int] = set()
        if outcome["status"] == "resolved":
            while f not in cycle_states:
                require(f not in visited and f in edges, "Malformed resolved path")
                visited.add(f)
                kept.add(f)
                f = edges[f]
        else:
            bits = []
            while f != outcome["last"]:
                require(f not in visited and f in edges, "Malformed unresolved path")
                visited.add(f)
                bits.append(str(f & 1))
                f = edges[f]
            failures.append(outcome | {"word": "".join(bits), "last_degree": f.bit_length() - 1})
    return {
        "field": raw["field"],
        "multiplier_mask": raw["multiplier_mask"],
        "seeds": raw["seeds"],
        "outcomes": raw["outcomes"],
        "complete": raw["complete"],
        "edges": [[f, edges[f]] for f in sorted(kept)],
        "cycles": raw["cycles"],
        "failures": failures,
        "full_edge_count": len(edges),
        "maximum_degree_before_failure": raw["maximum_degree"],
        "limits": raw["limits"],
        "raw_certificate_sha256": hashlib.sha256((ROOT / "certificate.json").read_bytes()).hexdigest(),
    }


def main() -> None:
    compact_path = ROOT / "evidence.json"
    if compact_path.exists():
        data = json.loads(compact_path.read_text())
    else:
        data = compact(json.loads((ROOT / "certificate.json").read_text()))
        compact_path.write_text(json.dumps(data, indent=2) + "\n")
    require(data["field"] == "F2" and data["multiplier_mask"] == 7, "Wrong map")
    require(data["seeds"] == list(range(1, 128, 2)), "Wrong seed domain")
    outcomes = {r["seed"]: r for r in data["outcomes"]}
    require(len(outcomes) == len(data["outcomes"]), "Duplicate outcomes")
    attempted = list(outcomes)
    require(attempted == data["seeds"][:len(attempted)], "Wrong attempted prefix")
    edges = dict(data["edges"])
    require(len(edges) == len(data["edges"]), "Duplicate stored edges")
    for f, nxt in edges.items():
        require(f > 0 and polynomial_step(f) == nxt, f"Incorrect edge at {f}")
    cycle_labels: dict[int, int] = {}
    for cycle in data["cycles"]:
        states = cycle["states"]
        require(len(set(states)) == len(states), "Nonprimitive repeated cycle")
        require(states[0] == min(states) == cycle["representative"], "Noncanonical cycle")
        for i, f in enumerate(states):
            require(f in edges and edges[f] == states[(i + 1) % len(states)], "Cycle not closed")
            require(f not in cycle_labels, "Overlapping cycles")
            cycle_labels[f] = states[0]
        require(cycle["length"] == len(states), "Wrong length")
        require(cycle["odd_count"] == sum(f & 1 for f in states), "Wrong odd count")
        require(cycle["word"] == "".join(str(f & 1) for f in states), "Wrong parity word")
        require(cycle["minimum_degree"] == min(f.bit_length() - 1 for f in states), "Wrong minimum")
        require(len(states) == 2 * cycle["odd_count"], "Degree balance fails")
    reached = set(cycle_labels)
    resolved = 0
    for seed, outcome in outcomes.items():
        if outcome["status"] != "resolved":
            continue
        resolved += 1
        f = seed
        visited: set[int] = set()
        while f not in cycle_labels:
            require(f not in visited and f in edges, "Uncertified resolved path")
            visited.add(f)
            reached.add(f)
            f = edges[f]
        require(outcome["cycle"] == cycle_labels[f], "Wrong basin label")
    require(reached == set(edges), "Unused stored graph edges")
    failure_count = 0
    failure_steps = 0
    max_degree = max(f.bit_length() - 1 for f in edges)
    for failure in data["failures"]:
        failure_count += 1
        require(failure["status"] == "degree_limit", "Unhandled failure type")
        f = failure["seed"]
        visited: set[int] = set()
        for index, bit in enumerate(failure["word"]):
            require(f not in visited and f not in edges, "Failure joined known graph or repeated")
            require(f.bit_length() - 1 <= data["limits"]["degree"], "Cutoff should have fired earlier")
            require(str(f & 1) == bit, "Failure native word mismatch")
            visited.add(f)
            max_degree = max(max_degree, f.bit_length() - 1)
            f = polynomial_step(f)
            if (index + 1) % 1000 == 0:
                print(json.dumps({"verified_failure_steps": index + 1, "degree": f.bit_length() - 1}), flush=True)
        require(len(failure["word"]) == failure["new_steps"], "Wrong failed-step count")
        require(f == failure["last"], "Failure endpoint mismatch")
        require(f.bit_length() - 1 == failure["last_degree"] > data["limits"]["degree"], "Wrong degree cutoff")
        require(f not in visited and f not in edges, "Failure endpoint repeated")
        failure_steps += len(failure["word"])
        require(outcomes[failure["seed"]]["last"] == f, "Failure outcome mismatch")
    require(resolved + failure_count == len(outcomes), "Outcome not verified")
    require(len(edges) + failure_steps == data["full_edge_count"], "Full edge count mismatch")
    require(max_degree == data["maximum_degree_before_failure"], "Maximum degree mismatch")
    require(data["complete"] == (resolved == len(data["seeds"]) and not failure_count), "Completeness mislabeled")
    counts: dict[int, int] = {}
    for cycle in data["cycles"]:
        u = cycle["odd_count"]
        counts[u] = counts.get(u, 0) + 1
    output = {
        "saved_evidence_verified": True,
        "complete_seed_domain": data["complete"],
        "declared_seeds": len(data["seeds"]),
        "resolved_seeds": resolved,
        "unresolved_attempted_seeds": failure_count,
        "unattempted_seeds": len(data["seeds"]) - len(outcomes),
        "stored_graph_edges": len(edges),
        "replayed_failure_steps": failure_steps,
        "cycles": len(data["cycles"]),
        "cycle_counts_by_odd_count": counts,
        "arithmetic": "coefficient-set polynomial multiplication, independent of search shift/XOR",
    }
    (ROOT / "verification.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output), flush=True)


if __name__ == "__main__":
    main()
