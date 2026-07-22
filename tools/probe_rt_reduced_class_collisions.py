#!/usr/bin/env python3
"""Find certified legal reduced-class collisions by exact prefix enumeration."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cyclic_numerator  # noqa: E402
from collatz.cylinders import cylinder_pair, word_summary  # noqa: E402
from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import (  # noqa: E402
    mechanical_weights,
    rooted_from_bridge,
)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def legal_prefix_count(*, n: int, u: int, height: int, prefix_length: int) -> int:
    """Count the exact legal prefixes used by the collision search."""
    increments = mechanical_increments(u, n - u)
    counts = {0: 1}
    for phase in range(1, prefix_length):
        next_counts: dict[int, int] = {}
        for previous, count in counts.items():
            for value in range(min(height, previous + increments[phase - 1]) + 1):
                next_counts[value] = next_counts.get(value, 0) + count
        counts = next_counts
    return sum(counts.values())


def _decorate_bridge(bridge: tuple[int, ...], *, n: int, u: int) -> dict[str, object]:
    gaps = rooted_from_bridge(bridge, n - u)
    parity = tuple(value for gap in gaps for value in (1, *(0,) * gap))
    numerator = cyclic_numerator(parity)
    cylinders = cylinder_pair(word_summary(parity))
    weights = mechanical_weights(u, n - u)
    defect = sum(weight * ((1 << bridge[index]) - 1) // (1 << bridge[index]) for index, weight in enumerate(weights))
    return {
        "bridge": bridge,
        "gaps": gaps,
        "rooted_numerator": numerator,
        "cylinder_residue": cylinders.residue,
        "cylinder_endpoint": cylinders.endpoint,
        "defect": defect,
        "defect_class": defect % ((1 << n) - 3**u),
    }


def _summary_text(metadata: dict[str, object]) -> str:
    return f"""# RT-C10 Reduced-Class Collision Pilot

Date: 2026-07-22  
Status: {metadata["status"]}

- reduced row: `({metadata["n"]},{metadata["u"]})`
- height cap: `{metadata["height"]}`
- prefix length: `{metadata["prefix_length"]}`
- declared legal prefixes: `{metadata["declared_prefixes"]}`
- processed prefixes: `{metadata["processed_prefixes"]}`
- distinct endpoint/residue states: `{metadata["states"]}`
- certified collision pairs: `{metadata["collisions"]}`
- verification failures: `{metadata["failures"]}`
- collisions: [`{Path(str(metadata["collision_path"])).name}`]({Path(str(metadata["collision_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

Two prefixes collide only when they have the same endpoint height and the
same scaled partial defect modulo $2^M D_0$.  Appending the identical all-zero
suffix therefore produces two distinct complete endpoint-zero legal bridges
whose exact defects agree modulo $D_0$.  The condition is sufficient, so an
empty result excludes only this prefix-collision construction on the declared
finite prefix language.
"""


def run_probe(  # noqa: C901
    *,
    n: int,
    u: int,
    height: int,
    prefix_length: int,
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Enumerate the declared legal prefixes and emit collision certificates."""
    if not 1 < prefix_length <= u or height < 1 or checkpoint_every < 1:
        raise ValueError("invalid prefix, height, or checkpoint parameters")
    denominator = (1 << n) - 3**u
    if denominator <= 0:
        raise ValueError("collision search requires positive D0")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    collision_path = output_prefix.with_name(output_prefix.name + "_collisions.jsonl")
    failure_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (collision_path, failure_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    increments = mechanical_increments(u, n - u)
    weights = mechanical_weights(u, n - u)
    scale = 1 << height
    modulus = scale * denominator
    contributions = tuple(
        tuple(weight * (scale - (1 << (height - value))) for value in range(height + 1)) for weight in weights
    )
    metadata: dict[str, object] = {
        "status": "running",
        "n": n,
        "u": u,
        "height": height,
        "prefix_length": prefix_length,
        "declared_prefixes": legal_prefix_count(n=n, u=u, height=height, prefix_length=prefix_length),
        "processed_prefixes": 0,
        "states": 0,
        "collisions": 0,
        "failures": 0,
        "collision_path": str(collision_path),
        "failure_path": str(failure_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    first_paths: dict[tuple[int, int], tuple[int, ...]] = {}

    def checkpoint() -> None:
        metadata["states"] = len(first_paths)
        metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    with (
        collision_path.open("x", encoding="utf-8") as collision_handle,
        failure_path.open("x", encoding="utf-8") as failure_handle,
    ):
        checkpoint()

        def visit(prefix: tuple[int, ...], scaled_defect: int) -> None:
            if len(prefix) == prefix_length:
                metadata["processed_prefixes"] = int(metadata["processed_prefixes"]) + 1
                key = (prefix[-1], scaled_defect % modulus)
                previous = first_paths.get(key)
                if previous is None:
                    first_paths[key] = prefix
                elif previous != prefix:
                    try:
                        left = (*previous, *(0,) * (u + 1 - prefix_length))
                        right = (*prefix, *(0,) * (u + 1 - prefix_length))
                        left_record = _decorate_bridge(left, n=n, u=u)
                        right_record = _decorate_bridge(right, n=n, u=u)
                        difference = int(right_record["defect"]) - int(left_record["defect"])
                        if difference % denominator:
                            raise ArithmeticError("completed bridges do not share a reduced class")
                        collision_handle.write(
                            json.dumps(
                                {
                                    "endpoint_height": key[0],
                                    "scaled_partial_residue": key[1],
                                    "defect_difference_quotient": difference // denominator,
                                    "left": left_record,
                                    "right": right_record,
                                },
                                separators=(",", ":"),
                            )
                            + "\n"
                        )
                        collision_handle.flush()
                        metadata["collisions"] = int(metadata["collisions"]) + 1
                    except Exception as error:  # noqa: BLE001 - retain exact failed certificate
                        metadata["failures"] = int(metadata["failures"]) + 1
                        failure_handle.write(
                            json.dumps(
                                {"prefix": prefix, "error": f"{type(error).__name__}: {error}"},
                                separators=(",", ":"),
                            )
                            + "\n"
                        )
                processed = int(metadata["processed_prefixes"])
                if processed % checkpoint_every == 0:
                    failure_handle.flush()
                    checkpoint()
                    print(
                        f"[progress] prefixes={processed}/{metadata['declared_prefixes']} "
                        f"states={len(first_paths)} collisions={metadata['collisions']} "
                        f"failures={metadata['failures']}",
                        flush=True,
                    )
                return

            phase = len(prefix)
            previous_height = prefix[-1]
            maximum = min(height, previous_height + increments[phase - 1])
            for value in range(maximum + 1):
                visit(prefix + (value,), scaled_defect + contributions[phase][value])

        visit((0,), 0)

    metadata["status"] = "complete exact prefix collision search"
    checkpoint()
    print(
        f"[summary] prefixes={metadata['processed_prefixes']} states={metadata['states']} "
        f"collisions={metadata['collisions']} failures={metadata['failures']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse arguments and run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=65)
    parser.add_argument("--u", type=int, default=41)
    parser.add_argument("--height", type=int, choices=(1, 2), required=True)
    parser.add_argument("--prefix-length", type=int, required=True)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_rt_reduced_class_collisions.py "
        f"--n {args.n} --u {args.u} --height {args.height} --prefix-length {args.prefix_length} "
        f"--output-prefix {args.output_prefix} --checkpoint-every {args.checkpoint_every} "
        f"--session-name {args.session_name}"
    )
    run_probe(
        n=args.n,
        u=args.u,
        height=args.height,
        prefix_length=args.prefix_length,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
