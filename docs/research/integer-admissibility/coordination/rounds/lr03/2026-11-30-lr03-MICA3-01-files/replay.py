"""Replay only MICA3's four published requests with exact frozen source bytes."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from pathlib import Path

OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[6]
EVALUATOR = (
    OWN.parent.parent
    / "lr02"
    / "2026-11-26-lr02-CPR1-01-files"
    / "evaluate.py"
)
SOURCE_HASHES = {
    EVALUATOR: "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae",
    ROOT / "collatz/cycles.py":
        "eee56de0f116a31dab1457b43d40c0d0fde038be6de13ec33212e9674ac7e4dd",
    ROOT / "collatz/word_alignment.py":
        "e8e7e17be9ed6597c16218e1ef2898db6bbb2d9d39ba660dc17e8b1a4b850412",
}
OLD_EVALUATOR_HASH = "0e2cac2905400a8abf641ad1ce64f914e6e4d7ffa75715f009370f6591ddfa5e"


def main() -> None:
    started = time.monotonic()
    source_checks: list[dict] = []
    for path, expected in SOURCE_HASHES.items():
        raw = path.read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        if actual != expected:
            raise ValueError(f"Frozen source mismatch: {path}")
        source_checks.append({
            "path": str(path.relative_to(ROOT)),
            "frozen_sha256": actual,
            "sha256_with_original_extra_newline": hashlib.sha256(raw + b"\n").hexdigest(),
        })

    requests = [json.loads(line) for line in (OWN / "requests.jsonl").read_text().splitlines() if line.strip()]
    originals = [json.loads(line) for line in (OWN / "witnesses-01.jsonl").read_text().splitlines() if line.strip()]
    if len(requests) != 4 or len(originals) != 4:
        raise ValueError("Replay is restricted to the existing four requests.")
    sys.path.insert(0, str(ROOT))
    spec = importlib.util.spec_from_file_location("lr02_frozen_evaluator", EVALUATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the frozen evaluator.")
    evaluator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evaluator)

    records: list[dict] = []
    comparisons: list[dict] = []
    for index, (request, old) in enumerate(zip(requests, originals, strict=True)):
        if time.monotonic() - started > 30:
            raise TimeoutError("Four-request replay exceeded its time ceiling.")
        record = evaluator.evaluate_request(request)
        if old.get("evaluator_sha256") != OLD_EVALUATOR_HASH:
            raise ValueError("Original evaluator provenance differs from the published receipt.")
        changed = sorted(key for key in old.keys() | record.keys() if old.get(key) != record.get(key))
        if changed != ["evaluator_sha256"]:
            raise ValueError(f"Non-provenance change in request {index}: {changed}")
        records.append(record)
        comparisons.append({"request_index": index, "changed_fields": changed, "all_other_fields_equal": True})

    encoded = "".join(json.dumps(record, sort_keys=True) + "\n" for record in records)
    if len(encoded.encode("utf-8")) > 900_000:
        raise ValueError("Replay output exceeds its byte ceiling.")
    with (OWN / "witnesses-02.jsonl").open("x", encoding="utf-8") as stream:
        stream.write(encoded)
    receipt = {
        "source_commit": "c6668b193b504d5a14bdbd0b7912527ab82abdc4",
        "status": "passed",
        "records": len(records),
        "seconds": round(time.monotonic() - started, 6),
        "source_checks": source_checks,
        "comparisons": comparisons,
        "original_shard_sha256": hashlib.sha256((OWN / "witnesses-01.jsonl").read_bytes()).hexdigest(),
        "replay_shard_sha256": hashlib.sha256(encoded.encode("utf-8")).hexdigest(),
        "unique_native_requests": len(requests),
    }
    with (OWN / "provenance-replay.json").open("x", encoding="utf-8") as stream:
        json.dump(receipt, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps(receipt, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
