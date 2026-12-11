"""Tests for ``doxtr_theme_grid`` brand theme, WCAG contrast, fonts, and layout orchestration."""

from __future__ import annotations

import builtins
import importlib.util
from pathlib import Path
from types import SimpleNamespace

from sphinx.application import Sphinx

from doxtr_theme_core import (
    collect_font_files,
    collect_theme_fonts,
    find_unbundled_css_fonts,
    generate_css_font_faces,
    get_ai_style_guidance,
    get_brand_theme,
    get_contrast_ratio,
    resolve_wcag_palette,
    validate_font_files,
)
from doxtr_html_layout_core import THEME_SPEC_FORBIDDEN_HTML_OPTIONS
import doxtr_theme_grid as grid_pkg


_FORBIDDEN_LAYOUT_GEOMETRY_KEYS = frozenset(
    {
        "style",
        "border_radius",
        "frame_width",
        "frame_arc",
        "show_mac_dots",
        "cutaway_depth",
        "before_skip",
        "after_skip",
        "headsep",
        "footskip",
        "headheight",
        "footheight",
    }
)


def _walk_dict_keys(node: object, prefix: str = "") -> list[str]:
    found: list[str] = []
    if isinstance(node, dict):
        for k, v in node.items():
            full = f"{prefix}.{k}" if prefix else str(k)
            if k in _FORBIDDEN_LAYOUT_GEOMETRY_KEYS:
                found.append(full)
            found.extend(_walk_dict_keys(v, full))
    return found


def test_grid_spec_completeness_and_guardrails() -> None:
    spec = get_brand_theme("grid")
    assert spec is grid_pkg.GRID_THEME_SPEC
    assert spec.name == "grid"
    assert spec.default_layout == "grid"
    assert spec.dark_strategy == "auto"
    assert spec.wcag_level == 4.5

    # Brand assets exist
    assert Path(spec.branding.logo_light).is_file()
    assert Path(spec.branding.logo_dark).is_file()
    assert Path(spec.branding.favicon).is_file()

    # Forbidden per-project HTML options must not be set on ThemeSpec
    for forbidden in THEME_SPEC_FORBIDDEN_HTML_OPTIONS:
        assert not spec.html_options.get(forbidden), f"Forbidden HTML option set: {forbidden}"

    # pdf_defaults must not contain layout-geometry keys
    assert _walk_dict_keys(spec.pdf_defaults) == []

    # AI style guidance includes key palette info
    guidance = get_ai_style_guidance("grid")
    assert "#FF8300" in guidance
    assert "#00D8FF" in guidance
    assert "Orbitron" in guidance


def test_grid_wcag_aa_contrast_light_and_dark() -> None:
    spec = grid_pkg.GRID_THEME_SPEC
    semantic_keys = ("primary", "secondary", "accent", "info", "success", "warning", "danger", "text", "text_muted", "link")
    for is_dark, raw in ((False, spec.light.to_semantic_dict()), (True, spec.dark.to_semantic_dict())):
        resolved = resolve_wcag_palette(raw, is_dark=is_dark, wcag_level=4.5)
        for bg in ("page", "surface", "surface_alt"):
            for fg in semantic_keys:
                ratio = get_contrast_ratio(resolved[fg], resolved[bg])
                assert ratio >= 4.5, f"{'dark' if is_dark else 'light'}: {fg} on {bg} = {ratio:.2f}"
                # Ensure carefully crafted tokens were not distorted by WCAG fallback
                assert resolved[fg].upper() == raw[fg].upper(), (
                    f"{'dark' if is_dark else 'light'} {fg} shifted {raw[fg]} -> {resolved[fg]}"
                )
        for tok in ("primary", "secondary", "accent", "info", "success", "warning", "danger"):
            on_ratio = get_contrast_ratio(resolved[f"on_{tok}"], resolved[tok])
            assert on_ratio >= 4.5, f"{'dark' if is_dark else 'light'} on_{tok} = {on_ratio:.2f}"
        assert get_contrast_ratio(resolved["code_fg"], resolved["code_bg"]) >= 4.5


def test_grid_bundled_static_fonts_and_no_fonttools_fallback(monkeypatch) -> None:
    spec = grid_pkg.GRID_THEME_SPEC
    fonts_dir = grid_pkg.FONTS_DIR
    assert fonts_dir.is_dir()
    ttfs = sorted(fonts_dir.glob("*.ttf"))
    assert len(ttfs) == 16  # 5 Orbitron + 5 Rajdhani + 6 GeistMono
    for lic in ("Orbitron-OFL.txt", "Rajdhani-OFL.txt", "GeistMono-OFL.txt"):
        assert (fonts_dir / lic).is_file()

    reg = collect_theme_fonts(SimpleNamespace(doxtr_fonts={}), spec=spec)
    assert {e["name"] for e in reg} == {"Orbitron", "Rajdhani", "Geist Mono"}
    assert len(collect_font_files(reg)) == 16
    validate_font_files(reg)
    assert find_unbundled_css_fonts(spec, reg) == []

    css = generate_css_font_faces(reg, url_prefix="fonts/")
    assert "font-family: 'Orbitron';" in css
    assert "font-family: 'Rajdhani';" in css
    assert "font-family: 'Geist Mono';" in css
    assert "font-weight: 800;" in css
    assert "font-weight: 300;" in css

    # Ensure explicit registered_families works even when fontTools is absent
    orig_import = builtins.__import__

    def _no_fonttools(name, *args, **kwargs):
        if name == "fontTools" or name.startswith("fontTools."):
            raise ImportError("mocked no fontTools")
        return orig_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", _no_fonttools)
    reg_no_ft = collect_theme_fonts(SimpleNamespace(doxtr_fonts={}), spec=spec)
    assert {e["name"] for e in reg_no_ft} == {"Orbitron", "Rajdhani", "Geist Mono"}
    assert len(collect_font_files(reg_no_ft)) == 16


def test_grid_fallback_to_core_html_and_epub(tmp_path: Path) -> None:
    src = tmp_path / "src"
    src.mkdir()
    (src / "conf.py").write_text(
        "project = 'Grid Core Fallback'\n"
        "extensions = ['doxtr_theme_grid']\n"
        "doxtr_autoload_layouts = False\n",
        encoding="utf-8",
    )
    (src / "index.rst").write_text("Grid Core\n=========\n\n.. note::\n\n   Hello Grid.\n", encoding="utf-8")

    out_html = tmp_path / "out_html"
    app_html = Sphinx(str(src), str(src), str(out_html), str(tmp_path / "dt_h"), buildername="html")
    app_html.build()
    assert app_html.config.html_theme == "doxtr_core"
    tokens = (out_html / "_static" / "doxtr-tokens.css").read_text(encoding="utf-8")
    assert "#FF8300" in tokens
    assert "#00D8FF" in tokens
    assert (out_html / "_static" / "fonts" / "Orbitron-Bold.ttf").is_file()

    out_epub = tmp_path / "out_epub"
    app_epub = Sphinx(str(src), str(src), str(out_epub), str(tmp_path / "dt_e"), buildername="epub")
    app_epub.build()
    assert app_epub.config.epub_theme == "doxtr_epub_core"
    assert (out_epub / "doxtr_core_fallback.epub").is_file() or list(out_epub.glob("*.epub"))


def test_grid_with_grid_layouts_when_installed(tmp_path: Path) -> None:
    if importlib.util.find_spec("doxtr_html_layout_grid") is None:
        return
    src = tmp_path / "src_full"
    src.mkdir()
    (src / "conf.py").write_text(
        "project = 'Grid Full Suite'\n"
        "extensions = ['doxtr_theme_grid']\n",
        encoding="utf-8",
    )
    (src / "index.rst").write_text("Grid Suite\n==========\n\nSection\n-------\n\nBody text.\n", encoding="utf-8")

    out_html = tmp_path / "out_grid_html"
    app = Sphinx(str(src), str(src), str(out_html), str(tmp_path / "dt_gh"), buildername="html")
    app.build()
    assert app.config.html_theme == "doxtr_grid"
    assert "doxtr_html_layout_grid" in app.extensions
    index_html = (out_html / "index.html").read_text(encoding="utf-8")
    assert "doxtr-grid.css" in index_html
    assert "doxtr-grid-game-modal" in index_html
    assert "data-doxtr-tron-modal" in index_html
    assert "doxtr-grid-game.js" in index_html

    if importlib.util.find_spec("doxtr_pdf_layout_grid") is not None:
        out_pdf = tmp_path / "out_grid_pdf"
        app_pdf = Sphinx(str(src), str(src), str(out_pdf), str(tmp_path / "dt_gp"), buildername="latex")
        app_pdf.build()
        assert "doxtr_pdf_layout_grid" in app_pdf.extensions
        tex_files = list(out_pdf.glob("*.tex"))
        assert tex_files
        tex_txt = tex_files[0].read_text(encoding="utf-8")
        assert "Orbitron" in tex_txt
        assert "arc=0pt" in tex_txt

    if importlib.util.find_spec("doxtr_epub_layout_grid") is not None:
        out_epub = tmp_path / "out_grid_epub"
        app_ep = Sphinx(str(src), str(src), str(out_epub), str(tmp_path / "dt_ge"), buildername="epub")
        app_ep.build()
        assert app_ep.config.epub_theme == "doxtr_epub_grid"
        assert "doxtr_epub_layout_grid" in app_ep.extensions
        assert any(out_epub.glob("*.epub"))


def test_grid_navigation_defaults_and_split_override(tmp_path: Path) -> None:
    assert grid_pkg.GRID_HTML_OPTIONS["navigation_expand"] == "current"
    if importlib.util.find_spec("doxtr_html_layout_grid") is None:
        return

    def _build(name: str, conf_extra: str) -> Path:
        src = tmp_path / f"{name}_src"
        out = tmp_path / f"{name}_out"
        (src / "eco").mkdir(parents=True)
        (src / "conf.py").write_text(
            f'project = "Grid Nav"\nextensions = ["doxtr_theme_grid"]\n{conf_extra}\n',
            encoding="utf-8",
        )
        (src / "index.rst").write_text("Root\n====\n\n.. toctree::\n   :maxdepth: 2\n\n   eco/index\n", encoding="utf-8")
        (src / "eco" / "index.rst").write_text("Bundled Ecosystem\n=================\n\n.. toctree::\n   :maxdepth: 2\n\n   needs\n", encoding="utf-8")
        (src / "eco" / "needs.rst").write_text("sphinx-needs\n============\n\nNeeds body.\n", encoding="utf-8")
        Sphinx(str(src), str(src), str(out), str(tmp_path / f"{name}_dt"), buildername="html", freshenv=True).build()
        return out

    out_def = _build("nav_def", "")
    def_html = (out_def / "eco" / "needs.html").read_text(encoding="utf-8")
    assert 'data-nav-expand="current"' in def_html
    assert 'data-nav-layout="tree"' in def_html

    out_split = _build("nav_split", 'doxtr_navigation_expand = "all"\ndoxtr_navigation_layout = "split"\n')
    split_eco = (out_split / "eco" / "index.html").read_text(encoding="utf-8")
    assert 'data-nav-expand="all"' in split_eco
    assert 'data-nav-layout="split"' in split_eco
    assert "doxtr-split-nav" in split_eco

