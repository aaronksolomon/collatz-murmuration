from __future__ import annotations

import csv
from pathlib import Path

from tools.validate_l5_selector_certificates import (
    ENDPOINT_AUDIT_REQUIRED_FIELDS,
    REQUIRED_FIELDS,
    validate_csv,
    validate_endpoint_audit_csv,
)


def write_rows(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def base_row(**updates: str) -> dict[str, str]:
    row = {
        "record_id": "1",
        "endpoint_tie_hazard": "0",
        "endpoint_tie_floor_certified": "0",
        "endpoint_tie_policy": "no_tie",
        "true_upper_floor": "100",
        "cap_endpoint_floor": "100",
        "cap_endpoint_floor_delta": "0",
        "no_wrap_pass": "1",
        "h_counts_match": "1",
        "selector_scope_status": "theorem_scope_candidate",
        "selector_hit": "0",
        "selector_certificate_status": "no_selector_hit",
        "selector_exact_route_certified": "0",
    }
    row.update(updates)
    return row


def test_validate_conservative_floor_tie_blocked(tmp_path: Path) -> None:
    path = tmp_path / "certs.csv"
    write_rows(
        path,
        [
            base_row(
                endpoint_tie_hazard="1",
                endpoint_tie_floor_certified="1",
                endpoint_tie_policy="certified_floor_tie_blocked_by_policy",
                selector_scope_status="blocked_endpoint_tie",
                selector_certificate_status="not_theorem_scope",
            )
        ],
    )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert result.ok


def test_validate_accepted_floor_tie_requires_exact_floor(tmp_path: Path) -> None:
    path = tmp_path / "certs.csv"
    write_rows(
        path,
        [
            base_row(
                endpoint_tie_hazard="1",
                endpoint_tie_floor_certified="1",
                endpoint_tie_policy="accepted_floor_tie",
                true_upper_floor="101",
                cap_endpoint_floor="100",
                cap_endpoint_floor_delta="1",
            )
        ],
    )

    result = validate_csv(path, accept_floor_certified_ties=True)

    assert not result.ok
    assert any("differs from cap_endpoint_floor" in error for error in result.errors)
    assert any("cap_endpoint_floor_delta=1" in error for error in result.errors)


def test_validate_accepted_floor_tie_passes(tmp_path: Path) -> None:
    path = tmp_path / "certs.csv"
    write_rows(
        path,
        [
            base_row(
                endpoint_tie_hazard="1",
                endpoint_tie_floor_certified="1",
                endpoint_tie_policy="accepted_floor_tie",
            )
        ],
    )

    result = validate_csv(path, accept_floor_certified_ties=True)

    assert result.ok


def test_validate_theorem_scope_hit_needs_exact_route(tmp_path: Path) -> None:
    path = tmp_path / "certs.csv"
    write_rows(
        path,
        [
            base_row(
                selector_hit="1",
                selector_certificate_status="missing_l5b_certificate",
                selector_exact_route_certified="0",
            )
        ],
    )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert not result.ok
    assert any("lacks exact route certificate" in error for error in result.errors)


def test_validate_certified_selector_hit_route_passes(tmp_path: Path) -> None:
    fieldnames = (*REQUIRED_FIELDS, "selector_strict_route", "selector_certificate_missing")
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="l5b_upper_gate",
                selector_certificate_status="certified_l5b_upper_gate",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert result.ok


def test_validate_certified_l5b_high_route_fields_pass(tmp_path: Path) -> None:
    fieldnames = (
        *REQUIRED_FIELDS,
        "selector_strict_route",
        "selector_certificate_missing",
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
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="l5b_upper_gate",
                selector_certificate_status="certified_l5b_upper_gate",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
                l5b_J_start="24",
                l5b_J_stop="40",
                l5b_J_len="16",
                l5b_branch="high_endpoint",
                l5b_i_star="31",
                l5b_r_i_num="2",
                l5b_r_i_den="7",
                l5b_S_M_num="1",
                l5b_S_M_den="5",
                l5b_gamma_num="0",
                l5b_gamma_den="35",
                l5b_sigma_num="-1",
                l5b_sigma_den="35",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert result.ok


def test_validate_certified_l5b_low_route_requires_positive_sigma(tmp_path: Path) -> None:
    fieldnames = (
        *REQUIRED_FIELDS,
        "selector_strict_route",
        "selector_certificate_missing",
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
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="l5b_upper_gate",
                selector_certificate_status="certified_l5b_upper_gate",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
                l5b_J_start="24",
                l5b_J_stop="25",
                l5b_J_len="1",
                l5b_branch="low_no_shield",
                l5b_i_star="24",
                l5b_r_i_num="1",
                l5b_r_i_den="7",
                l5b_S_M_num="1",
                l5b_S_M_den="5",
                l5b_gamma_num="-1",
                l5b_gamma_den="35",
                l5b_sigma_num="0",
                l5b_sigma_den="35",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert not result.ok
    assert any("l5b_J_len=1" in error for error in result.errors)
    assert any("low L5B route has l5b_sigma_num=0" in error for error in result.errors)


def test_validate_selector_hit_rejects_unclassified_route(tmp_path: Path) -> None:
    fieldnames = (*REQUIRED_FIELDS, "selector_strict_route", "selector_certificate_missing")
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="unclassified_hit",
                selector_certificate_status="unclassified_hit",
                selector_certificate_missing="no finite/centered/L5B route",
                selector_exact_route_certified="0",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert not result.ok
    assert any("invalid route" in error for error in result.errors)
    assert any("missing certificate" in error for error in result.errors)
    assert any("uncertified status" in error for error in result.errors)


def test_validate_rejects_exact_route_without_selector_hit(tmp_path: Path) -> None:
    fieldnames = (*REQUIRED_FIELDS, "selector_strict_route", "selector_certificate_missing")
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="0",
                selector_strict_route="finite_exception",
                selector_certificate_status="certified_finite_exception",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert not result.ok
    assert any("exact selector route without selector hit" in error for error in result.errors)
    assert any("non-hit row has selector route" in error for error in result.errors)


def test_validate_certified_finite_route_requires_rank_certificate(tmp_path: Path) -> None:
    fieldnames = (
        *REQUIRED_FIELDS,
        "selector_strict_route",
        "selector_certificate_missing",
        "finite_exception_id",
        "finite_bad_t_count",
        "finite_bad_rank",
        "finite_bad_rank_above_count",
    )
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="finite_exception",
                selector_certificate_status="certified_finite_exception",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
                finite_exception_id="bad_t_rank_0_of_3",
                finite_bad_t_count="3",
                finite_bad_rank="0",
                finite_bad_rank_above_count="0",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert result.ok


def test_validate_finite_route_rejects_rank_above_count(tmp_path: Path) -> None:
    fieldnames = (
        *REQUIRED_FIELDS,
        "selector_strict_route",
        "selector_certificate_missing",
        "finite_exception_id",
        "finite_bad_t_count",
        "finite_bad_rank",
        "finite_bad_rank_above_count",
    )
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="finite_exception",
                selector_certificate_status="certified_finite_exception",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
                finite_exception_id="",
                finite_bad_t_count="3",
                finite_bad_rank="3",
                finite_bad_rank_above_count="1",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert not result.ok
    assert any("missing finite_exception_id" in error for error in result.errors)
    assert any("rank is above bad count" in error for error in result.errors)


def test_validate_certified_centered_damage_requires_positive_margin(tmp_path: Path) -> None:
    fieldnames = (
        *REQUIRED_FIELDS,
        "selector_strict_route",
        "selector_certificate_missing",
        "centered_damage_margin_num",
        "centered_damage_margin_den",
    )
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="fixed_centered_damage",
                selector_certificate_status="certified_centered_damage",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
                centered_damage_margin_num="1",
                centered_damage_margin_den="17",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert result.ok


def test_validate_centered_damage_rejects_nonpositive_margin(tmp_path: Path) -> None:
    fieldnames = (
        *REQUIRED_FIELDS,
        "selector_strict_route",
        "selector_certificate_missing",
        "centered_damage_margin_num",
        "centered_damage_margin_den",
    )
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                selector_hit="1",
                selector_strict_route="fixed_centered_damage",
                selector_certificate_status="certified_centered_damage",
                selector_certificate_missing="",
                selector_exact_route_certified="1",
                centered_damage_margin_num="0",
                centered_damage_margin_den="17",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert not result.ok
    assert any("centered_damage_margin_num=0" in error for error in result.errors)


def test_validate_d1_aggregate_fields_pass_when_present(tmp_path: Path) -> None:
    fieldnames = (*REQUIRED_FIELDS, "alpha_le_cap_floor", "endpoint_min_floor_residual", "endpoint_floor_safe_all")
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                alpha_le_cap_floor="1",
                endpoint_min_floor_residual="0",
                endpoint_floor_safe_all="1",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert result.ok


def test_validate_d1_aggregate_fields_reject_negative_residual(tmp_path: Path) -> None:
    fieldnames = (*REQUIRED_FIELDS, "alpha_le_cap_floor", "endpoint_min_floor_residual", "endpoint_floor_safe_all")
    path = tmp_path / "certs.csv"
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerow(
            base_row(
                alpha_le_cap_floor="1",
                endpoint_min_floor_residual="-1",
                endpoint_floor_safe_all="0",
            )
        )

    result = validate_csv(path, accept_floor_certified_ties=False)

    assert not result.ok
    assert any("endpoint_floor_safe_all" in error for error in result.errors)
    assert any("endpoint_min_floor_residual=-1" in error for error in result.errors)


def endpoint_row(**updates: str) -> dict[str, str]:
    row = {
        "record_id": "1",
        "endpoint_rank": "1",
        "cap_endpoint_floor": "10",
        "alpha_le_cap_floor": "1",
        "record_min_floor_residual": "0",
        "record_floor_safe_all": "1",
        "endpoint_source": "cap:p1",
        "endpoint_numerator": "52",
        "endpoint_denominator": "5",
        "floor_residual": "2",
        "floor_safe": "1",
    }
    row.update(updates)
    return row


def write_endpoint_rows(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=ENDPOINT_AUDIT_REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def test_validate_endpoint_audit_recomputes_residual(tmp_path: Path) -> None:
    path = tmp_path / "endpoints.csv"
    write_endpoint_rows(path, [endpoint_row()])

    result = validate_endpoint_audit_csv(path)

    assert result.ok


def test_validate_endpoint_audit_rejects_bad_residual(tmp_path: Path) -> None:
    path = tmp_path / "endpoints.csv"
    write_endpoint_rows(path, [endpoint_row(floor_residual="1")])

    result = validate_endpoint_audit_csv(path)

    assert not result.ok
    assert any("expected 2" in error for error in result.errors)


def test_validate_endpoint_audit_rejects_negative_floor_residual(tmp_path: Path) -> None:
    path = tmp_path / "endpoints.csv"
    write_endpoint_rows(
        path,
        [
            endpoint_row(
                endpoint_numerator="49",
                endpoint_denominator="5",
                floor_residual="-1",
                floor_safe="0",
                record_min_floor_residual="-1",
                record_floor_safe_all="0",
            )
        ],
    )

    result = validate_endpoint_audit_csv(path)

    assert not result.ok
    assert any("negative floor_residual=-1" in error for error in result.errors)
    assert any("record_floor_safe_all=0" in error for error in result.errors)
