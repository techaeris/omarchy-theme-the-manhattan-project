<div align="center">

<img src="assets/hero.png" alt="The Manhattan Project — A Watchmen Theme for Omarchy 4.6+ Hero Banner" width="100%" />

# The Manhattan Project for Omarchy

**A Watchmen Theme — Deep CarbonOLED black (`#050507`) with vivid Dr. Manhattan Blue (`#00BFFF`), Watchmen Yellow (`#FFE600`), and sparse Comedian Blood Red (`#C8102E`) accents on Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-00bfff?style=for-the-badge&labelColor=050507)](https://omarchy.org/)
[![Mode: Dark OLED](https://img.shields.io/badge/Mode-CarbonOLED%20Dark-ffe600?style=for-the-badge&labelColor=050507)](#color-palette--wcag-contrast-matrix)
[![25 Comic Plates](https://img.shields.io/badge/Wallpapers-25%20Plates%202880%C3%971800-00bfff?style=for-the-badge&labelColor=050507)](#25-plate-28801800-comic-panel-gallery-webp)
[![Hyprland](https://img.shields.io/badge/Hyprland-Blue%20%E2%86%92%20Yellow%2045%C2%B0-ffe600?style=for-the-badge&labelColor=050507)](https://hyprland.org/)
[![Cursors](https://img.shields.io/badge/Cursors-ManhattanProject-29d3ff?style=for-the-badge&labelColor=050507)](#custom-cursor-pack--manhattanproject)
[![License: MIT](https://img.shields.io/badge/License-MIT-c8102e?style=for-the-badge&labelColor=050507)](LICENSE)
[![More Themes](https://img.shields.io/badge/Techaeris-Omarchy%20Themes-00bfff?style=for-the-badge&labelColor=050507)](https://techaeris.com/omarchy-themes-github/)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-the-manhattan-project
```

</div>

---

## Design Philosophy

**The Manhattan Project** (`the-manhattan-project` — *A Watchmen Theme*) fuses true-black **CarbonOLED** engineering with the stark graphic-novel contrast of *Watchmen*:

- **CarbonOLED Canvas (`#050507` / `#000000`):** Deep true-black surfaces keep OLED pixels off and glare-free while **Panel Shadow (`#0D0E12`)** creates crisp card/window elevation and **Crisp Off-White (`#E6EBF0`, `16.9:1` WCAG AAA)** ensures razor-sharp legibility.
- **Iconic Watchmen Tri-Color Hierarchy:** **Dr. Manhattan Blue (`#00BFFF` / `#29D3FF`)** drives primary focus, active borders, and atomic telemetry; **Watchmen Yellow (`#FFE600` / `#F5D000`)** powers secondary highlights, clock readouts, and comic callouts; **Comedian Blood Red (`#C8102E` / `#E01A22`)** is applied sparingly for urgent alerts, errors, and subtle 11:55 Doomsday accents.
- **25 Raised, Skewed Comic-Panel `2880×1800` WebP Wallpapers:** Plates `01–23` frame each Watchmen artwork at its exact natural aspect ratio inside a lifted, dynamically tilted comic-book panel (`-2.0°` to `+2.0°` with perspective skew, crisp ink gutters, offset drop shadows, and Watchmen drafting geometry). Plates `24–25` add two bonus multi-panel comic-page collage spreads to bring the suite to **25 plates**.

Built natively on Omarchy 4.6's `colors.toml` + `shell.toml` template engine—shipping **zero forbidden `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Included

- **Omarchy 4.6+ Native Palette ([`colors.toml`](colors.toml)):** Drives `45deg` Dr. Manhattan Blue → Watchmen Yellow active Hyprland borders, **Ghostty**, **Foot**, **Alacritty**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and keyboard RGB directly via Omarchy's template engine.
- **Omarchy 4.6+ Shell, Launcher, Notifications & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** CarbonOLED bar, Walker/launcher, desktop menus, Mako/notifications, OSD, polkit prompts, image picker, and lockscreen chrome.
- **System Monitors, Browser, GTK, Strata & Discord ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`gtk.css`](gtk.css), [`icons.theme`](icons.theme), [`cursor.theme`](cursor.theme), [`strata.toml`](strata.toml), [`vencord.theme.css`](vencord.theme.css)):** Cohesive OLED high-contrast theming across desktop apps.
- **25 Comic-Panel `2880×1800` WebP Wallpapers ([`backgrounds/`](backgrounds/)):** 23 individual framed plates + 2 bonus multi-panel collages generated reproducibly via [`scripts/generate-wallpapers.py`](scripts/generate-wallpapers.py) and [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Dual Cursor Pack ([`cursors/ManhattanProject/`](cursors/ManhattanProject/)):** Multi-size XCursor (`24`, `32`, `48` px, 94 entries/symlinks) + native SVG Hyprcursor (`24` `.hlc` archives) with an 8-frame rotating Hydrogen Atom / Doomsday Clock orbital spinner.
- **2 Lockscreen Explorer QML Presets ([`lock-designs/HydrogenHud.qml`](lock-designs/HydrogenHud.qml) & [`lock-designs/DoomsdayClock.qml`](lock-designs/DoomsdayClock.qml)):** Dr. Manhattan Blue atomic HUD and Watchmen Yellow 11:55 Doomsday Clock / blood-stained smiley pin telemetry rail.
- **Fastfetch & Theme Hook ([`fastfetch/config.jsonc`](fastfetch/config.jsonc), [`ascii/the-manhattan-project.txt`](ascii/the-manhattan-project.txt), [`hooks/65-fastfetch-sync`](hooks/65-fastfetch-sync)):** Hydrogen/Doomsday ASCII art with automatic `omarchy-theme-set the-manhattan-project` switching.
- **Custom ASCII Screensaver ([`screensaver/the-manhattan-project.txt`](screensaver/the-manhattan-project.txt)):** Zero-wrap `68×20` Watchmen Doomsday Clock & Hydrogen Atom block art styled for `#00BFFF`, `#FFE600`, and `#C8102E`.

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="The Manhattan Project Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6+ CarbonOLED desktop featuring Hero Plate 01 (<code>01-the-watchmen-one.webp</code>), 45° Dr. Manhattan Blue → Watchmen Yellow active Hyprland border, Ghostty Fastfetch telemetry, and verified Palette Matrix</em>
</div>

---

## Application Launcher, Context Menu & Notifications

<div align="center">
  <img src="assets/launcher-menu-preview.webp" alt="The Manhattan Project Application Launcher and Desktop Menu Preview" width="100%" />
  <br />
  <em>Omarchy 4.6+ shell launcher, context menu, and notification chrome styled from <code>shell.toml</code> over Plate 02 (<code>02-the-eye-of-manhattan.webp</code>)</em>
</div>

---

## Color Palette — WCAG Contrast Matrix

All foreground and semantic accent colors are validated against **CarbonOLED Black (`#050507`)** via `omarchy agent look theme` (`problems: none`).

| Role | Name | Hex | Contrast on `#050507` |
| :--- | :--- | :---: | :---: |
| Canvas / Background (`color0`) | CarbonOLED Black | `#050507` | — |
| Elevated Surface | Panel Shadow | `#0D0E12` | — |
| Primary Accent (`color4`) | Dr. Manhattan Blue | `#00BFFF` | `9.7:1` (AAA) |
| Bright Primary (`color6` / `color12`) | Intrinsic Field Glow | `#29D3FF` | `11.5:1` (AAA) |
| Secondary Accent (`color3`) | Watchmen Yellow | `#FFE600` | `16.5:1` (AAA) |
| Secondary Gold (`orange`) | Watchmen Gold | `#F5D000` | `13.9:1` (AAA) |
| Sparse Alert / Badge | Comedian Blood Red | `#C8102E` | `3.5:1` (AA Large / UI) |
| Urgent / Terminal Red (`color1`) | Alert Crimson | `#E01A22` | `4.1:1` (AA) |
| Foreground / Ink (`color7`) | Crisp Off-White | `#E6EBF0` | `16.9:1` (AAA) |
| Muted / Dark Foreground | Muted Slate | `#7C8594` | `5.4:1` (AA) |
| Selection Background | Intrinsic Field Blue | `#102838` | `14.1:1` (`#F4F8FC` on sel) |
| Hyprland Active Border | Manhattan → Watchmen (`45deg`) | `#00BFFF` → `#FFE600` | — |

---

## 25-Plate `2880×1800` Comic-Panel Gallery (WebP)

Every plate preserves 100% of its source artwork's natural aspect ratio inside a raised, dynamically skewed comic-book panel on a true-black CarbonOLED drafting canvas. **Plates 24 and 25 are multi-panel comic-page collages** combining complementary Watchmen portraits and strips. Click any preview to open the full `2880×1800` WebP master.

<div align="center">

#### Hero Plate `01 / 25` — *THE WATCHMEN ONE* (`2880×1800` WebP)

[![Plate 01 The Watchmen One](assets/preview-01-the-watchmen-one.webp)](backgrounds/01-the-watchmen-one.webp)

</div>

| `PLATE 02 / 25`<br/>*The Eye of Manhattan* | `PLATE 03 / 25`<br/>*Watchmen Family Ties* | `PLATE 04 / 25`<br/>*The Comedian's Badge* |
| :---: | :---: | :---: |
| [![Plate 02](assets/preview-02-the-eye-of-manhattan.webp)](backgrounds/02-the-eye-of-manhattan.webp) | [![Plate 03](assets/preview-03-watchmen-family-ties.webp)](backgrounds/03-watchmen-family-ties.webp) | [![Plate 04](assets/preview-04-blood-stained-smiley.webp)](backgrounds/04-blood-stained-smiley.webp) |

| `PLATE 05 / 25`<br/>*Dr. Manhattan: Control* | `PLATE 06 / 25`<br/>*Dr. Manhattan Floats* | `PLATE 07 / 25`<br/>*The Thinker on Mars* |
| :---: | :---: | :---: |
| [![Plate 05](assets/preview-05-dr-manhattan-control.webp)](backgrounds/05-dr-manhattan-control.webp) | [![Plate 06](assets/preview-06-dr-manhattan-floats.webp)](backgrounds/06-dr-manhattan-floats.webp) | [![Plate 07](assets/preview-07-dr-manhattan-the-thinker.webp)](backgrounds/07-dr-manhattan-the-thinker.webp) |

| `PLATE 08 / 25`<br/>*Rorschach Journal 003* | `PLATE 09 / 25`<br/>*Rorschach at the Window* | `PLATE 10 / 25`<br/>*Rorschach: Police Line* |
| :---: | :---: | :---: |
| [![Plate 08](assets/preview-08-rorschach-journal-entry-003.webp)](backgrounds/08-rorschach-journal-entry-003.webp) | [![Plate 09](assets/preview-09-rorschach-through-the-window.webp)](backgrounds/09-rorschach-through-the-window.webp) | [![Plate 10](assets/preview-10-rorschach-police-line.webp)](backgrounds/10-rorschach-police-line.webp) |

| `PLATE 11 / 25`<br/>*Night Owl Nights* | `PLATE 12 / 25`<br/>*Nite Owl Legacy* | `PLATE 13 / 25`<br/>*Silk Spectre & Nite Owl* |
| :---: | :---: | :---: |
| [![Plate 11](assets/preview-11-night-owl-nights.webp)](backgrounds/11-night-owl-nights.webp) | [![Plate 12](assets/preview-12-nite-owl-legacy.webp)](backgrounds/12-nite-owl-legacy.webp) | [![Plate 13](assets/preview-13-silk-spectre-and-nite-owl.webp)](backgrounds/13-silk-spectre-and-nite-owl.webp) |

| `PLATE 14 / 25`<br/>*Silk Spectre: Noir Ink* | `PLATE 15 / 25`<br/>*Silk Spectre in Gold* | `PLATE 16 / 25`<br/>*Ozymandias: Karnak* |
| :---: | :---: | :---: |
| [![Plate 14](assets/preview-14-silk-spectre-noir.webp)](backgrounds/14-silk-spectre-noir.webp) | [![Plate 15](assets/preview-15-silk-spectre-gold.webp)](backgrounds/15-silk-spectre-gold.webp) | [![Plate 16](assets/preview-16-ozymandias-karnak.webp)](backgrounds/16-ozymandias-karnak.webp) |

| `PLATE 17 / 25`<br/>*Ozymandias (Ink Study)* | `PLATE 18 / 25`<br/>*The Comedian in Rain* | `PLATE 19 / 25`<br/>*The Comedian: Neon* |
| :---: | :---: | :---: |
| [![Plate 17](assets/preview-17-ozymandias-by-jim-lee.webp)](backgrounds/17-ozymandias-by-jim-lee.webp) | [![Plate 18](assets/preview-18-the-comedian-rain.webp)](backgrounds/18-the-comedian-rain.webp) | [![Plate 19](assets/preview-19-comedian-neon.webp)](backgrounds/19-comedian-neon.webp) |

| `PLATE 20 / 25`<br/>*Rain Over New York* | `PLATE 21 / 25`<br/>*Watchmen Police Lineup* | `PLATE 22 / 25`<br/>*The Watchmen Wordmark* |
| :---: | :---: | :---: |
| [![Plate 20](assets/preview-20-rain-over-new-york.webp)](backgrounds/20-rain-over-new-york.webp) | [![Plate 21](assets/preview-21-watchmen-police-lineup.webp)](backgrounds/21-watchmen-police-lineup.webp) | [![Plate 22](assets/preview-22-the-watchmen-smile-banner.webp)](backgrounds/22-the-watchmen-smile-banner.webp) |

| `PLATE 23 / 25`<br/>*Issue No. 1: Under Cover* | `PLATE 24 / 25` *(Multi-Panel Triptych Collage)*<br/>*The Watchmen Dossier* | `PLATE 25 / 25` *(4-Panel Comic-Page Collage)*<br/>*Doomsday Chronicle* |
| :---: | :---: | :---: |
| [![Plate 23](assets/preview-23-under-cover-issue-one.webp)](backgrounds/23-under-cover-issue-one.webp) | [![Plate 24](assets/preview-24-watchmen-dossier-triptych.webp)](backgrounds/24-watchmen-dossier-triptych.webp) | [![Plate 25](assets/preview-25-doomsday-chronicle-collage.webp)](backgrounds/25-doomsday-chronicle-collage.webp) |

See [`CREDITS.md`](CREDITS.md) for the complete 25-plate index and collage pairing breakdown.

---

## Custom Cursor Pack — `ManhattanProject`

<div align="center">
  <img src="assets/cursor-preview.webp" alt="ManhattanProject Custom Cursor Pack Preview" width="100%" />
</div>

The bundled **`ManhattanProject`** cursor pack ships both **multi-size XCursor** (`24`, `32`, `48` px, 94 entries & symlinks) and **native SVG Hyprcursor** (`24` `.hlc` archives) in [`cursors/ManhattanProject/`](cursors/ManhattanProject/) with validated `index.theme` and `manifest.hl` metadata:

- **Pointer (`default` / `left_ptr`):** Matte CarbonOLED (`#050507` / `#0D0E12`) body with vivid Dr. Manhattan Blue (`#00BFFF`) outer contour and Watchmen Yellow (`#FFE600`) inner notch & tip highlight.
- **Wait / Progress Spinner:** 8-frame rotating Hydrogen Atom & Doomsday orbital spinner cycling `#00BFFF` → `#29D3FF` → `#FFE600` with a sparse Comedian Blood Red (`#C8102E`) 11:55 tick.

```bash
mkdir -p ~/.icons ~/.local/share/icons
cp -a cursors/ManhattanProject ~/.icons/ManhattanProject
cp -a cursors/ManhattanProject ~/.local/share/icons/ManhattanProject
hyprctl setcursor ManhattanProject 24
gsettings set org.gnome.desktop.interface cursor-theme "ManhattanProject"
```

---

## Lockscreen Explorer QML Presets

Two custom QML lockscreen presets are included in [`lock-designs/`](lock-designs/) for **Omarchy Lockscreen Explorer**:

| `HydrogenHud.qml` — Dr. Manhattan Atomic HUD | `DoomsdayClock.qml` — Watchmen Yellow 11:55 Rail |
| :---: | :---: |
| ![HydrogenHud Lockscreen Preview](assets/lockscreen-hydrogen-hud.webp) | ![DoomsdayClock Lockscreen Preview](assets/lockscreen-doomsday-clock.webp) |
| Centered CarbonOLED plaque with Canvas-drawn Dr. Manhattan Hydrogen Atom emblem, `#00BFFF` precision brackets, `#FFE600` telemetry divider, live weather, and sparse `#C8102E` breach alert state. | Asymmetric bottom-left CarbonOLED rail featuring a Canvas-drawn Watchmen Yellow blood-splattered smiley pin, bold `#FFE600` clock, `#00BFFF` telemetry spine, and unobstructed center wallpaper art. |

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/HydrogenHud.qml lock-designs/DoomsdayClock.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

---

## Fastfetch Telemetry & Theme Hook

<div align="center">
  <img src="assets/fastfetch-preview.webp" alt="The Manhattan Project Fastfetch Preview" width="90%" />
</div>

[`fastfetch/config.jsonc`](fastfetch/config.jsonc) pairs the custom Hydrogen/Doomsday block-art logo ([`ascii/the-manhattan-project.txt`](ascii/the-manhattan-project.txt) & [`fastfetch/the-manhattan-project.txt`](fastfetch/the-manhattan-project.txt)) with true-color `#00BFFF`, `#FFE600`, and `#C8102E` telemetry. Installing [`hooks/65-fastfetch-sync`](hooks/65-fastfetch-sync) switches Fastfetch automatically whenever you run `omarchy-theme-set the-manhattan-project`.

---

## Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="The Manhattan Project Custom ASCII Screensaver Preview" width="88%" />
</div>

[`screensaver/the-manhattan-project.txt`](screensaver/the-manhattan-project.txt) provides zero-wrap `68×20` Watchmen Doomsday Clock (`11:55`) & Hydrogen Atom UTF-8 block art styled for `omarchy-screensaver` / `tte` in `#00BFFF`, `#FFE600`, and `#C8102E`.

```bash
cp ~/.config/omarchy/branding/screensaver.txt ~/.config/omarchy/branding/screensaver.txt.bak.$(date +%Y%m%d-%H%M%S)
cp screensaver/the-manhattan-project.txt ~/.config/omarchy/branding/screensaver.txt
```

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-the-manhattan-project
```

### Option 2: Full Local Install (Includes Hooks, Lockscreen QML Presets, Strata Palette & Optional `ManhattanProject` Cursors)

```bash
git clone https://github.com/techaeris/omarchy-theme-the-manhattan-project.git
cd omarchy-theme-the-manhattan-project
./install.sh --install-cursor
omarchy-theme-set the-manhattan-project
```

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

---

## Credits & License

- **Theme Engineering, Comic-Panel Pipeline, `ManhattanProject` Cursors, QML Lockscreens, Fastfetch & Screensaver:** **Alex Hernandez / Techaeris**
- Released under the **MIT License** (see [`LICENSE`](LICENSE)). See [`CREDITS.md`](CREDITS.md) for the complete 25-plate index and Watchmen artwork disclaimer.

---

<div align="center">

Explore more custom Omarchy themes at **[techaeris.com/omarchy-themes-github](https://techaeris.com/omarchy-themes-github/)**

</div>
