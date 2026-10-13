"""Bounded, biased exact prefix-cylinder selection; never a coverage certificate."""

from __future__ import annotations

import hashlib
import json
import signal
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

OLD = Path(__file__).resolve().parent.parent / "2026-10-12-cr14-CPR1-12-files"
sys.path.insert(0, str(OLD))
import fr_probe as engine  # noqa: E402

STOP = False


def stop(signum, frame):
    global STOP
    STOP = True


@dataclass(frozen=True)
class Node:
    word: tuple[int, ...]
    B: int
    A: int
    rho: int
    lo: int
    hi: int  # inclusive
    residue: int
    shift: int  # -1 means first departure not yet determined


def lattice(node: Node) -> tuple[int, int, int]:
    modulus = 1 << (node.B + 1)
    first = node.lo + (node.residue - node.lo) % modulus
    count = max(0, (node.hi - first) // modulus + 1)
    return first, modulus, count


def child(
    node: Node,
    e: int,
    u: int = engine.U,
    z: int = engine.Z,
    floor: int = engine.FLOOR,
    allowed=frozenset(engine.SHIFTS),
) -> Node | None:
    """Intersect exact odd endpoint cylinder and every new affine gate."""
    t = len(node.word) + 1
    B = node.B + e
    m = t + t * z // u
    if e < 1 or B > m:
        return None
    A, rho = 3 * node.A, 3 * node.rho + (1 << node.B)
    lo, hi = node.lo, node.hi
    # X_t >= floor.
    lo = max(lo, -((rho - (floor << B)) // A))
    # X_t > 2^height*x, i.e. (A-2^m)*x+rho > 0.
    c = A - (1 << m)
    if c < 0:
        hi = min(hi, (rho - 1) // (-c))
    elif c == 0 and rho <= 0:
        return None
    elif c > 0:
        lo = max(lo, (-rho) // c + 1)
    # X_t < 2^(height+1)*x.
    c = (1 << (m + 1)) - A
    if c <= 0:
        return None
    lo = max(lo, rho // c + 1)
    mod = 1 << (B + 1)
    residue = (((1 << B) - rho) * pow(A, -1, mod)) % mod
    shift = engine.v2((7153 * residue + 1568693) % mod)
    if (7153 * residue + 1568693) % mod == 0:
        shift = -1
    if (shift != -1 and shift not in allowed) or (shift == -1 and B + 1 > max(allowed)):
        return None
    result = Node(node.word + (e,), B, A, rho, lo, hi, residue, shift)
    return result if lattice(result)[2] else None


def rank(node: Node) -> bytes:
    return hashlib.sha256(b"CPR1-prefix-v1:" + bytes(node.word)).digest()


def select(out: Path) -> dict:  # noqa: C901 - bounded selection and durable publication
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    nodes = [Node((), 0, 1, 0, engine.LOW, engine.HIGH - 1, 1, -1)]
    attempted = 0
    last_progress = started
    status = "completed_bounded_beam"
    with (out / "selection.jsonl").open("x") as journal:
        for depth in range(1, 65):
            groups: dict[int, list[Node]] = {}
            for node in nodes:
                for e in range(1, depth + depth * engine.Z // engine.U - node.B + 1):
                    if STOP or time.monotonic() - started >= 120 or attempted >= 2_000_000:
                        status = "partial_selection_limit"
                        break
                    attempted += 1
                    if time.monotonic() - last_progress >= 2:
                        progress = {
                            "type": "partial_layer_progress",
                            "depth": depth,
                            "attempted_extensions": attempted,
                            "accepted_children_so_far": sum(map(len, groups.values())),
                        }
                        journal.write(json.dumps(progress) + "\n")
                        journal.flush()
                        engine.os.fsync(journal.fileno())
                        engine.atomic_json(
                            out / "partial-layer.json",
                            {**progress, "accepted_nodes": [asdict(n) for group in groups.values() for n in group]},
                        )
                        print(json.dumps(progress), flush=True)
                        last_progress = time.monotonic()
                    nxt = child(node, e)
                    if nxt is not None:
                        groups.setdefault(nxt.shift, []).append(nxt)
                if status.startswith("partial"):
                    break
            if status.startswith("partial"):
                break  # keep last complete layer, never mix depths
            candidates = sum(map(len, groups.values()))
            kept = [n for key in sorted(groups) for n in sorted(groups[key], key=rank)[:64]]
            row = {
                "depth": depth,
                "attempted_extensions": attempted,
                "nonempty_children": candidates,
                "beam_discarded": candidates - len(kept),
                "retained": len(kept),
                "head_counts": {str(k): min(len(v), 64) for k, v in groups.items()},
            }
            journal.write(json.dumps(row) + "\n")
            journal.flush()
            engine.os.fsync(journal.fileno())
            print(json.dumps(row), flush=True)
            if not kept:
                status = "beam_extinct_using_previous_layer"
                break
            nodes = kept
            engine.atomic_json(out / "checkpoint.json", {"depth": depth, "nodes": [asdict(n) for n in nodes]})
    seeds = []
    for node in nodes:
        first, modulus, count = lattice(node)
        indices = sorted({0, count - 1})
        for index in indices:
            root = first + modulus * index
            seeds.append(
                {
                    "ordinal": len(seeds),
                    "seed_id": f"P{len(seeds):04}",
                    "root": str(root),
                    "stratum": f"biased_exact_prefix_depth_{len(node.word)}_head_{node.shift}",
                    "prefix_word": list(node.word),
                    "shift": node.shift,
                }
            )
    endpoint_discarded = max(0, len(seeds) - 2048)
    seeds = seeds[:2048]
    manifest = {
        "schema": "fr04_odd_probe_seeds_v1",
        "license_state": "FINITE_NECESSARY_PREFIX_ONLY",
        "selection_status": status,
        "selection": "64 SHA256-ranked cylinders per head per depth; endpoints only",
        "seeds": seeds,
        "caps": {
            "attempted_seeds": len(seeds),
            "odd_steps_per_seed": 2048,
            "total_odd_steps": 2_000_000,
            "bit_length_per_state": 512,
            "wall_seconds": 300,
            "flush_every_observed_steps": 32,
            "workers": 1,
        },
    }
    engine.atomic_json(out / "manifest.json", manifest)
    result = {
        "status": status,
        "depth": len(nodes[0].word),
        "seeds": len(seeds),
        "retained_cylinders": len(nodes),
        "endpoint_discarded": endpoint_discarded,
        "attempted_extensions": attempted,
        "elapsed_seconds": time.monotonic() - started,
    }
    engine.atomic_json(out / "summary.json", result)
    return result


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    print(json.dumps(select(Path(sys.argv[1]))), flush=True)
