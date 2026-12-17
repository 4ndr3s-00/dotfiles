<div align="center">

<img src="./assets/banner.svg" alt="Cupertino Obsidian — Ultra-Low RAM Edition" width="100%" />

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

<img src="https://img.shields.io/badge/Branch-ultra--low-FF3B30?style=flat-square&labelColor=13151B" alt="Branch ultra-low" />
<img src="https://img.shields.io/badge/Target-%3C%3D_4_GB_RAM-FF3B30?style=flat-square&labelColor=13151B" alt="Target <= 4 GB RAM" />
<img src="https://img.shields.io/badge/Stack_RAM-~25--40_MB-30D158?style=flat-square&labelColor=13151B" alt="Stack RAM ~25-40 MB" />
<img src="https://img.shields.io/badge/Bar--Off_Mode-~12--18_MB-F5F5F7?style=flat-square&labelColor=13151B" alt="Bar-Off Mode ~12-18 MB" />
<img src="https://img.shields.io/badge/AUR_Required-Zero-A1A1AA?style=flat-square&labelColor=13151B" alt="Zero AUR Required" />

<br />
<br />

**Cupertino Obsidian (`ultra-low` branch) — Engineered for `2–4 GB RAM` PCs without sacrificing aesthetics.**<br />
Zero blur/shadows/animations (saving ~80–150 MB of shared iGPU RAM), solid obsidian surfaces, `fuzzel`,<br />
native Fish prompt, `0 MB` toggleable bar + instant Mako HUD, and a complete ZRAM + `earlyoom` survival kit.

<br />

[Editions](#editions-comparison) &nbsp;&middot;&nbsp;
[RAM Engineering](#how-it-keeps-the-style-under-4-gb-ram) &nbsp;&middot;&nbsp;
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
| **[`minimal`](../../tree/minimal)** | Low-spec (`4–8 GB`) & Extreme Minimalism | ~50–65 MB | `git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git` |
| **`ultra-low`** *(current)* | **Ultra-Low-End PCs (`<= 4 GB RAM`)** | **~25–40 MB** *(~12–18 MB bar-off)* | `git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git` |

---

## How It Keeps the Style Under `<= 4 GB RAM`

1. **Massive Shared iGPU RAM Savings (~80–150 MB):**
   - On `<= 4 GB` laptops, integrated GPUs share system RAM. Disabling `blur`, `shadow`, and `animations` removes expensive per-window offscreen framebuffers (FBOs).
   - The Cupertino Obsidian aesthetic stays unmistakable through **solid dark graphite surfaces** (`#0B0C0F` / `#0E0F14` / `#13151B`), **1px specular borders** (`#272930`), **8px rounded corners**, and **#FF3B30 crimson active borders**.
   - `misc.vfr = true`, `misc.disable_autoreload = true`, and `render.direct_scanout = 1` minimize CPU/GPU wakeups and compositor copies.
2. **Pure C Wayland Launcher & Menus (`fuzzel`):**
   - Replaces Rofi and all Python/GTK4 apps with **`fuzzel`** (~5 MB open, **0 MB at rest**) for app launching, `quick-menu`, `wifi-menu`, `power-menu`, `wallpaper-selector`, and `monitor-layout`.
3. **`0 MB` Bar Mode (`Super + Shift + B`) + Instant HUD (`Super + I`):**
   - Ultra-slim `22px` Waybar with zero CSS transitions and a live RAM % indicator (turns `#FF3B30` above 85%).
   - Press **`Super + Shift + B`** whenever you open a browser or compiler to kill Waybar completely (**frees ~35–45 MB instantly**), and hit **`Super + I`** anytime for a sleek Mako HUD pill showing time, RAM, volume, battery, and Wi-Fi.
4. **Zero-Overhead Native Fish Prompt & Solid Foot:**
   - Replaces Starship with a **native `fish_prompt.fish`** (0 KB extra process overhead) using the exact `#F5F5F7` + `#FF3B30 ❯` palette.
   - `foot --server` runs solid (`alpha = 1.0`), no cursor blink, `1000`-line scrollback.
5. **0 MB Wallpaper Default:**
   - Uses Hyprland's native `background_color = 0x0B0C0F` (**0 MB daemon**) by default, with optional `swaybg` (~3 MB) if you choose an image.
6. **`<= 4 GB RAM` System Survival Kit (`--system-ram` + `--firefox`):**
   - **`zram-generator`** (`zstd`, `zram-size = ram`) effectively expands 4 GB RAM to ~6–7 GB usable memory.
   - **Optimal ZRAM `sysctl`** (`vm.swappiness = 180`, `vm.page-cluster = 0`, `vm.watermark_boost_factor = 0`).
   - **`journald` RAM capped at `8 MB`**.
   - **`earlyoom`** configured to prevent hard freezes from runaway browser tabs while protecting `Hyprland`, `foot`, and `fish`.
   - **Extreme Firefox `user.js`**: 1 content process, 60-second inactive tab unloading, and 32 MB RAM cache cap.

---

## Design System

<div align="center">
  <img src="./assets/palette.svg" alt="Cupertino Obsidian Color Palette" width="100%" />
</div>

---

## Quick Installation (Zero AUR Packages Required)

> [!IMPORTANT]
> Existing configs are automatically backed up to `~/.config/backups_cupertino_ultralow_<timestamp>`.

```bash
git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# Recommended for <= 4 GB RAM: official Arch packages + configs + ZRAM/earlyoom + ultra-low Firefox
./install.sh --packages --system-ram --firefox

# Or deploy configs only
./install.sh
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
    <td><code>Super + Shift + B</code></td>
    <td><b>Toggle Waybar On/Off</b> (<code>0 MB</code> mode)</td>
  </tr>
  <tr>
    <td><code>Super + D</code></td>
    <td>App Launcher (<code>fuzzel</code>)</td>
    <td><code>Super + I</code></td>
    <td><b>Instant System HUD</b> (Clock, RAM, Bat, Wi-Fi)</td>
  </tr>
  <tr>
    <td><code>Super + N</code> / <code>M</code></td>
    <td>Quick Menu (<code>fuzzel</code>)</td>
    <td><code>Super + Shift + W</code></td>
    <td>Wi-Fi Selector (<code>fuzzel</code>)</td>
  </tr>
  <tr>
    <td><code>Super + E</code> / <code>Y</code></td>
    <td>File Manager (<code>yazi</code>)</td>
    <td><code>Super + Shift + M</code></td>
    <td>Display Layout Selector</td>
  </tr>
  <tr>
    <td><code>Super + L</code></td>
    <td>Lock Screen (<code>hyprlock</code> 0-blur)</td>
    <td><code>Super + Escape</code></td>
    <td>Power Menu (<code>fuzzel</code>)</td>
  </tr>
  <tr>
    <td><code>Super + Shift + R</code></td>
    <td>Reload Hyprland (<code>autoreload</code> off)</td>
    <td><code>Super + C</code> / <code>F</code> / <code>V</code> / <code>W</code></td>
    <td>Close / Fullscreen / Float / Pin</td>
  </tr>
</table>

---

<div align="center">

**MIT / Free to share, adapt, and customize.** &middot; Crafted by [@4ndr3s-00](https://github.com/4ndr3s-00)

</div>
