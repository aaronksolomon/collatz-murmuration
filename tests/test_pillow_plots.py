"""Exercise the optional plotting stack with small, locally generated inputs."""

import gzip
from pathlib import Path

import pytest


def test_parity_png_and_bokeh(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    pytest.importorskip("bokeh")
    pytest.importorskip("matplotlib")
    from PIL import Image

    from collatz import plot_utils

    image_dir = tmp_path / "image outputs"
    monkeypatch.setattr(plot_utils, "IMAGE_DIR", str(image_dir))
    monkeypatch.setattr(plot_utils.webbrowser, "open", lambda *_args, **_kwargs: True)
    shown = []
    monkeypatch.setattr(plot_utils, "show_b", shown.append)
    plot_utils.generate_parity_image([[0, 1], [1, 0]])
    path = image_dir / "temp_image.png"
    html = (image_dir / "temp_image.html").read_text()
    assert 'src="temp_image.png"' in html
    assert str(tmp_path) not in html
    preview = tmp_path / "preview.html"
    plot_utils.embed_image_open(path, preview, open_page=False)
    assert 'src="image%20outputs/temp_image.png"' in preview.read_text()
    with Image.open(path) as image:
        assert image.mode == "L"
        assert image.tobytes() == bytes([0, 128, 128, 0])
    plot_utils.plot_image_b(path, 1, (0, 2), (0, 2))
    assert len(shown) == 1
    assert shown[0].renderers[0].data_source.data["image"][0].tolist() == [[0, 128], [128, 0]]


def test_raster_png(tmp_path: Path) -> None:
    image_module = pytest.importorskip("PIL.Image")
    from tools.render_mxq_signed_log_raster import render_point_table

    points = tmp_path / "points.csv.gz"
    with gzip.open(points, "wt") as handle:
        handle.write("order,signed_log_q\n1,-1\n2,0\n3,1\n")
    path = tmp_path / "points.png"
    render_point_table(
        points,
        path,
        width=32,
        height=24,
        dot_size=3,
        scale=2,
        point_style="filled",
        y_pad_fraction=0.0,
        x_count=3,
        y_min=-1,
        y_max=1,
    )
    with image_module.open(path) as image:
        assert image.size == (32, 24)
        assert image.mode == "L"
        assert image.getextrema() == (0, 255)
