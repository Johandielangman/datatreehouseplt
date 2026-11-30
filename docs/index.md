---
icon: lucide/house
---

# datatreehouseplt

[![PyPI - Version](https://img.shields.io/pypi/v/datatreehouseplt.svg)](https://pypi.org/project/datatreehouseplt)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/datatreehouseplt.svg)](https://pypi.org/project/datatreehouseplt)
[![Docs](https://img.shields.io/badge/docs-latest-blue)](https://johandielangman.github.io/datatreehouseplt/)

Matplotlib Theme for datatreehouse.org

## Installation

```bash
uv add datatreehouseplt
# or
pip install datatreehouseplt
```

Matplotlib discovers `plt.style.use("datatreehouseplt.dark")` by looking for
`.mplstyle` files inside the installed package, so it does need to be in
your environment. Bleeding edge? Install straight from GitHub instead:
`uv add git+https://github.com/johandielangman/datatreehouseplt`.

## Styles

=== "Dark"

    ![Dark theme collage](static/images/collage-dark.png)

=== "Light"

    ![Light theme collage](static/images/collage-light.png)

The collages above are stitched together by the test suite from every snippet in the gallery.

## Usage

Both styles are registered by name, no imports needed beyond Matplotlib itself:

```python
import matplotlib.pyplot as plt

with plt.style.context("datatreehouseplt.dark"):  # or "datatreehouseplt.light"
    ...
```

See the [Gallery](gallery/line_plot.md) for examples rendered in both styles.
