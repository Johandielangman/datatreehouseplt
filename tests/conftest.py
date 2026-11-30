from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).parent.parent

DOCS_DIR = REPO_ROOT / "docs"
DOCS_IMAGES = DOCS_DIR / "static" / "images"


@pytest.fixture
def docs_images() -> Path:
    DOCS_IMAGES.mkdir(parents=True, exist_ok=True)
    return DOCS_IMAGES
