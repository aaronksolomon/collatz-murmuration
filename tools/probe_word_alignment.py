"""Bounded controlled-word alignment probe; word-alignment-prereg.md owns scope."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import resource
import time
from pathlib import Path

from collatz.sr_row_search import N, U
from collatz.word_alignment import Placement, edit_diagnostic, placement, replay

SEED = 2026111503
CONTROL = Path(
    "docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-14-sr03-CPR1-08-files/best-control.json"
)
OPERATORS = ("adjacent", "distant", "reverse", "rotate")


def uniform(rng: random.Random) -> str:
    positions = set(rng.sample(range(N), U))
    return "".join(str(int(i in positions)) for i in range(N))


def composition(rng: random.Random, total: int, parts: int) -> list[int]:
    cuts = [0, *sorted(rng.sample(range(1, total), parts - 1)), total]
    return [b - a for a, b in zip(cuts, cuts[1:])]


def seeds(rng: random.Random) -> list[tuple[str, str]]:
    words = [(f"uniform-{i}", uniform(rng)) for i in range(4)]
    balanced = "".join(str((i + 1) * U // N - i * U // N) for i in range(N))
    for i in range(4):
        at = i * N // 4
        words.append((f"balanced-{i}", balanced[at:] + balanced[:at]))
    for runs in (2, 8, 32, 128):
        word = "".join("1" * a + "0" * b for a, b in zip(composition(rng, U, runs), composition(rng, N - U, runs)))
        words.append((f"runs-{runs}", word))
    for label, word in (("two-block", "0" * (N - U) + "1" * U), ("alternating", "10" * (N - U) + "1" * (2 * U - N))):
        for i in range(4):
            at = i * N // 4
            words.append((f"{label}-{i}", word[at:] + word[:at]))
    words.append(("previous-forced-rise", json.loads(CONTROL.read_text())["word"]))
    return words


def mutate(word: str, operator: str, rng: random.Random) -> tuple[str, dict]:
    if operator == "adjacent":
        a = rng.choice([i for i in range(N - 1) if word[i] != word[i + 1]])
        b = a + 1
    elif operator == "distant":
        a = rng.randrange(N)
        b = rng.choice([i for i, ch in enumerate(word) if ch != word[a]])
        a, b = sorted((a, b))
    elif operator == "reverse":
        a, b = sorted(rng.sample(range(N + 1), 2))
        return word[:a] + word[a:b][::-1] + word[b:], dict(a=a, b=b)
    elif operator == "rotate":
        at = rng.randrange(1, N)
        return word[at:] + word[:at], dict(at=at)
    else:
        raise ValueError(operator)
    return word[:a] + word[b] + word[a + 1 : b] + word[a] + word[b + 1 :], dict(a=a, b=b)


class BudgetReached(Exception):
    pass


class Run:
    def __init__(self, output: Path):
        self.output = output
        output.mkdir(parents=True, exist_ok=True)
        self.begin = time.monotonic()
        self.file = (output / "attempts.jsonl").open("x")
        self.events = (output / "events.jsonl").open("x")
        self.count = 0
        self.seen: set[str] = set()
        self.best: tuple[int, Placement] | None = None
        self.incumbents: dict[str, tuple[int, Placement]] = {}

    def checkpoint(self, status: str) -> None:
        self.file.flush()
        row = dict(
            status=status,
            evaluations=self.count,
            unique_words=len(self.seen),
            elapsed=time.monotonic() - self.begin,
            best_id=self.best[0] if self.best else None,
            best=self.best[1].metrics() if self.best else None,
        )
        self.events.write(json.dumps(row) + "\n")
        self.events.flush()
        (self.output / "status.tmp").write_text(json.dumps(row, indent=2) + "\n")
        (self.output / "status.tmp").replace(self.output / "status.json")
        print(json.dumps(row), flush=True)

    def evaluate(self, word: str, phase: str, family: str, parent=None, operator="none", edit=None):
        if self.count >= 5000 or time.monotonic() - self.begin >= 180:
            raise BudgetReached
        if word.count("1") != U or len(word) != N:
            raise ValueError("Edit changed the row.")
        result = placement(word)
        identity = hashlib.sha256(word.encode()).hexdigest()
        row = dict(
            id=self.count,
            phase=phase,
            family=family,
            operator=operator,
            edit=edit,
            word=word,
            sha256=identity,
            duplicate=identity in self.seen,
            start=hex(result.start),
            end=hex(result.end),
            numerator=hex(result.numerator),
            residue=hex(result.residue),
            determinant=hex(result.determinant),
            **result.metrics(),
            parent=parent[0] if parent else None,
        )
        if parent and parent[1].word != word:
            row.update(edit_diagnostic(parent[1], result))
        self.file.write(json.dumps(row) + "\n")
        self.file.flush()
        current = self.count, result
        self.seen.add(identity)
        self.count += 1
        if self.best is None or result.relative_error < self.best[1].relative_error:
            self.best = current
        if self.count % 16 == 0:
            self.checkpoint("running")
        return current

    def finish(self, status: str) -> None:
        self.checkpoint(status)
        records = []
        for family, (identity, result) in self.incumbents.items():
            values, diagnostics = replay(result)
            records.append(
                dict(
                    id=identity,
                    family=family,
                    word=result.word,
                    start=hex(result.start),
                    end=hex(result.end),
                    numerator=hex(result.numerator),
                    determinant=hex(result.determinant),
                    **result.metrics(),
                    **diagnostics,
                )
            )
        (self.output / "incumbents.json").write_text(json.dumps(records, indent=2) + "\n")
        self.file.close()
        self.events.close()


def main() -> None:  # noqa: C901 — fixed preregistered phases and failure preservation
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    # macOS ru_maxrss is bytes. RLIMIT_AS is not reliably implemented there;
    # a conservative file/data allocation ceiling and per-generation RSS check
    # supplement the fixed count/time budget.
    run = Run(args.output)
    rng = random.Random(SEED)
    status = "completed"
    try:
        original = {}
        for family, word in seeds(rng):
            original[family] = run.evaluate(word, "seed", family)
        run.incumbents.update(original)
        for family, parent in original.items():
            for j in range(16):
                op = OPERATORS[j % 4]
                word, edit = mutate(parent[1].word, op, rng)
                run.evaluate(word, "paired", family, parent, op, edit)
        for _ in range(128):
            run.evaluate(uniform(rng), "uniform-comparator", "uniform")
        for generation in range(8):
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512 * 1024**2:
                raise BudgetReached
            for family, parent in list(run.incumbents.items()):
                winner = parent
                for j in range(12):
                    op = OPERATORS[j % 4]
                    word, edit = mutate(parent[1].word, op, rng)
                    child = run.evaluate(word, f"adaptive-{generation + 1}", family, parent, op, edit)
                    if child[1].relative_error < winner[1].relative_error:
                        winner = child
                run.incumbents[family] = winner
            run.checkpoint(f"generation-{generation + 1}")
    except BudgetReached:
        status = "partial-resource-cap"
    except Exception:
        status = "failed"
        run.checkpoint("failed")
        raise
    finally:
        run.finish(status if status != "completed" else "collection-finished")


if __name__ == "__main__":
    main()
