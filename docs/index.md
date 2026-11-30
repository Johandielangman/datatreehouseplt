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
pip install datatreehouseplt
# or
uv add datatreehouseplt
```

## Usage

Both styles are registered by name, no imports needed beyond Matplotlib itself:

```python
import matplotlib.pyplot as plt

with plt.style.context("datatreehouseplt.light"):  # or "datatreehouseplt.dark"
    ...
```

See the [Gallery](gallery/line_plot.md) for examples rendered in both styles.
