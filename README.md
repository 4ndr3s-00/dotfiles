<div align="center">

<img src="./assets/banner.svg" alt="Cupertino Obsidian — Red Edition" width="100%" />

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

<!-- Tech Stack & Repo Badges -->
<img src="https://img.shields.io/badge/Arch_Linux-1793D1?style=flat-square&logo=arch-linux&logoColor=white&labelColor=13151B" alt="Arch Linux" />
<img src="https://img.shields.io/badge/Hyprland-Lua_Config-FF3B30?style=flat-square&logo=hyprland&logoColor=white&labelColor=13151B" alt="Hyprland Lua" />
<img src="https://img.shields.io/badge/Wayland-Native-F5F5F7?style=flat-square&logo=wayland&logoColor=black&labelColor=13151B" alt="Wayland" />
<img src="https://img.shields.io/badge/Shell-Fish-30D158?style=flat-square&logo=gnubash&logoColor=white&labelColor=13151B" alt="Fish Shell" />
<a href="https://github.com/4ndr3s-00/dotfiles/stargazers">
  <img src="https://img.shields.io/github/stars/4ndr3s-00/dotfiles?style=flat-square&color=FF3B30&labelColor=13151B" alt="GitHub Stars" />
</a>
<a href="https://github.com/4ndr3s-00/dotfiles/commits/main">
  <img src="https://img.shields.io/github/last-commit/4ndr3s-00/dotfiles?style=flat-square&color=A1A1AA&labelColor=13151B" alt="Last Commit" />
</a>

<br />
<br />

**Apple-inspired Monochrome Frosted Glass desktop environment for Arch Linux & Hyprland.**<br />
Engineered with surgical crimson accents (`#FF3B30`), crisp vector iconography (zero UI emojis),<br />
and **three dedicated branches** tailored from modern workstations down to `<= 4 GB RAM` machines.

<br />

[Showcase](#showcase) &nbsp;&middot;&nbsp;
[Editions](#choose-your-edition) &nbsp;&middot;&nbsp;
[Design System](#design-system) &nbsp;&middot;&nbsp;
[Installation](#quick-installation) &nbsp;&middot;&nbsp;
[Keybindings](#keybindings) &nbsp;&middot;&nbsp;
[Structure](#repository-structure)

</div>

---

## Showcase

<div align="center">
  <img src="./assets/desktop-preview.png" alt="Cupertino Obsidian Desktop Showcase" width="100%" />
  <br />
  <sub><b>Main Edition</b> &mdash; Hyprland (Lua), Waybar 28px obsidian menu bar, MPRIS media widget, and lightweight desktop Cava visualizer.</sub>
</div>

<br />

<table>
  <tr>
    <td width="42%" align="center">
      <img src="./assets/control-center.png" alt="GTK4 On-Demand Control Center" width="320" />
    </td>
    <td width="58%" valign="top">
      <h3>On-Demand GTK4 / Libadwaita Control Center</h3>
      <p>Consumes <b>0 MB RAM at rest</b> — launches instantly with <code>Super + N</code> or by clicking the Waybar clock and closes cleanly when dismissed.</p>
      <ul>
        <li><b>Quick Toggles:</b> Wi-Fi panel, Bluetooth, AFK / Caffeine mode, Night Light (<code>hyprsunset</code>), Do Not Disturb (<code>mako</code>), and Display layout switcher.</li>
        <li><b>Precision Sliders:</b> Volume (<code>wpctl</code>) and auto-detected backlight brightness (<code>/sys/class/backlight/*</code>).</li>
        <li><b>Integrated Media & Telemetry:</b> MPRIS playback controls, notification history drawer, and live CPU / GPU / RAM / Disk monitor.</li>
        <li><b>Unified Ecosystem:</b> Matching Cupertino Obsidian themes for GTK 3/4, Qt 5/6, Foot, Fish, Rofi, Mako, Hyprlock, Wlogout, Btop, Yazi, Neovim, VS Code, Vesktop, and Firefox.</li>
      </ul>
    </td>
  </tr>
</table>

---

## Choose Your Edition

Every branch preserves the exact **Cupertino Obsidian (Red Edition)** visual identity while scaling compositor effects, daemons, and system memory tuning to match your hardware.

<div align="center">
  <img src="./assets/editions-comparison.svg" alt="RAM Footprint Comparison Across Branches" width="100%" />
</div>

<br />

| Branch | Target Hardware | Desktop Stack RAM | Highlights | Quick Clone |
| :--- | :--- | :--- | :--- | :--- |
| **`main`** *(current)* | Modern PCs (`>= 8 GB RAM`) | **~100–120 MB** | 2-pass blur, soft shadows, Apple Fluid Light curves, `awww`, `desktop-cava`, GTK4 Control Center & Wi-Fi panel | `git clone https://github.com/4ndr3s-00/dotfiles.git` |
| **[`minimal`](../../tree/minimal)** | Low-spec PCs (`4–8 GB`) & Extreme Minimalists | **~50–65 MB** | 1-pass layer blur, zero shadows, `vfr=true`, `swaybg`, stripped 24px Waybar, Rofi `0 MB`-idle menus (zero Python/GTK4) | `git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git` |
| **[`ultra-low`](../../tree/ultra-low)** | Ultra-Low-End PCs (`<= 4 GB RAM`) | **~25–40 MB** *(~12–18 MB bar-off)* | Zero blur/shadows/animations (saves ~80–150 MB shared iGPU RAM), solid obsidian surfaces, `fuzzel`, native Fish prompt, `Super+Shift+B` bar toggle, `Super+I` HUD, ZRAM + `earlyoom` kit | `git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git` |

---

## Design System

<div align="center">
  <img src="./assets/palette.svg" alt="Cupertino Obsidian Color Palette" width="100%" />
</div>

<br />

| Layer | Choice | Details |
| :--- | :--- | :--- |
| **UI Typography** | `Inter` (`400`–`700`) | Waybar, Rofi, Mako, Control Center, Hyprlock, GTK/Qt |
| **Monospace & Glyphs** | `JetBrainsMono Nerd Font` | Foot terminal, clocks, tabular metrics, Starship, Btop, Neovim |
| **Icons & Theme** | `WhiteSur-dark` · `adw-gtk3-dark` | Clean vector glyphs across the entire stack — zero UI emojis |
| **Motion Language** | *Apple Fluid Light* Bézier Curves | Crisp deceleration curves (`0.22, 1, 0.36, 1`) with no exaggerated bounce |

---

## Quick Installation

> [!IMPORTANT]
> The installer automatically creates a timestamped backup of your existing configs in `~/.config/backups_cupertino_obsidian_<timestamp>` before copying any file.

```bash
# 1. Clone the repository (add `-b minimal` or `-b ultra-low` for lighter editions)
git clone https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# 2. Deploy core desktop configs + GTK4 apps + scripts
./install.sh

# 3. Optional: automatically install Arch packages (pacman + AUR)
./install.sh --packages

# 4. Optional: full install including Firefox, VS Code, Vesktop, Neovim & ZRAM tuning
./install.sh --packages --all --system-ram
```

> [!TIP]
> Already running Fish shell? You can run `./install.fish` with the exact same flags.

### Installer Flags

| Flag | Action |
| :--- | :--- |
| `--packages` | Installs official Arch packages (`pacman`) and AUR themes/tools (`paru`/`yay`). |
| `--firefox` | Applies RAM/VA-API `user.js` and Safari Obsidian `userChrome.css` to your detected `*.default-release` profile. |
| `--vscode` | Installs the local **Cupertino Obsidian (Red)** VS Code theme extension + native Wayland `code-flags.conf`. |
| `--vesktop` | Copies the transparent obsidian theme and Wayland flags for Vesktop. |
| `--nvim` | Deploys the Neovim configuration and colorscheme. |
| `--system-ram` | *(Optional, requires `sudo`)* Configures ZRAM sysctl tuning and caps `systemd-journald` RAM usage. |
| `--all` | Enables `--firefox --vscode --vesktop --nvim` in one command. |

<details>
<summary><b>Manual Dependency Installation (Arch Linux / EndeavourOS / CachyOS)</b></summary>

<br />

**Official repositories (`pacman`):**
```bash
sudo pacman -S --needed \
  hyprland hyprlock hypridle hyprsunset \
  waybar mako rofi foot fish starship fastfetch \
  btop yazi eza fzf jq \
  thunar pavucontrol wireplumber brightnessctl playerctl \
  networkmanager network-manager-applet blueman wlr-randr \
  inter-font ttf-jetbrains-mono-nerd \
  gtk4 libadwaita python-gobject python-cairo \
  qt5ct qt6ct kvantum cava libnotify
```

**AUR (`yay` or `paru`):**
```bash
yay -S --needed wlogout swayosd-git awww adw-gtk-theme whitesur-icon-theme
```

</details>

<details>
<summary><b>Post-Install Customization</b></summary>

<br />

1. **Keyboard Layout:** Edit `kb_layout` in `~/.config/hypr/hyprland.lua` (defaults to `"latam"` — change to `"us"`, `"es"`, etc.).
2. **Wallpapers:** Drop your images into `~/Pictures/Wallpapers` (or set `WALLPAPER_DIR`) and launch the selector with `rofi -show wallpaper`.
3. **Lockscreen Avatar:** Place a square avatar image at `~/.config/hypr/avatar.png` for `hyprlock`.
4. **Default Shell (optional):**
   ```bash
   chsh -s "$(which fish)"
   ```

</details>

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
    <td>GTK4 Control Center</td>
  </tr>
  <tr>
    <td><code>Super + D</code></td>
    <td>App Launcher (<code>rofi</code>)</td>
    <td><code>Super + Shift + M</code></td>
    <td>Display Layout Selector</td>
  </tr>
  <tr>
    <td><code>Super + B</code></td>
    <td>Browser (<code>firefox</code>)</td>
    <td><code>Super + L</code></td>
    <td>Lock Screen (<code>hyprlock</code>)</td>
  </tr>
  <tr>
    <td><code>Super + E</code></td>
    <td>File Manager (<code>thunar</code>)</td>
    <td><code>Super + Escape</code></td>
    <td>Power Menu (<code>wlogout</code>)</td>
  </tr>
  <tr>
    <td><code>Super + Y</code></td>
    <td>Terminal Files (<code>yazi</code>)</td>
    <td><code>Super + C</code></td>
    <td>Close Active Window</td>
  </tr>
  <tr>
    <td><code>Super + F</code></td>
    <td>Toggle Fullscreen</td>
    <td><code>Super + V</code> / <code>W</code></td>
    <td>Toggle Float / Pin Window</td>
  </tr>
  <tr>
    <td><code>Super + 1..5</code></td>
    <td>Switch Workspace</td>
    <td><code>Super + Shift + 1..5</code></td>
    <td>Move Window to Workspace</td>
  </tr>
</table>

---

## Repository Structure

<details>
<summary><b>Expand full directory tree</b></summary>

```text
dotfiles/
├── assets/                  # Banners, color palette card, RAM comparison chart & screenshots
├── apps/
│   ├── control-center/      # On-demand Python + GTK4 / Libadwaita Control Center
│   ├── desktop-cava/        # Lightweight desktop audio visualizer
│   └── wifi-panel/          # Native GTK4 Wi-Fi selector
├── configs/
│   ├── btop/                # Cupertino Obsidian theme for btop
│   ├── fastfetch/           # Minimalist fastfetch config
│   ├── firefox/             # RAM-tuned user.js + Safari Obsidian userChrome.css
│   ├── fish/                # Fish shell config, aliases & FZF obsidian palette
│   ├── foot/                # Foot server terminal config
│   ├── gtk-3.0/ & gtk-4.0/  # Unified obsidian GTK stylesheets
│   ├── hypr/                # hyprland.lua, hyprlock.conf, hypridle.conf
│   ├── mako/                # Notification & zero-RAM OSD daemon
│   ├── neowall/             # Optional GLSL shaders
│   ├── nvim/                # Neovim config & obsidian theme
│   ├── qt5ct/ & qt6ct/      # Unified Qt color palette
│   ├── rofi/                # Spotlight theme + wallpaper picker script
│   ├── starship/            # Minimalist prompt
│   ├── swayosd/             # OSD styling
│   ├── system/              # Optional ZRAM sysctl & journald RAM cap
│   ├── vesktop/             # Transparent Vesktop theme + Wayland flags
│   ├── vscode/              # Local VS Code Cupertino Obsidian (Red) theme extension
│   ├── waybar/              # Multi-monitor top menu bar + CSS + cava.conf
│   ├── wlogout/             # Session power overlay styling
│   └── yazi/                # Yazi file manager theme
├── scripts/                 # afk-mode, monitor-layout, osd-control, toggle-pin-float, waybar-cava, wifi-menu
├── install.sh               # Portable Bash installer with automatic backups
├── install.fish             # Native Fish wrapper
├── README.md                # English documentation
└── README.es.md             # Spanish documentation
```

</details>

---

<div align="center">

If you find these dotfiles useful, consider leaving a **Star** on the repository.

**MIT / Free to share, adapt, and customize.**<br />
Crafted by [@4ndr3s-00](https://github.com/4ndr3s-00)

</div>
