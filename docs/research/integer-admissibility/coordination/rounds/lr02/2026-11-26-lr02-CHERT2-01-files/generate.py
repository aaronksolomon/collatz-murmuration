"""CHERT2 fixed five-request shared-tail pilot, not a search."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

def window(seed: int, length: int) -> str:
    bits = []
    x = seed
    for _ in range(length):
        bit = x % 2
        bits.append(str(bit))
        x = (3*x+1)//2 if bit else x//2
    return "".join(bits)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    w = window(11750041759, 485)
    assert w[-5:].count("1") == 2
    tail = w[:480]
    q = window(41, 62)
    assert q.count("1") == 39
    assert 11750041759 % 9 == 4 and 41 % 3 == 2
    specs = [
        ("10010"+tail, [485,306], "merge-parent", "10010", "11750041759", 480, "merge-child"),
        ("00110"+tail, [485,306], "merge-child", "00110", "11750041759", 480, "merge-parent"),
        ("01010"+tail, [485,306], "adjacent-nonmerge", "01010", "11750041759", 480, "merge-parent"),
        ("100"+q, [65,40], "cross-row-parent", "100", "41", 62, "cross-row-child"),
        ("001"+q, [65,40], "cross-row-child", "001", "41", 62, "cross-row-parent"),
    ]
    with args.output.open("x") as out:
        for word,row,label,prefix,seed,length,contrast in specs:
            assert [len(word),word.count("1")] == row
            out.write(json.dumps({"word":word,"expected_row":row,
              "provenance":{"generator":"CHERT2 fixed inverse-prefix pilot",
              "phase":"constructed prefix cut","reason":"test CH2-S/M/B",
              "prior_coverage":"PRC1-S; SRRA native control; candidate CH2-S/M/B",
              "contrast":contrast,"label":label,"prefix":prefix,
              "tail_seed":seed,"tail_offset":0,"tail_length":length}},
              sort_keys=True)+"\n")

if __name__ == "__main__":
    main()
