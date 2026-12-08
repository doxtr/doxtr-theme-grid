# doxtr-theme-grid

**Grid** is a `thegridcn-ui`-inspired brand theme for the [Doxtr](https://github.com/doxtr) documentation framework across **HTML**, **EPUB3**, and **LuaLaTeX PDF**.

## Palette & Visual Identity

- **Dark Mode**: Deep GridCN navy-black (`#060912` / `#0C1421`) with bright neon orange (`#FF8300`) primary accents and cool neon cyan-blue (`#00D8FF`) secondary headers, links, and telemetry highlights.
- **Light Mode**: Clean architectural blueprint grid (`#F7F9FC` / `#EDF2F8`) with high-contrast signal orange (`#B83D00`) and electric cyan-blue (`#00648A`).
- **Typography**: Bundled static weights for **Orbitron** (display/headings), **Rajdhani** (body), and **Geist Mono** (code/telemetry).
- **WCAG AA Verified**: Every foreground/background token pair passes `>= 4.5:1` contrast across `page`, `surface`, and `surface_alt`.

## Installation

```bash
pip install "doxtr-theme-grid[grid]"
```

## Usage

Enable `doxtr_theme_grid` in your Sphinx `conf.py`:

```python
extensions = ["doxtr_theme_grid"]
```

By default, `doxtr_theme_grid` auto-loads the Grid layout engines (`doxtr-html-layout-grid`, `doxtr-pdf-layout-grid`, `doxtr-epub-layout-grid`) and pairs seamlessly with Atlas (`doxtr_layout = "atlas"`) or Core (`doxtr_autoload_layouts = False`).

In HTML builds using `doxtr-html-layout-grid`, typing `tron` anywhere on the documentation site launches the interactive Light Cycle mini-game Easter egg!

## Previews

| Light | Dark |
| --- | --- |
| ![Grid HTML Light](previews/doxamples-grid-html-light.png) | ![Grid HTML Dark](previews/doxamples-grid-html-dark.png) |
| ![Grid EPUB Light](previews/doxamples-grid-epub-light.png) | ![Grid EPUB Dark](previews/doxamples-grid-epub-dark.png) |

- [PDF Preview (Light)](previews/doxamples-grid-light.pdf)
- [PDF Preview (Dark)](previews/doxamples-grid-dark.pdf)
- [EPUB3 Preview](previews/doxamples-grid.epub)
