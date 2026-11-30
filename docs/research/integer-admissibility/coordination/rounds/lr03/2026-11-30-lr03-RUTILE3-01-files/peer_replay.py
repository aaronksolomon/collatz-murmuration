"""Exactly four preregistered peer-fixture replays; no trajectory search."""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
EVALUATOR = REPO / "docs/research/integer-admissibility/coordination/rounds/lr02/2026-11-26-lr02-CPR1-01-files/evaluate.py"
PINS = {
    EVALUATOR: "944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae",
    REPO / "collatz/cycles.py": "eee56de0f116a31dab1457b43d40c0d0fde038be6de13ec33212e9674ac7e4dd",
    REPO / "collatz/word_alignment.py": "e8e7e17be9ed6597c16218e1ef2898db6bbb2d9d39ba660dc17e8b1a4b850412",
}
SOURCE_HASH = "0e2cac2905400a8abf641ad1ce64f914e6e4d7ffa75715f009370f6591ddfa5e"


def main() -> None:
    started = time.monotonic()
    output_names = ("requests-03.jsonl", "witnesses-03.jsonl", "peer-replay-receipt.json")
    if any((HERE / name).exists() for name in output_names):
        raise FileExistsError("Prior fixed replay outputs must be preserved.")
    for path, expected in PINS.items():
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Frozen input hash mismatch: {path.name}")
    if hashlib.sha256(EVALUATOR.read_bytes() + b"\n").hexdigest() != SOURCE_HASH:
        raise ValueError("Expected one-newline source hash not reproduced.")
    requests = [json.loads(line) for line in (HERE / "mica-requests-source.jsonl").read_text().splitlines()]
    sources = [json.loads(line) for line in (HERE / "mica-witnesses-source.jsonl").read_text().splitlines()]
    if len(requests) != 4 or len(sources) != 4:
        raise ValueError("Exactly four fixed source requests and records required.")
    spec = importlib.util.spec_from_file_location("rutile3_peer_evaluator", EVALUATOR)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load frozen evaluator.")
    evaluator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(evaluator)
    outputs = []
    receipts = []
    for index, (request, source) in enumerate(zip(requests, sources), 1):
        if request != source["request"] or source["schema"] != "lr02-v1":
            raise ValueError("Source request/schema mismatch.")
        fresh = evaluator.evaluate_request(request)
        if source["evaluator_sha256"] != SOURCE_HASH or fresh["evaluator_sha256"] != PINS[EVALUATOR]:
            raise ValueError("Unexpected evaluator provenance.")
        left, right = copy.deepcopy(source), copy.deepcopy(fresh)
        del left["evaluator_sha256"]
        del right["evaluator_sha256"]
        equal = left == right
        obj = fresh["observed_or_lifted"] or fresh["least"]
        receipts.append({
            "source_index": index,
            "all_other_fields_equal": equal,
            "permitted_metadata_difference": "evaluator_sha256",
            "word_id": obj["word_id"],
            "start": obj["start"],
            "endpoint": obj["states"][-1],
            "n": obj["n"],
            "u": obj["u"],
        })
        outputs.append(fresh)
    elapsed = time.monotonic() - started
    with (HERE / "requests-03.jsonl").open("x") as out:
        for item in requests:
            out.write(json.dumps(item, sort_keys=True) + "\n")
    with (HERE / "witnesses-03.jsonl").open("x") as out:
        for item in outputs:
            out.write(json.dumps(item, sort_keys=True) + "\n")
    receipt = {
        "task": "RU3-3 fixed MICA source replay",
        "source_request_blob": "61ee3c7984a946a97c4e2ec89374f80bdc29012f",
        "source_witness_blob": "e3ba32edb70b2a84df3510a55e132aa863f89496",
        "source_evaluator_sha256": SOURCE_HASH,
        "fresh_evaluator_sha256": PINS[EVALUATOR],
        "one_appended_newline_explains_hash": True,
        "source_record_count": len(sources),
        "fresh_record_count": len(outputs),
        "all_semantic_fields_equal": all(r["all_other_fields_equal"] for r in receipts),
        "elapsed_seconds": elapsed,
        "records": receipts,
    }
    with (HERE / "peer-replay-receipt.json").open("x") as out:
        json.dump(receipt, out, indent=2, sort_keys=True)
        out.write("\n")
    print(json.dumps(receipt, sort_keys=True))
    if not receipt["all_semantic_fields_equal"]:
        raise ArithmeticError("Peer replay differs beyond the declared metadata field.")


if __name__ == "__main__":
    main()

