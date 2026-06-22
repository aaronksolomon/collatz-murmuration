"""Validate L5 Cap-3 selector certificate ledgers."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

REQUIRED_FIELDS = (
    "record_id",
    "endpoint_tie_hazard",
    "endpoint_tie_floor_certified",
    "endpoint_tie_policy",
    "true_upper_floor",
    "cap_endpoint_floor",
    "cap_endpoint_floor_delta",
    "no_wrap_pass",
    "h_counts_match",
    "selector_scope_status",
    "selector_hit",
    "selector_certificate_status",
    "selector_exact_route_certified",
)

D1_AGGREGATE_FIELDS = (
    "alpha_le_cap_floor",
    "endpoint_min_floor_residual",
    "endpoint_floor_safe_all",
)

D2_ROUTE_FIELDS = (
    "selector_strict_route",
    "selector_certificate_missing",
)

D2_FINITE_ROUTE_FIELDS = (
    "finite_exception_id",
    "finite_bad_t_count",
    "finite_bad_rank",
    "finite_bad_rank_above_count",
)

D2_CENTERED_ROUTE_FIELDS = (
    "centered_damage_margin_num",
    "centered_damage_margin_den",
)

D2_L5B_ROUTE_FIELDS = (
    "l5b_J_start",
    "l5b_J_stop",
    "l5b_J_len",
    "l5b_branch",
    "l5b_i_star",
    "l5b_r_i_num",
    "l5b_r_i_den",
    "l5b_S_M_num",
    "l5b_S_M_den",
    "l5b_gamma_num",
    "l5b_gamma_den",
    "l5b_sigma_num",
    "l5b_sigma_den",
)

EXACT_SELECTOR_ROUTES = frozenset(
    {
        "finite_exception",
        "fixed_centered_damage",
        "l5b_upper_gate",
    }
)

ENDPOINT_AUDIT_REQUIRED_FIELDS = (
    "record_id",
    "endpoint_rank",
    "cap_endpoint_floor",
    "alpha_le_cap_floor",
    "record_min_floor_residual",
    "record_floor_safe_all",
    "endpoint_source",
    "endpoint_numerator",
    "endpoint_denominator",
    "floor_residual",
    "floor_safe",
)


@dataclass(frozen=True)
class ValidationResult:
    """Certificate-ledger validation summary."""

    rows: int
    errors: tuple[str, ...]
    scope_counts: Counter[str]
    tie_policy_counts: Counter[str]
    certificate_status_counts: Counter[str]

    @property
    def ok(self) -> bool:
        """Return whether the ledger passed validation."""
        return not self.errors


def parse_bool(value: str, *, field: str, record_id: str) -> bool:
    """Parse a required certificate boolean field."""
    if value == "1":
        return True
    if value == "0":
        return False
    raise ValueError(f"record {record_id}: {field} must be 0 or 1, got {value!r}")


def parse_required_int(value: str, *, field: str, record_id: str) -> int:
    """Parse a required integer field."""
    if value == "":
        raise ValueError(f"record {record_id}: {field} is required")
    try:
        return int(value)
    except ValueError as exc:
        raise ValueError(f"record {record_id}: {field} must be an integer, got {value!r}") from exc


def optional_field_set(row: dict[str, str], fields: tuple[str, ...]) -> bool:
    """Return whether all optional fields are available in a row."""
    return all(field in row for field in fields)


def expected_tie_policy(*, raw_tie: bool, floor_certified: bool, accept_floor_certified_ties: bool) -> str:
    """Return the expected D1 tie policy label."""
    if not raw_tie:
        return "no_tie"
    if floor_certified and accept_floor_certified_ties:
        return "accepted_floor_tie"
    if floor_certified:
        return "certified_floor_tie_blocked_by_policy"
    return "blocked_uncertified_tie"


def validate_d1_aggregate_fields(row: dict[str, str], *, record_id: str) -> list[str]:
    """Validate row-level D1 endpoint-floor dominance summary fields."""
    errors: list[str] = []
    try:
        alpha_le_cap_floor = parse_bool(
            row["alpha_le_cap_floor"],
            field="alpha_le_cap_floor",
            record_id=record_id,
        )
        endpoint_floor_safe_all = parse_bool(
            row["endpoint_floor_safe_all"],
            field="endpoint_floor_safe_all",
            record_id=record_id,
        )
        endpoint_min_floor_residual = parse_required_int(
            row["endpoint_min_floor_residual"],
            field="endpoint_min_floor_residual",
            record_id=record_id,
        )
    except ValueError as exc:
        return [str(exc)]

    if not alpha_le_cap_floor:
        errors.append(f"record {record_id}: D1 failed alpha_le_cap_floor")
    if not endpoint_floor_safe_all:
        errors.append(f"record {record_id}: D1 failed endpoint_floor_safe_all")
    if endpoint_min_floor_residual < 0:
        errors.append(f"record {record_id}: D1 endpoint_min_floor_residual={endpoint_min_floor_residual}")
    return errors


def validate_finite_route_fields(row: dict[str, str], *, record_id: str) -> list[str]:
    """Validate the exact finite bad-bucket route fields."""
    errors: list[str] = []
    finite_id = row["finite_exception_id"]
    if not finite_id:
        errors.append(f"record {record_id}: finite route missing finite_exception_id")
    try:
        bad_count = parse_required_int(
            row["finite_bad_t_count"],
            field="finite_bad_t_count",
            record_id=record_id,
        )
        bad_rank = parse_required_int(
            row["finite_bad_rank"],
            field="finite_bad_rank",
            record_id=record_id,
        )
        rank_above_count = parse_bool(
            row["finite_bad_rank_above_count"],
            field="finite_bad_rank_above_count",
            record_id=record_id,
        )
    except ValueError as exc:
        return [*errors, str(exc)]

    if bad_count <= 0:
        errors.append(f"record {record_id}: finite_bad_t_count={bad_count}")
    if bad_rank < 0:
        errors.append(f"record {record_id}: finite_bad_rank={bad_rank}")
    if rank_above_count:
        errors.append(f"record {record_id}: finite route rank is above bad count")
    return errors


def validate_centered_damage_route_fields(row: dict[str, str], *, record_id: str) -> list[str]:
    """Validate the exact centered-damage route fields."""
    try:
        numerator = parse_required_int(
            row["centered_damage_margin_num"],
            field="centered_damage_margin_num",
            record_id=record_id,
        )
        denominator = parse_required_int(
            row["centered_damage_margin_den"],
            field="centered_damage_margin_den",
            record_id=record_id,
        )
    except ValueError as exc:
        return [str(exc)]

    errors: list[str] = []
    if numerator <= 0:
        errors.append(f"record {record_id}: centered_damage_margin_num={numerator}")
    if denominator <= 0:
        errors.append(f"record {record_id}: centered_damage_margin_den={denominator}")
    return errors


def validate_l5b_route_fields(row: dict[str, str], *, record_id: str) -> list[str]:
    """Validate the exact L5B upper-gate route fields."""
    errors: list[str] = []
    branch = row["l5b_branch"]
    if branch not in {"high_endpoint", "low_no_shield"}:
        errors.append(f"record {record_id}: invalid l5b_branch={branch!r}")
    try:
        j_start = parse_required_int(row["l5b_J_start"], field="l5b_J_start", record_id=record_id)
        j_stop = parse_required_int(row["l5b_J_stop"], field="l5b_J_stop", record_id=record_id)
        j_len = parse_required_int(row["l5b_J_len"], field="l5b_J_len", record_id=record_id)
        parse_required_int(row["l5b_i_star"], field="l5b_i_star", record_id=record_id)
        r_den = parse_required_int(row["l5b_r_i_den"], field="l5b_r_i_den", record_id=record_id)
        s_den = parse_required_int(row["l5b_S_M_den"], field="l5b_S_M_den", record_id=record_id)
        gamma_num = parse_required_int(row["l5b_gamma_num"], field="l5b_gamma_num", record_id=record_id)
        gamma_den = parse_required_int(row["l5b_gamma_den"], field="l5b_gamma_den", record_id=record_id)
        sigma_num = parse_required_int(row["l5b_sigma_num"], field="l5b_sigma_num", record_id=record_id)
        sigma_den = parse_required_int(row["l5b_sigma_den"], field="l5b_sigma_den", record_id=record_id)
    except ValueError as exc:
        return [*errors, str(exc)]

    if j_stop - j_start != j_len:
        errors.append(f"record {record_id}: l5b_J_len={j_len}, expected {j_stop - j_start}")
    if j_len < 2:
        errors.append(f"record {record_id}: l5b_J_len={j_len}")
    for field, denominator in (
        ("l5b_r_i_den", r_den),
        ("l5b_S_M_den", s_den),
        ("l5b_gamma_den", gamma_den),
        ("l5b_sigma_den", sigma_den),
    ):
        if denominator <= 0:
            errors.append(f"record {record_id}: {field}={denominator}")
    if branch == "high_endpoint" and gamma_num < 0:
        errors.append(f"record {record_id}: high L5B route has l5b_gamma_num={gamma_num}")
    if branch == "low_no_shield" and sigma_num <= 0:
        errors.append(f"record {record_id}: low L5B route has l5b_sigma_num={sigma_num}")
    return errors


def validate_d2_route_fields(  # noqa: C901
    row: dict[str, str],
    *,
    record_id: str,
    selector_hit: bool,
    exact_route: bool,
) -> list[str]:
    """Validate theorem-scope selector route fields when a hit occurs."""
    errors: list[str] = []
    route = row["selector_strict_route"]
    missing = row["selector_certificate_missing"]
    status = row["selector_certificate_status"]

    if selector_hit:
        if not exact_route:
            errors.append(f"record {record_id}: theorem-scope selector hit lacks exact route certificate")
        if route not in EXACT_SELECTOR_ROUTES:
            errors.append(f"record {record_id}: selector hit has invalid route {route!r}")
        if missing:
            errors.append(f"record {record_id}: selector hit has missing certificate {missing!r}")
        if status in {"unclassified_hit", "missing_exception_id", "missing_centered_margin", "missing_l5b_certificate"}:
            errors.append(f"record {record_id}: selector hit has uncertified status {status!r}")
        if route == "finite_exception" and optional_field_set(row, D2_FINITE_ROUTE_FIELDS):
            errors.extend(validate_finite_route_fields(row, record_id=record_id))
        if route == "fixed_centered_damage" and optional_field_set(row, D2_CENTERED_ROUTE_FIELDS):
            errors.extend(validate_centered_damage_route_fields(row, record_id=record_id))
        if route == "l5b_upper_gate" and optional_field_set(row, D2_L5B_ROUTE_FIELDS):
            errors.extend(validate_l5b_route_fields(row, record_id=record_id))
    else:
        if exact_route:
            errors.append(f"record {record_id}: exact selector route without selector hit")
        if route in EXACT_SELECTOR_ROUTES:
            errors.append(f"record {record_id}: non-hit row has selector route {route!r}")
    return errors


def validate_record(  # noqa: C901
    row: dict[str, str],
    *,
    accept_floor_certified_ties: bool,
) -> list[str]:
    """Validate one normalized selector certificate row."""
    record_id = row.get("record_id", "?") or "?"
    errors: list[str] = []
    try:
        raw_tie = parse_bool(row["endpoint_tie_hazard"], field="endpoint_tie_hazard", record_id=record_id)
        floor_certified = parse_bool(
            row["endpoint_tie_floor_certified"],
            field="endpoint_tie_floor_certified",
            record_id=record_id,
        )
        no_wrap = parse_bool(row["no_wrap_pass"], field="no_wrap_pass", record_id=record_id)
        h_counts_match = parse_bool(row["h_counts_match"], field="h_counts_match", record_id=record_id)
        selector_hit = parse_bool(row["selector_hit"], field="selector_hit", record_id=record_id)
        exact_route = parse_bool(
            row["selector_exact_route_certified"],
            field="selector_exact_route_certified",
            record_id=record_id,
        )
    except ValueError as exc:
        return [str(exc)]

    policy = row["endpoint_tie_policy"]
    expected_policy = expected_tie_policy(
        raw_tie=raw_tie,
        floor_certified=floor_certified,
        accept_floor_certified_ties=accept_floor_certified_ties,
    )
    if policy != expected_policy:
        errors.append(f"record {record_id}: endpoint_tie_policy={policy!r}, expected {expected_policy!r}")

    if floor_certified:
        try:
            true_upper_floor = parse_required_int(
                row["true_upper_floor"],
                field="true_upper_floor",
                record_id=record_id,
            )
            cap_floor = parse_required_int(
                row["cap_endpoint_floor"],
                field="cap_endpoint_floor",
                record_id=record_id,
            )
            cap_floor_delta = parse_required_int(
                row["cap_endpoint_floor_delta"],
                field="cap_endpoint_floor_delta",
                record_id=record_id,
            )
        except ValueError as exc:
            errors.append(str(exc))
        else:
            if true_upper_floor != cap_floor:
                errors.append(
                    f"record {record_id}: true_upper_floor={true_upper_floor} "
                    f"differs from cap_endpoint_floor={cap_floor}"
                )
            if cap_floor_delta != 0:
                errors.append(f"record {record_id}: floor-certified tie has cap_endpoint_floor_delta={cap_floor_delta}")

    tie_blocked = raw_tie and not (floor_certified and accept_floor_certified_ties)
    scope = row["selector_scope_status"]
    if scope == "theorem_scope_candidate":
        if tie_blocked:
            errors.append(f"record {record_id}: theorem-scope row has blocked endpoint tie")
        if not no_wrap:
            errors.append(f"record {record_id}: theorem-scope row failed no-wrap")
        if not h_counts_match:
            errors.append(f"record {record_id}: theorem-scope row failed H q/t consistency")
        if optional_field_set(row, D1_AGGREGATE_FIELDS):
            errors.extend(validate_d1_aggregate_fields(row, record_id=record_id))
    elif scope == "blocked_endpoint_tie":
        if not tie_blocked:
            errors.append(f"record {record_id}: endpoint tie is not blocked under active policy")

    if optional_field_set(row, D2_ROUTE_FIELDS):
        errors.extend(
            validate_d2_route_fields(
                row,
                record_id=record_id,
                selector_hit=selector_hit,
                exact_route=exact_route,
            )
        )
    elif selector_hit and not exact_route:
        errors.append(f"record {record_id}: theorem-scope selector hit lacks exact route certificate")

    return errors


def validate_csv(path: Path, *, accept_floor_certified_ties: bool) -> ValidationResult:
    """Validate a normalized selector certificate CSV."""
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [field for field in REQUIRED_FIELDS if field not in (reader.fieldnames or ())]
        if missing:
            return ValidationResult(
                rows=0,
                errors=(f"missing required field(s): {', '.join(missing)}",),
                scope_counts=Counter(),
                tie_policy_counts=Counter(),
                certificate_status_counts=Counter(),
            )
        rows = list(reader)

    errors: list[str] = []
    for row in rows:
        errors.extend(
            validate_record(
                row,
                accept_floor_certified_ties=accept_floor_certified_ties,
            )
        )

    return ValidationResult(
        rows=len(rows),
        errors=tuple(errors),
        scope_counts=Counter(row["selector_scope_status"] for row in rows),
        tie_policy_counts=Counter(row["endpoint_tie_policy"] for row in rows),
        certificate_status_counts=Counter(row["selector_certificate_status"] for row in rows),
    )


def validate_endpoint_audit_record(row: dict[str, str]) -> list[str]:
    """Validate one exact endpoint residual audit row."""
    record_id = row.get("record_id", "?") or "?"
    endpoint_rank = row.get("endpoint_rank", "?") or "?"
    label = f"record {record_id}, endpoint {endpoint_rank}"
    errors: list[str] = []
    try:
        alpha_le_cap_floor = parse_bool(
            row["alpha_le_cap_floor"],
            field="alpha_le_cap_floor",
            record_id=record_id,
        )
        record_floor_safe_all = parse_bool(
            row["record_floor_safe_all"],
            field="record_floor_safe_all",
            record_id=record_id,
        )
        floor_safe = parse_bool(row["floor_safe"], field="floor_safe", record_id=record_id)
        cap_floor = parse_required_int(
            row["cap_endpoint_floor"],
            field="cap_endpoint_floor",
            record_id=record_id,
        )
        endpoint_numerator = parse_required_int(
            row["endpoint_numerator"],
            field="endpoint_numerator",
            record_id=record_id,
        )
        endpoint_denominator = parse_required_int(
            row["endpoint_denominator"],
            field="endpoint_denominator",
            record_id=record_id,
        )
        floor_residual = parse_required_int(
            row["floor_residual"],
            field="floor_residual",
            record_id=record_id,
        )
        record_min_floor_residual = parse_required_int(
            row["record_min_floor_residual"],
            field="record_min_floor_residual",
            record_id=record_id,
        )
    except ValueError as exc:
        return [str(exc)]

    if endpoint_denominator <= 0:
        errors.append(f"{label}: endpoint_denominator={endpoint_denominator}")
    recomputed = endpoint_numerator - cap_floor * endpoint_denominator
    if floor_residual != recomputed:
        errors.append(f"{label}: floor_residual={floor_residual}, expected {recomputed}")
    if floor_residual < 0:
        errors.append(f"{label}: negative floor_residual={floor_residual}")
    if not floor_safe:
        errors.append(f"{label}: floor_safe=0")
    if not alpha_le_cap_floor:
        errors.append(f"{label}: alpha_le_cap_floor=0")
    if not record_floor_safe_all:
        errors.append(f"{label}: record_floor_safe_all=0")
    if record_min_floor_residual < 0:
        errors.append(f"{label}: record_min_floor_residual={record_min_floor_residual}")
    return errors


def validate_endpoint_audit_csv(path: Path) -> ValidationResult:
    """Validate a full endpoint-audit CSV."""
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [field for field in ENDPOINT_AUDIT_REQUIRED_FIELDS if field not in (reader.fieldnames or ())]
        if missing:
            return ValidationResult(
                rows=0,
                errors=(f"missing required endpoint field(s): {', '.join(missing)}",),
                scope_counts=Counter(),
                tie_policy_counts=Counter(),
                certificate_status_counts=Counter(),
            )
        rows = list(reader)

    errors: list[str] = []
    for row in rows:
        errors.extend(validate_endpoint_audit_record(row))

    return ValidationResult(
        rows=len(rows),
        errors=tuple(errors),
        scope_counts=Counter(row.get("selector_scope_status", "-") for row in rows),
        tie_policy_counts=Counter(row.get("endpoint_tie_policy", "-") for row in rows),
        certificate_status_counts=Counter(row.get("record_true_min_source", "-") for row in rows),
    )


def print_counter(label: str, counter: Counter[str]) -> None:
    """Print a compact counter line."""
    summary = ", ".join(f"{key}={value}" for key, value in counter.most_common()) or "-"
    print(f"{label}: {summary}")


def main() -> None:
    """Run certificate-ledger validation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument(
        "--accept-floor-certified-ties",
        action="store_true",
        help="Validate under the policy that accepts floor-certified endpoint ties.",
    )
    parser.add_argument("--max-errors", type=int, default=20)
    parser.add_argument(
        "--endpoint-audit-csv",
        type=Path,
        help="Also validate a full D1 endpoint-audit CSV.",
    )
    args = parser.parse_args()

    result = validate_csv(
        args.csv_path,
        accept_floor_certified_ties=args.accept_floor_certified_ties,
    )
    print(f"rows: {result.rows}")
    print_counter("selector scope", result.scope_counts)
    print_counter("endpoint tie policy", result.tie_policy_counts)
    print_counter("certificate status", result.certificate_status_counts)
    if args.endpoint_audit_csv is not None:
        endpoint_result = validate_endpoint_audit_csv(args.endpoint_audit_csv)
        print(f"endpoint audit rows: {endpoint_result.rows}")
        result = ValidationResult(
            rows=result.rows,
            errors=(*result.errors, *endpoint_result.errors),
            scope_counts=result.scope_counts,
            tie_policy_counts=result.tie_policy_counts,
            certificate_status_counts=result.certificate_status_counts,
        )
    if result.errors:
        print("errors:")
        for error in result.errors[: args.max_errors]:
            print(f"- {error}")
        if len(result.errors) > args.max_errors:
            print(f"- ... {len(result.errors) - args.max_errors} more")
        raise SystemExit(1)
    print("ok")


if __name__ == "__main__":
    main()
