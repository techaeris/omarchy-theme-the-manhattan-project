#!/usr/bin/env python3
"""Render all PII-free showcase artwork & screenshots for "The Manhattan Project":
  - assets/hero.png (1920x1080 circular-emblem hero banner matching recent themes)
  - preview.png (1920x1200 PII-free Omarchy desktop + Ghostty Fastfetch + Palette Matrix)
  - assets/launcher-menu-preview.webp (Application Launcher & Desktop Context Menu)
  - assets/lockscreen-hydrogen-hud.webp (HydrogenHud.qml preview — PII-free)
  - assets/lockscreen-doomsday-clock.webp (DoomsdayClock.qml preview — PII-free)
  - assets/fastfetch-preview.webp (Ghostty Fastfetch terminal preview — user@omarchy)
  - assets/screensaver-preview.webp (Custom ASCII Screensaver preview)

Usage:
  uv run --with pillow python3 scripts/render-previews.py
"""

from __future__ import annotations

import io
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parent.parent
ASSETS = REPO / "assets"
BGS = REPO / "backgrounds"

# Exact Theme Palette (10 Swatches)
OLED_BLACK = (0, 0, 0)
BG = (5, 5, 7)                # #050507 CarbonOLED Black
PANEL = (13, 14, 18)          # #0D0E12 Panel Shadow
RAISED = (22, 26, 36)         # #161A24 Raised Slate
SEL_BLUE = (16, 40, 56)       # #102838 Selection
BLUE = (0, 191, 255)          # #00BFFF Dr. Manhattan Blue
BRIGHT_BLUE = (41, 211, 255)  # #29D3FF Bright Manhattan Blue
YELLOW = (255, 230, 0)        # #FFE600 Watchmen Yellow
GOLD = (245, 208, 0)          # #F5D000 Watchmen Gold
RED = (200, 16, 46)           # #C8102E Comedian Blood Red
BRIGHT_RED = (224, 26, 34)    # #E01A22 Alert Crimson
INK = (230, 235, 240)         # #E6EBF0 Crisp Off-White
BRIGHT = (244, 248, 252)      # #F4F8FC Pure Ink White
SLATE = (124, 133, 148)       # #7C8594 Muted Slate
GREEN = (52, 211, 153)        # #34D399 Atomic Green
VIOLET = (168, 85, 247)       # #A855F7 Noir Violet


def font_path(pattern: str) -> str:
    return subprocess.check_output(["fc-match", "-f", "%{file}", pattern], text=True).strip()


def render_svg(svg_text: str, w: int, h: int) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(w), "-h", str(h), "--format=png"],
        input=svg_text.encode("utf-8"),
        capture_output=True,
        check=True,
    )
    return Image.open(io.BytesIO(proc.stdout)).convert("RGBA")


def load_fonts() -> tuple[str, str, str]:
    sans_b = font_path("Space Grotesk:style=Bold")
    if not sans_b or not Path(sans_b).is_file():
        sans_b = font_path("Commissioner:style=Bold")
    mono_b = font_path("JetBrainsMono Nerd Font:style=Bold")
    mono_r = font_path("JetBrainsMono Nerd Font:style=Regular")
    return sans_b, mono_b, mono_r


def draw_gradient_bar(img: Image.Image, x0: int, y0: int, x1: int, y1: int, c_start: tuple[int, int, int], c_mid: tuple[int, int, int], c_end: tuple[int, int, int]) -> None:
    draw = ImageDraw.Draw(img)
    w = max(1, x1 - x0)
    for dx in range(w):
        t = dx / max(1, w - 1)
        if t < 0.55:
            u = t / 0.55
            col = tuple(int(c_start[k] * (1 - u) + c_mid[k] * u) for k in range(3))
        else:
            u = (t - 0.55) / 0.45
            col = tuple(int(c_mid[k] * (1 - u) + c_end[k] * u) for k in range(3))
        draw.line([(x0 + dx, y0), (x0 + dx, y1)], fill=(*col, 255))


def render_hero_png() -> None:
    """Render 1920x1080 circular-emblem assets/hero.png matching CHESTER_PUNK 2077
    and Is There Anybody Out There? exact dimensions, aspect ratio, and layout."""
    W, H = 1920, 1080
    base = Image.new("RGBA", (W, H), (*BG, 255))

    # Build crisp 1920x1080 SVG backdrop (drafting grid, clockwork gears, corner stripes,
    # circular segmented Watchmen ring, left/right side cards, bottom banner, 10 swatches)
    grid = []
    for x in range(80, W, 80):
        op = "0.06" if x % 320 == 0 else "0.025"
        col = "#00BFFF" if x % 320 == 0 else "#7C8594"
        grid.append(f'<line x1="{x}" y1="26" x2="{x}" y2="{H - 26}" stroke="{col}" stroke-width="1" stroke-opacity="{op}"/>')
    for y in range(80, H, 80):
        op = "0.06" if y % 320 == 0 else "0.025"
        col = "#FFE600" if y % 320 == 0 else "#7C8594"
        grid.append(f'<line x1="26" y1="{y}" x2="{W - 26}" y2="{y}" stroke="{col}" stroke-width="1" stroke-opacity="{op}"/>')

    # Faint Watchmen clockwork gear ticks around center emblem
    cx, cy = 960, 358
    R_emb = 216
    gear_ticks = []
    for i in range(60):
        a = math.radians(i * 6.0 - 90.0)
        is_hr = (i % 5 == 0)
        r0 = (R_emb + 22) if is_hr else (R_emb + 28)
        r1 = R_emb + 37
        x0, y0 = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        stroke = "#C8102E" if i >= 55 else ("#FFE600" if is_hr else "#7C8594")
        op = "0.52" if i >= 55 else ("0.24" if is_hr else "0.14")
        gear_ticks.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{2.2 if is_hr else 1.1}" stroke-opacity="{op}"/>')

    # Segmented outer ring arcs around centerpiece circle (#00BFFF / #FFE600 / #C8102E)
    def arc_d(rad: float, deg0: float, deg1: float) -> str:
        a0, a1 = math.radians(deg0), math.radians(deg1)
        x0, y0 = cx + rad * math.cos(a0), cy + rad * math.sin(a0)
        x1, y1 = cx + rad * math.cos(a1), cy + rad * math.sin(a1)
        large = 1 if (deg1 - deg0) > 180 else 0
        return f"M {x0:.2f},{y0:.2f} A {rad:.2f},{rad:.2f} 0 {large},1 {x1:.2f},{y1:.2f}"

    ring_r = R_emb + 12
    ring_arcs = "\n".join([
        f'<path d="{arc_d(ring_r, -82, 28)}" fill="none" stroke="#00BFFF" stroke-width="5.5" stroke-linecap="round"/>',
        f'<path d="{arc_d(ring_r, 38, 128)}" fill="none" stroke="#29D3FF" stroke-width="5.0" stroke-linecap="round"/>',
        f'<path d="{arc_d(ring_r, 138, 224)}" fill="none" stroke="#FFE600" stroke-width="5.5" stroke-linecap="round"/>',
        f'<path d="{arc_d(ring_r, 234, 268)}" fill="none" stroke="#C8102E" stroke-width="5.5" stroke-linecap="round"/>',
    ])

    # 10 Exact Theme Palette Swatch Pills in Bottom Banner
    swatch_hexes = [
        "#050507", "#0D0E12", "#00BFFF", "#29D3FF", "#FFE600",
        "#F5D000", "#C8102E", "#E01A22", "#E6EBF0", "#7C8594",
    ]
    pill_w, pill_h, pill_gap = 46, 14, 14
    total_sw_w = len(swatch_hexes) * pill_w + (len(swatch_hexes) - 1) * pill_gap
    sx0 = (W - total_sw_w) / 2.0
    swatches_svg = []
    for idx, hx in enumerate(swatch_hexes):
        px = sx0 + idx * (pill_w + pill_gap)
        border = "#7C8594" if hx in ("#050507", "#0D0E12") else hx
        swatches_svg.append(
            f'<rect x="{px:.1f}" y="876" width="{pill_w}" height="{pill_h}" rx="7" fill="{hx}" stroke="{border}" stroke-width="1.2"/>'
        )

    svg_backdrop = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <linearGradient id="watchGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00BFFF"/>
      <stop offset="48%" stop-color="#FFE600"/>
      <stop offset="86%" stop-color="#F5D000"/>
      <stop offset="100%" stop-color="#C8102E"/>
    </linearGradient>
    <linearGradient id="leftBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00BFFF"/>
      <stop offset="100%" stop-color="#FFE600"/>
    </linearGradient>
    <linearGradient id="rightBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFE600"/>
      <stop offset="100%" stop-color="#00BFFF"/>
    </linearGradient>
  </defs>

  <!-- CarbonOLED Drafting Grid -->
  <g>{"".join(grid)}</g>

  <!-- Subtle Background Doomsday Gear Rings -->
  <circle cx="{cx}" cy="{cy}" r="{R_emb + 54}" fill="none" stroke="#00BFFF" stroke-width="1" stroke-opacity="0.14" stroke-dasharray="10 8"/>
  <circle cx="{cx}" cy="{cy}" r="{R_emb + 22}" fill="none" stroke="#7C8594" stroke-width="1" stroke-opacity="0.22"/>
  <g>{"".join(gear_ticks)}</g>

  <!-- Outer Frame & Corner Accents (matching recent hero banners) -->
  <rect x="24" y="24" width="{W - 48}" height="{H - 48}" fill="none" stroke="#1B202C" stroke-width="1.5"/>
  <!-- Top-left diagonal Watchmen stripes -->
  <g stroke-width="6" stroke-linecap="butt">
    <line x1="24" y1="88" x2="88" y2="24" stroke="#00BFFF"/>
    <line x1="24" y1="112" x2="112" y2="24" stroke="#FFE600"/>
    <line x1="24" y1="136" x2="136" y2="24" stroke="#C8102E"/>
  </g>
  <!-- Bottom-right diagonal Watchmen stripes -->
  <g stroke-width="7" stroke-linecap="butt">
    <line x1="{W - 165}" y1="{H - 24}" x2="{W - 24}" y2="{H - 165}" stroke="#00BFFF"/>
    <line x1="{W - 135}" y1="{H - 24}" x2="{W - 24}" y2="{H - 135}" stroke="#FFE600"/>
    <line x1="{W - 105}" y1="{H - 24}" x2="{W - 24}" y2="{H - 105}" stroke="#C8102E"/>
  </g>
  <!-- Top-right & Bottom-left corner ticks -->
  <path d="M {W - 72},24 L {W - 24},24 L {W - 24},72 M 24,{H - 72} L 24,{H - 24} L 72,{H - 24}" fill="none" stroke="#FFE600" stroke-width="3"/>

  <!-- Top Center Accent Rule -->
  <rect x="780" y="46" width="360" height="3" rx="1.5" fill="url(#watchGrad)"/>

  <!-- Horizontal Dashed Connectors + Diamond Nodes -->
  <line x1="506" y1="{cy}" x2="718" y2="{cy}" stroke="#7C8594" stroke-width="1.2" stroke-dasharray="4 6" stroke-opacity="0.55"/>
  <polygon points="612,{cy - 8} 620,{cy} 612,{cy + 8} 604,{cy}" fill="#00BFFF"/>
  <line x1="1202" y1="{cy}" x2="1414" y2="{cy}" stroke="#7C8594" stroke-width="1.2" stroke-dasharray="4 6" stroke-opacity="0.55"/>
  <polygon points="1308,{cy - 8} 1316,{cy} 1308,{cy + 8} 1300,{cy}" fill="#FFE600"/>

  <!-- LEFT SIDE CARD: THE MANHATTAN PROJECT / 25 COMIC PANELS -->
  <g>
    <rect x="176" y="138" width="330" height="444" rx="8" fill="#0D0E12" stroke="#1E2430" stroke-width="1.5"/>
    <rect x="206" y="138" width="270" height="3.5" rx="1.5" fill="url(#leftBar)"/>
    <text x="341" y="182" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="13.5" font-weight="700" letter-spacing="2.8" fill="#E6EBF0">CARBON OLED // H¹</text>
    <line x1="230" y1="202" x2="452" y2="202" stroke="#00BFFF" stroke-width="1" stroke-opacity="0.35"/>

    <!-- Minimal Hydrogen Atom Vector Icon -->
    <circle cx="341" cy="322" r="84" fill="#050507" stroke="#1E2430" stroke-width="1.4"/>
    <circle cx="341" cy="322" r="74" fill="none" stroke="#00BFFF" stroke-width="1.2" stroke-opacity="0.28" stroke-dasharray="5 5"/>
    <circle cx="341" cy="322" r="52" fill="none" stroke="#00BFFF" stroke-width="3.2"/>
    <line x1="275" y1="322" x2="407" y2="322" stroke="#7C8594" stroke-width="1.0" stroke-opacity="0.40"/>
    <line x1="341" y1="256" x2="341" y2="388" stroke="#7C8594" stroke-width="1.0" stroke-opacity="0.40"/>
    <circle cx="341" cy="322" r="10.5" fill="#00BFFF"/>
    <circle cx="341" cy="270" r="7.5" fill="#FFE600" stroke="#050507" stroke-width="2.2"/>

    <text x="341" y="476" text-anchor="middle" font-family="Space Grotesk, Commissioner, DejaVu Sans, sans-serif" font-size="16.5" font-weight="800" letter-spacing="1.6" fill="#F4F8FC">THE MANHATTAN PROJECT</text>
    <text x="341" y="516" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="14" font-weight="700" letter-spacing="2.8" fill="#FFE600">25 COMIC PANELS</text>
    <text x="341" y="544" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="13" letter-spacing="2.5" fill="#7C8594">2880 × 1800 WEBP</text>
  </g>

  <!-- RIGHT SIDE CARD: WATCHMEN SUITE / MANHATTANPROJECT CURSORS -->
  <g>
    <rect x="1414" y="138" width="330" height="444" rx="8" fill="#0D0E12" stroke="#1E2430" stroke-width="1.5"/>
    <rect x="1444" y="138" width="270" height="3.5" rx="1.5" fill="url(#rightBar)"/>
    <text x="1579" y="182" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="13.5" font-weight="700" letter-spacing="2.8" fill="#E6EBF0">WATCHMEN // 11:55</text>
    <line x1="1468" y1="202" x2="1690" y2="202" stroke="#FFE600" stroke-width="1" stroke-opacity="0.35"/>

    <!-- Minimal Doomsday Clock 11:55 Vector Icon -->
    <circle cx="1579" cy="322" r="84" fill="#050507" stroke="#1E2430" stroke-width="1.4"/>
    <circle cx="1579" cy="322" r="56" fill="none" stroke="#FFE600" stroke-width="3.2"/>
    <line x1="1579" y1="268" x2="1579" y2="278" stroke="#FFE600" stroke-width="2.6"/>
    <line x1="1633" y1="322" x2="1623" y2="322" stroke="#00BFFF" stroke-width="2.2"/>
    <line x1="1579" y1="376" x2="1579" y2="366" stroke="#00BFFF" stroke-width="2.2"/>
    <line x1="1525" y1="322" x2="1535" y2="322" stroke="#00BFFF" stroke-width="2.2"/>
    <!-- 11:55 hands -->
    <line x1="1579" y1="322" x2="1576" y2="286" stroke="#FFE600" stroke-width="3.8" stroke-linecap="round"/>
    <line x1="1579" y1="322" x2="1552" y2="282" stroke="#C8102E" stroke-width="3.4" stroke-linecap="round"/>
    <circle cx="1579" cy="322" r="5.5" fill="#00BFFF"/>

    <text x="1579" y="476" text-anchor="middle" font-family="Space Grotesk, Commissioner, DejaVu Sans, sans-serif" font-size="21" font-weight="800" letter-spacing="3.0" fill="#F4F8FC">WATCHMEN SUITE</text>
    <text x="1579" y="516" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="13.2" font-weight="700" letter-spacing="1.8" fill="#00BFFF">MANHATTANPROJECT CURSORS</text>
    <text x="1579" y="544" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="13" letter-spacing="2.4" fill="#7C8594">QML LOCK • FASTFETCH</text>
  </g>

  <!-- CENTERPIECE RING & CARDINAL TICKS -->
  <g>
    <circle cx="{cx}" cy="{cy}" r="{R_emb + 2}" fill="#000000" stroke="#1E2430" stroke-width="2"/>
    {ring_arcs}
    <line x1="{cx}" y1="{cy - R_emb - 34}" x2="{cx}" y2="{cy - R_emb - 18}" stroke="#FFE600" stroke-width="3"/>
    <line x1="{cx}" y1="{cy + R_emb + 18}" x2="{cx}" y2="{cy + R_emb + 34}" stroke="#00BFFF" stroke-width="3"/>
  </g>

  <!-- BOTTOM BANNER CARD -->
  <g>
    <rect x="276" y="676" width="1368" height="296" rx="10" fill="#0D0E12" stroke="#1E2430" stroke-width="1.6"/>
    <rect x="336" y="676" width="1248" height="4" rx="2" fill="url(#watchGrad)"/>

    <!-- Title with subtle Manhattan Blue offset shadow -->
    <text x="963" y="775" text-anchor="middle" font-family="Space Grotesk, Commissioner, DejaVu Sans, sans-serif" font-size="76" font-weight="800" letter-spacing="8" fill="#00BFFF" fill-opacity="0.42">THE MANHATTAN PROJECT</text>
    <text x="960" y="772" text-anchor="middle" font-family="Space Grotesk, Commissioner, DejaVu Sans, sans-serif" font-size="76" font-weight="800" letter-spacing="8" fill="#FFE600">THE MANHATTAN PROJECT</text>

    <!-- Subtitle -->
    <text x="960" y="832" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="22" font-weight="500" letter-spacing="7.5" fill="#E6EBF0">A WATCHMEN THEME  •  OMARCHY 4.6+</text>

    <!-- Exact 10-Swatch Palette Row -->
    {"".join(swatches_svg)}

    <!-- Footer Line (Techaeris-only, zero external concept credits) -->
    <text x="960" y="936" text-anchor="middle" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="14.5" font-weight="500" letter-spacing="5.5" fill="#7C8594">25 COMIC PANEL PLATES  •  BUILT BY TECHAERIS</text>
  </g>

  <!-- Bottom-right Colophon -->
  <text x="1720" y="1032" text-anchor="end" font-family="JetBrainsMono Nerd Font, DejaVu Sans Mono, monospace" font-size="16" letter-spacing="3.2" fill="#7C8594">built by TECHAERIS</text>
</svg>"""

    base.alpha_composite(render_svg(svg_backdrop, W, H))

    # Composite circular centerpiece Watchmen artwork (Blood-stained Smiley Pin from Plate 04,
    # centered cleanly on the yellow pin with blood splatter at 11:55!)
    with Image.open(BGS / "04-blood-stained-smiley.webp") as p04:
        # Locate the yellow smiley pin bounding box inside Plate 04 so it fills the circle perfectly
        rgb = p04.convert("RGB")
        # Crop tightly around the smiley pin center region (Plate 04 has pin centered near x=1490, y=905)
        crop_size = 960
        cx_p, cy_p = 1485, 895
        pin_crop = rgb.crop((cx_p - crop_size // 2, cy_p - crop_size // 2, cx_p + crop_size // 2, cy_p + crop_size // 2))
        diam = R_emb * 2 - 4
        pin_resized = pin_crop.resize((diam, diam), Image.Resampling.LANCZOS).convert("RGBA")

        # Anti-aliased circular mask (2x supersampled)
        mask_2x = Image.new("L", (diam * 2, diam * 2), 0)
        ImageDraw.Draw(mask_2x).ellipse([2, 2, diam * 2 - 3, diam * 2 - 3], fill=255)
        mask = mask_2x.resize((diam, diam), Image.Resampling.LANCZOS)

        circ = Image.new("RGBA", (diam, diam), (0, 0, 0, 0))
        circ.paste(pin_resized, (0, 0), mask)
        base.alpha_composite(circ, (cx - diam // 2, cy - diam // 2))

    # Crisp inner ring bevel over circular art edge
    ring_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring_ov)
    rd.ellipse([cx - R_emb, cy - R_emb, cx + R_emb, cy + R_emb], outline=(*BLUE, 175), width=3)
    base.alpha_composite(ring_ov)

    out_png = ASSETS / "hero.png"
    base.convert("RGB").save(out_png, format="PNG", optimize=True)
    # Remove any legacy hero.webp so repo stays clean
    old_webp = ASSETS / "hero.webp"
    if old_webp.exists():
        old_webp.unlink()
    print(f"Rendered {out_png} ({W}x{H}, {out_png.stat().st_size // 1024} KiB)")


def render_desktop_preview_png(sans_b: str, mono_b: str, mono_r: str) -> None:
    """Render 1920x1200 PII-free Omarchy desktop showcase (`preview.png`) matching
    CHESTER_PUNK 2077: clean bar, Ghostty Fastfetch (user@omarchy), and Palette Matrix."""
    W, H = 1920, 1200
    with Image.open(BGS / "01-the-watchmen-one.webp") as bg:
        img = bg.convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)

    draw = ImageDraw.Draw(img)
    f_bar_b = ImageFont.truetype(mono_b, 15)
    f_bar_r = ImageFont.truetype(mono_r, 15)
    f_art = ImageFont.truetype(mono_r, 17)
    f_key = ImageFont.truetype(mono_b, 16)
    f_val = ImageFont.truetype(mono_r, 16)
    f_sm_b = ImageFont.truetype(mono_b, 14)
    f_sm_r = ImageFont.truetype(mono_r, 14)

    # 1. Clean PII-Free Omarchy Top Bar (zero calendar events, location, or personal accounts)
    draw.rectangle([0, 0, W, 38], fill=(*BG, 246))
    draw.line([(0, 38), (W, 38)], fill=(*RAISED, 255), width=1)
    # Workspaces 1..5
    wx = 18
    for ws in range(1, 6):
        active = (ws == 1)
        fill_c = BLUE if active else PANEL
        txt_c = OLED_BLACK if active else SLATE
        draw.rounded_rectangle([wx, 7, wx + 26, 31], radius=3, fill=(*fill_c, 255), outline=(*BLUE, 180) if active else (*RAISED, 255), width=1)
        draw.text((wx + 8, 10), str(ws), font=f_bar_b, fill=(*txt_c, 255))
        wx += 34
    draw.text((wx + 12, 10), "⊙  THE MANHATTAN PROJECT", font=f_bar_b, fill=(*BLUE, 255))
    mid_txt = "11:55  //  OMARCHY 4.6+"
    draw.text((W // 2 - draw.textlength(mid_txt, font=f_bar_b) / 2, 10), mid_txt, font=f_bar_b, fill=(*YELLOW, 255))
    right_txt = "CPU 6%  •  MEM 22%  •  VOL 80%"
    draw.text((W - 22 - draw.textlength(right_txt, font=f_bar_r), 10), right_txt, font=f_bar_r, fill=(*INK, 235))

    # 2. Ghostty Terminal Window (PII-free user@omarchy Fastfetch) with 45deg Blue->Yellow border
    gx0, gy0, gx1, gy1 = 92, 152, 1340, 774
    # Drop shadow
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([gx0 + 10, gy0 + 14, gx1 + 10, gy1 + 14], radius=6, fill=(0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(sh)

    # Window fill
    draw = ImageDraw.Draw(img)
    draw.rectangle([gx0, gy0, gx1, gy1], fill=(*BG, 245))
    draw.rectangle([gx0, gy0, gx1, gy0 + 38], fill=(*PANEL, 255))
    draw.line([(gx0, gy0 + 38), (gx1, gy0 + 38)], fill=(*RAISED, 255), width=1)
    draw.text((gx0 + 20, gy0 + 11), "⊙  ghostty  //  user@omarchy:~  —  fastfetch", font=f_sm_r, fill=(*SLATE, 255))
    draw.ellipse([gx1 - 76, gy0 + 13, gx1 - 64, gy0 + 25], fill=(*YELLOW, 255))
    draw.ellipse([gx1 - 54, gy0 + 13, gx1 - 42, gy0 + 25], fill=(*BLUE, 255))
    draw.ellipse([gx1 - 32, gy0 + 13, gx1 - 20, gy0 + 25], fill=(*RED, 255))

    # 45deg Active Hyprland Border (#00BFFF -> #FFE600)
    bw = 3
    draw_gradient_bar(img, gx0, gy0, gx1, gy0 + bw, BLUE, BRIGHT_BLUE, YELLOW)
    draw_gradient_bar(img, gx0, gy1 - bw, gx1, gy1, BLUE, YELLOW, GOLD)
    draw = ImageDraw.Draw(img)
    draw.rectangle([gx0, gy0, gx0 + bw, gy1], fill=(*BLUE, 255))
    draw.rectangle([gx1 - bw, gy0, gx1, gy1], fill=(*YELLOW, 255))

    # Render Fastfetch ASCII art inside Ghostty
    col_map = {"1": BLUE, "2": YELLOW, "3": RED, "4": BRIGHT_BLUE, "5": INK, "6": SLATE}
    logo_lines = (REPO / "ascii" / "the-manhattan-project.txt").read_text(encoding="utf-8").splitlines()
    y = gy0 + 58
    for line in logo_lines:
        x = gx0 + 28
        cur = INK
        i = 0
        while i < len(line):
            if line[i] == "$" and i + 1 < len(line) and line[i + 1] in col_map:
                cur = col_map[line[i + 1]]
                i += 2
                continue
            j = i
            while j < len(line) and not (line[j] == "$" and j + 1 < len(line) and line[j + 1] in col_map):
                j += 1
            seg = line[i:j]
            draw.text((x, y), seg, font=f_art, fill=(*cur, 255))
            x += draw.textlength(seg, font=f_art)
            i = j
        y += 22

    # Fastfetch PII-free telemetry column
    rx = gx0 + 516
    draw.text((rx, gy0 + 66), "THE MANHATTAN PROJECT", font=f_key, fill=(*BLUE, 255))
    draw.text((rx + 224, gy0 + 66), "//", font=f_val, fill=(*SLATE, 255))
    draw.text((rx + 254, gy0 + 66), "A WATCHMEN THEME", font=f_key, fill=(*YELLOW, 255))
    draw.text((rx + 428, gy0 + 66), "•  11:55", font=f_key, fill=(*RED, 255))
    draw.rectangle([rx, gy0 + 94, rx + 260, gy0 + 97], fill=(*BLUE, 255))
    draw.rectangle([rx + 260, gy0 + 94, rx + 530, gy0 + 97], fill=(*YELLOW, 255))
    draw.rectangle([rx + 530, gy0 + 94, rx + 650, gy0 + 97], fill=(*RED, 255))

    ff_rows = [
        ("Host    ", "user@omarchy", BLUE),
        ("System  ", "Omarchy 4.6+ (Arch Linux x86_64)", INK),
        ("Kernel  ", "Linux 6.18-arch1-1", BRIGHT_BLUE),
        ("Uptime  ", "5 mins to midnight", YELLOW),
        ("Pkgs    ", "974 (pacman)", BLUE),
        ("WM      ", "Hyprland (Wayland • 45° Blue → Yellow)", YELLOW),
        ("Term    ", "Ghostty (CarbonOLED #050507)", BRIGHT_BLUE),
        ("Font    ", "JetBrainsMono Nerd Font (11pt)", INK),
        ("CPU     ", "x86_64 Multi-Core Processor", BLUE),
        ("GPU     ", "Wayland DRM / Vulkan Graphics", YELLOW),
        ("Panel   ", "2880×1800 @ 60 Hz (16:10 OLED)", BRIGHT_BLUE),
        ("Memory  ", "6.42 GiB / 32.00 GiB (20%)", YELLOW),
        ("Storage ", "71.8 GiB / 512.0 GiB (14%) — btrfs", RED),
    ]
    ry = gy0 + 114
    for k, v, kc in ff_rows:
        draw.text((rx, ry), f"◈ {k}", font=f_key, fill=(*kc, 255))
        draw.text((rx + 124, ry), v, font=f_val, fill=(*INK, 255))
        ry += 29

    draw.line([(rx, ry + 10), (rx + 650, ry + 10)], fill=(*RAISED, 255), width=1)
    row1 = [BG, RED, GREEN, YELLOW, BLUE, VIOLET, BRIGHT_BLUE, INK]
    row2 = [RAISED, BRIGHT_RED, (94, 234, 212), (255, 240, 77), BRIGHT_BLUE, (192, 132, 252), (107, 228, 255), BRIGHT]
    for idx in range(8):
        draw.rectangle([rx + idx * 38, ry + 24, rx + idx * 38 + 28, ry + 42], fill=(*row1[idx], 255), outline=(*RAISED, 255), width=1)
        draw.rectangle([rx + idx * 38, ry + 48, rx + idx * 38 + 28, ry + 66], fill=(*row2[idx], 255), outline=(*RAISED, 255), width=1)

    # 3. Floating Palette Matrix Window on Lower-Right (Inactive Window Style)
    px0, py0, px1, py1 = 1368, 566, 1848, 1028
    sh2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh2).rectangle([px0 + 8, py0 + 12, px1 + 8, py1 + 12], fill=(0, 0, 0, 195))
    sh2 = sh2.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(sh2)

    draw = ImageDraw.Draw(img)
    draw.rectangle([px0, py0, px1, py1], fill=(*BG, 244), outline=(*RAISED, 255), width=2)
    draw.rectangle([px0, py0, px1, py0 + 36], fill=(*PANEL, 255))
    draw.line([(px0, py0 + 36), (px1, py0 + 36)], fill=(*BLUE, 140), width=1)
    draw.text((px0 + 18, py0 + 10), "⊙  THE MANHATTAN PROJECT // PALETTE MATRIX", font=f_sm_b, fill=(*YELLOW, 255))

    matrix = [
        (BG,          "#050507", "CarbonOLED Black"),
        (PANEL,       "#0D0E12", "Panel Shadow"),
        (BLUE,        "#00BFFF", "Dr. Manhattan Blue"),
        (BRIGHT_BLUE, "#29D3FF", "Intrinsic Field Glow"),
        (YELLOW,      "#FFE600", "Watchmen Yellow"),
        (GOLD,        "#F5D000", "Watchmen Gold"),
        (RED,         "#C8102E", "Comedian Blood Red"),
        (BRIGHT_RED,  "#E01A22", "Urgent / Error"),
        (INK,         "#E6EBF0", "Crisp Ink (16.9:1)"),
        (SLATE,       "#7C8594", "Muted Slate (5.4:1)"),
    ]
    my = py0 + 52
    for col, hx, desc in matrix:
        draw.rounded_rectangle([px0 + 20, my, px0 + 48, my + 24], radius=3, fill=(*col, 255), outline=(*SLATE, 160), width=1)
        draw.text((px0 + 66, my + 4), hx, font=f_sm_b, fill=(*(BRIGHT_BLUE if col in (BG, PANEL) else col), 255))
        draw.text((px0 + 168, my + 4), desc, font=f_sm_r, fill=(*INK, 235))
        my += 39

    out_png = REPO / "preview.png"
    img.convert("RGB").save(out_png, format="PNG", optimize=True)
    print(f"Rendered {out_png} ({W}x{H}, {out_png.stat().st_size // 1024} KiB)")


def render_launcher_menu_preview(sans_b: str, mono_b: str, mono_r: str) -> None:
    """Render clean PII-free Application Launcher (Walker) & Desktop Context Menu preview."""
    W, H = 1600, 1000
    with Image.open(BGS / "02-the-eye-of-manhattan.webp") as bg:
        img = bg.convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)

    # Scrim per shell.toml
    img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 128)))
    draw = ImageDraw.Draw(img)
    f_hdr = ImageFont.truetype(mono_b, 15)
    f_inp = ImageFont.truetype(mono_r, 19)
    f_item_b = ImageFont.truetype(mono_b, 16)
    f_item_r = ImageFont.truetype(mono_r, 15)
    f_sub = ImageFont.truetype(mono_r, 13)

    # Left-Center: Application Launcher (Walker / Omarchy Launcher)
    lx0, ly0, lx1, ly1 = 156, 158, 926, 822
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([lx0 + 10, ly0 + 14, lx1 + 10, ly1 + 14], radius=8, fill=(0, 0, 0, 215))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(sh)

    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([lx0, ly0, lx1, ly1], radius=8, fill=(*BG, 248), outline=(*BLUE, 255), width=2)
    draw_gradient_bar(img, lx0 + 2, ly0, lx1 - 2, ly0 + 3, BLUE, BRIGHT_BLUE, YELLOW)
    draw = ImageDraw.Draw(img)

    # Search input box
    draw.rounded_rectangle([lx0 + 22, ly0 + 24, lx1 - 22, ly0 + 78], radius=5, fill=(*PANEL, 255), outline=(*BLUE, 210), width=1)
    draw.text((lx0 + 42, ly0 + 40), "   Search applications, commands, files...", font=f_inp, fill=(*SLATE, 255))
    draw.text((lx1 - 160, ly0 + 44), "OMARCHY 4.6+", font=f_sub, fill=(*BLUE, 230))

    apps = [
        ("", "Ghostty Terminal",      "CarbonOLED GPU Terminal Emulator",    True),
        ("", "Neovim",                "Modal Text Editor • Watchmen Palette", False),
        ("󰖟", "Chromium Browser",      "Themed Chrome Frame (#050507)",        False),
        ("󰨇", "btop++ System Monitor", "Manhattan Blue / Yellow Telemetry",    False),
        ("󰉋", "Strata File Manager",   "Omarchy Native Palette Sync",          False),
        ("󰒓", "Omarchy Theme Picker",  "Switch Themes & 25 Watchmen Plates",   False),
        ("󰌾", "Lockscreen Explorer",   "HydrogenHud & DoomsdayClock QML",      False),
        ("󰍹", "Screensaver Preview",   "Watchmen 11:55 ASCII Screensaver",     False),
    ]
    ay = ly0 + 98
    for icon, name, desc, selected in apps:
        if selected:
            draw.rounded_rectangle([lx0 + 22, ay, lx1 - 22, ay + 62], radius=5, fill=(*SEL_BLUE, 246), outline=(*BLUE, 245), width=1)
            draw.rectangle([lx0 + 22, ay + 6, lx0 + 26, ay + 56], fill=(*YELLOW, 255))
            draw.text((lx0 + 44, ay + 12), f"{icon}   {name}", font=f_item_b, fill=(*YELLOW, 255))
            draw.text((lx0 + 82, ay + 36), desc, font=f_sub, fill=(*BRIGHT_BLUE, 255))
        else:
            draw.text((lx0 + 44, ay + 12), f"{icon}   {name}", font=f_item_r, fill=(*INK, 240))
            draw.text((lx0 + 82, ay + 36), desc, font=f_sub, fill=(*SLATE, 240))
        ay += 67

    draw.line([(lx0 + 22, ly1 - 44), (lx1 - 22, ly1 - 44)], fill=(*RAISED, 255), width=1)
    draw.text((lx0 + 28, ly1 - 32), "Enter Launch    ↑↓ Navigate    Esc Close", font=f_sub, fill=(*SLATE, 255))
    draw.text((lx1 - 210, ly1 - 32), "THE MANHATTAN PROJECT", font=f_sub, fill=(*YELLOW, 235))

    # Right Side: Desktop Context / Omarchy Menu + Notification Toast
    mx0, my0, mx1, my1 = 988, 210, 1444, 622
    sh2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh2).rounded_rectangle([mx0 + 10, my0 + 14, mx1 + 10, my1 + 14], radius=8, fill=(0, 0, 0, 215))
    sh2 = sh2.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(sh2)

    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([mx0, my0, mx1, my1], radius=8, fill=(*BG, 248), outline=(*BRIGHT_BLUE, 240), width=2)
    draw.text((mx0 + 24, my0 + 20), "⊙  OMARCHY MENU", font=f_hdr, fill=(*BLUE, 255))
    draw.line([(mx0 + 20, my0 + 48), (mx1 - 20, my0 + 48)], fill=(*RAISED, 255), width=1)

    menu_items = [
        ("󰏘", "Appearance & Themes",    True),
        ("󰸉", "Next Wallpaper (25)",    False),
        ("󰌾", "Lock Screen (QML)",      False),
        ("󰔎", "Toggle Screensaver",     False),
        ("󰃠", "Display & Night Light",  False),
        ("󰐥", "System Power",           False),
    ]
    my = my0 + 64
    for icon, label, active in menu_items:
        if active:
            draw.rounded_rectangle([mx0 + 18, my, mx1 - 18, my + 48], radius=5, fill=(*SEL_BLUE, 248), outline=(*YELLOW, 235), width=1)
            draw.text((mx0 + 36, my + 14), f"{icon}   {label}", font=f_item_b, fill=(*BRIGHT, 255))
            draw.text((mx1 - 44, my + 14), "›", font=f_item_b, fill=(*YELLOW, 255))
        else:
            draw.text((mx0 + 36, my + 14), f"{icon}   {label}", font=f_item_r, fill=(*INK, 235))
        my += 54

    # Notification Toast Preview (Mako / Shell Notification)
    nx0, ny0, nx1, ny1 = 988, 666, 1444, 822
    draw.rounded_rectangle([nx0, ny0, nx1, ny1], radius=8, fill=(*PANEL, 250), outline=(*BLUE, 245), width=2)
    draw.rectangle([nx0, ny0 + 10, nx0 + 4, ny1 - 10], fill=(*YELLOW, 255))
    draw.text((nx0 + 24, ny0 + 22), "⊙  THEME ACTIVATED", font=f_hdr, fill=(*YELLOW, 255))
    draw.text((nx0 + 24, ny0 + 52), "The Manhattan Project (Watchmen)", font=f_item_b, fill=(*BRIGHT, 255))
    draw.text((nx0 + 24, ny0 + 80), "25 OLED plates • ManhattanProject cursors", font=f_sub, fill=(*SLATE, 255))
    # Countdown progress bar + sparse urgent badge
    draw.rounded_rectangle([nx0 + 24, ny0 + 114, nx1 - 24, ny0 + 120], radius=3, fill=(*RAISED, 255))
    draw.rounded_rectangle([nx0 + 24, ny0 + 114, nx0 + 290, ny0 + 120], radius=3, fill=(*YELLOW, 255))
    draw.rounded_rectangle([nx1 - 102, ny0 + 20, nx1 - 22, ny0 + 42], radius=3, fill=(*RED, 255))
    draw.text((nx1 - 88, ny0 + 24), "11:55 PM", font=f_sub, fill=(*BRIGHT, 255))

    out_p = ASSETS / "launcher-menu-preview.webp"
    img.convert("RGB").save(out_p, format="WEBP", quality=88, method=6)
    print(f"Rendered {out_p} ({W}x{H}, {out_p.stat().st_size // 1024} KiB)")


def render_lockscreen_mockups(sans_b: str, mono_b: str, mono_r: str) -> None:
    """Render PII-free mockups of HydrogenHud.qml and DoomsdayClock.qml."""
    W, H = 1280, 800
    f_clock = ImageFont.truetype(sans_b, 118)
    f_clock_sm = ImageFont.truetype(sans_b, 84)
    f_mono_b = ImageFont.truetype(mono_b, 14)
    f_mono_r = ImageFont.truetype(mono_r, 15)

    # 1. HydrogenHud.qml preview over Plate 02 (zero personal username/city PII)
    with Image.open(ASSETS / "preview-02-the-eye-of-manhattan.webp") as bg:
        im1 = bg.convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    im1.alpha_composite(Image.new("RGBA", (W, H), (5, 5, 7, 115)))
    d1 = ImageDraw.Draw(im1)

    px0, py0, px1, py1 = 310, 155, 970, 500
    d1.rounded_rectangle([px0, py0, px1, py1], radius=6, fill=(5, 5, 7, 232), outline=(*RAISED, 255), width=2)
    m, L = 12, 30
    d1.line([(px0 + m, py0 + m + L), (px0 + m, py0 + m), (px0 + m + L, py0 + m)], fill=(*BLUE, 255), width=3)
    d1.line([(px1 - m - L, py0 + m), (px1 - m, py0 + m), (px1 - m, py0 + m + L)], fill=(*BLUE, 255), width=3)
    d1.line([(px0 + m, py1 - m - L), (px0 + m, py1 - m), (px0 + m + L, py1 - m)], fill=(*BLUE, 255), width=3)
    d1.line([(px1 - m - L, py1 - m), (px1 - m, py1 - m), (px1 - m, py1 - m - L)], fill=(*BLUE, 255), width=3)

    ov1 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od1 = ImageDraw.Draw(ov1)
    cx, cy, r = W // 2, (py0 + py1) // 2, 132
    od1.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(*BLUE, 64), width=3)
    od1.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(*BLUE, 52))
    od1.ellipse([cx - 7, cy - r - 7, cx + 7, cy - r + 7], fill=(*BRIGHT_BLUE, 210))
    im1.alpha_composite(ov1)
    d1 = ImageDraw.Draw(im1)

    ey = "⊙  THE MANHATTAN PROJECT  //  INTRINSIC FIELD HUD  ⊙"
    d1.text((W // 2 - d1.textlength(ey, font=f_mono_b) / 2, py0 + 36), ey, font=f_mono_b, fill=(*BRIGHT_BLUE, 255))
    t_str = "11:55"
    d1.text((W // 2 - d1.textlength(t_str, font=f_clock) / 2, py0 + 82), t_str, font=f_clock, fill=(*BLUE, 255))
    d1.rectangle([W // 2 - 90, py0 + 226, W // 2 - 2, py0 + 229], fill=(*BLUE, 255))
    d1.rectangle([W // 2 + 4, py0 + 226, W // 2 + 68, py0 + 229], fill=(*YELLOW, 255))
    d1.rectangle([W // 2 + 74, py0 + 226, W // 2 + 92, py0 + 229], fill=(*RED, 255))
    dt = "SUNDAY  //  NOV 2, 1985"
    d1.text((W // 2 - d1.textlength(dt, font=f_mono_r) / 2, py0 + 248), dt, font=f_mono_r, fill=(*INK, 255))
    wt = "MARS SURFACE  •  INTRINSIC FIELD"
    d1.text((W // 2 - d1.textlength(wt, font=f_mono_b) / 2, py0 + 278), wt, font=f_mono_b, fill=(*YELLOW, 255))

    d1.rounded_rectangle([W // 2 - 190, 540, W // 2 + 190, 588], radius=4, fill=(13, 14, 18, 245), outline=(*BLUE, 255), width=2)
    ph = "INTRINSIC FIELD PASSCODE"
    d1.text((W // 2 - d1.textlength(ph, font=f_mono_r) / 2, 555), ph, font=f_mono_r, fill=(*SLATE, 255))
    ft = "USER  //  NOTHING EVER ENDS"
    d1.text((W // 2 - d1.textlength(ft, font=f_mono_b) / 2, 608), ft, font=f_mono_b, fill=(*SLATE, 230))
    im1.convert("RGB").save(ASSETS / "lockscreen-hydrogen-hud.webp", format="WEBP", quality=86, method=6)

    # 2. DoomsdayClock.qml preview over Plate 01 (zero personal username/city PII)
    with Image.open(ASSETS / "preview-01-the-watchmen-one.webp") as bg:
        im2 = bg.convert("RGBA").resize((W, H), Image.Resampling.LANCZOS)
    im2.alpha_composite(Image.new("RGBA", (W, H), (5, 5, 7, 72)))
    d2 = ImageDraw.Draw(im2)

    cx0, cy0, cx1, cy1 = 62, 412, 494, 742
    d2.rounded_rectangle([cx0, cy0, cx1, cy1], radius=4, fill=(5, 5, 7, 236), outline=(*RAISED, 255), width=2)
    d2.rectangle([cx0, cy0, cx0 + 5, cy0 + 185], fill=(*YELLOW, 255))
    d2.rectangle([cx0, cy0 + 185, cx0 + 5, cy0 + 288], fill=(*BLUE, 255))
    d2.rectangle([cx0, cy0 + 288, cx0 + 5, cy1], fill=(*RED, 255))

    sx, sy, sr = cx0 + 44, cy0 + 44, 18
    d2.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(*YELLOW, 255), outline=(0, 0, 0, 255), width=2)
    d2.ellipse([sx - 7, sy - 7, sx - 3, sy - 1], fill=(5, 5, 7, 255))
    d2.ellipse([sx + 3, sy - 7, sx + 7, sy - 1], fill=(5, 5, 7, 255))
    d2.arc([sx - 10, sy - 6, sx + 10, sy + 11], start=25, end=155, fill=(5, 5, 7, 255), width=2)
    d2.line([(sx - 11, sy - 11), (sx - 3, sy - 2)], fill=(*RED, 255), width=3)

    d2.text((cx0 + 76, cy0 + 27), "DOOMSDAY CLOCK  //  11:55 PM", font=f_mono_b, fill=(*YELLOW, 255))
    d2.text((cx0 + 76, cy0 + 49), "THE MANHATTAN PROJECT  •  WATCHMEN", font=f_mono_r, fill=(*BLUE, 255))
    d2.text((cx0 + 26, cy0 + 82), "11:55", font=f_clock_sm, fill=(*YELLOW, 255))
    d2.text((cx0 + 26, cy0 + 182), "SAT  •  2 NOV 1985", font=f_mono_r, fill=(*INK, 255))
    d2.text((cx0 + 26, cy0 + 206), "FIVE MINUTES TO MIDNIGHT", font=f_mono_b, fill=(*BRIGHT_BLUE, 255))
    d2.rounded_rectangle([cx0 + 26, cy0 + 242, cx1 - 24, cy0 + 284], radius=4, fill=(13, 14, 18, 245), outline=(*YELLOW, 255), width=2)
    d2.text((cx0 + 42, cy0 + 255), "WHO WATCHES // PASSCODE", font=f_mono_r, fill=(*SLATE, 255))
    d2.text((cx0 + 26, cy0 + 298), "USER  •  OMARCHY LOCKSCREEN EXPLORER", font=f_mono_b, fill=(*SLATE, 230))
    im2.convert("RGB").save(ASSETS / "lockscreen-doomsday-clock.webp", format="WEBP", quality=86, method=6)


def render_fastfetch_and_screensaver(mono_b: str, mono_r: str) -> None:
    """Render PII-free Ghostty Fastfetch (`user@omarchy`) and Screensaver previews."""
    W, H = 1360, 620
    im = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle([16, 16, W - 16, H - 16], radius=8, fill=BG, outline=BLUE, width=2)
    draw.rectangle([18, 18, W - 18, 52], fill=PANEL)
    draw.ellipse([34, 29, 46, 41], fill=RED)
    draw.ellipse([56, 29, 68, 41], fill=YELLOW)
    draw.ellipse([78, 29, 90, 41], fill=BLUE)
    f_bar = ImageFont.truetype(mono_b, 14)
    f_art = ImageFont.truetype(mono_r, 17)
    f_key = ImageFont.truetype(mono_b, 17)
    f_val = ImageFont.truetype(mono_r, 17)
    draw.text((110, 27), "ghostty  //  user@omarchy:~ — fastfetch", font=f_bar, fill=SLATE)

    col_map = {"1": BLUE, "2": YELLOW, "3": RED, "4": BRIGHT_BLUE, "5": INK, "6": SLATE}
    logo_lines = (REPO / "ascii" / "the-manhattan-project.txt").read_text(encoding="utf-8").splitlines()
    y = 74
    for line in logo_lines:
        x = 42
        cur = INK
        i = 0
        while i < len(line):
            if line[i] == "$" and i + 1 < len(line) and line[i + 1] in col_map:
                cur = col_map[line[i + 1]]
                i += 2
                continue
            j = i
            while j < len(line) and not (line[j] == "$" and j + 1 < len(line) and line[j + 1] in col_map):
                j += 1
            seg = line[i:j]
            draw.text((x, y), seg, font=f_art, fill=cur)
            x += draw.textlength(seg, font=f_art)
            i = j
        y += 22

    rx = 520
    draw.text((rx, 84), "THE MANHATTAN PROJECT", font=f_key, fill=BLUE)
    draw.text((rx + 236, 84), "//", font=f_val, fill=SLATE)
    draw.text((rx + 268, 84), "A WATCHMEN THEME", font=f_key, fill=YELLOW)
    draw.text((rx + 450, 84), "• 11:55", font=f_key, fill=RED)
    draw.rectangle([rx, 114, rx + 290, 117], fill=BLUE)
    draw.rectangle([rx + 290, 114, rx + 580, 117], fill=YELLOW)
    draw.rectangle([rx + 580, 114, rx + 680, 117], fill=RED)

    # 100% PII-free generic user@omarchy host & generic hardware strings
    rows = [
        ("Host    ", "user@omarchy", BLUE),
        ("System  ", "Omarchy 4.6+ (Arch Linux x86_64)", INK),
        ("Kernel  ", "Linux 6.18-arch1-1", BRIGHT_BLUE),
        ("Uptime  ", "5 mins to midnight", YELLOW),
        ("WM      ", "Hyprland (Wayland)", YELLOW),
        ("Term    ", "Ghostty (CarbonOLED #050507)", BRIGHT_BLUE),
        ("Theme   ", "The Manhattan Project (Dark)", BLUE),
        ("Cursors ", "ManhattanProject (24/32/48px + .hlc)", YELLOW),
        ("Panel   ", "2880×1800 @ 60 Hz OLED", BRIGHT_BLUE),
        ("Palette ", "#050507 • #00BFFF • #FFE600 • #C8102E", RED),
    ]
    ry = 136
    for k, v, kc in rows:
        draw.text((rx, ry), k, font=f_key, fill=kc)
        draw.text((rx + 110, ry), v, font=f_val, fill=INK)
        ry += 32

    draw.line([(rx, ry + 14), (rx + 680, ry + 14)], fill=SLATE, width=1)
    palette_dots = [BG, RED, GREEN, YELLOW, BLUE, VIOLET, BRIGHT_BLUE, INK]
    for idx, c in enumerate(palette_dots):
        draw.rectangle([rx + idx * 36, ry + 32, rx + idx * 36 + 24, ry + 56], fill=c, outline=RAISED, width=1)

    im.save(ASSETS / "fastfetch-preview.webp", format="WEBP", quality=88, method=6)

    SW, SH = 1280, 620
    sim = Image.new("RGB", (SW, SH), OLED_BLACK)
    sd = ImageDraw.Draw(sim)
    sd.rounded_rectangle([16, 16, SW - 16, SH - 16], radius=6, fill=BG, outline=RAISED, width=2)
    f_sc = ImageFont.truetype(mono_r, 22)
    sc_lines = (REPO / "screensaver" / "the-manhattan-project.txt").read_text(encoding="utf-8").splitlines()
    sy = 64
    for idx, line in enumerate(sc_lines):
        col = BLUE if idx in (1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14) else (YELLOW if idx in (17, 18) else SLATE)
        if "#00BFFF" in line or "#FFE600" in line:
            col = BRIGHT_BLUE
        if idx == 18:
            col = YELLOW
        tw = sd.textlength(line, font=f_sc)
        sd.text(((SW - tw) / 2, sy), line, font=f_sc, fill=col)
        if "11:55" in line or "#C8102E" in line:
            pos = line.find("11:55") if "11:55" in line else line.find("#C8102E")
            token = "11:55" if "11:55" in line else "#C8102E"
            px = (SW - tw) / 2 + sd.textlength(line[:pos], font=f_sc)
            sd.text((px, sy), token, font=f_sc, fill=RED)
        if "#FFE600" in line:
            pos = line.find("#FFE600")
            px = (SW - tw) / 2 + sd.textlength(line[:pos], font=f_sc)
            sd.text((px, sy), "#FFE600", font=f_sc, fill=YELLOW)
        sy += 26
    sim.save(ASSETS / "screensaver-preview.webp", format="WEBP", quality=88, method=6)
    print("Rendered lockscreens, fastfetch (user@omarchy), and screensaver previews.")


def main() -> int:
    sans_b, mono_b, mono_r = load_fonts()
    render_hero_png()
    render_desktop_preview_png(sans_b, mono_b, mono_r)
    render_launcher_menu_preview(sans_b, mono_b, mono_r)
    render_lockscreen_mockups(sans_b, mono_b, mono_r)
    render_fastfetch_and_screensaver(mono_b, mono_r)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
