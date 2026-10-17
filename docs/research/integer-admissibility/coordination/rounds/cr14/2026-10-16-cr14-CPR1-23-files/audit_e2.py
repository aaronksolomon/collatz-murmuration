"""Independent finite E2 audit: direct odd replay and elimination in root coordinates.

Does not import MINK's producer. Its grid enumerates ordinary odd roots directly;
the third root is solved from the affine moment equation, not native indices.
All audit work is included in the existing E2 allocation.
"""

import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path

PAIRS = 0
TRANSITIONS = 0
REPLAY_ROOTS = set()


def require(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=4096)
def direct_grid(word, bound, root_cap, fixed):
    global TRANSITIONS
    rows = {}
    roots = [fixed] if fixed is not None else range(1, root_cap + 1, 2)
    for root in roots:
        REPLAY_ROOTS.add((word, root))
        require(len(REPLAY_ROOTS) <= 2048, "independent input-root cap")
        x = root
        states = []
        for expected in word:
            states.append(x)
            value, exponent = 3 * x + 1, 0
            while value % 2 == 0:
                value //= 2
                exponent += 1
            TRANSITIONS += 1
            require(TRANSITIONS <= 200000, "independent transition cap")
            if exponent != expected:
                break
            x = value
        else:
            if max(*states, x) <= bound:
                rows[root] = (tuple(states), x)
    return rows


def domains(config):
    if config["mode"] == "presets":
        yield from config["cases"]
        return
    family = config["family"]
    words = sorted({w for length in family["block_lengths"] for w in product(family["exponents"], repeat=length)})
    for triple in product(words, repeat=3):
        yield {
            "name": "family:" + "|".join(",".join(map(str, word)) for word in triple),
            "slots": [{"word": list(word), "start": None} for word in triple],
            "selected_joins": [0, 1, 2],
        }


def phase_caps(case, config):
    word = [e for slot in case["slots"] for e in slot["word"]]
    n, u = sum(word), len(word)
    determinant = 2**n - 3**u
    cap = config["max_state"]
    if case.get("cap_mode", config.get("cap_mode")) != "canonical":
        return [cap] * u, determinant
    require(determinant > 0, "canonical determinant")
    rho = sum(3 ** (u - 1 - t) * 2 ** (n * t // u) for t in range(u))
    cumulative = 0
    result = []
    for t, e in enumerate(word):
        height = n * t // u - cumulative
        require(height >= 0, "canonical height")
        upper = rho if t == 0 else rho * 2 ** (height + 1)
        result.append(min(cap, (upper - 1) // determinant))
        cumulative += e
    return result, determinant


def exact_fiber(case, config):
    global PAIRS
    slots = case["slots"]
    caps, determinant = phase_caps(case, config)
    grids, position = [], 0
    for slot in slots:
        word = tuple(slot["word"])
        terminal_cap = (
            caps[(position + len(word)) % len(caps)] if config.get("terminal_canonical_cap") else config["max_state"]
        )
        grid = {
            root: terminal
            for root, (states, terminal) in direct_grid(
                word, config["max_state"], caps[position], slot.get("start")
            ).items()
            if all(x <= cap for x, cap in zip(states, caps[position:]))
            and terminal <= terminal_cap
            and (slot.get("start") is None or root == slot["start"])
        }
        grids.append(grid)
        position += len(word)
    physical = prod(map(len, grids))
    if not physical or determinant <= 0:
        return physical, 0, {}, grids
    free = [i for i, slot in enumerate(slots) if slot.get("start") is None]
    require(len(free) == 3, "three free roots")
    a, b, c = free
    word = slots[c]["word"]
    p, multiplier, offset, prefix = 2 ** sum(word), 3 ** len(word), 0, 0
    for j, exp in enumerate(word):
        offset += 3 ** (len(word) - 1 - j) * 2**prefix
        prefix += exp
    fixed = [slot.get("start") for slot in slots]
    fixed_delta = sum(grids[i][x] - x for i, x in enumerate(fixed) if x is not None)
    selected = case.get("selected_joins", free)
    moments, survivors = 0, {}
    for left, right in product(grids[a], grids[b]):
        PAIRS += 1
        require(PAIRS <= 315000, "independent pair budget")
        delta = fixed_delta + grids[a][left] - left + grids[b][right] - right
        candidate, remainder = divmod(-p * delta - offset, multiplier - p)
        if remainder or candidate not in grids[c]:
            continue
        moments += 1
        roots = fixed.copy()
        roots[a], roots[b], roots[c] = left, right, candidate
        ends = [grid[x] for grid, x in zip(grids, roots)]
        require(sum(roots) == sum(ends), "independent moment elimination")
        if prod(roots) != prod(ends):
            continue
        bad = [j for j, end in enumerate(ends) if end != roots[(j + 1) % len(roots)]]
        mask = sum(1 << bit for bit, j in enumerate(selected) if j not in bad)
        survivors[tuple(roots)] = (mask, bad, ends)
    return physical, moments, survivors, grids


def check_predicate_certificates(row, survivors, histogram, totals):
    chosen = row["selected_join_indices"]
    for subset, entry in row.get("joint_predicate_feasibility", {}).items():
        subset = int(subset)
        count = sum(v for mask, v in histogram.items() if mask & subset == subset)
        require(count == entry["count"], "subset count")
        if entry["witness"] is not None:
            roots = tuple(entry["witness"]["source_roots"])
            require(roots in survivors and survivors[roots][0] & subset == subset, "subset witness")
    for core in row.get("inclusion_minimal_cores", []):
        mask = core["bitmask"]
        require(not any(m & mask == mask for m in histogram), "core not empty")
        for bit, join in enumerate(chosen):
            if mask & (1 << bit):
                roots = tuple(core["removal_witnesses"][str(join)]["source_roots"])
                subset = mask ^ (1 << bit)
                require(roots in survivors and survivors[roots][0] & subset == subset, "core removal witness")
        totals["minimal_cores"] += 1
    for repair in row.get("repair_comparison", {}).get("examples", []):
        before, after = tuple(repair["before"]), tuple(repair["after"])
        require(before in survivors and after in survivors, "repair outside scalar fiber")
        old_bad, new_bad = set(survivors[before][1]), set(survivors[after][1])
        require(new_bad < old_bad, "repair lost a retained join or gained none")
        require(sorted(old_bad - new_bad) == repair["newly_true_original_joins"], "repair gain")
        totals["observed_repairs"] += 1


def audit(config_path, output_dir):
    config = json.loads(Path(config_path).read_text())
    output = Path(output_dir)
    summary = json.loads((output / "summary.json").read_text())
    require(summary["status"] == "complete", "audit needs completed producer journal")
    cases = [json.loads(line) for line in (output / "cases.jsonl").read_text().splitlines()]
    published = defaultdict(dict)
    for line in (output / "survivors.jsonl").read_text().splitlines():
        record = json.loads(line)
        roots = tuple(record["roots"])
        require(roots not in published[record["case"]], "duplicate survivor")
        published[record["case"]][roots] = record
    definitions = list(domains(config))
    require(len(cases) == len(definitions) == summary["cases_completed"], "case coverage")
    totals = Counter()
    details = []
    for case, row in zip(definitions, cases):
        require(row["name"] == case["name"], "case order")
        require(row["status"].startswith("complete"), "incomplete case")
        word = [e for slot in case["slots"] for e in slot["word"]]
        require(row["words"] == [slot["word"] for slot in case["slots"]], "word labels")
        require(
            (row["n"], row["u"], int(row["D"])) == (sum(word), len(word), 2 ** sum(word) - 3 ** len(word)),
            "row signature",
        )
        require(row["selected_join_indices"] == case["selected_joins"], "selected join labels")
        physical, moments, survivors, _ = exact_fiber(case, config)
        require(physical == int(row["physical_assignments"]), "physical count")
        if int(row["D"]) > 0 and physical:
            require(moments == row["moment_points"], "moment count")
        require(len(survivors) == row.get("exact_scalar_points", 0), "scalar count")
        require(set(survivors) == set(published[case["name"]]), "survivor completeness")
        histogram = Counter()
        for roots, (mask, bad, ends) in survivors.items():
            item = published[case["name"]][roots]
            require(item["mask"] == mask and item["bad_join_indices"] == bad, "joins")
            histogram[mask] += 1
            totals["closed_assignments" if not bad else "nonclosing_assignments"] += 1
            if not bad:
                require(all(x == 1 for x in roots + tuple(ends)), "AUDIT: nontrivial closed candidate")
        require(dict(histogram) == {int(k): v for k, v in row.get("mask_histogram", {}).items()}, "mask histogram")
        check_predicate_certificates(row, survivors, histogram, totals)
        totals["cases"] += 1
        totals["scalar_assignments"] += len(survivors)
        totals["scalar_nonempty_cases"] += bool(survivors)
        totals["moment_assignments"] += moments
        totals["physical_assignments"] += physical
        totals["early:" + str(row.get("earliest_empty"))] += 1
        if survivors:
            details.append(
                {
                    "case": case["name"],
                    "scalar_points": len(survivors),
                    "mask_histogram": dict(histogram),
                    "n": row["n"],
                    "u": row["u"],
                    "repeated_maps": row["repeated_complete_maps"],
                    "bad_join_counts": sorted({len(s[1]) for s in survivors.values()}),
                }
            )
    return {"status": "independently_verified_complete", "totals": dict(totals), "nonempty_cases": details}
