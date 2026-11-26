"""Validate the LR02 shared witness collection and stream a new local view."""

import argparse
import json
from pathlib import Path

from evaluate import evaluate_request


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    paths = [here / "controls.jsonl", *sorted(here.parent.glob("*-files/witnesses-*.jsonl"))]
    if args.output.name.startswith("witnesses-"):
        raise ValueError("Use collection-view.jsonl, not a witness shard name.")
    with args.output.open("x") as output:
        for path in paths:
            with path.open() as source:
                for line_number, line in enumerate(source, 1):
                    if not line.strip():
                        continue
                    record = json.loads(line)
                    if evaluate_request(record["request"]) != record:
                        raise ValueError(f"Unverified or changed evaluator record: {path}:{line_number}")
                    output.write(
                        json.dumps(
                            {"source": str(path.relative_to(here.parent)), "line": line_number, "record": record},
                            sort_keys=True,
                        )
                        + "\n"
                    )
                    output.flush()


if __name__ == "__main__":
    main()
