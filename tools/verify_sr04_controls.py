"""Replay published SR04 controls with exact native and precision checks; no search."""

import json
from pathlib import Path


def verify_control(row: dict) -> None:
    word = row["word"]
    raw = row.get("start", row.get("start_hex"))
    start = int(raw, 0) if isinstance(raw, str) else raw
    value = start
    states = [value]
    for bit in word:
        if value % 2 != int(bit):
            raise ValueError("Non-native prescribed parity")
        value = (3 * value + 1) // 2 if value % 2 else value // 2
        states.append(value)
    if len(word) == 485 and (word.count("1") != 306 or min(states) <= 2):
        raise ValueError("485-row predicate failed")
    endpoint = row.get("end", row.get("endpoint"))
    if endpoint is not None:
        endpoint = int(endpoint, 0) if isinstance(endpoint, str) else endpoint
        if endpoint != value:
            raise ValueError("Endpoint mismatch")
    if "q_ge_point1" in row and bool(row["q_ge_point1"]) != (abs(value - start) ** 10 <= start**9):
        raise ValueError("Exact quality flag mismatch")


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    count = 0
    for path in (root / "data/sr-sawtooth-returns/witnesses.json", root / "data/sr-return-controls/witnesses.json"):
        packet = json.loads(path.read_text())
        for rows in packet.values():
            if isinstance(rows, list):
                for row in rows:
                    if isinstance(row, dict) and "word" in row:
                        verify_control(row)
                        count += 1
    if count < 2:
        raise ValueError("Expected selected actual controls")
    print(f"PASS: {count} saved native controls; exact integer replay, no search.")


if __name__ == "__main__":
    main()
