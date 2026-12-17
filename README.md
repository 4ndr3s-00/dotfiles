<div align="center">

<img src="./assets/banner.svg" alt="Cupertino Obsidian — Minimal Edition" width="100%" />

<br />
<br />

<!-- Language Switcher -->
<a href="./README.md">
  <img src="https://img.shields.io/badge/Language-English-FF3B30?style=for-the-badge&labelColor=13151B" alt="English" />
</a>
<a href="./README.es.md">
  <img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-272930?style=for-the-badge&labelColor=0B0C0F" alt="Español" />
</a>

<br />
<br />

<img src="https://img.shields.io/badge/Branch-minimal-FF3B30?style=flat-square&labelColor=13151B" alt="Branch minimal" />
<img src="https://img.shields.io/badge/Target-4--8_GB_RAM-F5F5F7?style=flat-square&labelColor=13151B" alt="Target 4-8 GB RAM" />
<img src="https://img.shields.io/badge/Stack_RAM-~50--65_MB-30D158?style=flat-square&labelColor=13151B" alt="Stack RAM ~50-65 MB" />
<img src="https://img.shields.io/badge/Zero_GTK4_Apps-Rofi_0MB_Idle-A1A1AA?style=flat-square&labelColor=13151B" alt="Zero GTK4 Apps" />

<br />
<br />

**Cupertino Obsidian (`minimal` branch) — Built for low-spec PCs (`4–8 GB RAM`) and extreme minimalists.**<br />
Zero visual clutter, zero Python/GTK4 daemons, zero shadows, `swaybg`, and `0 MB`-idle Rofi menus.

<br />

[Editions](#editions-comparison) &nbsp;&middot;&nbsp;
[What Changed](#whats-optimized-in-minimal) &nbsp;&middot;&nbsp;
[Palette](#design-system) &nbsp;&middot;&nbsp;
[Installation](#quick-installation) &nbsp;&middot;&nbsp;
[Keybindings](#keybindings)

</div>

---

## Editions Comparison

<div align="center">
  <img src="./assets/editions-comparison.svg" alt="RAM Footprint Comparison Across Branches" width="100%" />
</div>

<br />

| Branch | Target Hardware | Desktop Stack RAM | Quick Switch |
| :--- | :--- | :--- | :--- |
| **[`main`](../../tree/main)** | Modern PCs (`>= 8 GB RAM`) | ~100–120 MB | `git clone https://github.com/4ndr3s-00/dotfiles.git` |
| **`minimal`** *(current)* | Low-spec (`4–8 GB`) & Extreme Minimalism | **~50–65 MB** | `git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git` |
| **[`ultra-low`](../../tree/ultra-low)** | Ultra-Low-End PCs (`<= 4 GB RAM`) | ~25–40 MB *(~12–18 MB bar-off)* | `git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git` |

---

## What's Optimized in `minimal`

- **Lean Compositor (`hyprland.lua`):** `misc.vfr = true` (GPU idles when static), **no shadows**, **no `dim_inactive`**, solid windows (`opacity = 1.0`, `foot` at `0.94`), **1-pass blur** strictly on UI overlays (`waybar`, `rofi`, `mako`), and a crisp crimson (`#FF3B30`) active border.
- **No Heavy Daemons:** Replaces `awww-daemon` with lightweight **`swaybg`** (~3 MB, with solid `#0B0C0F` mode). Removes `desktop-cava`, `neowall`, `swayosd`, `wlogout`, and all Python/GTK4 apps.
- **`0 MB`-Idle Rofi Menus:** On-demand `quick-menu` (`Super + N`), `wifi-menu` (`Super + Shift + W`), and `power-menu` (`Super + Escape`) styled in Cupertino Obsidian.
- **Essential 24px Waybar:** Keeps only workspaces, clock/calendar, network, volume, battery, and power — zero `tray`, `mpris`, `bluetooth`, or polling overhead.
- **Typographic Mako (`icons = 0`) & Instant Fish:** Clean text-only notifications + OSD, `foot --server` with no cursor blink (`1500` scrollback lines), and instant shell startup (no auto-`fastfetch`).

---

## Design System

<div align="center">
  <img src="./assets/palette.svg" alt="Cupertino Obsidian Color Palette" width="100%" />
</div>

---

## Quick Installation

> [!IMPORTANT]
> Existing configs are automatically backed up to `~/.config/backups_cupertino_minimal_<timestamp>`.

```bash
git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# Deploy configs & scripts
./install.sh

# Deploy configs + install lightweight Arch packages
./install.sh --packages

# Full optional stack (low-RAM Firefox, VS Code, Vesktop, Neovim & ZRAM tuning)
./install.sh --packages --all --system-ram
```

> [!TIP]
> Fish shell users can run `./install.fish` with the exact same flags.

---

## Keybindings

<table>
  <tr>
    <th align="left">Shortcut</th>
    <th align="left">Action</th>
    <th align="left">Shortcut</th>
    <th align="left">Action</th>
  </tr>
  <tr>
    <td><code>Super + T</code></td>
    <td>Terminal (<code>footclient</code>)</td>
    <td><code>Super + N</code> / <code>M</code></td>
    <td>Rofi Quick Menu (<code>0 MB</code> idle)</td>
  </tr>
  <tr>
    <td><code>Super + D</code></td>
    <td>App Launcher (<code>rofi</code>)</td>
    <td><code>Super + Shift + W</code></td>
    <td>Wi-Fi Selector (<code>wifi-menu</code>)</td>
  </tr>
  <tr>
    <td><code>Super + B</code> / <code>E</code> / <code>Y</code></td>
    <td>Firefox / Thunar / Yazi</td>
    <td><code>Super + Shift + M</code></td>
    <td>Display Layout Selector</td>
  </tr>
  <tr>
    <td><code>Super + L</code></td>
    <td>Lock Screen (<code>hyprlock</code>)</td>
    <td><code>Super + Escape</code></td>
    <td>Rofi Power Menu</td>
  </tr>
  <tr>
    <td><code>Super + C</code> / <code>F</code></td>
    <td>Close / Fullscreen</td>
    <td><code>Super + V</code> / <code>W</code></td>
    <td>Float / Pin Window</td>
  </tr>
</table>

---

<div align="center">

**MIT / Free to share, adapt, and customize.** &middot; Crafted by [@4ndr3s-00](https://github.com/4ndr3s-00)

</div>
