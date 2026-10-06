#!/usr/bin/env python3
"""Probe exact exchange-concavity properties of fixed-row RLL geometry.

For every positive-denominator row with ``u + z <= max_uz``, enumerate the
complete labeled fixed-sum simplex

    g in Z_{>=0}^u,  sum(g) = z,

and compute ``R(g) = min_i F_i(g)`` exactly.  The probe tests:

1. additive M-concavity of ``R``;
2. M-concavity of ``log R``, using the equivalent exact product inequality;
3. additive exchange inequality on every eligible cyclic-adjacent counterflow;
4. product exchange inequality on every eligible cyclic-adjacent counterflow.
5. strong ordinal exchange: for every donor, some reciprocal exchange
   improves at least one side or preserves both;
6. weak ordinal exchange: every distinct pair has some such exchange;
7. the ordinal condition on every eligible cyclic-adjacent counterflow.

It also audits whether each nonbalanced word has any improving oriented
predecessor transfer and whether the plateau-selected transfer improves R.

The full fixed-sum simplex is the domain of the M-concavity tests.  Primitive
and mixed-zero-return flags annotate failure witnesses; they do not define a
filtered domain, because those subsets are not generally exchange closed.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from datetime import date
from itertools import combinations
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_local_ladder_chain_charging import (  # noqa: E402, I001
    balanced_canonical,
    centered_walk,
    compute_profile,
    find_extremal_pair_plateau,
)


AXIOMS = (
    "m_additive",
    "m_log_product",
    "adjacent_additive",
    "adjacent_log_product",
    "ordinal_strong",
    "ordinal_weak",
    "ordinal_adjacent",
)

CSV_FIELDS = (
    "event",
    "elapsed_seconds",
    "max_uz",
    "u",
    "z",
    "D",
    "axiom",
    "event_kind",
    "words",
    "pairs_checked",
    "comparisons",
    "failures",
    "failures_both_primitive",
    "failures_both_mixed",
    "failures_both_primitive_mixed",
    "left_value",
    "best_right_value",
    "deficit",
    "x",
    "y",
    "i",
    "j",
    "x_exchange",
    "y_exchange",
    "R_x",
    "R_y",
    "R_x_exchange",
    "R_y_exchange",
    "x_primitive",
    "y_primitive",
    "x_mixed_zero_return",
    "y_mixed_zero_return",
    "x_balanced",
    "y_balanced",
    "x_any_oriented_improvement",
    "y_any_oriented_improvement",
    "x_plateau_improvement",
    "y_plateau_improvement",
    "stats_json",
    "note",
)


def all_compositions(total: int, parts: int):
    """Yield all labeled weak compositions of ``total`` into ``parts``."""
    if total < 0:
        raise ValueError("total must be nonnegative")
    if parts <= 0:
        raise ValueError("parts must be positive")
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in all_compositions(total - first, parts - 1):
            yield (first,) + rest


def canonical_rotation(g: tuple[int, ...]) -> tuple[int, ...]:
    """Return the lexicographically least cyclic rotation of ``g``."""
    return min(g[index:] + g[:index] for index in range(len(g)))


def is_primitive(g: tuple[int, ...]) -> bool:
    """Return whether ``g`` has full cyclic period."""
    size = len(g)
    return all(
        size % period != 0 or any(g[index] != g[index % period] for index in range(size)) for period in range(1, size)
    )


def exchange(g: tuple[int, ...], donor: int, recipient: int) -> tuple[int, ...]:
    """Move one unit from ``donor`` to ``recipient``."""
    if donor == recipient:
        raise ValueError("donor and recipient must differ")
    if g[donor] <= 0:
        raise ValueError("donor must be positive")
    values = list(g)
    values[donor] -= 1
    values[recipient] += 1
    return tuple(values)


def rho_min_gap(g: tuple[int, ...]) -> int:
    """Return the exact fixed-row translation-numerator minimum ``R(g)``."""
    return min(rho_profile_gap(g))


def rho_profile_gap(g: tuple[int, ...]) -> tuple[int, ...]:
    """Return all rooted translation numerators in linear cyclic time."""
    u = len(g)
    z = sum(g)
    denominator = 2 ** (u + z) - 3**u
    term = 3 ** (u - 1)
    first = term
    for t in range(1, u):
        term = (term // 3) * 2 ** (g[t - 1] + 1)
        first += term
    values = [first]
    current = first
    for index in range(u - 1):
        divisor = 2 ** (g[index] + 1)
        numerator = 3 * current + denominator
        quotient, remainder = divmod(numerator, divisor)
        if remainder:
            raise ArithmeticError("rooted rho recurrence did not divide exactly")
        values.append(quotient)
        current = quotient
    return tuple(values)


@dataclass(frozen=True)
class WordInfo:
    g: tuple[int, ...]
    r_value: int
    primitive: bool
    mixed_zero_return: bool
    balanced: bool
    any_oriented_improvement: bool
    plateau_improvement: bool


@dataclass(frozen=True)
class Witness:
    axiom: str
    u: int
    z: int
    x: tuple[int, ...]
    y: tuple[int, ...]
    i: int
    j: int
    x_exchange: tuple[int, ...]
    y_exchange: tuple[int, ...]
    left_value: int
    best_right_value: int
    deficit: int


@dataclass
class AxiomStats:
    comparisons: int = 0
    failures: int = 0
    failures_both_primitive: int = 0
    failures_both_mixed: int = 0
    failures_both_primitive_mixed: int = 0
    first: Witness | None = None
    worst: Witness | None = None
    first_primitive_mixed: Witness | None = None
    worst_primitive_mixed: Witness | None = None

    def add_failure(
        self,
        witness: Witness,
        x_info: WordInfo,
        y_info: WordInfo,
    ) -> tuple[bool, bool, bool, bool]:
        """Record one failure and return global and primitive-mixed event flags."""
        self.failures += 1
        both_primitive = x_info.primitive and y_info.primitive
        both_mixed = x_info.mixed_zero_return and y_info.mixed_zero_return
        if both_primitive:
            self.failures_both_primitive += 1
        if both_mixed:
            self.failures_both_mixed += 1
        if both_primitive and both_mixed:
            self.failures_both_primitive_mixed += 1
        is_first = self.first is None
        if is_first:
            self.first = witness
        is_new_worst = self.worst is None or witness.deficit > self.worst.deficit
        if is_new_worst:
            self.worst = witness
        is_first_primitive_mixed = False
        is_new_worst_primitive_mixed = False
        if both_primitive and both_mixed:
            is_first_primitive_mixed = self.first_primitive_mixed is None
            if is_first_primitive_mixed:
                self.first_primitive_mixed = witness
            is_new_worst_primitive_mixed = (
                self.worst_primitive_mixed is None or witness.deficit > self.worst_primitive_mixed.deficit
            )
            if is_new_worst_primitive_mixed:
                self.worst_primitive_mixed = witness
        return (
            is_first,
            is_new_worst,
            is_first_primitive_mixed,
            is_new_worst_primitive_mixed,
        )


@dataclass(frozen=True)
class RowResult:
    u: int
    z: int
    denominator: int
    words: int
    pairs_checked: int
    nonbalanced_words: int
    any_oriented_failures: int
    plateau_failures: int
    stats: dict[str, AxiomStats]
    elapsed_seconds: float


class EventWriter:
    """Append and flush durable probe events."""

    def __init__(self, path: Path, *, max_uz: int, started: float) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self.max_uz = max_uz
        self.started = started
        self.handle = path.open("w", newline="")
        self.writer = csv.DictWriter(self.handle, fieldnames=CSV_FIELDS)
        self.writer.writeheader()
        self.handle.flush()

    def close(self) -> None:
        self.handle.flush()
        self.handle.close()

    def emit(self, **values: object) -> None:
        row = {field_name: "" for field_name in CSV_FIELDS}
        row.update(
            event=values.pop("event", "progress"),
            elapsed_seconds=f"{time.monotonic() - self.started:.6f}",
            max_uz=self.max_uz,
        )
        row.update(values)
        self.writer.writerow(row)
        self.handle.flush()


def _mixed_zero_return(g: tuple[int, ...], a_values: list[int]) -> bool:
    walk = centered_walk(g)
    q, r = find_extremal_pair_plateau(g, a_values, walk)
    delta, _weights, _p_q, _p_r = compute_profile(g, q, r)
    return any(value == 0 for value in delta) and any(value >= 2 for value in delta)


def build_word_info(
    g: tuple[int, ...],
    *,
    r_values: dict[tuple[int, ...], int],
    balanced: tuple[int, ...],
) -> WordInfo:
    """Build exact structural annotations for one labeled composition."""
    r_value = r_values[g]
    b_value = 3 ** (len(g) - 1)
    a_values = [value - b_value for value in rho_profile_gap(g)]
    walk = centered_walk(g)
    q, _r = find_extremal_pair_plateau(g, a_values, walk)
    any_improvement = any(
        r_values[exchange(g, donor, (donor - 1) % len(g))] > r_value for donor, value in enumerate(g) if value > 0
    )
    plateau_improvement = g[q] > 0 and r_values[exchange(g, q, (q - 1) % len(g))] > r_value
    return WordInfo(
        g=g,
        r_value=r_value,
        primitive=is_primitive(g),
        mixed_zero_return=_mixed_zero_return(g, a_values),
        balanced=canonical_rotation(g) == balanced,
        any_oriented_improvement=any_improvement,
        plateau_improvement=plateau_improvement,
    )


def _witness_values(
    witness: Witness,
    x_info: WordInfo,
    y_info: WordInfo,
    r_values: dict[tuple[int, ...], int],
) -> dict[str, object]:
    return {
        "axiom": witness.axiom,
        "left_value": witness.left_value,
        "best_right_value": witness.best_right_value,
        "deficit": witness.deficit,
        "x": json.dumps(witness.x),
        "y": json.dumps(witness.y),
        "i": witness.i,
        "j": witness.j,
        "x_exchange": json.dumps(witness.x_exchange),
        "y_exchange": json.dumps(witness.y_exchange),
        "R_x": x_info.r_value,
        "R_y": y_info.r_value,
        "R_x_exchange": r_values[witness.x_exchange],
        "R_y_exchange": r_values[witness.y_exchange],
        "x_primitive": x_info.primitive,
        "y_primitive": y_info.primitive,
        "x_mixed_zero_return": x_info.mixed_zero_return,
        "y_mixed_zero_return": y_info.mixed_zero_return,
        "x_balanced": x_info.balanced,
        "y_balanced": y_info.balanced,
        "x_any_oriented_improvement": x_info.any_oriented_improvement,
        "y_any_oriented_improvement": y_info.any_oriented_improvement,
        "x_plateau_improvement": x_info.plateau_improvement,
        "y_plateau_improvement": y_info.plateau_improvement,
    }


def _record_failure(
    *,
    stats: AxiomStats,
    witness: Witness,
    infos: dict[tuple[int, ...], WordInfo],
    r_values: dict[tuple[int, ...], int],
    event_writer: EventWriter | None,
    denominator: int,
    words: int,
    pairs_checked: int,
) -> None:
    x_info = infos[witness.x]
    y_info = infos[witness.y]
    is_first, is_worst, is_first_primitive_mixed, is_worst_primitive_mixed = stats.add_failure(witness, x_info, y_info)
    if event_writer is None or not (is_first or is_worst or is_first_primitive_mixed or is_worst_primitive_mixed):
        return
    event_labels = []
    if is_first:
        event_labels.append("first")
    if is_worst:
        event_labels.append("new_worst")
    if is_first_primitive_mixed:
        event_labels.append("first_primitive_mixed")
    if is_worst_primitive_mixed:
        event_labels.append("new_worst_primitive_mixed")
    event_writer.emit(
        event="witness",
        event_kind="+".join(event_labels),
        u=witness.u,
        z=witness.z,
        D=denominator,
        words=words,
        pairs_checked=pairs_checked,
        comparisons=stats.comparisons,
        failures=stats.failures,
        failures_both_primitive=stats.failures_both_primitive,
        failures_both_mixed=stats.failures_both_mixed,
        failures_both_primitive_mixed=stats.failures_both_primitive_mixed,
        **_witness_values(witness, x_info, y_info, r_values),
    )


def audit_row(  # noqa: C901
    u: int,
    z: int,
    *,
    event_writer: EventWriter | None = None,
    progress_interval: int = 5000,
    heartbeat_seconds: float = 3.0,
    output: TextIO | None = None,
) -> RowResult:
    """Exhaustively audit one positive-denominator fixed-sum simplex."""
    denominator = 2 ** (u + z) - 3**u
    if denominator <= 0:
        raise ValueError("row must have positive denominator")
    if u < 2 or z < 1:
        raise ValueError("row must have u >= 2 and z >= 1")

    started = time.monotonic()
    words = list(all_compositions(z, u))
    r_values = {g: rho_min_gap(g) for g in words}
    balanced = balanced_canonical(u, z)
    infos = {g: build_word_info(g, r_values=r_values, balanced=balanced) for g in words}
    stats = {axiom: AxiomStats() for axiom in AXIOMS}
    pairs_checked = 0
    last_progress = started

    for x_index, y_index in combinations(range(len(words)), 2):
        pairs_checked += 1
        weak_passes = False
        weak_best: (
            tuple[
                int,
                int,
                int,
                tuple[int, ...],
                tuple[int, ...],
                tuple[int, ...],
                tuple[int, ...],
            ]
            | None
        ) = None
        for x, y in ((words[x_index], words[y_index]), (words[y_index], words[x_index])):
            r_x = r_values[x]
            r_y = r_values[y]
            for i in range(u):
                if x[i] <= y[i]:
                    continue
                candidates = [j for j in range(u) if x[j] < y[j]]
                if not candidates:
                    raise RuntimeError("fixed-sum exchange pair has no deficit coordinate")

                add_stats = stats["m_additive"]
                log_stats = stats["m_log_product"]
                add_stats.comparisons += 1
                log_stats.comparisons += 1
                best_add: tuple[int, int, tuple[int, ...], tuple[int, ...]] | None = None
                best_product: tuple[int, int, tuple[int, ...], tuple[int, ...]] | None = None
                ordinal_passes = False
                ordinal_best: tuple[int, int, tuple[int, ...], tuple[int, ...]] | None = None
                for j in candidates:
                    x_exchange = exchange(x, i, j)
                    y_exchange = exchange(y, j, i)
                    right_add = r_values[x_exchange] + r_values[y_exchange]
                    right_product = r_values[x_exchange] * r_values[y_exchange]
                    if best_add is None or right_add > best_add[0]:
                        best_add = (right_add, j, x_exchange, y_exchange)
                    if best_product is None or right_product > best_product[0]:
                        best_product = (right_product, j, x_exchange, y_exchange)
                    delta_x = r_values[x_exchange] - r_x
                    delta_y = r_values[y_exchange] - r_y
                    ordinal_candidate_passes = delta_x > 0 or delta_y > 0 or (delta_x == 0 and delta_y == 0)
                    if ordinal_candidate_passes:
                        ordinal_passes = True
                        weak_passes = True
                    else:
                        loss = -(delta_x + delta_y)
                        if ordinal_best is None or loss < ordinal_best[0]:
                            ordinal_best = (loss, j, x_exchange, y_exchange)
                        if weak_best is None or loss < weak_best[0]:
                            weak_best = (loss, i, j, x, y, x_exchange, y_exchange)
                if best_add is None or best_product is None:
                    raise RuntimeError("exchange maximum was not computed")

                ordinal_strong = stats["ordinal_strong"]
                ordinal_strong.comparisons += 1
                if not ordinal_passes:
                    if ordinal_best is None:
                        raise RuntimeError("ordinal failure has no candidate witness")
                    witness = Witness(
                        "ordinal_strong",
                        u,
                        z,
                        x,
                        y,
                        i,
                        ordinal_best[1],
                        ordinal_best[2],
                        ordinal_best[3],
                        r_x + r_y,
                        r_values[ordinal_best[2]] + r_values[ordinal_best[3]],
                        ordinal_best[0],
                    )
                    _record_failure(
                        stats=ordinal_strong,
                        witness=witness,
                        infos=infos,
                        r_values=r_values,
                        event_writer=event_writer,
                        denominator=denominator,
                        words=len(words),
                        pairs_checked=pairs_checked,
                    )

                left_add = r_x + r_y
                if left_add > best_add[0]:
                    witness = Witness(
                        "m_additive",
                        u,
                        z,
                        x,
                        y,
                        i,
                        best_add[1],
                        best_add[2],
                        best_add[3],
                        left_add,
                        best_add[0],
                        left_add - best_add[0],
                    )
                    _record_failure(
                        stats=add_stats,
                        witness=witness,
                        infos=infos,
                        r_values=r_values,
                        event_writer=event_writer,
                        denominator=denominator,
                        words=len(words),
                        pairs_checked=pairs_checked,
                    )

                left_product = r_x * r_y
                if left_product > best_product[0]:
                    witness = Witness(
                        "m_log_product",
                        u,
                        z,
                        x,
                        y,
                        i,
                        best_product[1],
                        best_product[2],
                        best_product[3],
                        left_product,
                        best_product[0],
                        left_product - best_product[0],
                    )
                    _record_failure(
                        stats=log_stats,
                        witness=witness,
                        infos=infos,
                        r_values=r_values,
                        event_writer=event_writer,
                        denominator=denominator,
                        words=len(words),
                        pairs_checked=pairs_checked,
                    )

                adjacent_j = (i - 1) % u
                if x[adjacent_j] < y[adjacent_j]:
                    x_exchange = exchange(x, i, adjacent_j)
                    y_exchange = exchange(y, adjacent_j, i)
                    right_add = r_values[x_exchange] + r_values[y_exchange]
                    adjacent_add = stats["adjacent_additive"]
                    adjacent_add.comparisons += 1
                    if left_add > right_add:
                        witness = Witness(
                            "adjacent_additive",
                            u,
                            z,
                            x,
                            y,
                            i,
                            adjacent_j,
                            x_exchange,
                            y_exchange,
                            left_add,
                            right_add,
                            left_add - right_add,
                        )
                        _record_failure(
                            stats=adjacent_add,
                            witness=witness,
                            infos=infos,
                            r_values=r_values,
                            event_writer=event_writer,
                            denominator=denominator,
                            words=len(words),
                            pairs_checked=pairs_checked,
                        )

                    right_product = r_values[x_exchange] * r_values[y_exchange]
                    adjacent_log = stats["adjacent_log_product"]
                    adjacent_log.comparisons += 1
                    if left_product > right_product:
                        witness = Witness(
                            "adjacent_log_product",
                            u,
                            z,
                            x,
                            y,
                            i,
                            adjacent_j,
                            x_exchange,
                            y_exchange,
                            left_product,
                            right_product,
                            left_product - right_product,
                        )
                        _record_failure(
                            stats=adjacent_log,
                            witness=witness,
                            infos=infos,
                            r_values=r_values,
                            event_writer=event_writer,
                            denominator=denominator,
                            words=len(words),
                            pairs_checked=pairs_checked,
                        )

                    adjacent_ordinal = stats["ordinal_adjacent"]
                    adjacent_ordinal.comparisons += 1
                    delta_x = r_values[x_exchange] - r_x
                    delta_y = r_values[y_exchange] - r_y
                    if not (delta_x > 0 or delta_y > 0 or (delta_x == 0 and delta_y == 0)):
                        witness = Witness(
                            "ordinal_adjacent",
                            u,
                            z,
                            x,
                            y,
                            i,
                            adjacent_j,
                            x_exchange,
                            y_exchange,
                            r_x + r_y,
                            r_values[x_exchange] + r_values[y_exchange],
                            -(delta_x + delta_y),
                        )
                        _record_failure(
                            stats=adjacent_ordinal,
                            witness=witness,
                            infos=infos,
                            r_values=r_values,
                            event_writer=event_writer,
                            denominator=denominator,
                            words=len(words),
                            pairs_checked=pairs_checked,
                        )

        ordinal_weak = stats["ordinal_weak"]
        ordinal_weak.comparisons += 1
        if not weak_passes:
            if weak_best is None:
                raise RuntimeError("weak ordinal failure has no candidate witness")
            loss, i, j, x, y, x_exchange, y_exchange = weak_best
            witness = Witness(
                "ordinal_weak",
                u,
                z,
                x,
                y,
                i,
                j,
                x_exchange,
                y_exchange,
                r_values[x] + r_values[y],
                r_values[x_exchange] + r_values[y_exchange],
                loss,
            )
            _record_failure(
                stats=ordinal_weak,
                witness=witness,
                infos=infos,
                r_values=r_values,
                event_writer=event_writer,
                denominator=denominator,
                words=len(words),
                pairs_checked=pairs_checked,
            )

        now = time.monotonic()
        if pairs_checked % progress_interval == 0 or now - last_progress >= heartbeat_seconds:
            stats_payload = {
                axiom: {
                    "comparisons": axiom_stats.comparisons,
                    "failures": axiom_stats.failures,
                    "worst_deficit": axiom_stats.worst.deficit if axiom_stats.worst else 0,
                }
                for axiom, axiom_stats in stats.items()
            }
            message = (
                f"PROGRESS row=({u},{z}) words={len(words)} pairs={pairs_checked}/"
                f"{len(words) * (len(words) - 1) // 2} "
                f"m_add_fail={stats['m_additive'].failures} "
                f"m_log_fail={stats['m_log_product'].failures}"
            )
            print(message, file=output or sys.stdout, flush=True)
            if event_writer is not None:
                event_writer.emit(
                    event="checkpoint",
                    u=u,
                    z=z,
                    D=denominator,
                    words=len(words),
                    pairs_checked=pairs_checked,
                    stats_json=json.dumps(stats_payload, sort_keys=True),
                )
            last_progress = now

    nonbalanced_infos = [info for info in infos.values() if not info.balanced]
    return RowResult(
        u=u,
        z=z,
        denominator=denominator,
        words=len(words),
        pairs_checked=pairs_checked,
        nonbalanced_words=len(nonbalanced_infos),
        any_oriented_failures=sum(not info.any_oriented_improvement for info in nonbalanced_infos),
        plateau_failures=sum(not info.plateau_improvement for info in nonbalanced_infos),
        stats=stats,
        elapsed_seconds=time.monotonic() - started,
    )


def iter_rows(max_uz: int):
    """Yield positive-denominator rows in increasing total size."""
    for total in range(3, max_uz + 1):
        for u in range(2, total):
            z = total - u
            if 2**total > 3**u:
                yield u, z


def _stats_payload(stats: dict[str, AxiomStats]) -> str:
    return json.dumps(
        {
            axiom: {
                "comparisons": value.comparisons,
                "failures": value.failures,
                "failures_both_primitive": value.failures_both_primitive,
                "failures_both_mixed": value.failures_both_mixed,
                "failures_both_primitive_mixed": value.failures_both_primitive_mixed,
                "worst_deficit": value.worst.deficit if value.worst else 0,
                "worst_primitive_mixed_deficit": (
                    value.worst_primitive_mixed.deficit if value.worst_primitive_mixed else 0
                ),
            }
            for axiom, value in stats.items()
        },
        sort_keys=True,
    )


def write_markdown(  # noqa: C901
    results: list[RowResult],
    path: Path,
    *,
    max_uz: int,
    output_csv: Path,
    elapsed_seconds: float,
    status: str,
    command: str,
    session_name: str,
    log_path: str,
) -> None:
    """Write the current standalone run summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    totals = {
        axiom: {
            "comparisons": sum(result.stats[axiom].comparisons for result in results),
            "failures": sum(result.stats[axiom].failures for result in results),
        }
        for axiom in AXIOMS
    }
    lines = [
        "# RLL Exchange-Convexity Audit",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {status}  ",
        f"Scope: all positive-denominator rows with $u+z\\le {max_uz}$",
        "",
        "## Run Metadata",
        "",
        f"- Session: `{session_name or 'not supplied'}`",
        f"- Command: `{command}`",
        f"- Event/checkpoint CSV: [`{output_csv.name}`](./{output_csv.name})",
        f"- Log: [`{Path(log_path).name}`](./{Path(log_path).name})" if log_path else "- Log: not supplied",
        f"- Status check: `screen -ls | grep {session_name}`" if session_name else "- Status check: not supplied",
        f"- Elapsed seconds: {elapsed_seconds:.6f}",
        "",
        "The M-concavity domain is the complete labeled fixed-sum simplex. "
        "Primitive and mixed-zero-return fields annotate witnesses only; they "
        "do not define filtered exchange domains.",
        "",
        "## Aggregate Results",
        "",
        "| axiom | exact comparisons | failures | status |",
        "|---|---:|---:|---|",
    ]
    for axiom in AXIOMS:
        values = totals[axiom]
        lines.append(
            f"| `{axiom}` | {values['comparisons']} | {values['failures']} | "
            f"{'passes audited range' if values['failures'] == 0 else 'falsified'} |"
        )
    lines.extend(
        [
            "",
            "## Row Results",
            "",
            "| $(u,z)$ | $D$ | words | pairs | M-add failures | M-log failures | "
            "adjacent-add failures | adjacent-log failures | ordinal-strong failures | "
            "ordinal-weak failures | ordinal-adjacent failures | any-oriented failures | "
            "plateau failures |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for result in results:
        lines.append(
            f"| $({result.u},{result.z})$ | {result.denominator} | {result.words} | "
            f"{result.pairs_checked} | {result.stats['m_additive'].failures} | "
            f"{result.stats['m_log_product'].failures} | "
            f"{result.stats['adjacent_additive'].failures} | "
            f"{result.stats['adjacent_log_product'].failures} | "
            f"{result.stats['ordinal_strong'].failures} | "
            f"{result.stats['ordinal_weak'].failures} | "
            f"{result.stats['ordinal_adjacent'].failures} | "
            f"{result.any_oriented_failures} | {result.plateau_failures} |"
        )
    lines.extend(["", "## First And Worst Witnesses", ""])
    any_witness = False
    for result in results:
        for axiom in AXIOMS:
            axiom_stats = result.stats[axiom]
            if axiom_stats.first is None:
                continue
            any_witness = True
            lines.append(f"### Row $({result.u},{result.z})$ — `{axiom}`")
            lines.append("")
            for label, witness in (("First", axiom_stats.first), ("Worst", axiom_stats.worst)):
                if witness is None:
                    continue
                x_info_note = (
                    f"deficit `{witness.deficit}`; $i={witness.i}$, $j={witness.j}$; "
                    f"$x={witness.x}$, $y={witness.y}$; "
                    f"$x'={witness.x_exchange}$, $y'={witness.y_exchange}$"
                )
                lines.append(f"- **{label}:** {x_info_note}.")
            for label, witness in (
                ("First primitive mixed", axiom_stats.first_primitive_mixed),
                ("Worst primitive mixed", axiom_stats.worst_primitive_mixed),
            ):
                if witness is None:
                    continue
                witness_note = (
                    f"deficit `{witness.deficit}`; $i={witness.i}$, $j={witness.j}$; "
                    f"$x={witness.x}$, $y={witness.y}$; "
                    f"$x'={witness.x_exchange}$, $y'={witness.y_exchange}$"
                )
                lines.append(f"- **{label}:** {witness_note}.")
            lines.append("")
    if not any_witness:
        lines.extend(["No failures in the completed range.", ""])
    lines.extend(
        [
            "## Interpretation",
            "",
            "`m_additive` is the standard M-concavity exchange axiom for $R$. "
            "`m_log_product` is the same axiom for $\\log R$, evaluated by "
            "exact integer products. The adjacent tests ask for the corresponding "
            "inequality on every eligible predecessor counterflow; they are stronger "
            "local restrictions, not standard M-concavity axioms.",
            "",
            "`ordinal_strong` asks, for every donor coordinate of every ordered "
            "pair, whether some reciprocal exchange improves at least one word or "
            "preserves both. `ordinal_weak` asks only for some such exchange for "
            "each unordered pair. `ordinal_adjacent` imposes the same order-only "
            "condition on every eligible predecessor counterflow.",
            "",
            "Because $\\min_i A_i=R-3^{u-1}$ on a fixed row, its additive "
            "exchange test is identical to `m_additive` and is not duplicated.",
        ]
    )
    path.write_text("\n".join(lines) + "\n")


def parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-uz", type=int, default=12)
    parser.add_argument("--progress-interval", type=int, default=5000)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_exchange_convexity_max12_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_exchange_convexity_max12_{today}.md"),
    )
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", default="")
    parser.add_argument("--command", default="")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.max_uz < 3:
        raise SystemExit("--max-uz must be at least 3")
    if args.progress_interval <= 0:
        raise SystemExit("--progress-interval must be positive")
    if args.heartbeat_seconds <= 0:
        raise SystemExit("--heartbeat-seconds must be positive")

    started = time.monotonic()
    command = args.command or " ".join(sys.argv)
    print(f"RLL exchange-convexity probe: max_uz={args.max_uz}", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    writer = EventWriter(args.output_csv, max_uz=args.max_uz, started=started)
    writer.emit(event="metadata", note=command)
    results: list[RowResult] = []
    status = "running"
    try:
        for u, z in iter_rows(args.max_uz):
            print(f"ROW start ({u},{z}) D={2 ** (u + z) - 3**u}", flush=True)
            result = audit_row(
                u,
                z,
                event_writer=writer,
                progress_interval=args.progress_interval,
                heartbeat_seconds=args.heartbeat_seconds,
            )
            results.append(result)
            writer.emit(
                event="row_summary",
                u=u,
                z=z,
                D=result.denominator,
                words=result.words,
                pairs_checked=result.pairs_checked,
                stats_json=_stats_payload(result.stats),
                note=json.dumps(
                    {
                        "nonbalanced_words": result.nonbalanced_words,
                        "any_oriented_failures": result.any_oriented_failures,
                        "plateau_failures": result.plateau_failures,
                    },
                    sort_keys=True,
                ),
            )
            write_markdown(
                results,
                args.output_md,
                max_uz=args.max_uz,
                output_csv=args.output_csv,
                elapsed_seconds=time.monotonic() - started,
                status="partial; run in progress",
                command=command,
                session_name=args.session_name,
                log_path=args.log_path,
            )
            print(
                f"ROW done ({u},{z}) words={result.words} pairs={result.pairs_checked} "
                f"m_add_fail={result.stats['m_additive'].failures} "
                f"m_log_fail={result.stats['m_log_product'].failures} "
                f"elapsed={result.elapsed_seconds:.3f}s",
                flush=True,
            )
        status = "complete"
    except KeyboardInterrupt:
        status = "interrupted; durable CSV contains partial checkpoints"
        writer.emit(event="interrupted", note=status)
        raise
    finally:
        elapsed = time.monotonic() - started
        write_markdown(
            results,
            args.output_md,
            max_uz=args.max_uz,
            output_csv=args.output_csv,
            elapsed_seconds=elapsed,
            status=status,
            command=command,
            session_name=args.session_name,
            log_path=args.log_path,
        )
        writer.emit(event="final", note=status, stats_json=json.dumps({"rows": len(results)}))
        writer.close()

    print("=" * 72, flush=True)
    print(f"Rows processed: {len(results)}", flush=True)
    print(f"Elapsed seconds: {time.monotonic() - started:.3f}", flush=True)
    print(f"Wrote CSV:      {args.output_csv}", flush=True)
    print(f"Wrote markdown: {args.output_md}", flush=True)


if __name__ == "__main__":
    main()
