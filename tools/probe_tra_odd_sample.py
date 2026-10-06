"""Seeded larger-row stress sample for fixed-slack odd-suffix histories."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import Run
from tools.probe_tra_odd_feas import parameters, replay

PREFIX = "TRA-odd-sample-01"
SEED = 20260909
PREREG = Path(
    "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-odd-sample-01.md"
)
BANDS = [(309, 512), *[(2**i + 1, 2 ** (i + 1)) for i in range(9, 17)], (131073, 262143)]


def top_weights(n: int) -> list[int]:
    """Two largest eligible coprime odd counts, using exact binary search."""
    lo, hi = 0, n
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if 3**mid < (1 << n) - 1:
            lo = mid
        else:
            hi = mid
    out = []
    for u in range(lo, n // 2, -1):
        if math.gcd(n, u) == 1:
            out.append(u)
            if len(out) == 2:
                break
    return out


def sample_indices(count: int, rng: random.Random) -> list[int]:
    if count < 0:
        raise ValueError("negative population")
    if count <= 8:
        return list(range(count))
    selected = set()
    while len(selected) < 8:
        selected.add(rng.randrange(count))
    return sorted(selected)


def main() -> int:  # noqa: C901 -- one bounded streaming domain owner
    rng = random.Random(SEED)
    run = Run(PREFIX, seconds=45, data_cap=128 * 1024**2)
    rows = csv.writer(run.open("rows.csv"))
    rows.writerow(["band", "n", "u", "d", "mass_low", "mass_high", "disposition"])
    contexts = csv.writer(run.open("contexts.csv"))
    contexts.writerow(["n", "u", "k", "m", "ell", "surplus", "disposition", "first_b", "step", "population", "indices"])
    tests = run.open("tests.jsonl")
    total, failures = Counter(), Counter()
    try:
        groups = [rng.sample(range(lo, hi + 1), 6) for lo, hi in BANDS]
        schedule = [(band, groups[band][i]) for i in range(6) for band in range(len(BANDS))]
        run.open("schedule.json").write(json.dumps(dict(seed=SEED, bands=BANDS, schedule=schedule)))
        for p in [
            Path(__file__),
            PREREG,
            *[
                Path("tools") / name
                for name in (
                    "probe_tra_odd_feas.py",
                    "probe_tra_cover.py",
                    "probe_tra_window.py",
                    "probe_tra_hidden.py",
                    "probe_tra_sync.py",
                )
            ],
        ]:
            run.emit(dict(source=str(p), sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
        run.emit(dict(seed=SEED, selection="six lengths per band, two highest eligible coprime weights"))
        run.tick(True)
        for cursor, (band, n) in enumerate(schedule):
            run.state.update(schedule_index=cursor, n=n, phase="row_selection")
            run.tick()
            for u in top_weights(n):
                denominator = (1 << n) - 3**u
                deficit = n - (denominator.bit_length() - 1)
                mass_low = max(4, (u - 10 - deficit) // 2 + 1)
                mass_high = min(1232 + 143 * deficit, u - 4, n - 11)
                total["rows"] += 1
                disposition = "row_gate" if mass_low > mass_high else "sample"
                rows.writerow([band, n, u, deficit, mass_low, mass_high, disposition])
                run.state.update(u=u, totals=dict(total), rng_state=rng.getstate(), phase="row_gate")
                run.tick()
                if disposition == "row_gate":
                    total["row_gate_rejections"] += 1
                    continue
                total["sampled_rows"] += 1
                upper = ((1 << (n - u)) * (3**u - (1 << u))) // denominator
                charge = u + deficit
                seen = set()
                for attempt in range(1024):
                    if len(seen) >= 64:
                        break
                    total["pair_draws"] += 1
                    mass = rng.randint(mass_low, mass_high)
                    rank = rng.randint(1, (mass - 2) // 2)
                    odd = mass - 2 * rank
                    if (rank, odd) in seen:
                        total["duplicate_draws"] += 1
                        continue
                    seen.add((rank, odd))
                    total["pairs"] += 1
                    for slack in range(1, 6):
                        for surplus in (0, 1):
                            total["subcontexts"] += 1
                            run.state.update(
                                k=rank,
                                m=odd,
                                ell=slack,
                                surplus=surplus,
                                attempt=attempt,
                                pairs_seen=sorted(seen),
                                rng_state=rng.getstate(),
                                totals=dict(total),
                                phase="context",
                            )
                            run.tick()
                            a = u - (2 * rank + odd + 3) - surplus
                            q = n - (3 * rank + 7 + odd + slack)
                            lengths = [v for v in (charge - a, charge + 1 - a) if v >= a]
                            if a < 1 or not lengths or q < min(lengths) + surplus:
                                total["type_gate"] += 1
                                contexts.writerow([n, u, rank, odd, slack, surplus, "type_gate", "", "", 0, ""])
                                continue
                            total["typed_contexts"] += 1
                            values = parameters(rank, odd, slack, upper)
                            count = max(0, (values.stop - values.start + values.step - 1) // values.step)
                            indices = sample_indices(count, rng)
                            contexts.writerow(
                                [
                                    n,
                                    u,
                                    rank,
                                    odd,
                                    slack,
                                    surplus,
                                    "nonempty" if count else "empty",
                                    values.start,
                                    values.step,
                                    count,
                                    json.dumps(indices),
                                ]
                            )
                            total["nonempty_progressions"] += bool(count)
                            total["unreplayed_parameters"] += max(0, count - len(indices))
                            for index in indices:
                                if total["histories"] >= 10000:
                                    raise TimeoutError("history cap")
                                b = values.start + index * values.step
                                run.state.update(
                                    next_b=b, parameter_index=index, indices=indices, rng_state=rng.getstate()
                                )
                                rec = replay(n, u, rank, odd, slack, surplus, b, upper)
                                tests.write(json.dumps(rec) + "\n")
                                total["histories"] += 1
                                failures[rec["disposition"]] += 1
                                run.state.update(totals=dict(total), failures=dict(failures))
                                run.tick()
                                if rec["closing"]:
                                    raise ArithmeticError("closure match requires audit")
                total["completed_sampled_rows"] += 1
                run.state.update(totals=dict(total), rng_state=rng.getstate())
            run.state.update(completed_schedule=cursor + 1, totals=dict(total))
            run.tick()
        return run.finish()
    except Exception as error:
        run.state.update(totals=dict(total), failures=dict(failures), rng_state=rng.getstate())
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
