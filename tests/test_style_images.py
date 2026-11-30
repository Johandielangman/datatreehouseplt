import runpy
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

REPO_ROOT = Path(__file__).parent.parent
SNIPPETS_DIR = REPO_ROOT / "docs" / "snippets"

SNIPPETS = sorted(path.name for path in SNIPPETS_DIR.glob("*.py"))


@pytest.mark.parametrize(
    ("style", "expected_facecolor"),
    [
        ("light", "#fbfaf8"),
        ("dark", "#1e1e2e"),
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
        out = docs_images / f"{Path(snippet).stem}-{style}.png"
        fig.savefig(out)  # no bbox_inches="tight": it would break the square

    plt.close("all")

    assert out.exists()
    assert out.stat().st_size > 0
