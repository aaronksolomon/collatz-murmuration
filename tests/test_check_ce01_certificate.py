from __future__ import annotations

import json
from pathlib import Path

import pytest

from tools.check_ce01_certificate import verify

CERTIFICATE = Path("data/ce01-head-cert.json")


def test_tracked_certificate() -> None:
    assert verify(CERTIFICATE) == (32, 2514)


def test_rejects_changed_witness(tmp_path: Path) -> None:
    value = json.loads(CERTIFICATE.read_text(encoding="utf-8"))
    value["witnesses"][0]["density"] += 1
    changed = tmp_path / "changed.json"
    changed.write_text(json.dumps(value), encoding="utf-8")

    with pytest.raises(ValueError, match="root 0"):
        verify(changed)
