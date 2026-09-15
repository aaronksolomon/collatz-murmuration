"""Stream a targeted critical/window panel across carry-55 success and failure."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from functools import cache
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c55_ceil import pair
from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_hidden import trajectory
from tools.probe_tra_odd_feas import parameters, replay
from tools.probe_tra_odd_sample import top_weights
from tools.probe_tra_window import canonical_failure

PREFIX = "TRA-c55-phys-01"
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-c55-phys-01.md"
)
SUFFIXES = (5, 14, 15, 146, 197)
MINIMUM = {5: 8, 14: 12, 15: 12, 146: 80, 197: 1}


@cache
def words(k: int, m: int) -> tuple[str, str | None]:
    if m == 197:
        return "101" * k + "1001100" + "1" * m + "0", None
    low, high, _ = pair(k, m)
    return low, high


@cache
def one_positions(word: str) -> tuple[int, ...]:
    return tuple(i for i, bit in enumerate(word) if bit == "1")


def slack_threshold(word: str, n: int, u: int, base: int, minimum: int) -> int:
    if n <= u or u < 1:
        raise ValueError("slope greater than one required")
    positions = one_positions(word)
    need = max(0, *(u * p - n * i for i, p in enumerate(positions)))
    return max(minimum, -(-(n * len(positions) - u * base + need) // u))


def selected_slacks(n: int, u: int, k: int, m: int) -> tuple[list[int], int, int | None]:
    low, high = words(k, m)
    minimum, base = MINIMUM[m], 3 * k + 7 + m
    left = slack_threshold(low, n, u, base, minimum)
    if high is None:
        return sorted({1, 5, 12, 80, 96, 128, left, left + 1, left + 7}), left, None
    right = slack_threshold(high, n, u, base, minimum)
    return sorted({minimum, left, right - 1, right, right + 1}), left, right


def progression_data(k: int, m: int, slack: int, upper: int) -> tuple[int, int, int, int]:
    a, z = 3 ** (2 * k + 2), 1 << (m + 5)
    bmax = (upper + 1) // 3 ** (m + 1)
    jmax = (upper + 10) // (6 * 9**k)
    last = min(bmax, (a * jmax - 1) // z)
    values = parameters(k, m, slack, upper)
    first, step = values.start, values.step
    count = max(0, (last - first) // step + 1)
    check_equal(count, max(0, (values.stop - first + step - 1) // step), "b progression count")
    jlo, jhi = -(-(z + 1) // a), min(jmax, (z * bmax + 1) // a)
    jstep = 1 << (m + 5 + slack)
    residue = ((1 + z * pow(3 ** (m + 1), -1, 1 << slack)) * pow(a, -1, jstep)) % jstep
    jfirst = residue + -(-(jlo - residue) // jstep) * jstep
    jcount = max(0, (jhi - jfirst) // jstep + 1)
    check_equal(count, jcount, "independent j population")
    if count:
        check_equal(a * jfirst - z * first, 1, "first b/j correspondence")
        check_equal(a * (jfirst + (count - 1) * jstep) - z * (first + (count - 1) * step), 1, "last b/j correspondence")
    return first, step, last, count


def physical_disposition(record: dict) -> str:
    if record["disposition"] != "component_survivor":
        return record["disposition"]
    if record["m"] != 197:
        _, upper = words(record["k"], record["m"])
        upper += "0" * (record["ell"] - MINIMUM[record["m"]])
        states = trajectory(record["hidden_states"][0] - 441, upper)
        check_equal(states[-1], record["hidden_states"][-1], "bypass terminal")
        check_equal(all(1 <= x <= record["V"] for x in states), True, "bypass windows")
        record.update(
            bypass=upper, bypass_states=states, bypass_canonical_failure=canonical_failure(record["Q"] + upper)
        )
    if record["canonical_failure"] is not None:
        return "baseline_canonical"
    if record["m"] == 197:
        return "canonical_failure_length"
    return "bypass_admitted" if record["bypass_canonical_failure"] is None else "bypass_canonical"


def record_context(
    run: Run, out: dict, counts: Counter, closest: dict, args: tuple[int, ...], limits: tuple[int, int | None]
) -> None:
    n, u, k, m, surplus, slack, upper = args
    first, step, last, count = progression_data(k, m, slack, upper)
    counts["typed"] += 1
    counts["nonempty"] += count > 0
    out["contexts"].writerow([n, u, k, m, surplus, slack, *limits, first, step, last, count])
    run.state.update(ell=slack, first=first, step=step, last=last, population=count, next_b=first)
    run.state["context_counts"] = dict(counts)
    if count == 0:
        old = closest.get(m)
        if old is None or max(0, last) * old["first"] > max(0, old["last"]) * first:
            closest[m] = dict(n=n, u=u, k=k, m=m, surplus=surplus, ell=slack, first=first, step=step, last=last)
            out["closest"].write(json.dumps(closest[m]) + "\n")
    run.tick(bool(count))
    for index in range(count):
        if run.state["histories"] >= 5000:
            raise TimeoutError("5000 history ceiling")
        b = first + index * step
        run.state.update(next_b=b, parameter_index=index)
        rec = replay(n, u, k, m, slack, surplus, b, upper)
        try:
            rec["physical_disposition"] = physical_disposition(rec)
        except Exception as error:
            rec["audit_error"] = repr(error)
            out["histories"].write(json.dumps(rec) + "\n")
            run.tick(True)
            raise
        out["histories"].write(json.dumps(rec) + "\n")
        counts["histories"] += 1
        counts[rec["physical_disposition"]] += 1
        run.state.update(histories=run.state["histories"] + 1, next_b=b + step, context_counts=dict(counts))
        run.tick()
        if rec["closing"]:
            raise ArithmeticError("closing equality preserved; independent audit required")


def audit_row(run: Run, out: dict, n: int, u: int, closest: dict) -> Counter:
    denominator = (1 << n) - 3**u
    upper = ((1 << (n - u)) * (3**u - (1 << u))) // denominator
    charge = n + u - (denominator.bit_length() - 1)
    total = Counter()
    for k in range(2, 33):
        for m in SUFFIXES:
            counts = Counter()
            for surplus in (0, 1):
                counts["base_contexts"] += 1
                a = u - (2 * k + m + 3) - surplus
                types = [v for v in (charge - a, charge + 1 - a) if v >= a]
                run.state.update(k=k, m=m, surplus=surplus, row_counts=dict(total + counts))
                if a < 1 or not types or n - (3 * k + 7 + m + MINIMUM[m]) < min(types) + surplus:
                    counts["base_type_fail"] += 1
                    continue
                slacks, low, high = selected_slacks(n, u, k, m)
                for slack in slacks:
                    counts["slacks"] += 1
                    if n - (3 * k + 7 + m + slack) < min(types) + surplus:
                        counts["slack_type_fail"] += 1
                        continue
                    record_context(run, out, counts, closest, (n, u, k, m, surplus, slack, upper), (low, high))
            out["rows"].writerow([n, u, k, m, json.dumps(dict(counts), sort_keys=True)])
            total.update(counts)
            run.tick()
    return total


def main() -> int:
    run = Run(PREFIX, 180, 128 * 1024**2)
    out = {name: csv.writer(run.open(name + ".csv")) for name in ("schedule", "rows", "contexts")}
    out["schedule"].writerow(["n", "u"])
    out["rows"].writerow(["n", "u", "k", "m", "counts"])
    out["contexts"].writerow(
        ["n", "u", "k", "m", "surplus", "ell", "lower_slack", "upper_slack", "first", "step", "last", "count"]
    )
    out.update({name: run.open(name + ".jsonl") for name in ("histories", "closest")})
    total, closest = Counter(), {}
    run.state.update(histories=0, completed_rows=0, phase="schedule")
    try:
        for path in [
            Path(__file__),
            PREREG,
            Path("tools/run_tra_c55_phys.zsh"),
            *[
                Path("tools") / name
                for name in (
                    "probe_tra_c55_ceil.py",
                    "probe_tra_odd_feas.py",
                    "probe_tra_odd_sample.py",
                    "probe_tra_window.py",
                    "probe_tra_cover.py",
                    "probe_tra_hidden.py",
                    "probe_tra_sync.py",
                )
            ],
            BASE / "TRA-c55-ceil-01-envelopes.csv",
        ]:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        schedule = []
        for n in range(5, 2049):
            for u in top_weights(n):
                schedule.append((n, u))
                out["schedule"].writerow([n, u])
            run.state.update(schedule_n=n)
            run.tick()
        run.state.update(schedule_rows=len(schedule), phase="contexts")
        run.tick(True)
        for cursor, (n, u) in enumerate(schedule):
            run.state.update(schedule_index=cursor, n=n, u=u, totals=dict(total))
            total.update(audit_row(run, out, n, u, closest))
            run.state.update(completed_rows=cursor + 1, totals=dict(total))
            run.tick()
        run.state.update(closest=closest, totals=dict(total))
        return run.finish()
    except Exception as error:
        run.state.update(closest=closest)
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
