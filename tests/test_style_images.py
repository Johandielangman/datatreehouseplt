import math
import runpy
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest
from PIL import Image

REPO_ROOT = Path(__file__).parent.parent
SNIPPETS_DIR = REPO_ROOT / "docs" / "snippets"

SNIPPETS = sorted(path.name for path in SNIPPETS_DIR.glob("*.py"))


@pytest.mark.order(1)
@pytest.mark.parametrize(
    ("style", "expected_facecolor"),
    [
        ("dark", "#1e1e2e"),
        ("light", "#fbfaf8"),
    ],
)
@pytest.mark.parametrize("snippet", SNIPPETS)
def test_snippet(docs_images, monkeypatch, tmp_path, style, expected_facecolor, snippet):
    # Snippets call fig.savefig("test.png") -- run them in a temp cwd.
    monkeypatch.chdir(tmp_path)

    with plt.style.context(f"datatreehouseplt.{style}"):
        assert plt.rcParams["axes.facecolor"] == expected_facecolor

        runpy.run_path(SNIPPETS_DIR / snippet, run_name="__main__")

        fig = plt.gcf()
        fig.set_size_inches(6, 6)  # Gallery images must always be 1:1.
        out = docs_images / style / f"{Path(snippet).stem}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out)  # no bbox_inches="tight": it would break the square

    plt.close("all")

    assert out.exists()
    assert out.stat().st_size > 0


@pytest.mark.order(2)  # after test_snippet
@pytest.mark.parametrize("style", ["dark", "light"])
def test_collage(docs_images, style):
    """Stitch all per-style gallery images into one grid collage."""
    images = []
    for snippet in SNIPPETS:
        path = docs_images / style / f"{Path(snippet).stem}.png"
        assert path.exists(), f"{path} missing -- run test_snippet first (it has @pytest.mark.order(1))"
        images.append(Image.open(path).convert("RGB"))

    cols = math.ceil(math.sqrt(len(images)))
    rows = math.ceil(len(images) / cols)
    cell = images[0].size[0]  # images are square and uniform (see test_snippet)

    collage = Image.new("RGB", (cols * cell, rows * cell))
    for index, img in enumerate(images):
        collage.paste(img, ((index % cols) * cell, (index // cols) * cell))
        img.close()

    out = docs_images / f"collage-{style}.png"
    collage.save(out)

    assert out.exists()
    assert out.stat().st_size > 0
