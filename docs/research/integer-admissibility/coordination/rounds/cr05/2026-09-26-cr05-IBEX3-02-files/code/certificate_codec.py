#!/usr/bin/env python3
"""Lossless JSON packaging for the exact IBEX3 execution output; no research tests.

Only repeated root-record field names and consecutive integer lists are compressed.
Decode restores the ORIGINAL JSON bytes and verifies their SHA-256 before writing.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

FIELDS = ["root", "g", "terminal", "first", "nodes", "edges", "returns", "disposition"]


def encode(x):
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    if isinstance(x, list):
        if len(x) >= 4 and all(type(v) is int for v in x) and x == list(range(x[0], x[-1] + 1)):
            return {"inclusive_integer_range": [x[0], x[-1]]}
        return [encode(v) for v in x]
    return x


def decode(x):
    if isinstance(x, dict):
        if set(x) == {"inclusive_integer_range"}:
            lo, hi = x["inclusive_integer_range"]
            if not (type(lo) is int and type(hi) is int and 0 <= hi - lo <= 100000):
                raise ValueError("invalid compressed range")
            return list(range(lo, hi + 1))
        return {k: decode(v) for k, v in x.items()}
    return [decode(v) for v in x] if isinstance(x, list) else x


def pack(raw: bytes) -> bytes:
    obj = json.loads(raw)
    if any(list(row) != FIELDS for row in obj["root_graphs"]):
        raise ValueError("unexpected root-record field order")
    obj["root_graphs"] = [[row[k] for k in FIELDS] for row in obj["root_graphs"]]
    certificate = {"format": "IBEX3-lossless-JSON-v1", "root_graph_fields": FIELDS,
                   "source_sha256": hashlib.sha256(raw).hexdigest(), "data": encode(obj)}
    return (json.dumps(certificate, separators=(",", ":")) + "\n").encode()


def unpack(raw: bytes) -> bytes:
    cert = json.loads(raw)
    if cert["format"] != "IBEX3-lossless-JSON-v1" or cert["root_graph_fields"] != FIELDS:
        raise ValueError("unrecognized certificate format")
    obj = decode(cert["data"])
    obj["root_graphs"] = [dict(zip(FIELDS, row, strict=True)) for row in obj["root_graphs"]]
    restored = (json.dumps(obj, separators=(",", ":")) + "\n").encode()
    if hashlib.sha256(restored).hexdigest() != cert["source_sha256"]:
        raise ValueError("decoded certificate digest mismatch")
    return restored


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["pack", "unpack"])
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    a.output.write_bytes((pack if a.mode == "pack" else unpack)(a.input.read_bytes()))
