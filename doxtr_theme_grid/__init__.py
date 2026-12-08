"""
Doxtr Brand Theme — Grid (inspired by ``educlopez/thegridcn-ui``).

Pairs a bright neon orange primary (``#FF8300``) and cool neon cyan-blue
secondary (``#00D8FF``) on deep GridCN navy-black (``#060912`` / ``#0C1421``)
in dark mode with an architectural blueprint light mode (``#B83D00`` signal
orange, ``#00648A`` electric cyan-blue on ``#F7F9FC`` / ``#EDF2F8``), bundled
static Orbitron / Rajdhani / Geist Mono fonts, and multi-layout orchestration
across HTML, EPUB3, and LuaLaTeX PDF.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from doxtr_theme_core import (
    BrandConfig,
    ColorPalette,
    FontSpec,
    ThemeSpec,
    register_brand_theme,
    setup_brand_theme,
)

__version__ = "0.1.0"

PACKAGE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = PACKAGE_DIR / "assets"
FONTS_DIR = PACKAGE_DIR / "fonts"

# ---------------------------------------------------------------------------
# GridCN Color Constants (Dark Mode: thegridcn-ui Neon Orange + Cool Cyan)
# ---------------------------------------------------------------------------
GRID_VOID = "#060912"
GRID_PANEL = "#0C1421"
GRID_PANEL_ALT = "#131F33"
GRID_BORDER_DARK = "#2B4263"
GRID_TEXT_DARK = "#EAF4FF"
GRID_MUTED_DARK = "#92B0CE"
GRID_CODE_BG_DARK = "#080E1A"
GRID_CODE_FG_DARK = "#E6F2FF"

NEON_ORANGE = "#FF8300"      # oklch(0.75 0.20 55) — exact thegridcn-ui CLU primary
NEON_ORANGE_GLOW = "#FF6A00"
NEON_CYAN = "#00D8FF"        # Cool Tron neon cyan-blue
NEON_CYAN_INFO = "#22E5FF"
NEON_EMERALD = "#00E699"
NEON_GOLD = "#FFB81C"
NEON_RED = "#FF4D5A"
NEON_BLUE = "#0081F1"
NEON_PINK = "#FF4D9E"

# ---------------------------------------------------------------------------
# GridCN Color Constants (Light Mode: Architectural Blueprint Grid)
# ---------------------------------------------------------------------------
LAB_PAGE = "#F7F9FC"
LAB_PANEL = "#EDF2F8"
LAB_PANEL_ALT = "#E2EAF3"
LAB_BORDER = "#B8C8DC"
LAB_TEXT = "#0B1220"
LAB_MUTED = "#3E4F66"

SIGNAL_ORANGE = "#B83D00"
SIGNAL_ORANGE_ACCENT = "#BA3F00"
ELECTRIC_CYAN = "#00648A"
ELECTRIC_INFO = "#006187"
CIRCUIT_EMERALD = "#046A4C"
TACTICAL_AMBER = "#8F5300"
ARES_RED = "#C01C1C"

GRID_DARK_SWATCHES: dict[str, str] = {
    "glow": NEON_ORANGE,
    "glow_secondary": NEON_CYAN,
    "panel": GRID_PANEL,
    "grid_void": GRID_VOID,
    "neon_orange": NEON_ORANGE,
    "neon_cyan": NEON_CYAN,
    "neon_red": NEON_RED,
    "neon_gold": NEON_GOLD,
    "neon_emerald": NEON_EMERALD,
    "neon_blue": NEON_BLUE,
    "neon_pink": NEON_PINK,
}

GRID_LIGHT_SWATCHES: dict[str, str] = {
    "glow": "#F97316",
    "glow_secondary": "#0099CC",
    "panel": LAB_PANEL,
    "grid_void": LAB_TEXT,
    "neon_orange": NEON_ORANGE,
    "neon_cyan": NEON_CYAN,
    "neon_red": ARES_RED,
    "neon_gold": "#B46900",
    "neon_emerald": CIRCUIT_EMERALD,
    "neon_blue": "#0066CC",
    "neon_pink": "#C2185B",
}

GRID_LIGHT_PALETTE = ColorPalette(
    primary=SIGNAL_ORANGE,
    secondary=ELECTRIC_CYAN,
    info=ELECTRIC_INFO,
    success=CIRCUIT_EMERALD,
    warning=TACTICAL_AMBER,
    danger=ARES_RED,
    page=LAB_PAGE,
    text=LAB_TEXT,
    text_muted=LAB_MUTED,
    surface=LAB_PANEL,
    surface_alt=LAB_PANEL_ALT,
    border=LAB_BORDER,
    accent=SIGNAL_ORANGE_ACCENT,
    extra={
        "link": ELECTRIC_INFO,
        "code_bg": LAB_PANEL,
        "code_fg": LAB_TEXT,
        **GRID_LIGHT_SWATCHES,
    },
)

GRID_DARK_PALETTE = ColorPalette(
    primary=NEON_ORANGE,
    secondary=NEON_CYAN,
    info=NEON_CYAN_INFO,
    success=NEON_EMERALD,
    warning=NEON_GOLD,
    danger=NEON_RED,
    page=GRID_VOID,
    text=GRID_TEXT_DARK,
    text_muted=GRID_MUTED_DARK,
    surface=GRID_PANEL,
    surface_alt=GRID_PANEL_ALT,
    border=GRID_BORDER_DARK,
    accent=NEON_ORANGE_GLOW,
    extra={
        "link": NEON_CYAN,
        "code_bg": GRID_CODE_BG_DARK,
        "code_fg": GRID_CODE_FG_DARK,
        **GRID_DARK_SWATCHES,
    },
)

GRID_FONTS = FontSpec(
    main_font="Rajdhani",
    main_font_options="AutoFakeSlant=0.18",
    sans_font="Orbitron",
    sans_font_options="Scale=MatchLowercase, AutoFakeSlant=0.18",
    mono_font="Geist Mono",
    mono_font_options="Scale=MatchLowercase",
    main_font_size="11pt",
    css_body_stack="'Rajdhani', system-ui, -apple-system, 'Segoe UI', sans-serif",
    css_heading_stack="'Orbitron', 'Rajdhani', system-ui, sans-serif",
    css_mono_stack="'Geist Mono', ui-monospace, 'Cascadia Mono', monospace",
    fonts_dirs=(str(FONTS_DIR),),
    registered_families={
        "Rajdhani": {
            "dir": str(FONTS_DIR),
            "upright": "Rajdhani-Regular.ttf",
            "bold": "Rajdhani-Bold.ttf",
            "italic": "Rajdhani-Regular.ttf",
            "bold_italic": "Rajdhani-Bold.ttf",
            "extra_faces": [
                {"file": "Rajdhani-Light.ttf", "weight": 300, "style": "normal"},
                {"file": "Rajdhani-Medium.ttf", "weight": 500, "style": "normal"},
                {"file": "Rajdhani-SemiBold.ttf", "weight": 600, "style": "normal"},
            ],
            "options": "AutoFakeSlant=0.18",
        },
        "Orbitron": {
            "dir": str(FONTS_DIR),
            "upright": "Orbitron-Regular.ttf",
            "bold": "Orbitron-Bold.ttf",
            "italic": "Orbitron-Regular.ttf",
            "bold_italic": "Orbitron-Bold.ttf",
            "extra_faces": [
                {"file": "Orbitron-Medium.ttf", "weight": 500, "style": "normal"},
                {"file": "Orbitron-SemiBold.ttf", "weight": 600, "style": "normal"},
                {"file": "Orbitron-ExtraBold.ttf", "weight": 800, "style": "normal"},
            ],
            "options": "Scale=MatchLowercase, AutoFakeSlant=0.18",
        },
        "Geist Mono": {
            "dir": str(FONTS_DIR),
            "upright": "GeistMono-Regular.ttf",
            "bold": "GeistMono-Bold.ttf",
            "italic": "GeistMono-Italic.ttf",
            "bold_italic": "GeistMono-BoldItalic.ttf",
            "extra_faces": [
                {"file": "GeistMono-Medium.ttf", "weight": 500, "style": "normal"},
                {"file": "GeistMono-SemiBold.ttf", "weight": 600, "style": "normal"},
            ],
            "options": "Scale=MatchLowercase",
        },
    },
    heading_fonts={
        "part": "Orbitron",
        "chapter": "Orbitron",
        "section": "Orbitron",
        "subsection": "Orbitron",
        "subsubsection": "Rajdhani",
    },
)

GRID_BRANDING = BrandConfig(
    name="grid",
    display_name="Doxtr Grid",
    short_name="Grid",
    logo_light=str(ASSETS_DIR / "grid_logo_light.png"),
    logo_dark=str(ASSETS_DIR / "grid_logo_dark.png"),
    favicon=str(ASSETS_DIR / "grid_favicon.png"),
    tagline="Enter the Grid — Technical documentation with neon precision",
    footer_text="Styled with Doxtr Grid",
    repository_url="https://github.com/doxtr/doxtr-theme-grid",
)

# ---------------------------------------------------------------------------
# Output Layout Configurations (Grid HTML / EPUB / PDF + Swift tokens)
# ---------------------------------------------------------------------------
GRID_HTML_OPTIONS: dict[str, Any] = {
    "show_prev_next": True,
    "show_toc": True,
    "show_nav": True,
    "navigation_depth": 4,
    "navigation_expand": "current_subtree",
    "color_scheme_toggle": True,
    "color_scheme_shortcut": "t",
    "show_full_width_toggle": True,
    "show_sidebar_toggles": True,
    "show_search_button": True,
    "search_shortcut": "/",
    "skip_link_label": "Skip to main content",
    "repo_url": GRID_BRANDING.repository_url,
    "tagline": GRID_BRANDING.tagline,
    # Exposed empty by default for end-user conf.py notices or staging tooling (doxtr test).
    "announcement_banner": "",
}

GRID_EPUB_OPTIONS: dict[str, Any] = {
    "embed_fonts": True,
    "auto_cover": True,
    "dark_images": True,
    "image_brightness_threshold": 0.62,
    "cover_style": {
        "light": {
            "background_color": LAB_TEXT,
            "surface_color": GRID_PANEL,
            "accent_color": NEON_ORANGE,
            "title_color": GRID_TEXT_DARK,
            "muted_color": NEON_CYAN,
            "subtitle": GRID_BRANDING.tagline,
        },
        "dark": {
            "background_color": GRID_VOID,
            "surface_color": GRID_PANEL,
            "accent_color": NEON_ORANGE,
            "title_color": GRID_TEXT_DARK,
            "muted_color": NEON_CYAN,
            "subtitle": GRID_BRANDING.tagline,
        },
    },
}


def _grid_admon(bg_token: str, icon_bg_expr: str | None = None) -> dict[str, str]:
    """Build color/font-only admonition overrides backed by Grid tokens."""
    icon_bg = icon_bg_expr or f"dd:{bg_token}:darken:22"
    return {
        "title_background_color": f"dd:{bg_token}",
        "title_icon_box_background_color": icon_bg,
        "title_font_color": f"dd:{bg_token}:contrast:fg:page",
        "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
        "title_font": "Orbitron",
        "content_background_color": "dd:surface",
        "content_background_color_nested": "dd:surface_alt",
        "content_font_color": "dd:text",
        "content_font": "Rajdhani",
    }


def _grid_need_variant(token: str) -> dict[str, str]:
    """Build color/font-only need overrides backed by Grid tokens."""
    return {
        "title_background_color": f"dd:{token}",
        "title_font_color": f"dd:{token}:contrast:fg:page",
        "title_color": f"dd:{token}:contrast:fg:page",
        "title_icon_color": f"dd:{token}:contrast:fg:page",
        "title_font": "Orbitron",
        "segmentation_color": f"dd:{token}",
        "metadata_background_color": "dd:surface",
        "metadata_key_color": f"dd:{token}",
        "metadata_key_font": "Orbitron",
        "metadata_font_color": "dd:text_muted",
        "metadata_font": "Rajdhani",
        "content_background_color": "dd:page",
        "content_font_color": "dd:text",
        "content_font": "Rajdhani",
    }


# Strictly colors, fonts, and branding — layout geometry lives in doxtr-pdf-layout-grid/atlas/core.
GRID_PDF_DEFAULTS: dict[str, Any] = {
    "semantic_palette": {
        **GRID_LIGHT_PALETTE.to_semantic_dict(),
        "dark": GRID_DARK_PALETTE.to_semantic_dict(),
    },
    "globals": {
        "light": {
            "main_font": GRID_FONTS.main_font,
            "main_font_options": GRID_FONTS.main_font_options,
            "sans_font": GRID_FONTS.sans_font,
            "sans_font_options": GRID_FONTS.sans_font_options,
            "mono_font": GRID_FONTS.mono_font,
            "mono_font_options": GRID_FONTS.mono_font_options,
            "main_font_size": GRID_FONTS.main_font_size,
            "footer_logo": GRID_BRANDING.logo_light,
            "wcag_level": 4.5,
        },
        "dark": {
            "footer_logo": GRID_BRANDING.logo_dark,
            "wcag_level": 4.5,
        },
    },
    "title_page": {
        "page_color": "dd:grid_void",
        "title_font": "Orbitron",
        "title_color": "dd:#EAF4FF",
        "subtitle_font": "Rajdhani",
        "subtitle_color": "dd:neon_orange",
        "author_font": "Rajdhani",
        "author_color": "dd:#EAF4FF",
        "date_font": "Geist Mono",
        "date_color": "dd:#92B0CE",
        "release_version_font": "Geist Mono",
        "release_version_color": "dd:neon_cyan",
    },
    "headings": {
        "chapter": {
            "font": "Orbitron",
            "color": "dd:primary",
            "line_color": "dd:secondary",
            "number_font": "Orbitron",
            "number_color": "dd:primary",
        },
        "section": {
            "font": "Orbitron",
            "color": "dd:secondary",
            "number_font": "Orbitron",
            "number_color": "dd:secondary",
        },
        "subsection": {
            "font": "Orbitron",
            "color": "dd:primary",
            "number_font": "Orbitron",
            "number_color": "dd:primary",
        },
        "subsubsection": {
            "font": "Rajdhani",
            "color": "dd:text_muted",
            "number_font": "Rajdhani",
            "number_color": "dd:text_muted",
        },
    },
    "parts": {
        "font": "Orbitron",
        "color": "dd:primary",
        "number_font": "Orbitron",
        "number_color": "dd:secondary",
        "number_part_font": "Orbitron",
        "number_part_color": "dd:text_muted",
        "number_number_font": "Orbitron",
        "number_number_color": "dd:secondary",
    },
    "epigraphs": {
        "font": "Rajdhani",
        "color": "dd:text_muted",
        "author_font": "Orbitron",
        "author_color": "dd:primary",
    },
    "draft": {
        "color": "dd:border",
        "font": "Orbitron",
    },
    "admonitions": {
        "generic": _grid_admon("primary", "dd:primary:darken:25"),
        "note": _grid_admon("info"),
        "tip": _grid_admon("success"),
        "hint": _grid_admon("secondary"),
        "important": _grid_admon("primary"),
        "warning": _grid_admon("warning"),
        "caution": _grid_admon("accent"),
        "danger": _grid_admon("danger"),
        "error": _grid_admon("danger", "dd:danger:darken:25"),
        "attention": _grid_admon("warning"),
        "seealso": _grid_admon("secondary"),
    },
    "tables": {
        "generic": {
            "title_background_fade_mask_color": "dd:page",
            "header_background_color": "dd:primary",
            "header_font_color": "dd:primary:contrast:fg:page",
            "header_font": "Orbitron",
            "row_color_odd": "dd:surface",
            "row_color_even": "dd:page",
            "title_background_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_font": "Orbitron",
        },
    },
    "figures": {
        "generic": {
            "caption_background_color": "dd:surface",
            "caption_font_color": "dd:secondary",
            "caption_font": "Orbitron",
        },
    },
    "code": {
        "generic": {
            "title_background_color": "dd:surface_alt",
            "title_font_color": "dd:primary",
            "title_font": "Orbitron",
            "icon_color": "dd:primary",
            "content_background_color": "dd:code_bg",
            "content_font_color": "dd:code_fg",
            "content_font": "Geist Mono",
            "border_color": "dd:border",
        },
        "bash": {
            "title_background_color": "dd:surface_alt",
            "title_font_color": "dd:success",
            "icon_color": "dd:success",
            "border_color": "dd:border",
        },
        "sh": {
            "title_background_color": "dd:surface_alt",
            "title_font_color": "dd:success",
            "icon_color": "dd:success",
            "border_color": "dd:border",
        },
        "python": {
            "title_background_color": "dd:secondary",
            "title_font_color": "dd:secondary:contrast:fg:page",
            "icon_color": "dd:secondary:contrast:fg:page",
            "border_color": "dd:secondary",
        },
    },
    "containers": {
        "default": {
            "title_font": "Orbitron",
            "title_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:primary:contrast:fg:page",
            "content_font": "Rajdhani",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
        },
        "typewriter": {
            "title_font": "Geist Mono",
            "title_color": "dd:surface_alt",
            "title_font_color": "dd:text",
            "title_icon_color": "dd:primary",
            "content_font": "Geist Mono",
            "content_font_color": "dd:text",
            "content_background_color": "dd:page",
        },
        "highlight-section": {
            "title_font": "Orbitron",
            "title_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:secondary",
            "content_font": "Rajdhani",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface_alt",
        },
        "alice": {
            "title_font": "Orbitron",
            "title_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_icon_color": "dd:primary:contrast:fg:page",
            "content_font": "Rajdhani",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
        },
        "bob": {
            "title_font": "Orbitron",
            "title_color": "dd:secondary",
            "title_font_color": "dd:secondary:contrast:fg:page",
            "title_icon_color": "dd:secondary:contrast:fg:page",
            "content_font": "Rajdhani",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface_alt",
        },
        "folder": {
            "title_font": "Orbitron",
            "title_color": "dd:primary",
            "title_font_color": "dd:secondary:contrast:fg:page",
            "title_background_color": "dd:secondary",
            "content_font": "Rajdhani",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "shadow_color": "dd:border",
        },
    },
    "needs": {
        "generic": _grid_need_variant("primary"),
        "req": _grid_need_variant("secondary"),
        "spec": _grid_need_variant("info"),
        "decision": _grid_need_variant("success"),
        "risk": _grid_need_variant("danger"),
    },
    "sidebar": {
        "border_color": "dd:secondary",
        "title_font": "Orbitron",
        "title_background_color": "dd:secondary",
        "title_font_color": "dd:secondary:contrast:fg:page",
        "title_icon_color": "dd:secondary:contrast:fg:page",
        "subtitle_font": "Orbitron",
        "subtitle_font_color": "dd:primary",
        "content_font": "Rajdhani",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "highlights": {
        "title_font": "Orbitron",
        "title_font_color": "dd:primary",
        "border_color": "dd:secondary",
        "content_font": "Rajdhani",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "todo": {
        "title_font": "Orbitron",
        "title_font_color": "dd:warning:contrast:fg:page",
        "title_background_color": "dd:warning",
        "content_font": "Rajdhani",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "topic": {
        "title_font": "Orbitron",
        "title_font_color": "dd:primary:contrast:fg:page",
        "title_icon_color": "dd:primary:contrast:fg:page",
        "title_background_color": "dd:primary",
        "border_color": "dd:border",
        "bottom_frame_color": "dd:secondary",
        "cutaway_fill_color": "dd:page",
        "content_font": "Rajdhani",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "contents": {
        "title_font": "Orbitron",
        "title_font_color": "dd:primary:contrast:fg:page",
        "title_icon_color": "dd:primary:contrast:fg:page",
        "title_background_color": "dd:primary",
        "border_color": "dd:border",
        "bottom_frame_color": "dd:secondary",
        "cutaway_fill_color": "dd:page",
        "content_font": "Rajdhani",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "toc": {
        "title_font": "Orbitron",
        "title_color": "dd:primary",
        "chapter_font": "Orbitron",
        "chapter_color": "dd:primary",
        "section_font": "Rajdhani",
        "section_color": "dd:secondary",
        "subsection_font": "Rajdhani",
        "subsection_color": "dd:text_muted",
        "dot_leader_color": "dd:border",
        "page_number_font": "Geist Mono",
        "page_number_color": "dd:primary",
    },
    "bibliography": {
        "title_font": "Orbitron",
        "title_color": "dd:primary",
        "entry_font": "Rajdhani",
        "entry_color": "dd:text",
        "label_color": "dd:secondary",
        "label_font": "Geist Mono",
    },
    "index": {
        "title_font": "Orbitron",
        "title_color": "dd:primary",
        "entry_font": "Rajdhani",
        "subentry_font": "Rajdhani",
        "letter_group_font": "Orbitron",
        "letter_group_color": "dd:primary",
    },
    "glossary": {
        "term_font": "Orbitron",
        "term_color": "dd:primary",
        "definition_font": "Rajdhani",
        "definition_color": "dd:text",
    },
    "links": {
        "inner_color": "dd:link",
        "outer_color": "dd:primary",
    },
}

GRID_SWIFT_OPTIONS: dict[str, Any] = {
    "accent_color": NEON_ORANGE,
    "secondary_accent": NEON_CYAN,
    "background_light": LAB_PAGE,
    "background_dark": GRID_VOID,
    "surface_light": LAB_PANEL,
    "surface_dark": GRID_PANEL,
    "text_light": LAB_TEXT,
    "text_dark": GRID_TEXT_DARK,
    "font_body": GRID_FONTS.main_font,
    "font_heading": GRID_FONTS.sans_font,
    "font_mono": GRID_FONTS.mono_font,
}

GRID_AI_GUIDANCE = (
    "Doxtr Grid draws from The GridCN design system: Dark mode anchors on deep "
    f"space-navy ({GRID_VOID}) / HUD panel ({GRID_PANEL}) with bright neon orange "
    f"({NEON_ORANGE}) as primary and cool neon cyan-blue ({NEON_CYAN}) for secondary "
    f"headers, links, and telemetry highlights. Light mode adapts the same blueprint "
    f"grammar onto crisp architectural off-white ({LAB_PAGE}) / cool panel ({LAB_PANEL}) "
    f"with high-contrast signal orange ({SIGNAL_ORANGE}) and electric cyan-blue "
    f"({ELECTRIC_CYAN}). Both modes use Orbitron headings, Rajdhani body typography, "
    "and Geist Mono code typography verified to WCAG AA (>= 4.5:1)."
)

GRID_THEME_SPEC = ThemeSpec(
    name="grid",
    default_layout="grid",
    light=GRID_LIGHT_PALETTE,
    dark=GRID_DARK_PALETTE,
    fonts=GRID_FONTS,
    branding=GRID_BRANDING,
    dark_strategy="auto",
    wcag_level=4.5,
    ai_guidance=GRID_AI_GUIDANCE,
    html_options=GRID_HTML_OPTIONS,
    pdf_defaults=GRID_PDF_DEFAULTS,
    epub_options=GRID_EPUB_OPTIONS,
    swift_options=GRID_SWIFT_OPTIONS,
    pygments_style="friendly",
    pygments_dark_style="monokai",
)

register_brand_theme(GRID_THEME_SPEC)


def setup(app: Any) -> dict[str, Any]:
    """Sphinx extension entry point orchestrating Grid across Grid/Atlas/Core layouts."""
    register_brand_theme(GRID_THEME_SPEC)
    resolved = setup_brand_theme(app, "grid")
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
        "resolved_layouts": resolved,
    }


__all__ = [
    "__version__",
    "PACKAGE_DIR",
    "ASSETS_DIR",
    "FONTS_DIR",
    "GRID_VOID",
    "GRID_PANEL",
    "GRID_PANEL_ALT",
    "GRID_BORDER_DARK",
    "GRID_TEXT_DARK",
    "GRID_MUTED_DARK",
    "GRID_CODE_BG_DARK",
    "GRID_CODE_FG_DARK",
    "NEON_ORANGE",
    "NEON_ORANGE_GLOW",
    "NEON_CYAN",
    "NEON_CYAN_INFO",
    "NEON_EMERALD",
    "NEON_GOLD",
    "NEON_RED",
    "NEON_BLUE",
    "NEON_PINK",
    "LAB_PAGE",
    "LAB_PANEL",
    "LAB_PANEL_ALT",
    "LAB_BORDER",
    "LAB_TEXT",
    "LAB_MUTED",
    "SIGNAL_ORANGE",
    "SIGNAL_ORANGE_ACCENT",
    "ELECTRIC_CYAN",
    "ELECTRIC_INFO",
    "CIRCUIT_EMERALD",
    "TACTICAL_AMBER",
    "ARES_RED",
    "GRID_DARK_SWATCHES",
    "GRID_LIGHT_SWATCHES",
    "GRID_LIGHT_PALETTE",
    "GRID_DARK_PALETTE",
    "GRID_FONTS",
    "GRID_BRANDING",
    "GRID_HTML_OPTIONS",
    "GRID_EPUB_OPTIONS",
    "GRID_PDF_DEFAULTS",
    "GRID_SWIFT_OPTIONS",
    "GRID_AI_GUIDANCE",
    "GRID_THEME_SPEC",
    "setup",
]
