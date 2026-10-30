#!/usr/bin/env python3
"""One preregistered fixed-tail unpadding comparison; no new native orbit."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import resource
import signal
import time


def require(value: bool, message: str) -> None:
    if not value:
        raise ValueError(message)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    signal.alarm(30)
    start = time.monotonic()
    previous = json.loads(Path("receipt.json").read_text())
    local = {x["root"]: x for x in previous["local_controls"]}
    source, endpoint, length, weight, h, k = 614399, 614395, 3647, 2301, 10, 7
    head = local[source]["head"]
    old_tail = local[endpoint]["tail"]["word"]
    padding = local[endpoint]["tail"]["leading_zero_padding"]
    require(padding == 12 and old_tail.startswith("0" * padding), "wrong fixed padding")
    new_tail = old_tail[padding:]
    require(len(new_tail) == 23 and new_tail.startswith("1"), "wrong unpadded tail")
    receipt = {"status": "running", "checks": [],
               "source": source, "endpoint": endpoint, "counts": [length, weight],
               "head": head, "old_tail": old_tail, "new_tail": new_tail,
               "input_receipt_sha256": hashlib.sha256(Path("receipt.json").read_bytes()).hexdigest(),
               "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

    def save() -> None:
        temporary = args.out.with_suffix(".partial")
        temporary.write_text(json.dumps(receipt, indent=2) + "\n")
        temporary.replace(args.out)

    save()
    required = (1 << length) * endpoint - 3**weight * source
    numerators = []
    for tail in (old_tail, new_tail):
        a, t = head.count("1"), len(tail)
        head_positions = [i for i, b in enumerate(head) if b == "1"]
        tail_positions = [length - t + i for i, b in enumerate(tail) if b == "1"]
        lower_positions = head_positions + [h + j - a for j in range(a, weight-k)] + tail_positions
        upper_positions = head_positions + [min((3**j).bit_length()-1,
            length-t-(weight-k)+j) for j in range(a, weight-k)] + tail_positions
        values = []
        word_hashes = []
        for positions in (lower_positions, upper_positions):
            require(len(positions) == weight and all(x < y for x,y in zip(positions,positions[1:])),
                    "infeasible ordered extrema")
            require(all((1 << p) <= 3**j for j,p in enumerate(positions)),
                    "first-hit deadline failure")
            require(3**weight < (1 << length) < 2*3**weight,
                    "fixed total not a first-hit coefficient")
            values.append(sum(3**(weight-1-j)*(1 << p) for j,p in enumerate(positions)))
            odd = set(positions)
            word = "".join("1" if i in odd else "0" for i in range(length))
            require(word[:h] == head and word[-t:] == tail, "fixed window changed")
            word_hashes.append(hashlib.sha256(word.encode()).hexdigest())
        low, high = values
        tail_rho = sum(3**(k-1-j)*(1 << p) for j,p in enumerate(
            [i for i,b in enumerate(tail) if b == "1"]))
        numerators.append((low, high))
        item = {"tail_length": t, "tail_rho": tail_rho,
                "terminal_residues": {str(3**power): tail_rho*pow(1<<t,-1,3**power)%(3**power)
                                      for power in (k,k+1)},
                "normalized_floors": [low//3**weight, required//3**weight, high//3**weight],
                "strict_hull_survival": low < required < high,
                "required_minus_lower_hex": hex(required-low),
                "upper_minus_required_hex": hex(high-required),
                "lower_word_sha256": word_hashes[0], "upper_word_sha256": word_hashes[1]}
        receipt["checks"].append(item)
        save()
        print(f"tail_length={t} normalized_floors={item['normalized_floors']} "
              f"strict_survival={item['strict_hull_survival']}", flush=True)
    require(numerators[0][0] == numerators[1][0], "lower hull unexpectedly changed")
    require(receipt["checks"][0]["terminal_residues"] == receipt["checks"][1]["terminal_residues"],
            "terminal congruence changed")
    gain = numerators[1][1]-numerators[0][1]
    require(gain > 0, "upper hull did not grow")
    receipt["exact_upper_gain_hex"] = hex(gain)
    receipt["normalized_upper_gain_floor"] = gain//3**weight
    receipt["lower_hull_unchanged"] = True
    receipt["terminal_residues_unchanged"] = True
    receipt["new_tail_entrance"] = local[endpoint]["tail"]["states"][padding]
    receipt["elapsed_seconds"] = time.monotonic()-start
    receipt["status"] = "completed"
    save()
    print(f"upper_gain_floor={receipt['normalized_upper_gain_floor']} "
          f"status=completed elapsed={receipt['elapsed_seconds']:.3f}s", flush=True)


if __name__ == "__main__":
    main()
