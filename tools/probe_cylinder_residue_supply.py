"""Compute algebraic root-residue supply for two-sided Haar-rooted cylinders.

For each (incoming, outgoing) cylinder pair, count the number of admissible
root values x_r modulo 2^K * 3^H that simultaneously satisfy:
  - x_r follows outgoing prefix c in the forward direction (mod 2^K constraint)
  - backward chain from x_r along incoming block a is valid (mod 3 constraints)

If high-lift cylinders have systematically larger residue supply, Lemma D has
an algebraic account.  If not, the lift must be explained by a different mechanism.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_two_sided_cylinder_lift import rooted_record
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.survey_integer_near_cycles import parse_row

# ---------------------------------------------------------------------------
# Core residue-supply computation
# ---------------------------------------------------------------------------


def backward_chain_valid(x_r: int, incoming: tuple[int, ...]) -> bool:
    """Return True if backward chain from x_r along incoming bits is valid.

    Incoming bits are in forward (trajectory) order.  We invert them in
    reverse: last bit first.  Each odd backward step requires x ≡ 2 (mod 3).
    """
    x = x_r
    for bit in reversed(incoming):
        if bit == 0:
            x = 2 * x
        else:
            if x % 3 != 2:
                return False
            x = (2 * x - 1) // 3
        if x <= 0:
            return False
    return True


def count_admissible_residues(
    incoming: tuple[int, ...],
    outgoing: tuple[int, ...],
) -> int:
    """Count admissible x_r classes in the common modulo 2^K * 3^H box.

    For a fixed outgoing prefix, parity_cylinder_residue gives the unique
    residue r_out mod 2^K.  Valid root candidates are r_out + j*2^K for
    j in [0, 3^H).  We count those passing the backward-chain validity check.

    This common-box count is useful for comparing fixed incoming depth H, but
    it is mostly determined by the number of odd incoming bits: each incoming
    odd step imposes one independent mod-3 constraint.
    """
    H = len(incoming)
    K = len(outgoing)
    r_out = parity_cylinder_residue(outgoing)
    modulus_out = 1 << K
    candidates = [r_out + j * modulus_out for j in range(3**H)]
    return sum(1 for x_r in candidates if x_r > 0 and backward_chain_valid(x_r, incoming))


def expected_positive_common_residue_count(
    incoming: tuple[int, ...],
    outgoing: tuple[int, ...],
) -> int:
    """Return the common-box residue count after excluding the zero root."""
    count = 3 ** (len(incoming) - sum(incoming))
    if sum(incoming) == 0 and parity_cylinder_residue(outgoing) == 0:
        return count - 1
    return count


# ---------------------------------------------------------------------------
# Cylinder records
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CylinderEntry:
    """One cylinder with its observed lift and algebraic supply count."""

    label: str
    row: tuple[int, int]
    incoming: tuple[int, ...]
    outgoing: tuple[int, ...]
    observed_lift: float | None
    residue_supply: int

    @property
    def H(self) -> int:
        return len(self.incoming)

    @property
    def K(self) -> int:
        return len(self.outgoing)

    @property
    def incoming_odd_steps(self) -> int:
        return sum(self.incoming)

    @property
    def common_modulus(self) -> int:
        return (1 << self.K) * (3**self.H)

    @property
    def canonical_modulus(self) -> int:
        return (1 << self.K) * (3**self.incoming_odd_steps)

    @property
    def common_density(self) -> float:
        return self.residue_supply / self.common_modulus


def make_entry(
    label: str,
    row: tuple[int, int],
    incoming: tuple[int, ...],
    outgoing: tuple[int, ...],
    lift: float | None = None,
) -> CylinderEntry:
    supply = count_admissible_residues(incoming, outgoing)
    return CylinderEntry(
        label=label,
        row=row,
        incoming=incoming,
        outgoing=outgoing,
        observed_lift=lift,
        residue_supply=supply,
    )


# ---------------------------------------------------------------------------
# Named high-lift cylinders from H6 probes (2026-06-05)
# ---------------------------------------------------------------------------

_BITS = lambda s: tuple(int(c) for c in s)  # noqa: E731


def named_h6_cylinders() -> list[CylinderEntry]:
    """Return the top H6 named cylinders from the research doc."""
    entries = []
    # Row (317, 184) -- from two_sided_cylinder_lift_317_184_H6_30k
    row_184 = (317, 184)
    entries += [
        make_entry("317/184 loss≤3.5 top", row_184,
                   _BITS("001000"), _BITS("1110011000"), lift=1058.7),
        make_entry("317/184 all top", row_184,
                   _BITS("110000"), _BITS("1111000001"), lift=561.7),
        make_entry("317/184 loss≤3 top", row_184,
                   _BITS("010000"), _BITS("1101011111"), lift=529.2),
        make_entry("317/184 floor≥0.15 top", row_184,
                   _BITS("011000"), _BITS("1111010101"), lift=305.5),
    ]
    # Row (317, 190) -- from two_sided_cylinder_lift_317_190_H6_50k
    row_190 = (317, 190)
    entries += [
        make_entry("317/190 loss≤3 top", row_190,
                   _BITS("100000"), _BITS("1100101010"), lift=2016.6),
        make_entry("317/190 all top", row_190,
                   _BITS("101000"), _BITS("1011100001"), lift=1435.0),
        make_entry("317/190 floor≥0.1 top", row_190,
                   _BITS("100000"), _BITS("1100101010"), lift=1272.2),
        make_entry("317/190 loss≤3 2nd", row_190,
                   _BITS("011000"), _BITS("1111000101"), lift=1232.4),
    ]
    return entries


# ---------------------------------------------------------------------------
# Random control cylinders
# ---------------------------------------------------------------------------


def random_control_cylinders(
    row: tuple[int, int],
    *,
    n_controls: int,
    incoming_depth: int,
    prefix_depth: int,
    rng: random.Random,
) -> list[CylinderEntry]:
    """Sample random fixed-row symbolic words and extract rooted cylinders."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    entries = []
    for i in range(n_controls):
        word = random_fixed_row_word(row, rng)
        rec = rooted_record(
            word,
            incoming_depth=incoming_depth,
            prefix_depth=prefix_depth,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        supply = count_admissible_residues(rec.incoming, rec.prefix)
        entries.append(CylinderEntry(
            label=f"random-{i}",
            row=row,
            incoming=rec.incoming,
            outgoing=rec.prefix,
            observed_lift=None,
            residue_supply=supply,
        ))
    return entries


# ---------------------------------------------------------------------------
# Rank correlation
# ---------------------------------------------------------------------------


def spearman_rho(xs: Sequence[float], ys: Sequence[float]) -> float:
    """Spearman rank correlation for two equal-length sequences."""
    n = len(xs)
    if n < 2:
        return float("nan")

    def ranks(seq: Sequence[float]) -> list[float]:
        order = sorted(range(n), key=lambda i: seq[i])
        r = [0.0] * n
        for rank, idx in enumerate(order):
            r[idx] = rank + 1
        return r

    rx, ry = ranks(xs), ranks(ys)
    mean_x = sum(rx) / n
    mean_y = sum(ry) / n
    num = sum((rx[i] - mean_x) * (ry[i] - mean_y) for i in range(n))
    den_x = sum((rx[i] - mean_x) ** 2 for i in range(n)) ** 0.5
    den_y = sum((ry[i] - mean_y) ** 2 for i in range(n)) ** 0.5
    if den_x == 0 or den_y == 0:
        return float("nan")
    return num / (den_x * den_y)


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------


def bits(word: tuple[int, ...]) -> str:
    return "".join(str(b) for b in word)


def print_report(
    named: list[CylinderEntry],
    controls: list[CylinderEntry],
) -> None:
    print("# Cylinder Residue Supply Spike")
    print()

    # Named high-lift cylinders
    print("## Named H6 High-Lift Cylinders")
    print()
    print("H = incoming depth, K = outgoing depth")
    print()
    print(
        "| label | row | incoming | outgoing | H | K | incoming ones | "
        "common modulus | canonical modulus | common supply | observed lift |"
    )
    print("|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    named_sorted = sorted(named, key=lambda e: e.observed_lift or 0, reverse=True)
    for e in named_sorted:
        lift_str = f"{e.observed_lift:.1f}" if e.observed_lift is not None else "—"
        print(f"| {e.label} | {e.row} | `{bits(e.incoming)}` | `{bits(e.outgoing)}` | "
              f"{e.H} | {e.K} | {e.incoming_odd_steps} | {e.common_modulus} | "
              f"{e.canonical_modulus} | {e.residue_supply} | {lift_str} |")

    # Rank correlation for named cylinders with known lift
    known = [(e.observed_lift, float(e.residue_supply))
             for e in named if e.observed_lift is not None]
    if len(known) >= 3:
        lifts_known, supplies_known = zip(*known)
        rho = spearman_rho(lifts_known, supplies_known)
        print()
        print(f"Spearman ρ (lift vs residue_supply, n={len(known)}): **{rho:.3f}**")

    # Control distribution summary
    if controls:
        supplies = [e.residue_supply for e in controls]
        row = controls[0].row
        supplies_sorted = sorted(supplies)
        n = len(supplies_sorted)
        q50 = supplies_sorted[n // 2]
        q90 = supplies_sorted[int(0.9 * n)]
        q99 = supplies_sorted[int(0.99 * n)]
        top = max(supplies)
        mean = sum(supplies) / n
        print()
        print(f"## Random Symbolic Controls (row {row}, n={n})")
        print()
        print("| mean | q50 | q90 | q99 | max |")
        print("|---:|---:|---:|---:|---:|")
        print(f"| {mean:.1f} | {q50} | {q90} | {q99} | {top} |")
        print()

        print("## Control Supply By Incoming Ones")
        print()
        print("| incoming ones | count | mean | q50 | q90 | max |")
        print("|---:|---:|---:|---:|---:|---:|")
        for ones in sorted({entry.incoming_odd_steps for entry in controls}):
            group = sorted(
                entry.residue_supply
                for entry in controls
                if entry.incoming_odd_steps == ones
            )
            group_n = len(group)
            group_q50 = group[group_n // 2]
            group_q90 = group[int(0.9 * (group_n - 1))]
            print(
                f"| {ones} | {group_n} | {sum(group) / group_n:.1f} | "
                f"{group_q50} | {group_q90} | {max(group)} |"
            )

        # How do named cylinder supplies compare to control distribution?
        print("## Named Cylinder Supply vs Control Quantiles")
        print()
        print(
            "| label | incoming ones | common supply | all-control pctile | "
            "matched-ones pctile | observed lift |"
        )
        print("|---|---:|---:|---:|---:|---:|")
        for e in named_sorted:
            pctile = 100 * sum(1 for s in supplies if s < e.residue_supply) / n
            matched = [
                control.residue_supply
                for control in controls
                if control.incoming_odd_steps == e.incoming_odd_steps
            ]
            if matched:
                matched_pctile = (
                    100 * sum(1 for supply in matched if supply < e.residue_supply) / len(matched)
                )
                matched_text = f"{matched_pctile:.1f}%"
            else:
                matched_text = "n/a"
            lift_str = f"{e.observed_lift:.1f}" if e.observed_lift is not None else "—"
            print(
                f"| {e.label} | {e.incoming_odd_steps} | {e.residue_supply} | "
                f"{pctile:.1f}% | {matched_text} | {lift_str} |"
            )

        print()
        print("## Interpretation")
        print()
        print(
            "The common-box residue count is almost entirely explained by the number "
            "of odd incoming bits.  Matched-ones percentiles are therefore the relevant "
            "negative control; if those are not elevated, root-residue count alone does "
            "not explain the two-sided lift."
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--control-row", type=parse_row, default=(317, 184),
        help="Row for random control cylinders (default: 317,184)",
    )
    parser.add_argument("--n-controls", type=int, default=500)
    parser.add_argument("--incoming-depth", type=int, default=6)
    parser.add_argument("--prefix-depth", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rng = random.Random(args.seed)

    print("Computing named H6 cylinder residue supplies...", flush=True)
    named = named_h6_cylinders()

    print(f"Sampling {args.n_controls} random control cylinders...", flush=True)
    controls = random_control_cylinders(
        args.control_row,
        n_controls=args.n_controls,
        incoming_depth=args.incoming_depth,
        prefix_depth=args.prefix_depth,
        rng=rng,
    )

    import contextlib
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, \
                contextlib.redirect_stdout(handle):
            print_report(named, controls)
        print(f"wrote report: {args.output}")
    else:
        print_report(named, controls)


if __name__ == "__main__":
    main()
