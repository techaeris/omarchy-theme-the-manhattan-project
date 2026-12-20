#!/usr/bin/env python3
"""Generate all 25 native 2880x1800 (16:10) CarbonOLED comic-book panel WebP
wallpapers and 960x600 gallery previews for "The Manhattan Project"
(`the-manhattan-project` — A Watchmen Theme) for Omarchy 4.6+.

Pipeline:
  - Plates 01–23: Each of the 23 untouched source artworks framed individually
    inside a raised, dynamically skewed/tilted comic-book panel (-2.0° to +2.0°)
    with crisp dark-ink borders, offset physical drop shadows, and thin Watchmen
    Yellow (#FFE600), Dr. Manhattan Blue (#00BFFF), or sparse Comedian Blood Red
    (#C8102E) accent rules floating over a deep CarbonOLED Black (#050507 / #000000)
    drafting canvas with faint Doomsday Clock gears, hydrogen orbital geometry,
    and Ben-Day halftone textures.
  - Plates 24–25: Two bonus multi-panel comic-page collage spreads combining
    complementary portrait and panoramic source artworks in the same raised,
    skewed graphic-novel style (bringing the total to 25 wallpapers).
  - Aspect-Ratio Integrity: Every source image preserves 100% of its natural
    aspect ratio inside its panel—zero cropping of faces/subjects, zero distortion.

Usage:
  uv run --with pillow --with numpy python3 scripts/generate-wallpapers.py \
    --source-dir "/home/techaeris/Pictures/The Manhattan Project A Watchmen Theme"
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import math
import subprocess
import xml.sax.saxutils as sax
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

WIDTH = 2880
HEIGHT = 1800

# The Manhattan Project — CarbonOLED Watchmen Palette
OLED_BLACK = "#000000"
CANVAS_BG = "#050507"
PANEL_SHADOW = "#0D0E12"
SLATE_LINE = "#1A1E28"
MANHATTAN_BLUE = "#00BFFF"
MANHATTAN_BRIGHT = "#29D3FF"
WATCHMEN_YELLOW = "#FFE600"
WATCHMEN_GOLD = "#F5D000"
COMEDIAN_RED = "#C8102E"
COMEDIAN_BRIGHT = "#E01A22"
INK_WHITE = "#E6EBF0"
MUTED_SLATE = "#7C8594"


@dataclass(frozen=True)
class SinglePlateSpec:
    num: int
    source_file: str
    slug: str
    title: str
    subtitle: str
    dossier_tag: str
    accent: str
    secondary: str
    angle_deg: float
    skew_x: float
    layout: str  # "wide" | "strip" | "offset_left" | "offset_right" | "portrait_left" | "portrait_right"
    motif: str   # "hydrogen" | "clock" | "halftone"


SINGLE_PLATES: list[SinglePlateSpec] = [
    SinglePlateSpec(1,  "The Watchmen One.jpg",             "01-the-watchmen-one",             "THE WATCHMEN ONE",             "ENSEMBLE IN THE RAIN  •  NEW YORK 1985",            "FILE 01 // MANHATTAN",  MANHATTAN_BLUE,  WATCHMEN_YELLOW, -0.9,  0.010, "wide",           "hydrogen"),
    SinglePlateSpec(2,  "The Eye.jpg",                      "02-the-eye-of-manhattan",         "THE EYE OF MANHATTAN",         "HYDROGEN ATOM SIGIL  •  INTRINSIC FIELD",           "FILE 02 // ATOMIC",     MANHATTAN_BLUE,  MANHATTAN_BRIGHT, 1.1, -0.012, "wide",           "hydrogen"),
    SinglePlateSpec(3,  "The Watchmen Family Ties.jpg",     "03-watchmen-family-ties",         "WATCHMEN FAMILY TIES",         "SIX MASKS  •  CLASSIC COMIC MASTHEAD",              "FILE 03 // ISSUE",      WATCHMEN_YELLOW, MANHATTAN_BLUE,  -1.2,  0.011, "wide",           "clock"),
    SinglePlateSpec(4,  "Snile.jpg",                        "04-blood-stained-smiley",         "THE COMEDIAN'S BADGE",         "SMILEY PIN & BLOOD DROP  •  ELEVEN FIFTY-FIVE",     "FILE 04 // ARTIFACT",   WATCHMEN_YELLOW, COMEDIAN_RED,     1.6, -0.014, "offset_right",   "clock"),
    SinglePlateSpec(5,  "Dr Manhattan Control.jpg",         "05-dr-manhattan-control",         "DR. MANHATTAN: CONTROL",       "MATTER REASSEMBLY  •  GILA FLATS TELEMETRY",        "FILE 05 // OSTERMAN",   MANHATTAN_BLUE,  WATCHMEN_YELLOW, -1.7,  0.015, "offset_left",    "hydrogen"),
    SinglePlateSpec(6,  "Dr Manhattan Floats.jpg",          "06-dr-manhattan-floats",          "DR. MANHATTAN FLOATS",         "CRYSTAL PALACE ON MARS  •  WATCHMAKER'S SON",       "FILE 06 // MARS",       MANHATTAN_BLUE,  MANHATTAN_BRIGHT, 1.5, -0.014, "offset_right",   "hydrogen"),
    SinglePlateSpec(7,  "Dr Manhattan The Thinker.jpg",     "07-dr-manhattan-the-thinker",     "THE THINKER ON MARS",          "SOLITUDE BEYOND HUMAN TIME  •  1959–1985",          "FILE 07 // SOLITUDE",   MANHATTAN_BLUE,  WATCHMEN_YELLOW, -1.8,  0.016, "portrait_left",  "hydrogen"),
    SinglePlateSpec(8,  "Rorschach Journal Entry 003.jpg",  "08-rorschach-journal-entry-003",  "RORSCHACH JOURNAL 003",        "WHO WATCHES THE WATCHMEN?  •  ALLEY GRAFFITI",      "FILE 08 // JOURNAL",    WATCHMEN_YELLOW, COMEDIAN_RED,     1.0, -0.011, "wide",           "halftone"),
    SinglePlateSpec(9,  "Rorschach Through The Window.jpg", "09-rorschach-through-the-window", "RORSCHACH AT THE WINDOW",      "NOIR INKBLOT VIGILANTE  •  MIDNIGHT ENTRY",         "FILE 09 // KOVACS",     WATCHMEN_YELLOW, MANHATTAN_BLUE,  -1.5,  0.015, "offset_left",    "halftone"),
    SinglePlateSpec(10, "Rorschach Police Line.jpg",        "10-rorschach-police-line",        "RORSCHACH: POLICE LINE",       "UNCOMPROMISING SYMMETRY  •  DOSSIER 010",           "FILE 10 // SUSPECT",    WATCHMEN_YELLOW, MANHATTAN_BLUE,   1.9, -0.016, "portrait_right", "clock"),
    SinglePlateSpec(11, "Night Owl Nights.png",             "11-night-owl-nights",             "NIGHT OWL NIGHTS",             "MULTI-PANEL SEQUENTIAL STRIP  •  MIDNIGHT PATROL",  "FILE 11 // ARCHIE",     MANHATTAN_BLUE,  WATCHMEN_YELLOW, -1.1,  0.012, "wide",           "clock"),
    SinglePlateSpec(12, "Nite Owl.jpg",                     "12-nite-owl-legacy",              "NITE OWL LEGACY",              "HOLLIS MASON & DAN DREIBERG  •  OWLSHIP ARCHIVE",   "FILE 12 // DREIBERG",   WATCHMEN_YELLOW, MANHATTAN_BLUE,   1.4, -0.014, "offset_left",    "clock"),
    SinglePlateSpec(13, "Silk Spectre and Nite Owl.jpg",    "13-silk-spectre-and-nite-owl",    "SILK SPECTRE & NITE OWL",      "PARTNERS IN THE SHADOWS  •  KEENE ACT ERA",         "FILE 13 // ALLIANCE",   WATCHMEN_YELLOW, MANHATTAN_BLUE,  -1.6,  0.014, "offset_right",   "halftone"),
    SinglePlateSpec(14, "Silk Spectre.jpg",                 "14-silk-spectre-noir",            "SILK SPECTRE: NOIR INK",       "MONOCHROME GRAPHIC STUDY  •  LAURIE JUSPECZYK",     "FILE 14 // MONOCHROME", MANHATTAN_BLUE,  INK_WHITE,        1.7, -0.015, "portrait_left",  "halftone"),
    SinglePlateSpec(15, "Silk Spectre color.jpg",           "15-silk-spectre-gold",            "SILK SPECTRE IN GOLD",         "YELLOW & OBSIDIAN CONTRAST  •  CRIMSON ERA",        "FILE 15 // JUSPECZYK",  WATCHMEN_YELLOW, MANHATTAN_BLUE,  -1.8,  0.016, "portrait_right", "halftone"),
    SinglePlateSpec(16, "Ozymandias.jpg",                   "16-ozymandias-karnak",            "OZYMANDIAS: KARNAK",           "THE SMARTEST MAN ON EARTH  •  ANTARCTIC CITADEL",   "FILE 16 // VEIDT",      WATCHMEN_YELLOW, MANHATTAN_BLUE,   1.5, -0.014, "offset_left",    "clock"),
    SinglePlateSpec(17, "Ozymandias by Jim Lee.jpg",        "17-ozymandias-by-jim-lee",        "OZYMANDIAS (INK STUDY)",       "JIM LEE LINEWORK  •  GRAND ARCHITECT OF PEACE",     "FILE 17 // ARCHITECT",  MANHATTAN_BLUE,  WATCHMEN_YELLOW, -1.9,  0.016, "portrait_right", "clock"),
    SinglePlateSpec(18, "The Comedian 2.jpg",               "18-the-comedian-rain",            "THE COMEDIAN IN RAIN",         "NEON ALLEYWAY  •  EDWARD BLAKE CASEFILE",           "FILE 18 // BLAKE",      COMEDIAN_RED,    MANHATTAN_BLUE,   1.6, -0.015, "offset_left",    "halftone"),
    SinglePlateSpec(19, "Comedian.jpg",                     "19-comedian-neon",                "THE COMEDIAN: NEON",           "SMOKING BARREL & CYNICISM  •  NEW YORK STREETS",    "FILE 19 // INCIDENT",   COMEDIAN_RED,    WATCHMEN_YELLOW, -2.0,  0.017, "portrait_right", "clock"),
    SinglePlateSpec(20, "Rain 1.jpg",                       "20-rain-over-new-york",           "RAIN OVER NEW YORK",           "MIDNIGHT DOWNPOUR  •  DR. MANHATTAN ASCENDING",     "FILE 20 // DOWNPOUR",   MANHATTAN_BLUE,  WATCHMEN_YELLOW, -1.4,  0.013, "offset_left",    "hydrogen"),
    SinglePlateSpec(21, "Police Lineup.jpg",                "21-watchmen-police-lineup",       "WATCHMEN POLICE LINEUP",       "ALL SIX OPERATIVES  •  HEIGHT CHART PANORAMA",      "FILE 21 // LINEUP",     WATCHMEN_YELLOW, MANHATTAN_BLUE,   1.1, -0.011, "strip",          "clock"),
    SinglePlateSpec(22, "The Watchmen Smile.jpg",           "22-the-watchmen-smile-banner",    "THE WATCHMEN WORDMARK",        "CINEMASCOPE TITLE BANNER  •  SMILEY EMBLEM",        "FILE 22 // MASTHEAD",   WATCHMEN_YELLOW, COMEDIAN_RED,    -1.0,  0.010, "strip",          "clock"),
    SinglePlateSpec(23, "Under Cover.jpg",                  "23-under-cover-issue-one",        "ISSUE NO. 1: UNDER COVER",     "THE BLOOD DROP FALLS  •  FIVE MINUTES TO MIDNIGHT", "FILE 23 // ISSUE #1",   WATCHMEN_YELLOW, COMEDIAN_RED,     1.7, -0.015, "portrait_right", "clock"),
]


def hex_to_rgba(h: str, a: int = 255) -> tuple[int, int, int, int]:
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def build_oled_base() -> Image.Image:
    """Create a deep CarbonOLED Black (#000000 -> #050507) canvas with ultra-subtle
    OLED-safe matte grain so displays stay true black with zero banding."""
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    nx = (xx - WIDTH * 0.5) / (WIDTH * 0.5)
    ny = (yy - HEIGHT * 0.5) / (HEIGHT * 0.5)
    dist = np.sqrt((nx * 0.92) ** 2 + (ny * 1.05) ** 2)
    t = np.clip(dist / 1.15, 0.0, 1.0)
    t_s = t * t * (3.0 - 2.0 * t)

    c_mid = np.array([7.0, 7.5, 11.0], dtype=np.float32)   # ~#07070B near #050507
    c_edge = np.array([0.0, 0.0, 0.0], dtype=np.float32)   # true OLED #000000
    base = c_mid * (1.0 - t_s[:, :, None]) + c_edge * t_s[:, :, None]

    rng = np.random.default_rng(1985)
    grain = rng.normal(0.0, 0.55, (HEIGHT, WIDTH, 1)).astype(np.float32)
    rgb = np.clip(base + grain, 0, 255).astype(np.uint8)
    return Image.fromarray(rgb, mode="RGB").convert("RGBA")


def render_svg_layer(svg_text: str, w: int = WIDTH, h: int = HEIGHT) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(w), "-h", str(h), "--format=png"],
        input=svg_text.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    return Image.open(io.BytesIO(proc.stdout)).convert("RGBA")


def svg_halftone_cluster(cx: float, cy: float, color: str, cols: int = 12, rows: int = 8, step: float = 22.0, max_r: float = 5.2) -> str:
    """Generate a subtle comic-book Ben-Day halftone dot gradient cluster."""
    dots = []
    for r in range(rows):
        for c in range(cols):
            dx = (c - (cols - 1) / 2.0) * step
            dy = (r - (rows - 1) / 2.0) * step
            norm = math.hypot(dx / (cols * step * 0.55), dy / (rows * step * 0.55))
            if norm > 1.0:
                continue
            rad = max_r * (1.0 - norm * 0.82)
            op = 0.14 * (1.0 - norm * 0.75)
            dots.append(f'<circle cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" r="{rad:.2f}" fill="{color}" fill-opacity="{op:.3f}"/>')
    return "\n  ".join(dots)


def svg_doomsday_clock(cx: float, cy: float, radius: float, accent: str, opacity: float = 0.15) -> str:
    """Draw Watchmen's iconic 11:55 Doomsday Clock gear & dial drafting geometry."""
    parts = [
        f'<g opacity="{opacity:.3f}">',
        f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="none" stroke="{accent}" stroke-width="2.2"/>',
        f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius * 0.88:.1f}" fill="none" stroke="{MUTED_SLATE}" stroke-width="1.2" stroke-dasharray="10 8"/>',
        f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius * 0.62:.1f}" fill="none" stroke="{accent}" stroke-width="1.0" stroke-dasharray="4 10"/>',
    ]
    # 12 hour ticks + 60 minute ticks
    for i in range(60):
        ang = math.radians(i * 6.0 - 90.0)
        is_hr = (i % 5 == 0)
        r0 = radius * (0.91 if is_hr else 0.955)
        r1 = radius * 0.995
        x0, y0 = cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        stroke = COMEDIAN_RED if i >= 55 else (accent if is_hr else MUTED_SLATE)
        sw = 3.4 if is_hr else 1.2
        parts.append(f'  <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{sw}"/>')

    # Gear teeth on outer ring
    for i in range(24):
        ang = math.radians(i * 15.0)
        r0 = radius * 1.02
        r1 = radius * 1.07
        x0, y0 = cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        parts.append(f'  <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{MUTED_SLATE}" stroke-width="4.5"/>')

    # Hands locked at 11:55 (five minutes to midnight)
    ang_hr = math.radians(-92.5)   # almost 12
    ang_min = math.radians(-120.0) # 11 (55 min)
    hx, hy = cx + radius * 0.56 * math.cos(ang_hr), cy + radius * 0.56 * math.sin(ang_hr)
    mx, my = cx + radius * 0.80 * math.cos(ang_min), cy + radius * 0.80 * math.sin(ang_min)
    parts.append(f'  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{accent}" stroke-width="4.0" stroke-linecap="square"/>')
    parts.append(f'  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{COMEDIAN_RED}" stroke-width="3.2" stroke-linecap="square"/>')
    parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="{CANVAS_BG}" stroke="{accent}" stroke-width="2.6"/>')
    parts.append("</g>")
    return "\n".join(parts)


def svg_hydrogen_emblem(cx: float, cy: float, radius: float, accent: str, opacity: float = 0.22) -> str:
    """Draw Dr. Manhattan's iconic Hydrogen Atom (1 proton + 1 electron orbital) blueprint."""
    ex = cx
    ey = cy - radius
    return f"""<g opacity="{opacity:.3f}">
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius * 1.24:.1f}" fill="none" stroke="{MUTED_SLATE}" stroke-width="1.0" stroke-dasharray="6 10"/>
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="none" stroke="{accent}" stroke-width="3.0"/>
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius * 0.52:.1f}" fill="none" stroke="{accent}" stroke-width="1.1" stroke-dasharray="3 9"/>
  <line x1="{cx - radius * 1.38:.1f}" y1="{cy:.1f}" x2="{cx + radius * 1.38:.1f}" y2="{cy:.1f}" stroke="{MUTED_SLATE}" stroke-width="1.0" stroke-dasharray="14 8"/>
  <line x1="{cx:.1f}" y1="{cy - radius * 1.38:.1f}" x2="{cx:.1f}" y2="{cy + radius * 1.38:.1f}" stroke="{MUTED_SLATE}" stroke-width="1.0" stroke-dasharray="14 8"/>
  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius * 0.14:.1f}" fill="{accent}"/>
  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="{radius * 0.095:.1f}" fill="{accent}" stroke="{CANVAS_BG}" stroke-width="3"/>
</g>"""


def build_backdrop_svg(
    plate_num: int,
    title: str,
    subtitle: str,
    dossier_tag: str,
    accent: str,
    secondary: str,
    layout: str,
    motif: str,
    watermark: str,
    extra_svg: str = "",
) -> str:
    """Generate the full 2880x1800 CarbonOLED drafting backdrop SVG."""
    t_esc = sax.escape(title)
    s_esc = sax.escape(subtitle)
    d_esc = sax.escape(dossier_tag)
    w_esc = sax.escape(watermark)

    # Subtle technical drafting grid (low opacity so OLED stays true black)
    grid_lines = []
    for x in range(120, WIDTH, 120):
        major = (x % 480 == 0)
        op = "0.065" if major else "0.028"
        col = accent if major else MUTED_SLATE
        grid_lines.append(f'<line x1="{x}" y1="68" x2="{x}" y2="{HEIGHT - 68}" stroke="{col}" stroke-width="1" stroke-opacity="{op}"/>')
    for y in range(120, HEIGHT, 120):
        major = (y % 480 == 0)
        op = "0.065" if major else "0.028"
        col = accent if major else MUTED_SLATE
        grid_lines.append(f'<line x1="68" y1="{y}" x2="{WIDTH - 68}" y2="{y}" stroke="{col}" stroke-width="1" stroke-opacity="{op}"/>')

    # Motif geometry placement depends on layout so negative space feels intentional
    motif_parts = []
    if layout in ("offset_left", "portrait_left"):
        mx, my = 2240, 880
        motif_parts.append(svg_halftone_cluster(340, 260, accent, 11, 7, 24, 4.8))
        motif_parts.append(svg_halftone_cluster(2520, 1480, secondary, 12, 7, 24, 5.2))
    elif layout in ("offset_right", "portrait_right"):
        mx, my = 640, 880
        motif_parts.append(svg_halftone_cluster(2540, 260, accent, 11, 7, 24, 4.8))
        motif_parts.append(svg_halftone_cluster(360, 1480, secondary, 12, 7, 24, 5.2))
    else:
        mx, my = (2420, 440) if plate_num % 2 == 0 else (460, 1340)
        motif_parts.append(svg_halftone_cluster(260, 230, accent, 10, 6, 22, 4.4))
        motif_parts.append(svg_halftone_cluster(2620, 1560, secondary, 10, 6, 22, 4.4))

    if motif == "hydrogen":
        motif_parts.append(svg_hydrogen_emblem(mx, my, 270 if "portrait" in layout or "offset" in layout else 230, accent, 0.22))
        motif_parts.append(svg_doomsday_clock(WIDTH - mx, HEIGHT - my + 80, 175, secondary, 0.09))
    elif motif == "clock":
        motif_parts.append(svg_doomsday_clock(mx, my, 290 if "portrait" in layout or "offset" in layout else 240, accent, 0.17))
        motif_parts.append(svg_hydrogen_emblem(WIDTH - mx, HEIGHT - my + 60, 155, secondary, 0.11))
    else:
        motif_parts.append(svg_doomsday_clock(mx, my, 255, accent, 0.14))
        motif_parts.append(svg_halftone_cluster(mx, my + 40, accent, 16, 10, 26, 5.5))

    # Editorial dossier callout panel in negative space for offset & portrait plates
    editorial_svg = ""
    if layout in ("offset_left", "portrait_left", "offset_right", "portrait_right"):
        on_right = layout in ("offset_left", "portrait_left")
        col_x = 1860 if layout == "portrait_left" else (2040 if layout == "offset_left" else (140 if layout == "portrait_right" else 110))
        col_w = 820 if "portrait" in layout else 710
        col_y = 530 if "portrait" in layout else 590
        anchor_x = col_x if on_right else (col_x + col_w)
        leader_end = col_x - 110 if on_right else (col_x + col_w + 110)
        text_x = col_x + 34
        title_size = 30 if len(title) >= 22 else (34 if len(title) >= 18 else 40)
        sub_size = 14 if len(subtitle) >= 44 else 16
        spec_color = WATCHMEN_YELLOW if secondary == COMEDIAN_RED else secondary

        editorial_svg = f"""
  <g>
    <!-- Subtle editorial dossier box on CarbonOLED surface -->
    <rect x="{col_x}" y="{col_y}" width="{col_w}" height="430" rx="2" fill="{PANEL_SHADOW}" fill-opacity="0.76" stroke="{SLATE_LINE}" stroke-width="1.5"/>
    <rect x="{col_x}" y="{col_y}" width="6" height="430" fill="{accent}"/>
    <rect x="{col_x + 6}" y="{col_y}" width="{col_w - 6}" height="2" fill="{accent}" fill-opacity="0.55"/>

    <!-- Drafting leader line toward comic panel -->
    <line x1="{anchor_x}" y1="{col_y + 110}" x2="{leader_end}" y2="{col_y + 110}" stroke="{accent}" stroke-width="1.8" stroke-dasharray="8 6" stroke-opacity="0.78"/>
    <circle cx="{leader_end}" cy="{col_y + 110}" r="5" fill="{accent}"/>
    <circle cx="{anchor_x}" cy="{col_y + 110}" r="4" fill="{secondary}"/>

    <!-- Eyebrow & Issue index -->
    <text x="{text_x}" y="{col_y + 58}" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="18" font-weight="700" letter-spacing="3.5" fill="{accent}">{d_esc}  //  PLATE {plate_num:02d}/25</text>
    <line x1="{text_x}" y1="{col_y + 78}" x2="{col_x + col_w - 36}" y2="{col_y + 78}" stroke="{MUTED_SLATE}" stroke-width="1" stroke-opacity="0.45"/>

    <!-- Main Editorial Title -->
    <text x="{text_x}" y="{col_y + 146}" font-family="Space Grotesk, Commissioner, DejaVu Sans, sans-serif" font-size="{title_size}" font-weight="800" letter-spacing="1.8" fill="{INK_WHITE}">{t_esc}</text>
    <text x="{text_x}" y="{col_y + 188}" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="{sub_size}" font-weight="500" letter-spacing="1.8" fill="{MUTED_SLATE}">{s_esc}</text>

    <!-- Watchmen Accent Bar -->
    <rect x="{text_x}" y="{col_y + 220}" width="110" height="4" fill="{MANHATTAN_BLUE}"/>
    <rect x="{text_x + 120}" y="{col_y + 220}" width="110" height="4" fill="{WATCHMEN_YELLOW}"/>
    <rect x="{text_x + 240}" y="{col_y + 220}" width="42" height="4" fill="{COMEDIAN_RED}"/>

    <!-- Technical Telemetry Block -->
    <text x="{text_x}" y="{col_y + 278}" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="15" letter-spacing="2.2" fill="{MUTED_SLATE}">DOOMSDAY CLOCK  ::  11:55 PM  (5 MIN TO MIDNIGHT)</text>
    <text x="{text_x}" y="{col_y + 312}" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="15" letter-spacing="2.2" fill="{MUTED_SLATE}">INTRINSIC FIELD ::  GILA FLATS  •  CARBON OLED</text>
    <text x="{text_x}" y="{col_y + 346}" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="15" letter-spacing="2.2" fill="{spec_color}">PALETTE SPEC    ::  #050507  •  #00BFFF  •  #FFE600</text>
    <text x="{text_x}" y="{col_y + 392}" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="14" letter-spacing="3.0" fill="{INK_WHITE}" fill-opacity="0.72">THE MANHATTAN PROJECT  //  A WATCHMEN THEME</text>
  </g>"""

    # Top and bottom drafting rails
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <!-- Technical Drafting Grid -->
  <g>
    {"".join(grid_lines)}
  </g>

  <!-- Watchmen Geometric Motifs & Halftones -->
  {"".join(motif_parts)}

  <!-- Outer Precision Frame -->
  <rect x="44" y="40" width="{WIDTH - 88}" height="{HEIGHT - 80}" fill="none" stroke="{SLATE_LINE}" stroke-width="1.5"/>
  <!-- Corner Registration Brackets -->
  <path d="M 44,96 L 44,40 L 104,40 M {WIDTH - 104},40 L {WIDTH - 44},40 L {WIDTH - 44},96 M 44,{HEIGHT - 96} L 44,{HEIGHT - 40} L 104,{HEIGHT - 40} M {WIDTH - 104},{HEIGHT - 40} L {WIDTH - 44},{HEIGHT - 40} L {WIDTH - 44},{HEIGHT - 96}"
        fill="none" stroke="{accent}" stroke-width="3"/>

  <!-- Top Header Rail -->
  <rect x="72" y="54" width="12" height="12" fill="{accent}"/>
  <rect x="90" y="54" width="6" height="12" fill="{secondary}"/>
  <text x="112" y="66" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="16" font-weight="700" letter-spacing="3.5" fill="{INK_WHITE}">PLATE {plate_num:02d} / 25   //   {t_esc}</text>
  <text x="{WIDTH - 72}" y="66" text-anchor="end" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="15" font-weight="700" letter-spacing="3.2" fill="{accent}">THE MANHATTAN PROJECT  •  11:55</text>
  <line x1="72" y1="80" x2="{WIDTH - 72}" y2="80" stroke="{SLATE_LINE}" stroke-width="1.2"/>

  <!-- Editorial Dossier / Extra Layout Elements -->
  {editorial_svg}
  {extra_svg}

  <!-- Bottom Footer Rail -->
  <line x1="72" y1="{HEIGHT - 80}" x2="{WIDTH - 72}" y2="{HEIGHT - 80}" stroke="{SLATE_LINE}" stroke-width="1.2"/>
  <text x="72" y="{HEIGHT - 54}" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="14" letter-spacing="2.8" fill="{MUTED_SLATE}">{s_esc}</text>
  <text x="{WIDTH - 72}" y="{HEIGHT - 54}" text-anchor="end" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="14" font-weight="700" letter-spacing="3.0" fill="{MUTED_SLATE}">A WATCHMEN THEME  •  {w_esc}</text>
</svg>"""


def make_raised_comic_panel(
    src_img: Image.Image,
    max_w: int,
    max_h: int,
    angle_deg: float,
    skew_x: float,
    accent_hex: str,
    secondary_hex: str,
    badge_label: str | None = None,
) -> tuple[Image.Image, Image.Image, Image.Image]:
    """Create a razor-sharp, raised, skewed comic-book panel preserving 100% of
    src_img's natural aspect ratio.

    Returns (shadow_layer, offset_backplate, panel_layer), all identically sized
    RGBA images ready to be alpha-composited at the same target top-left point.
    """
    src_rgb = ImageOps.exif_transpose(src_img).convert("RGB")
    sw, sh = src_rgb.size
    scale = min(max_w / sw, max_h / sh)
    art_w = max(64, int(round(sw * scale)))
    art_h = max(64, int(round(sh * scale)))
    art = src_rgb.resize((art_w, art_h), Image.Resampling.LANCZOS)

    # Build supersampled panel frame (1.5x) for silky anti-aliased tilted edges
    ss = 1.5
    pad_outer = int(round(18 * ss))  # dark-ink bezel thickness
    ink_inner = int(round(5 * ss))   # jet-black inner ink gutter
    accent_w = int(round(3.5 * ss))

    aw_s = int(round(art_w * ss))
    ah_s = int(round(art_h * ss))
    art_s = art.resize((aw_s, ah_s), Image.Resampling.LANCZOS)

    fw = aw_s + 2 * (pad_outer + ink_inner)
    fh = ah_s + 2 * (pad_outer + ink_inner)

    panel_ss = Image.new("RGBA", (fw, fh), hex_to_rgba(PANEL_SHADOW, 255))
    draw = ImageDraw.Draw(panel_ss)

    # Outer crisp black comic ink border + thin vivid accent rule
    draw.rectangle([0, 0, fw - 1, fh - 1], outline=hex_to_rgba(OLED_BLACK, 255), width=int(round(6 * ss)))
    inset = int(round(6 * ss))
    draw.rectangle(
        [inset, inset, fw - 1 - inset, fh - 1 - inset],
        outline=hex_to_rgba(accent_hex, 245),
        width=max(2, accent_w),
    )
    # Corner accent ticks in secondary color
    tk = int(round(28 * ss))
    sec_c = hex_to_rgba(secondary_hex, 255)
    tw = max(3, int(round(4.5 * ss)))
    draw.line([(inset, inset + tk), (inset, inset), (inset + tk, inset)], fill=sec_c, width=tw)
    draw.line([(fw - 1 - inset - tk, fh - 1 - inset), (fw - 1 - inset, fh - 1 - inset), (fw - 1 - inset, fh - 1 - inset - tk)], fill=sec_c, width=tw)

    # Inner black comic gutter
    g0 = pad_outer
    draw.rectangle(
        [g0, g0, fw - 1 - g0, fh - 1 - g0],
        fill=hex_to_rgba(OLED_BLACK, 255),
    )

    # Paste artwork cleanly inside the gutter (zero cropping!)
    panel_ss.paste(art_s, (pad_outer + ink_inner, pad_outer + ink_inner))

    # Optional tiny comic caption pill on top-left inside bezel
    if badge_label:
        # Subtle comic caption corner tab in Watchmen style
        tab_w = int(round((len(badge_label) * 11 + 28) * ss))
        tab_h = int(round(28 * ss))
        draw.rectangle(
            [pad_outer, pad_outer, pad_outer + tab_w, pad_outer + tab_h],
            fill=hex_to_rgba(CANVAS_BG, 232),
            outline=hex_to_rgba(accent_hex, 255),
            width=max(2, int(round(2 * ss))),
        )

    # Add transparent margin before affine shear + rotation so nothing clips
    margin = int(round(max(fw, fh) * 0.14))
    padded = Image.new("RGBA", (fw + 2 * margin, fh + 2 * margin), (0, 0, 0, 0))
    padded.paste(panel_ss, (margin, margin))

    # Also build an identical-shape solid backplate silhouette for crisp physical lift
    back_ss = Image.new("RGBA", (fw, fh), hex_to_rgba("#090B10", 255))
    bdraw = ImageDraw.Draw(back_ss)
    bdraw.rectangle([0, 0, fw - 1, fh - 1], outline=hex_to_rgba(accent_hex, 195), width=max(3, int(round(4 * ss))))
    padded_back = Image.new("RGBA", (fw + 2 * margin, fh + 2 * margin), (0, 0, 0, 0))
    padded_back.paste(back_ss, (margin, margin))

    # Apply subtle perspective-like shear + rotation around center
    pw, ph = padded.size
    cx, cy = pw / 2.0, ph / 2.0
    # Affine transform: x_in = x + skew_x * (y - cy), y_in = y + (skew_x * 0.35) * (x - cx)
    sx = skew_x
    sy = skew_x * 0.30
    matrix = (1.0, sx, -sx * cy, sy, 1.0, -sy * cx)

    sheared_panel = padded.transform((pw, ph), Image.Transform.AFFINE, matrix, resample=Image.Resampling.BICUBIC)
    sheared_back = padded_back.transform((pw, ph), Image.Transform.AFFINE, matrix, resample=Image.Resampling.BICUBIC)

    rot_panel = sheared_panel.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=True)
    rot_back = sheared_back.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=True)

    # Downsample from 1.5x supersampled to final 1.0x crisp resolution
    out_w = int(round(rot_panel.width / ss))
    out_h = int(round(rot_panel.height / ss))
    final_panel = rot_panel.resize((out_w, out_h), Image.Resampling.LANCZOS)
    final_back = rot_back.resize((out_w, out_h), Image.Resampling.LANCZOS)

    # Trim excess transparent border identically for panel and backplate
    bbox = final_panel.getbbox()
    if bbox:
        pad_trim = 4
        x0 = max(0, bbox[0] - pad_trim)
        y0 = max(0, bbox[1] - pad_trim)
        x1 = min(out_w, bbox[2] + pad_trim)
        y1 = min(out_h, bbox[3] + pad_trim)
        final_panel = final_panel.crop((x0, y0, x1, y1))
        final_back = final_back.crop((x0, y0, x1, y1))

    # Soft deep drop shadow from panel alpha
    shadow_pad = 56
    sw2 = final_panel.width + 2 * shadow_pad
    sh2 = final_panel.height + 2 * shadow_pad
    shadow_mask = Image.new("L", (sw2, sh2), 0)
    shadow_mask.paste(final_panel.split()[3], (shadow_pad, shadow_pad))
    shadow_mask = shadow_mask.filter(ImageFilter.GaussianBlur(radius=28))
    shadow_mask = shadow_mask.point(lambda p: int(p * 0.90))
    shadow_layer = Image.new("RGBA", (sw2, sh2), (0, 0, 0, 0))
    shadow_layer.paste((0, 0, 0, 255), (0, 0), shadow_mask)

    return shadow_layer, final_back, final_panel


def composite_panel_centered(
    canvas: Image.Image,
    shadow_layer: Image.Image,
    back_layer: Image.Image,
    panel_layer: Image.Image,
    center_x: int,
    center_y: int,
    lift_dx: int = 22,
    lift_dy: int = 24,
) -> None:
    """Alpha-composite shadow + lifted comic backplate + crisp skewed panel onto canvas."""
    px = center_x - panel_layer.width // 2
    py = center_y - panel_layer.height // 2
    shadow_pad = (shadow_layer.width - panel_layer.width) // 2

    canvas.alpha_composite(shadow_layer, (px - shadow_pad + lift_dx + 6, py - shadow_pad + lift_dy + 10))
    canvas.alpha_composite(back_layer, (px + lift_dx, py + lift_dy))
    canvas.alpha_composite(panel_layer, (px, py))


def save_plate_and_preview(canvas: Image.Image, slug: str, out_dir: Path, assets_dir: Path) -> None:
    rgb = canvas.convert("RGB")
    master_path = out_dir / f"{slug}.webp"
    rgb.save(master_path, format="WEBP", quality=88, method=6)

    preview_path = assets_dir / f"preview-{slug}.webp"
    prev = rgb.resize((960, 600), Image.Resampling.LANCZOS)
    prev.save(preview_path, format="WEBP", quality=84, method=6)


def generate_single_plate(spec: SinglePlateSpec, src_dir: Path, out_dir: Path, assets_dir: Path, watermark: str, base_canvas: Image.Image) -> str:
    canvas = base_canvas.copy()

    extra_svg = ""
    if spec.layout == "strip":
        # Add bold comic editorial header/footer bands above & below ultra-wide strip panels
        t_esc = sax.escape(spec.title)
        s_esc = sax.escape(spec.subtitle)
        d_esc = sax.escape(spec.dossier_tag)
        extra_svg = f"""
  <g>
    <text x="{WIDTH // 2}" y="290" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="20" font-weight="700" letter-spacing="6" fill="{spec.accent}">{d_esc}  //  PANORAMIC ARCHIVE STRIP</text>
    <text x="{WIDTH // 2}" y="362" text-anchor="middle" font-family="Space Grotesk, Commissioner, DejaVu Sans, sans-serif" font-size="60" font-weight="800" letter-spacing="6" fill="{INK_WHITE}">{t_esc}</text>
    <rect x="{WIDTH // 2 - 220}" y="388" width="180" height="4" fill="{MANHATTAN_BLUE}"/>
    <rect x="{WIDTH // 2 - 25}" y="388" width="180" height="4" fill="{WATCHMEN_YELLOW}"/>
    <rect x="{WIDTH // 2 + 170}" y="388" width="50" height="4" fill="{COMEDIAN_RED}"/>
    <text x="{WIDTH // 2}" y="1520" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="18" letter-spacing="4" fill="{MUTED_SLATE}">{s_esc}</text>
    <text x="{WIDTH // 2}" y="1560" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="15" letter-spacing="5" fill="{spec.secondary}" fill-opacity="0.82">WHO WATCHES THE WATCHMEN?   //   11:55 PM</text>
  </g>"""

    backdrop_svg = build_backdrop_svg(
        plate_num=spec.num,
        title=spec.title,
        subtitle=spec.subtitle,
        dossier_tag=spec.dossier_tag,
        accent=spec.accent,
        secondary=spec.secondary,
        layout=spec.layout,
        motif=spec.motif,
        watermark=watermark,
        extra_svg=extra_svg,
    )
    canvas.alpha_composite(render_svg_layer(backdrop_svg))

    # Determine bounding box & center based on layout
    if spec.layout == "wide":
        max_w, max_h = 2260, 1340
        cx, cy = WIDTH // 2, HEIGHT // 2 + 6
    elif spec.layout == "strip":
        max_w, max_h = 2440, 880
        cx, cy = WIDTH // 2, HEIGHT // 2 + 30
    elif spec.layout == "offset_left":
        max_w, max_h = 1520, 1380
        cx, cy = WIDTH // 2 - 285, HEIGHT // 2 + 4
    elif spec.layout == "offset_right":
        max_w, max_h = 1520, 1380
        cx, cy = WIDTH // 2 + 285, HEIGHT // 2 + 4
    elif spec.layout == "portrait_left":
        max_w, max_h = 1140, 1410
        cx, cy = WIDTH // 2 - 430, HEIGHT // 2 + 4
    elif spec.layout == "portrait_right":
        max_w, max_h = 1140, 1410
        cx, cy = WIDTH // 2 + 430, HEIGHT // 2 + 4
    else:
        max_w, max_h = 2000, 1360
        cx, cy = WIDTH // 2, HEIGHT // 2

    src_path = src_dir / spec.source_file
    with Image.open(src_path) as src_im:
        shadow, back, panel = make_raised_comic_panel(
            src_img=src_im,
            max_w=max_w,
            max_h=max_h,
            angle_deg=spec.angle_deg,
            skew_x=spec.skew_x,
            accent_hex=spec.accent,
            secondary_hex=spec.secondary,
        )

    lift_dx = 22 if spec.angle_deg >= 0 else -20
    composite_panel_centered(canvas, shadow, back, panel, cx, cy, lift_dx=lift_dx, lift_dy=24)
    save_plate_and_preview(canvas, spec.slug, out_dir, assets_dir)
    return f"{spec.slug}.webp"


def generate_collage_plate_24(src_dir: Path, out_dir: Path, assets_dir: Path, watermark: str, base_canvas: Image.Image) -> str:
    """Plate 24: 3-Panel Watchmen Dossier Triptych combining three complementary
    tall vertical character portraits:
      - Left:   Rorschach Police Line.jpg      (-1.8° tilt, #FFE600)
      - Center: Dr Manhattan The Thinker.jpg   (+0.8° tilt, #00BFFF, elevated hero)
      - Right:  Ozymandias by Jim Lee.jpg      (+1.9° tilt, #FFE600)
    """
    slug = "24-watchmen-dossier-triptych"
    canvas = base_canvas.copy()

    extra_svg = f"""
  <g>
    <!-- Connecting comic-page gutter telemetry lines behind triptych -->
    <line x1="220" y1="900" x2="{WIDTH - 220}" y2="900" stroke="{MANHATTAN_BLUE}" stroke-width="1.5" stroke-dasharray="10 8" stroke-opacity="0.45"/>
    <text x="{WIDTH // 2}" y="1648" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="16" font-weight="700" letter-spacing="5" fill="{WATCHMEN_YELLOW}">RORSCHACH   //   DR. MANHATTAN   //   OZYMANDIAS</text>
  </g>"""

    backdrop_svg = build_backdrop_svg(
        plate_num=24,
        title="THE WATCHMEN DOSSIER TRIPTYCH",
        subtitle="THREE-PANEL COMIC SPREAD  •  RORSCHACH, DR. MANHATTAN & OZYMANDIAS",
        dossier_tag="BONUS COLLAGE 01",
        accent=MANHATTAN_BLUE,
        secondary=WATCHMEN_YELLOW,
        layout="wide",
        motif="hydrogen",
        watermark=watermark,
        extra_svg=extra_svg,
    )
    canvas.alpha_composite(render_svg_layer(backdrop_svg))

    panels_spec = [
        # (filename, max_w, max_h, cx, cy, angle, skew, accent, secondary, lift_dx)
        ("Rorschach Police Line.jpg",    720, 1270, 560,  915, -1.8,  0.015, WATCHMEN_YELLOW, COMEDIAN_RED,    -18),
        ("Ozymandias by Jim Lee.jpg",    720, 1270, 2320, 915,  1.9, -0.015, WATCHMEN_YELLOW, MANHATTAN_BLUE,   20),
        ("Dr Manhattan The Thinker.jpg", 880, 1340, 1440, 885,  0.8, -0.010, MANHATTAN_BLUE,  WATCHMEN_YELLOW,  22),
    ]

    for fname, mw, mh, cx, cy, ang, sk, acc, sec, ldx in panels_spec:
        with Image.open(src_dir / fname) as im:
            shadow, back, panel = make_raised_comic_panel(im, mw, mh, ang, sk, acc, sec)
        composite_panel_centered(canvas, shadow, back, panel, cx, cy, lift_dx=ldx, lift_dy=24)

    save_plate_and_preview(canvas, slug, out_dir, assets_dir)
    return f"{slug}.webp"


def generate_collage_plate_25(src_dir: Path, out_dir: Path, assets_dir: Path, watermark: str, base_canvas: Image.Image) -> str:
    """Plate 25: 4-Panel Doomsday Chronicle Comic-Page Collage combining:
      - Top Banner:   The Watchmen Smile.jpg  (-0.8° tilt, #FFE600)
      - Bottom-Left:  Comedian.jpg            (-1.6° tilt, #C8102E)
      - Bottom-Mid:   Snile.jpg               (+1.0° tilt, #FFE600)
      - Bottom-Right: Silk Spectre color.jpg  (+1.7° tilt, #00BFFF)
    """
    slug = "25-doomsday-chronicle-collage"
    canvas = base_canvas.copy()

    extra_svg = f"""
  <g>
    <line x1="200" y1="525" x2="{WIDTH - 200}" y2="525" stroke="{WATCHMEN_YELLOW}" stroke-width="1.5" stroke-dasharray="12 8" stroke-opacity="0.40"/>
    <text x="{WIDTH // 2}" y="1675" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="16" font-weight="700" letter-spacing="4.5" fill="{MANHATTAN_BLUE}">ISSUE #25  //  THE COMEDIAN  •  THE BADGE  •  SILK SPECTRE  •  FIVE MINUTES TO MIDNIGHT</text>
  </g>"""

    backdrop_svg = build_backdrop_svg(
        plate_num=25,
        title="DOOMSDAY CHRONICLE: FOUR-PANEL ISSUE",
        subtitle="MULTI-PANEL COMIC PAGE  •  WATCHMEN BANNER, COMEDIAN, SMILEY PIN & SILK SPECTRE",
        dossier_tag="BONUS COLLAGE 02",
        accent=WATCHMEN_YELLOW,
        secondary=COMEDIAN_RED,
        layout="wide",
        motif="clock",
        watermark=watermark,
        extra_svg=extra_svg,
    )
    canvas.alpha_composite(render_svg_layer(backdrop_svg))

    panels_spec = [
        # Top panoramic masthead strip
        ("The Watchmen Smile.jpg", 1860, 385, 1440, 320, -0.8,  0.009, WATCHMEN_YELLOW, COMEDIAN_RED,     18),
        # Bottom-left tall Comedian strip
        ("Comedian.jpg",           620,  1020, 520, 1085, -1.6,  0.015, COMEDIAN_RED,    WATCHMEN_YELLOW, -18),
        # Bottom-right tall Silk Spectre strip
        ("Silk Spectre color.jpg", 660,  1020, 2345, 1085, 1.7, -0.015, MANHATTAN_BLUE,  WATCHMEN_YELLOW,  20),
        # Bottom-center hero Smiley pin raised slightly above siblings
        ("Snile.jpg",              990,  940, 1435, 1095,  1.0, -0.011, WATCHMEN_YELLOW, COMEDIAN_RED,     22),
    ]

    for fname, mw, mh, cx, cy, ang, sk, acc, sec, ldx in panels_spec:
        with Image.open(src_dir / fname) as im:
            shadow, back, panel = make_raised_comic_panel(im, mw, mh, ang, sk, acc, sec)
        composite_panel_centered(canvas, shadow, back, panel, cx, cy, lift_dx=ldx, lift_dy=22)

    save_plate_and_preview(canvas, slug, out_dir, assets_dir)
    return f"{slug}.webp"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 25 comic-panel WebP wallpapers for The Manhattan Project.")
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=Path("/home/techaeris/Pictures/The Manhattan Project A Watchmen Theme"),
    )
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent.parent / "backgrounds")
    parser.add_argument("--assets-dir", type=Path, default=Path(__file__).resolve().parent.parent / "assets")
    parser.add_argument("--watermark", type=str, default="BUILT BY TECHAERIS")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()

    if not args.source_dir.is_dir():
        raise SystemExit(f"Source directory not found: {args.source_dir}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.assets_dir.mkdir(parents=True, exist_ok=True)

    # Pre-verify all 23 source files exist before rendering
    missing = [s.source_file for s in SINGLE_PLATES if not (args.source_dir / s.source_file).is_file()]
    if missing:
        raise SystemExit(f"Missing source artwork files: {missing}")

    base_canvas = build_oled_base()
    generated: list[str] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [
            pool.submit(generate_single_plate, spec, args.source_dir, args.output_dir, args.assets_dir, args.watermark, base_canvas)
            for spec in SINGLE_PLATES
        ]
        futs.append(pool.submit(generate_collage_plate_24, args.source_dir, args.output_dir, args.assets_dir, args.watermark, base_canvas))
        futs.append(pool.submit(generate_collage_plate_25, args.source_dir, args.output_dir, args.assets_dir, args.watermark, base_canvas))

        for fut in concurrent.futures.as_completed(futs):
            name = fut.result()
            generated.append(name)
            print(f"  [OK] {name}", flush=True)

    generated.sort()
    print(f"\nGenerated {len(generated)} native 2880x1800 WebP wallpapers in {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
