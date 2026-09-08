"""Stream the exact consecutive-three-root observation and CRT audit."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import resource
import signal
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_ia142_ed1 import _word_from_bridge
from tools.probe_tra_c01 import positive_cell_mass
from tools.probe_tra_c3_small import BASE, SOURCE, SOURCE_HASH, check_equal

PREFIX = "TRA-sync-01"
PANEL = {(21, 13, 8): (9690, 152579), (22, 13, 9): (22610, 954367)}


def numerator(word: str) -> int:
    value = 0
    for position, bit in enumerate(word):
        if bit == "1":
            value = 3 * value + (1 << position)
        elif bit != "0":
            raise ValueError("nonbinary word")
    return value


def first_critical(word: str, threshold: int) -> tuple[int, int]:
    weight = 0
    for length, bit in enumerate(word, 1):
        weight += int(bit)
        if length + weight >= threshold:
            return length, weight
    raise ValueError("critical threshold not reached")


def crt(a: int, m: int, b: int, q: int) -> int:
    """Least residue for two coprime moduli, allowing modulus one."""
    return (a + m * (((b - a) * pow(m, -1, q)) % q)) % (m * q)


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def progression(residue: int, modulus: int, lower: int, upper: int) -> dict:
    first = residue + modulus * ceil_div(lower - residue, modulus)
    last = residue + modulus * ((upper - residue) // modulus)
    count = max(0, (last - first) // modulus + 1)
    return {
        "residue": residue,
        "modulus": modulus,
        "lower": lower,
        "upper": upper,
        "first": first if count else None,
        "last": last if count else None,
        "count": count,
    }


@dataclass(frozen=True)
class Observation:
    k: int
    a: int
    remaining_ones: int
    arc_bits: tuple[int, int]
    dyadic: tuple[int, int, int]
    ternary: tuple[int, int, int]
    known: str
    hidden_length: int
    hidden_ones: int
    hidden_residue: int
    diameter: int
    gate: str

    def full_key(self) -> tuple:
        return (self.k, self.a, self.arc_bits, self.dyadic, self.ternary)

    def reduced_key(self) -> tuple:
        return (self.k, self.a, self.known, self.hidden_residue)


def observe(word: str, denominator: int) -> tuple[str, Observation | None]:
    n, u = len(word), word.count("1")
    threshold = n + u - (denominator.bit_length() - 1)
    roots = tuple(word[i:] + word[:i] for i in range(3))
    types = tuple(first_critical(root, threshold) for root in roots)
    if len(set(types)) != 1:
        return "different_type", None
    k, a = types[0]
    prefixes = tuple(root[:k] for root in roots)
    if len(set(prefixes)) != 3:
        return "repeated_prefix", None
    remaining = u - a
    dyadic_modulus, ternary_modulus = 1 << k, 3**remaining
    dyadic = tuple((-pow(3**a, -1, dyadic_modulus) * numerator(p)) % dyadic_modulus for p in prefixes)
    ternary = tuple((pow(1 << (n - k), -1, ternary_modulus) * numerator(root[k:])) % ternary_modulus for root in roots)
    check_equal(len(set(dyadic)), 3, "distinct-prefix dyadic residues")
    known, hidden = word[: k + 2], word[k + 2 :]
    h, b = len(hidden), hidden.count("1")
    residue = numerator(hidden) % ternary_modulus
    diameter = ((1 << (h - b)) - 1) * (3**b - (1 << b))
    gate = "decoded_overlap" if n - 2 <= k else "decoded_diameter" if diameter < ternary_modulus else "eligible"
    if n - 2 > k:
        known_suffix = known[k:]
        decoded_residue = (
            pow(4, -1, ternary_modulus) * ((1 << (n - k)) * ternary[0] - 3**b * numerator(known_suffix))
        ) % ternary_modulus
        check_equal(decoded_residue, residue, "TRA-S1 hidden residue")
    observation = Observation(
        k, a, remaining, (int(word[0]), int(word[1])), dyadic, ternary, known, h, b, residue, diameter, gate
    )
    for root, r2, r3 in zip(roots, dyadic, ternary):
        rho = numerator(root)
        check_equal(rho * pow(denominator, -1, dyadic_modulus) % dyadic_modulus, r2, "rational dyadic residue")
        check_equal(rho * pow(denominator, -1, ternary_modulus) % ternary_modulus, r3, "rational ternary residue")
    for i in range(2):
        bit = int(word[i])
        check_equal(
            2 * numerator(roots[i + 1]) - 3**bit * numerator(roots[i]), denominator * bit, "observed arc transport"
        )
    return gate, observation


def two_edge_states(
    k: int,
    remaining: int,
    bits: tuple[int, int],
    dyadic: tuple[int, int, int],
    ternary: tuple[int, int, int],
    upper: int,
) -> dict:
    """TRA-S2 with two one-bit arcs and the same positive window at all roots."""
    power3 = 3**remaining
    g2 = [progression(crt(a, 1 << k, b, power3), (1 << k) * power3, 1, upper) for a, b in zip(dyadic, ternary)]
    odd_counts = (0, bits[0], sum(bits))
    arc_rho = (0, bits[0], 3 ** bits[1] * bits[0] + 2 * bits[1])
    deep_modulus = 1 << (k + 2)
    deep_residue = (pow(3 ** odd_counts[2], -1, deep_modulus) * (4 * dyadic[2] - arc_rho[2])) % deep_modulus
    residue = crt(deep_residue, deep_modulus, ternary[0], power3)
    modulus = deep_modulus * power3
    lower = max(ceil_div((1 << i) - arc_rho[i], 3 ** odd_counts[i]) for i in range(3))
    last = min(((1 << i) * upper - arc_rho[i]) // 3 ** odd_counts[i] for i in range(3))

    def states(value: int) -> list[int]:
        result = []
        for i in range(3):
            num = 3 ** odd_counts[i] * value + arc_rho[i]
            check_equal(num % (1 << i), 0, "state integrality")
            state = num // (1 << i)
            check_equal(state % (1 << k), dyadic[i], "state dyadic compatibility")
            check_equal(state % power3, ternary[i], "state ternary compatibility")
            result.append(state)
        return result

    states(residue)
    windowed = progression(residue, modulus, lower, last)
    fixed = set()
    for i in range(3):
        for j in range(i + 1, 3):
            coefficient = 3 ** odd_counts[i] * (1 << j) - 3 ** odd_counts[j] * (1 << i)
            constant = arc_rho[j] * (1 << i) - arc_rho[i] * (1 << j)
            if not coefficient:
                raise ArithmeticError("equal slopes at distinct cuts")
            if constant % coefficient == 0:
                fixed.add(constant // coefficient)
    removed = sorted(x for x in fixed if lower <= x <= last and (x - residue) % modulus == 0)
    count = windowed["count"] - len(removed)
    examples = []
    if count:
        value = windowed["first"]
        while value in fixed:
            value += modulus
        examples.append(states(value))
        if not all(1 <= x <= upper for x in examples[0]) or len(set(examples[0])) != 3:
            raise ArithmeticError("invalid progression witness")
    return {
        "g2": g2,
        "g2_counts": [v["count"] for v in g2],
        "g3": windowed,
        "fixed_points": sorted(fixed),
        "removed": removed,
        "g3_count": count,
        "survivor_examples": examples,
    }


@dataclass
class Carrier:
    observation: Observation
    profiles: set[int] = field(default_factory=set)
    phases: set[int] = field(default_factory=set)
    rooted_count: int = 0


def main() -> int:  # noqa: C901
    start, last_tick = time.monotonic(), 0.0
    signals = []
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda value, _frame: signals.append(value))
    BASE.mkdir(parents=True, exist_ok=True)
    handles = {
        name: (BASE / f"{PREFIX}-{name}.jsonl").open("x") for name in ("carriers", "sources", "worst", "failures")
    }
    accepted = (BASE / f"{PREFIX}-accepted.csv").open("x", newline="")
    rows = (BASE / f"{PREFIX}-rows.csv").open("x", newline="")
    accepted_writer = csv.writer(accepted)
    accepted_writer.writerow(
        [
            "n",
            "u",
            "profile",
            "rotation",
            "word",
            "k",
            "A",
            "U",
            "gate",
            "Q",
            "h",
            "b",
            "hidden_residue",
            "canonical_phase",
            "dyadic",
            "ternary",
        ]
    )
    row_columns = [
        "n",
        "u",
        "z",
        "D",
        "profiles",
        "rooted_records",
        "different_type",
        "repeated_prefix",
        "decoded_overlap_records",
        "decoded_diameter_records",
        "eligible_records",
        "carriers",
        "decoded_carriers",
        "eligible_singleton_carriers",
        "eligible_nonproper_carriers",
        "proper_carriers",
        "rejected_g2",
        "newly_rejected_g3",
        "g3_survivors",
        "max_carrier",
        "max_necklaces",
        "max_phases",
        "state_upper",
    ]
    row_writer = csv.DictWriter(rows, fieldnames=row_columns)
    row_writer.writeheader()
    state = {
        "status": "running",
        "phase": "init",
        "source_scanned": 0,
        "profiles_loaded": 0,
        "rooted_records": 0,
        "accepted": 0,
        "carriers_done": 0,
        "rows_done": 0,
    }
    completed = []
    active_counts: Counter | None = None

    def manifest() -> None:
        text = (
            "# TRA-sync-01 Operational Manifest\n\n"
            "Status: " + str(state["status"]) + ". Exact consecutive-root domain: "
            "all 21 and 22 rotations of the 9,690 and 22,610 pinned canonical profiles; "
            "triples (r,r+1,r+2) only. Expected 700,910 rooted records.\n\n"
            "Command: `screen -dmS tra_sync_01 /bin/zsh tools/run_tra_sync.zsh`. "
            "Status check: `screen -ls tra_sync_01`; checkpoint and log below.\n\n"
            "Caps: 180 seconds, 4 GiB RSS, 128 MiB new data, 1,000,000 rooted records. "
            "No random seed. Progress/checkpoints every 1.5 seconds.\n\n"
        )
        for suffix in (
            "accepted.csv",
            "rows.csv",
            "carriers.jsonl",
            "sources.jsonl",
            "worst.jsonl",
            "failures.jsonl",
            "checkpoint.json",
            "log",
        ):
            name = f"{PREFIX}-{suffix}" if suffix != "log" else f"{PREFIX}.log"
            text += f"- [{name}]({name})\n"
        text += "\nCounters: `" + json.dumps(state, sort_keys=True) + "`\n\n"
        text += "Completed row counters: `" + json.dumps(completed, sort_keys=True) + "`\n"
        path = BASE / f"{PREFIX}-summary.md"
        temporary = path.with_suffix(".tmp")
        temporary.write_text(text)
        temporary.replace(path)

    def tick(force: bool = False) -> None:
        nonlocal last_tick
        now = time.monotonic()
        if not force and now - last_tick < 1.5:
            return
        last_tick = now
        for handle in [*handles.values(), accepted, rows]:
            handle.flush()
            os.fsync(handle.fileno())
        state["elapsed"] = round(now - start, 3)
        state["rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (
            1 if sys.platform == "darwin" else 1024
        )
        state["data_bytes"] = sum(os.fstat(h.fileno()).st_size for h in [*handles.values(), accepted, rows])
        if active_counts is not None:
            state["row_counters"] = dict(active_counts)
        path = BASE / f"{PREFIX}-checkpoint.json"
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(state) + "\n")
        temporary.replace(path)
        manifest()
        print(json.dumps(state), flush=True)
        if (
            signals
            or now - start > 180
            or state["rss_bytes"] > 4 * 1024**3
            or state["data_bytes"] > 128 * 1024**2
            or state["rooted_records"] > 1_000_000
        ):
            raise TimeoutError("resource or signal cap")

    try:
        tick(True)
        digest = hashlib.sha256()
        state["phase"] = "hash"
        with SOURCE.open("rb") as handle:
            while chunk := handle.read(1024**2):
                digest.update(chunk)
                tick()
        check_equal(digest.hexdigest(), SOURCE_HASH, "pinned profile checksum")
        handles["sources"].write(
            json.dumps({"path": str(SOURCE), "sha256": digest.hexdigest(), "command": sys.argv, "panel": list(PANEL)})
            + "\n"
        )
        records = {key: [] for key in PANEL}
        mechanical = {
            key: numerator("".join(map(str, _word_from_bridge([0] * (key[1] + 1), u=key[1], z=key[2]))))
            for key in PANEL
        }
        state["phase"] = "source"
        with SOURCE.open(newline="") as handle:
            for record in csv.DictReader(handle):
                key = tuple(int(record[c]) for c in ("n", "u", "z"))
                state["source_scanned"] += 1
                if key in records:
                    n, u, z = key
                    denominator = (1 << n) - 3**u
                    check_equal(int(record["denominator"]), denominator, "source denominator")
                    word = "".join(map(str, _word_from_bridge(json.loads(record["bridge"]), u=u, z=z)))
                    mass = sum(positive_cell_mass(g, u=u, z=z) for g in json.loads(record["ideal"]))
                    check_equal(numerator(word), mechanical[key] - 4 * mass, "integer mass-numerator map")
                    phase = int(record["flat_endpoint"])
                    check_equal((1 + PANEL[key][1] * mass) % denominator, phase, "canonical flat map")
                    records[key].append((int(record["profile_index"]), word, phase))
                    state["profiles_loaded"] += 1
                if state["source_scanned"] % 1000 == 0:
                    tick()
        for key in PANEL:
            n, u, z = key
            denominator = (1 << n) - 3**u
            check_equal(len(records[key]), PANEL[key][0], "row source count")
            check_equal(len({w for _, w, _ in records[key]}), PANEL[key][0], "canonical word uniqueness")
            carriers: dict[tuple, Carrier] = {}
            reverse_keys = {}
            counters = Counter()
            active_counts = counters
            state.update(phase="roots", row=key)
            for profile, canonical_word, canonical_phase in records[key]:
                for rotation in range(n):
                    word = canonical_word[rotation:] + canonical_word[:rotation]
                    state["rooted_records"] += 1
                    counters["rooted_records"] += 1
                    gate, observation = observe(word, denominator)
                    if observation is None:
                        counters[gate] += 1
                        tick()
                        continue
                    counters[f"{gate}_records"] += 1
                    full_key, reduced_key = observation.full_key(), observation.reduced_key()
                    if full_key in reverse_keys:
                        check_equal(reverse_keys[full_key], reduced_key, "observation determines reduced carrier")
                    else:
                        reverse_keys[full_key] = reduced_key
                    if reduced_key not in carriers:
                        carriers[reduced_key] = Carrier(observation)
                    carrier = carriers[reduced_key]
                    check_equal(
                        carrier.observation.full_key(), full_key, "reduced carrier preserves all six residues and arcs"
                    )
                    carrier.profiles.add(profile)
                    carrier.phases.add(canonical_phase)
                    carrier.rooted_count += 1
                    accepted_writer.writerow(
                        [
                            n,
                            u,
                            profile,
                            rotation,
                            word,
                            observation.k,
                            observation.a,
                            observation.remaining_ones,
                            gate,
                            observation.known,
                            observation.hidden_length,
                            observation.hidden_ones,
                            observation.hidden_residue,
                            canonical_phase,
                            json.dumps(observation.dyadic),
                            json.dumps(observation.ternary),
                        ]
                    )
                    state["accepted"] += 1
                    tick()
            upper = ((1 << z) * (3**u - (1 << u))) // denominator
            worst_count = -1
            state["phase"] = "carriers"
            for carrier_id, carrier in enumerate(carriers.values()):
                observation = carrier.observation
                proper = len(carrier.profiles) >= 2 and len(carrier.phases) >= 2
                counters["carriers"] += 1
                counters["max_carrier"] = max(counters["max_carrier"], carrier.rooted_count)
                counters["max_necklaces"] = max(counters["max_necklaces"], len(carrier.profiles))
                counters["max_phases"] = max(counters["max_phases"], len(carrier.phases))
                outcome = {
                    "row": key,
                    "carrier": carrier_id,
                    "gate": observation.gate,
                    "k": observation.k,
                    "A": observation.a,
                    "U": observation.remaining_ones,
                    "Q": observation.known,
                    "h": observation.hidden_length,
                    "b": observation.hidden_ones,
                    "hidden_residue": observation.hidden_residue,
                    "diameter": observation.diameter,
                    "arc_bits": observation.arc_bits,
                    "dyadic": observation.dyadic,
                    "ternary": observation.ternary,
                    "rooted_count": carrier.rooted_count,
                    "necklaces": len(carrier.profiles),
                    "canonical_phases": len(carrier.phases),
                    "proper": proper,
                    "state_upper": upper,
                }
                if observation.gate.startswith("decoded"):
                    check_equal(carrier.rooted_count, 1, "decoded carrier uniqueness")
                    branch = "decoded_carriers"
                elif not proper:
                    branch = (
                        "eligible_singleton_carriers" if carrier.rooted_count == 1 else "eligible_nonproper_carriers"
                    )
                else:
                    counters["proper_carriers"] += 1
                    states = two_edge_states(
                        observation.k,
                        observation.remaining_ones,
                        observation.arc_bits,
                        observation.dyadic,
                        observation.ternary,
                        upper,
                    )
                    outcome["states"] = states
                    branch = (
                        "rejected_g2"
                        if not all(states["g2_counts"])
                        else "newly_rejected_g3"
                        if not states["g3_count"]
                        else "g3_survivors"
                    )
                    if branch == "rejected_g2" and states["g3_count"]:
                        raise ArithmeticError("G3 survives an empty G2 coordinate")
                    if branch == "g3_survivors" and states["g3_count"] > worst_count:
                        worst_count = states["g3_count"]
                        handles["worst"].write(json.dumps(outcome) + "\n")
                counters[branch] += 1
                outcome["branch"] = branch
                handles["carriers"].write(json.dumps(outcome, separators=(",", ":")) + "\n")
                state["carriers_done"] += 1
                tick()
            check_equal(counters["rooted_records"], n * PANEL[key][0], "all root count")
            check_equal(
                counters["rooted_records"],
                counters["different_type"]
                + counters["repeated_prefix"]
                + counters["decoded_overlap_records"]
                + counters["decoded_diameter_records"]
                + counters["eligible_records"],
                "root dispositions",
            )
            check_equal(
                counters["carriers"],
                counters["decoded_carriers"]
                + counters["eligible_singleton_carriers"]
                + counters["eligible_nonproper_carriers"]
                + counters["proper_carriers"],
                "carrier dispositions",
            )
            summary = {column: counters[column] for column in row_columns}
            summary.update(n=n, u=u, z=z, D=denominator, profiles=PANEL[key][0], state_upper=upper)
            row_writer.writerow(summary)
            completed.append(summary)
            state["rows_done"] += 1
            tick(True)
        check_equal(state["rooted_records"], 700910, "full panel rooted count")
        state["status"] = "complete"
        tick(True)
        return 0
    except Exception as error:
        if active_counts is not None:
            state["row_counters"] = dict(active_counts)
        state.update(status="partial" if isinstance(error, TimeoutError) else "failed", error=repr(error))
        handles["failures"].write(json.dumps(state) + "\n")
        for handle in [*handles.values(), accepted, rows]:
            handle.flush()
            os.fsync(handle.fileno())
        (BASE / f"{PREFIX}-checkpoint.json").write_text(json.dumps(state) + "\n")
        manifest()
        print(json.dumps(state), flush=True)
        return 2
    finally:
        for handle in [*handles.values(), accepted, rows]:
            handle.close()


if __name__ == "__main__":
    raise SystemExit(main())
