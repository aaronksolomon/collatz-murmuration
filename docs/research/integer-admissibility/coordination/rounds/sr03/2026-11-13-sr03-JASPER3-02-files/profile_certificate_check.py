"""Exact, standard-library checker for the preregistered profile evidence."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
U = 6597
TYPES = [(a, b, ell) for a in (0, 1) for b in (0, 1) for ell in range(1, 13)]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def strict(value: Fraction) -> int:
    return (value.numerator - 1) // value.denominator


def capacities(m: int) -> dict[str, int]:
    limits = {}
    for j in range(1, 12):
        limits[f"L{j}"] = min(
            strict(Fraction(m, 3 ** (j + 1)) + Fraction(4 * (j + 1), 3)),
            strict(Fraction(m, 4 * 3**j) + 2 * (j + 1)),
            strict(Fraction(8 * m + 1, 36 * 3**j) + Fraction(6 * j + 7, 3)),
        )
        limits[f"W{j}"] = strict(Fraction(58 * m - 11, 432 * 3**j) + 4 * (j + 3))
    for r in range(1, 13):
        limits[f"E{r}"] = strict(Fraction(8 * m + 1, 36 * 3 ** (r + 1)) + Fraction(6 * r + 7, 3))
    limits["q_positive"] = -1
    return limits


def column(name: str, kind: tuple[int, int, int] | None) -> int:
    if name == "q_positive":
        return 0 if kind is None else -1
    if kind is None:
        return 0
    a, b, ell = kind
    index = int(name[1:])
    if name[0] == "L":
        return max(0, ell - index)
    if name[0] == "W":
        return max(0, ell - index) - (b if ell > index else 0)
    if name[0] == "E":
        return int(a == 0 and ell >= index)
    raise ValueError("Unknown capacity name")


def check_dual(dual: dict, limits: dict[str, int]) -> int:
    weights = {key: Fraction(value) for key, value in dual["lambda"].items()}
    total_weight = Fraction(dual["nu"].get("total", "0"))
    flow_weight = Fraction(dual["nu"].get("flow", "0"))
    require(set(weights) <= set(limits), "Unknown dual inequality")
    require(set(dual["nu"]) <= {"total", "flow"}, "Unknown dual equality")
    require(all(value <= 0 for value in weights.values()), "Dual sign violation")
    for j, kind in enumerate(TYPES + [None]):
        if kind is None:
            h_coeff, total_coeff, flow_coeff = 1, 1, 0
        else:
            a, b, ell = kind
            h_coeff, total_coeff, flow_coeff = 1 + b, ell + 1 + b, b - a
        lhs = sum(value * column(name, kind) for name, value in weights.items())
        lhs += total_weight * total_coeff + flow_weight * flow_coeff
        slack = Fraction(h_coeff) - lhs
        require(slack >= 0, f"Dual coefficient violation in variable {j}")
        require(str(slack) == dual["coefficient_slack"][j], "Incorrect reported coefficient slack")
    lower = sum(weights[key] * limits[key] for key in weights) + total_weight * U
    require(lower == Fraction(dual["lower_bound"]), "Incorrect dual lower bound")
    integer_bound = -((-lower.numerator) // lower.denominator)
    require(integer_bound == dual["integer_floor"], "Incorrect integer rounding")
    return integer_bound


def check_witness(witness: dict, limits: dict[str, int], case: str) -> dict:
    counts = witness["counts"]
    require(len(counts) == 49 and all(type(v) is int and v >= 0 for v in counts),
            "Invalid integer counts")
    order = witness["edge_order"]
    require(bool(order), "Empty cyclic profile")
    require(all(type(v) is int and 0 <= v < 48 for v in order), "Invalid edge labels")
    frequency = Counter(order)
    require(all(frequency[j] == counts[j] for j in range(48)), "Euler counts differ from histogram")
    require(witness["R"] == counts[-1], "High-excess mismatch")
    low = [TYPES[j][2] for j in order]
    high = [1 + TYPES[j][1] for j in order]
    extra_pos = witness["extra_high_edge_position"]
    if counts[-1]:
        require(type(extra_pos) is int and 0 <= extra_pos < len(high), "Invalid excess location")
        require(high[extra_pos] == 2, "Excess attached to singleton")
        high[extra_pos] += counts[-1]
    for i, edge in enumerate(order):
        incoming = int(high[i - 1] >= 2)
        outgoing = int(high[i] >= 2)
        require((incoming, outgoing) == TYPES[edge][:2], "Incoming/outgoing phase mismatch")
    q, h = len(low), sum(high)
    require(sum(low) + h == U, "Wrong total odd-state count")
    require(witness["q"] == q and witness["h"] == h, "Wrong reported q or h")
    if case == "singleton":
        require(all(k == 1 for k in high), "Not singleton-only")
    elif case == "nonsingleton":
        require(all(k >= 2 for k in high), "Not nonsingleton-only")
    else:
        require(any(k == 1 for k in high) and any(k >= 2 for k in high), "Not mixed")
    observed = {"q_positive": -q}
    for j in range(1, 12):
        observed[f"L{j}"] = sum(max(0, ell - j) for ell in low)
        observed[f"W{j}"] = sum(max(0, ell - j) - int(ell > j and high[i] >= 2)
                                 for i, ell in enumerate(low))
    for r in range(1, 13):
        observed[f"E{r}"] = sum(int(ell >= r and high[i - 1] == 1) for i, ell in enumerate(low))
    require(observed == witness["observables"], "Reported observables differ from cyclic word")
    require(all(observed[key] <= limits[key] for key in limits), "Cyclic capacity violation")
    for p in range(2, 7):
        functional = observed[f"W{2*p-1}"] + sum(observed[f"E{r}"] for r in range(p + 1, 2 * p))
        defect = sum(max(p - ell, 0) for ell in low)
        defect += sum(int(high[i] >= 2 and ell <= 2 * p - 1) for i, ell in enumerate(low))
        defect += sum(int(high[i - 1] >= 2) * min(p - 1, max(2 * p - 1 - ell, 0))
                      for i, ell in enumerate(low))
        require(functional == U - (p + 1) * h + p * counts[-1] + defect,
                "Two-boundary identity failed on saved cyclic witness")
    return {"h": h, "q": q, "R": counts[-1], "verified_capacities": len(limits),
            "episode_types": len(witness["nonzero"])}


def main() -> None:
    evidence = json.loads((ROOT / "profile_capacity_results.json").read_text())
    require(evidence["domain"]["minimum_caps"] == [915263, 895675], "Unexpected domain")
    require(evidence["domain"]["u"] == U and evidence["domain"]["variable_count"] == 49,
            "Unexpected size")
    require(set(evidence["cases"]) == {"915263", "895675"}, "Missing or expanded cap cases")
    for name in ("profile_capacity_probe.py", "profile_certificate_check.py"):
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == evidence["sha256"][name],
                f"Code hash changed: {name}")
    report = {"status": "exact_checks_passed", "cases": {}}
    for cap_text, data in evidence["cases"].items():
        limits = capacities(int(cap_text))
        require(limits == data["capacities"], "Capacity table mismatch")
        summary = {"integer_lower_bound": None, "witnesses": {}}
        dual = data["lp"].get("exact_dual")
        if dual is not None:
            summary["integer_lower_bound"] = check_dual(dual, limits)
        for case, output in data["integer_cases"].items():
            if "witness" in output:
                summary["witnesses"][case] = check_witness(output["witness"], limits, case)
        possible = [w["h"] for w in summary["witnesses"].values()]
        summary["certified_projection_optimum"] = (
            min(possible) if possible and min(possible) == summary["integer_lower_bound"] else None
        )
        report["cases"][cap_text] = summary
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
