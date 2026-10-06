"""Algebraic structure of singleton words and their cycle candidacy.

A singleton word has no two adjacent 1-bit positions.  For positions
p_0 < p_1 < ... < p_{u-1} forming an arithmetic progression with step 2
(p_k = a + 2k), the ρ formula gives a geometric series:

    ρ_AP(a) = Σ_{k=0}^{u-1} 3^{u-1-k} · 2^{a+2k}
             = 2^a · Σ_{k=0}^{u-1} 3^{u-1-k} · 4^k
             = 2^a · (4^u - 3^u)

Since D = 2^n - 3^u, when n = 2u we have 4^u - 3^u = 2^{2u} - 3^u = D, so

    ρ_AP(a) = 2^a · D  ≡  0  mod D

for every valid a.  These arithmetic-progression (AP) singletons are thus
exact cycle words for every row (2u, u).

For n ≠ 2u the formula still holds but 4^u - 3^u ≠ D, so AP singletons are
not generally cycle words.

This probe:
  1. Enumerates all singletons for each row.
  2. Identifies which are AP (step-2 arithmetic progressions).
  3. Verifies the formula ρ_AP(a) = 2^a · (4^u - 3^u) exactly.
  4. Reports which singletons are cycle words (D | ρ) and whether they are AP.
  5. Tests the n = 2u special case: all AP singletons are cycle words.

PROGRESS {step}/{total} emitted per row.
"""
# ruff: noqa: E402
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_rho_cf_subclass import _enumerate_words

# ---------------------------------------------------------------------------
# AP singleton classification
# ---------------------------------------------------------------------------

def _is_ap_singleton(positions: list[int]) -> bool:
    """True iff positions form an arithmetic progression with step exactly 2."""
    s = sorted(positions)
    if len(s) < 2:
        return True  # single element: trivially AP with any step
    return all(s[i + 1] - s[i] == 2 for i in range(len(s) - 1))


def _rho_ap_formula(a: int, u: int) -> int:
    """Compute ρ_AP(a) = 2^a * (4^u - 3^u) for AP singleton starting at a."""
    return (1 << a) * (4**u - 3**u)


# ---------------------------------------------------------------------------
# Result types
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SingletonRecord:
    positions: tuple[int, ...]
    rho: int
    rho_mod_d: int
    is_cycle_word: bool
    is_ap: bool
    ap_start: int | None     # 'a' if AP, else None
    formula_rho: int | None  # 2^a*(4^u-3^u) if AP, else None
    formula_matches: bool    # True if formula_rho == rho (always True for AP)


@dataclass(frozen=True)
class SingletonAlgebraicResult:
    n: int
    u: int
    d: int
    n_is_2u: bool
    total_words: int
    singleton_count: int
    cycle_words: int        # words with D | rho (over all C(n,u) words)
    singleton_cycle_words: int   # singletons with D | rho
    ap_count: int
    ap_cycle_count: int     # AP singletons with D | rho
    ap_formula_correct: bool  # ρ_AP(a) = 2^a*(4^u-3^u) for all AP singletons
    ap_all_cycle_when_n_eq_2u: bool  # True iff n=2u => all AP are cycle words
    records: tuple[SingletonRecord, ...]


def run_singleton_algebraic(
    n: int, u: int, *, output: TextIO = sys.stdout
) -> SingletonAlgebraicResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")

    total = comb(n, u)
    print(f"PROGRESS ({n},{u}) D={d} n_is_2u={n == 2*u} ...", file=output, flush=True)

    words = _enumerate_words(n, u)
    # Count all cycle words
    all_cycle = sum(1 for rho, _ in words if rho % d == 0)

    records: list[SingletonRecord] = []
    for rho, pos in words:
        s = sorted(pos)
        # Is it a singleton? No two adjacent
        is_single = all(s[i + 1] - s[i] >= 2 for i in range(len(s) - 1))
        if not is_single:
            continue
        is_ap = _is_ap_singleton(pos)
        ap_start = s[0] if is_ap else None
        formula_rho = _rho_ap_formula(s[0], u) if is_ap else None
        formula_matches = (formula_rho == rho) if is_ap else True
        records.append(SingletonRecord(
            positions=tuple(s),
            rho=rho,
            rho_mod_d=rho % d,
            is_cycle_word=(rho % d == 0),
            is_ap=is_ap,
            ap_start=ap_start,
            formula_rho=formula_rho,
            formula_matches=formula_matches,
        ))

    ap_records = [r for r in records if r.is_ap]
    ap_formula_correct = all(r.formula_matches for r in ap_records)

    # For n=2u, all AP singletons should be cycle words
    ap_all_cycle = all(r.is_cycle_word for r in ap_records)

    return SingletonAlgebraicResult(
        n=n,
        u=u,
        d=d,
        n_is_2u=(n == 2 * u),
        total_words=total,
        singleton_count=len(records),
        cycle_words=all_cycle,
        singleton_cycle_words=sum(r.is_cycle_word for r in records),
        ap_count=len(ap_records),
        ap_cycle_count=sum(r.is_cycle_word for r in ap_records),
        ap_formula_correct=ap_formula_correct,
        ap_all_cycle_when_n_eq_2u=ap_all_cycle if n == 2 * u else True,
        records=tuple(records),
    )


def _print_summary(res: SingletonAlgebraicResult, output: TextIO) -> None:
    print(
        f"\n### ({res.n},{res.u})  D={res.d}  n=2u={'Y' if res.n_is_2u else 'N'}",
        file=output,
    )
    print(
        f"  total={res.total_words}  singletons={res.singleton_count}"
        f"  AP={res.ap_count}  cycle_words={res.cycle_words}"
        f"  singleton_cycles={res.singleton_cycle_words}"
        f"  AP_cycles={res.ap_cycle_count}  formula_ok={res.ap_formula_correct}",
        file=output,
    )
    for r in res.records:
        tag = ""
        if r.is_ap:
            tag += f"  AP(a={r.ap_start}) formula={r.formula_rho}"
        if r.is_cycle_word:
            tag += "  *** CYCLE ***"
        print(
            f"  {list(r.positions)}  ρ={r.rho}  ρ mod D={r.rho_mod_d}{tag}",
            file=output,
        )
    output.flush()


def _default_rows() -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (10, 5), (11, 6), (12, 6), (13, 8),
        (16, 9), (16, 10),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="n/u", default=None)
    args = parser.parse_args(argv)

    from tools.survey_integer_near_cycles import parse_row

    rows = (
        [parse_row(r) for r in args.rows]
        if args.rows
        else _default_rows()
    )
    rows = [(n, u) for n, u in rows if 0 < 2**n - 3**u]

    print(
        f"# Singleton Algebraic Structure  rows={len(rows)}\n"
        f"Theorem: ρ_AP(a) = 2^a·(4^u−3^u); for n=2u, 4^u−3^u=D → AP⟹cycle word.",
        flush=True,
    )

    print(
        "| row | D | n=2u | singletons | AP | singleton_cycles | AP_cycles | formula_ok |",
        file=sys.stdout,
    )
    print("|---|---:|:---:|---:|---:|---:|---:|:---:|", file=sys.stdout)

    for n, u in rows:
        res = run_singleton_algebraic(n, u, output=sys.stdout)
        print(
            f"| ({n},{u}) | {res.d} | {'Y' if res.n_is_2u else 'N'} "
            f"| {res.singleton_count} | {res.ap_count} "
            f"| {res.singleton_cycle_words} | {res.ap_cycle_count} "
            f"| {'Y' if res.ap_formula_correct else 'N'} |",
            file=sys.stdout,
            flush=True,
        )
        _print_summary(res, sys.stdout)


if __name__ == "__main__":
    main()
