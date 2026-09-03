from __future__ import annotations

import hashlib

from tools.generate_manuscript_v5_intro_figures import (
    bridge_figure_data,
    profile_boundary_data,
)
from tools.generate_manuscript_v5_intro_figures_v2 import update_sha256_manifest


def test_bridge_figure_uses_exact_manuscript_example() -> None:
    data = bridge_figure_data()

    assert data.mechanical == (0, 0, 1, 1, 2, 3)
    assert data.bridge == (0, 0, 1, 0, 1, 0)
    assert data.cumulative == (0, 0, 0, 1, 1, 3)
    assert data.gaps == (0, 0, 1, 0, 2)
    assert all(
        cumulative == mechanical - height
        for cumulative, mechanical, height in zip(
            data.cumulative,
            data.mechanical,
            data.bridge,
            strict=True,
        )
    )


def test_profile_boundary_uses_exact_manuscript_example() -> None:
    data = profile_boundary_data()

    assert data.residues_by_time == (0, 3, 1, 4, 2)
    assert data.time_by_residue == (0, 2, 4, 1, 3)
    assert data.heights == (0, 1, 1, 0, 0)
    assert data.profile == (2, 1, 1, 2, 2)
    assert data.boundary_by_power == (2, 0, 1, 0, -1)
    assert data.plateaux == ((0, 0), (1, 2), (3, 4))
    assert sum(value != 0 for value in data.boundary_by_power) == len(data.plateaux)


def test_zenodo_artifact_updates_release_checksum(tmp_path) -> None:
    artifact = tmp_path / "profile-boundary-1000.png"
    manifest = tmp_path / "release.sha256"
    artifact.write_bytes(b"figure bytes")
    manifest.write_text("abc123  manuscript.pdf\nold123  profile-boundary-1000.png\n")

    update_sha256_manifest(artifact, manifest)

    digest = hashlib.sha256(b"figure bytes").hexdigest()
    assert manifest.read_text(encoding="utf-8") == (f"abc123  manuscript.pdf\n{digest}  profile-boundary-1000.png\n")
