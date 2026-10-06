#!/usr/bin/env python3
"""Restore the exact saved CW-1 output; performs no mathematical replay."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import zlib


def restore(source: Path, destination: Path) -> None:
    packed = json.loads(source.read_text(encoding="utf-8"))
    if packed.get("encoding") != "zlib+base64":
        raise ValueError("Unsupported encoding")
    expected = packed["original_bytes"]
    if not isinstance(expected, int) or not 0 <= expected <= 1048576:
        raise ValueError("Invalid decoded size")
    compressed = base64.b64decode("".join(packed["chunks"]), validate=True)
    decoder = zlib.decompressobj()
    raw = decoder.decompress(compressed, expected + 1)
    if len(raw) != expected or not decoder.eof or decoder.unused_data:
        raise ValueError("Decoded payload size or stream mismatch")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != packed["original_sha256"]:
        raise ValueError("SHA-256 mismatch")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    print(json.dumps({"bytes": len(raw), "sha256": digest, "output": str(destination)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("packed", type=Path)
    parser.add_argument("output", type=Path)
    arguments = parser.parse_args()
    restore(arguments.packed, arguments.output)
