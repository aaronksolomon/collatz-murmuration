"""Complete the finite seed obligation supplied by TRA-S88."""

from __future__ import annotations

import csv
import hashlib
import sys
from fractions import Fraction
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c55_ceil import direct_need
from tools.probe_tra_cover import Run, check_equal
from tools.probe_tra_head import positions
from tools.probe_tra_head_full import admitted_head, decode_head, head_target
from tools.probe_tra_negative import audit_head, terminal_catalogue
from tools.probe_tra_sync import numerator

PREFIX = "TRA-seed-01"
PREREG = Path("docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-seed-01.md")
EXPECTED = {231, 259, 291, 316, 317, 327, 328, 355, 364, 365, 367, 369, 375, 392, 399, 401, 409, 420, 421, 425, 441}


def seed_word(gap: int, k: int = 108) -> str | None:
    if not 1 <= gap <= 441:
        raise ValueError("seed gap outside proved bound")
    value = head_target(k) + gap * 3 ** (2 * k + 3)
    word = decode_head(value, k)
    return word if word is not None and admitted_head(k, value, word) is not None else None


def extension(word: str, h: int) -> str:
    if h < 0 or not word.endswith("1001101111"):
        raise ValueError("invalid extension")
    return word[:-10] + "101" * h + word[-10:]


def main() -> int:
    run = Run(PREFIX, 120, 16 * 1024**2)
    out = csv.DictWriter(run.open("candidates.csv"), "gap accepted word precision capture rank9_seed".split())
    out.writeheader()
    try:
        for path in (
            Path(__file__),
            PREREG,
            Path("tools/run_tra_seed.zsh"),
            Path("tools/probe_tra_head_full.py"),
            Path("tools/probe_tra_negative.py"),
        ):
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        catalogue = terminal_catalogue()
        accepted = []
        for gap in range(1, 442):
            word = seed_word(gap)
            row = dict(
                gap=gap, accepted=int(word is not None), word=word or "", precision="", capture="", rank9_seed=""
            )
            if word is not None:
                x = Fraction(65, 41)
                audit = audit_head(108, word, x, Fraction(1000), x, Fraction(1000), catalogue)
                check_equal(audit["deletion"], "valid", "seed deletion")
                row.update(precision=audit["precision"], capture=audit["capture_time"])
                value9 = head_target(9) + gap * 3**21
                small = decode_head(value9, 9)
                valid9 = small is not None and admitted_head(9, value9, small) is not None
                row["rank9_seed"] = small if valid9 else ""
                for h in (0, 1, 2, 16, 404):
                    grown = extension(word, h)
                    k = 108 + h
                    check_equal(numerator(grown), head_target(k) + gap * 3 ** (2 * k + 3), "extension numerator")
                    check_equal(
                        all(p >= a for p, a in zip(positions(grown), positions("101" * k + "1001100"))),
                        True,
                        "extension order",
                    )
                    for slope in (Fraction(65, 41), Fraction(485, 306), Fraction(19, 10)):
                        check_equal(direct_need(grown, slope), direct_need(word, slope), "need preservation")
                if valid9 and small.endswith("1001101111"):
                    check_equal(extension(small, 99), word, "rank-nine seed extension")
                accepted.append(gap)
                run.emit({"accepted": row})
            out.writerow(row)
            run.state.update(phase="seed", queries=gap, next_gap=gap + 1, accepted=accepted)
            if gap % 16 == 0:
                run.tick()
        run.state.update(
            matches_observed=set(accepted) == EXPECTED,
            extra=sorted(set(accepted) - EXPECTED),
            missing=sorted(EXPECTED - set(accepted)),
            surplus_counts=[sum(c % 3**s == 0 for c in accepted) for s in range(7)],
        )
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
