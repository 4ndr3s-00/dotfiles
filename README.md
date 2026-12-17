# Cupertino Obsidian (Red Edition) — Arch Linux + Hyprland Dotfiles

Entorno minimalista de escritorio para **Arch Linux** y **Hyprland (configuración Lua)** inspirado en el lenguaje visual oscuro de macOS (**Obsidian Frosted Glass**), con acento único en rojo carmesí (`#FF3B30`), iconografía vectorial limpia (cero emojis en UI) y arquitectura ligera optimizada para bajo consumo de RAM.

---

## Ediciones / Ramas disponibles

Este repositorio ofrece **3 ramas** con la misma identidad visual adaptadas al hardware de cada equipo:

| Rama | Perfil objetivo | Consumo estimado (escritorio) | Clonar |
| :--- | :--- | :--- | :--- |
| **`main`** *(actual)* | PCs modernos (>= 8 GB RAM) · Experiencia completa (blur 2 pasadas, sombras, Control Center GTK4, `desktop-cava`, `awww`) | ~100–120 MB | `git clone https://github.com/4ndr3s-00/dotfiles.git` |
| **[`minimal`](../../tree/minimal)** | PCs de bajo rendimiento (4–8 GB RAM) o minimalismo extremo (sin sombras ni GTK4/Python, `swaybg`, Waybar esencial, menús Rofi `0 MB` en reposo) | ~50–65 MB | `git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git` |
| **[`ultra-low`](../../tree/ultra-low)** | PCs de ultrabajo rendimiento (<= 4 GB RAM) sin perder el estilo (0 blur/sombras/animaciones, ahorra ~80–150 MB en iGPU, `fuzzel`, Fish nativo, barra ocultable `0 MB` + HUD, kit ZRAM + `earlyoom`) | ~25–40 MB *(~12–18 MB sin barra)* | `git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git` |

---

## Características principales

- **Compositor:** Hyprland (`.lua`) con blur selectivo en superficies glass y curvas Bézier estilo *Apple Fluid Light*.
- **Menu Bar:** Waybar compacta con soporte multi-monitor (barra para laptop con batería/brillo en `eDP-1` y barra limpia en monitores externos), MPRIS, reloj con calendario emergente y controles rápidos.
- **Centro de Control GTK4/Libadwaita bajo demanda (`0 MB` en reposo):** Toggles de Wi-Fi, Bluetooth, Modo AFK, Luz Nocturna (`hyprsunset`), micrófono, sliders de brillo/volumen, historial de notificaciones (`mako`), reproductor multimedia y pestaña de rendimiento en vivo.
- **Panel Wi-Fi GTK4 & Visualizador Cava de escritorio:** Aplicaciones ligeras en Python + GTK4 listas para usar desde `~/.local/bin/`.
- **Notificaciones & OSD:** `mako` + `swayosd` estilizados con vidrio ahumado.
- **Terminal & Shell:** `foot` en modo servidor (`foot --server` + `footclient`), `fish`, `starship`, `fastfetch`, `btop`, `yazi` y `fzf` unificados bajo la misma paleta.
- **Launcher, Lockscreen & Sesión:** `rofi` (drun + selector visual de wallpapers), `hyprlock` + `hypridle` y `wlogout`.
- **Temas opcionales incluidos:** GTK 3/4, Qt5/Qt6 (`qt5ct`/`qt6ct`), Neovim, VS Code (extensión local Cupertino Obsidian), Vesktop y Firefox (`user.js` + `userChrome.css`).

---

## Paleta de diseño

| Token | Valor | Uso |
| :--- | :--- | :--- |
| Fondo base | `#0B0C0F` | Terminal, GTK/Qt, editores |
| Superficie elevada | `#13151B` | Tarjetas, sidebars, menús |
| Vidrio ahumado | `rgba(14, 15, 20, 0.74)` | Waybar, Mako, Rofi, Control Center |
| Texto principal | `#F5F5F7` | Reloj, títulos, foco |
| Texto secundario | `#A1A1AA` | Metadatos e iconos en reposo |
| Acento principal | `#FF3B30` | Foco activo, toggles ON, sliders |

---

## Requisitos previos

- **Distribución:** Arch Linux (o derivadas como EndeavourOS / CachyOS).
- **Hyprland:** Versión con soporte de configuración Lua (`hyprland.lua`).
- **Tipografías e iconos:** `inter-font`, `ttf-jetbrains-mono-nerd`, `adw-gtk-theme`, `whitesur-icon-theme`.

### Instalación manual de dependencias (si no usas `--packages`)

**Repositorios oficiales (`pacman`):**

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

**Paquetes AUR (`yay` o `paru`):**

```bash
yay -S --needed wlogout swayosd-git awww adw-gtk-theme whitesur-icon-theme
```

---

## Instalación rápida

1. Clona el repositorio:

```bash
git clone https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles
```

2. Ejecuta el instalador (crea automáticamente un respaldo en `~/.config/backups_cupertino_obsidian_<fecha>` antes de copiar archivos):

```bash
# Instalación base (Hyprland, Waybar, Mako, Rofi, Foot, Fish, Starship, GTK/Qt, apps GTK4 y scripts)
./install.sh

# Instalación base + instalación automática de paquetes (Arch Linux)
./install.sh --packages

# Instalación completa incluyendo Firefox, VS Code, Vesktop y Neovim
./install.sh --packages --all
```

> Si ya utilizas Fish shell, también puedes ejecutar `./install.fish` con las mismas banderas.

### Opciones disponibles del instalador

| Bandera | Descripción |
| :--- | :--- |
| `--packages` | Instala paquetes oficiales (`pacman`) y de AUR (`paru`/`yay`). |
| `--firefox` | Aplica `user.js` y `userChrome.css` en el perfil `*.default-release` detectado. |
| `--vscode` | Instala la extensión local del tema Cupertino Obsidian y `code-flags.conf` para Wayland. |
| `--vesktop` | Copia el tema transparente y flags Wayland para Vesktop. |
| `--nvim` | Despliega la configuración de Neovim. |
| `--system-ram` | *(Opcional, requiere `sudo`)* Aplica tuning de ZRAM (`sysctl`) y límite de RAM para `journald`. |
| `--all` | Activa `--firefox --vscode --vesktop --nvim`. |

---

## Ajustes recomendados después de instalar

1. **Distribución de teclado:** Edita `kb_layout` en `~/.config/hypr/hyprland.lua` (por defecto `"latam"`; cámbialo a `"us"`, `"es"`, etc. según tu teclado).
2. **Wallpapers:** Coloca tus fondos en `~/Pictures/Wallpapers` (o define la variable de entorno `WALLPAPER_DIR`) y abre el selector con `rofi -show wallpaper`.
3. **Avatar del Lockscreen:** Guarda una imagen cuadrada en `~/.config/hypr/avatar.png` para mostrar tu foto de perfil en `hyprlock`.
4. **Shell predeterminado (opcional):**

```bash
chsh -s "$(which fish)"
```

---

## Atajos de teclado principales (`Super`)

| Atajo | Acción |
| :--- | :--- |
| `Super + T` | Abrir terminal (`footclient`) |
| `Super + D` | Lanzador de aplicaciones (`rofi`) |
| `Super + B` | Navegador (`firefox`) |
| `Super + E` | Gestor de archivos (`thunar`) |
| `Super + Y` | Gestor de archivos en terminal (`yazi`) |
| `Super + N` / `Super + M` | Abrir Centro de Control GTK4 |
| `Super + Shift + M` | Selector de distribución de pantallas (`monitor-layout`) |
| `Super + L` | Bloquear pantalla (`hyprlock`) |
| `Super + Escape` | Menú de sesión (`wlogout`) |
| `Super + C` | Cerrar ventana activa |
| `Super + F` | Pantalla completa |
| `Super + V` | Alternar ventana flotante |
| `Super + W` | Fijar ventana flotante (*pin*) |
| `Super + 1..5` | Cambiar de espacio de trabajo |
| `Super + Shift + 1..5` | Mover ventana al espacio de trabajo |

---

## Estructura del repositorio

```text
dotfiles/
├── apps/
│   ├── control-center/      # Centro de Control en Python + GTK4/Adwaita
│   ├── desktop-cava/        # Visualizador de audio ligero para escritorio
│   └── wifi-panel/          # Panel Wi-Fi en Python + GTK4
├── configs/
│   ├── btop/                # Tema Cupertino Obsidian para btop
│   ├── fastfetch/           # Configuración minimalista de fastfetch
│   ├── firefox/             # user.js + userChrome.css (Safari Obsidian)
│   ├── fish/                # Configuración y alias de Fish
│   ├── foot/                # Terminal Foot (servidor + paleta)
│   ├── gtk-3.0/ & gtk-4.0/  # Temas y CSS unificados
│   ├── hypr/                # hyprland.lua, hyprlock.conf, hypridle.conf
│   ├── mako/                # Daemon de notificaciones
│   ├── neowall/             # Shaders GLSL opcionales
│   ├── nvim/                # Configuración de Neovim
│   ├── qt5ct/ & qt6ct/      # Paleta Qt unificada
│   ├── rofi/                # Tema Spotlight + selector de wallpapers
│   ├── starship/            # Prompt minimalista
│   ├── swayosd/             # Estilo OSD de volumen/brillo
│   ├── system/              # Tuning opcional de ZRAM y journald
│   ├── vesktop/             # Tema transparente + flags Wayland
│   ├── vscode/              # Extensión local Cupertino Obsidian (Red)
│   ├── waybar/              # Barra superior + estilo CSS + cava.conf
│   ├── wlogout/             # Menú de apagado/sesión
│   └── yazi/                # Tema del gestor de archivos Yazi
├── scripts/                 # afk-mode, monitor-layout, osd-control, toggle-pin-float, waybar-cava, wifi-menu
├── install.sh               # Instalador portable (Bash)
└── install.fish             # Wrapper para Fish shell
```

---

## Licencia

Uso libre para compartir, adaptar y modificar.
