<div align="center">

<img src="./assets/banner.svg" alt="Cupertino Obsidian — Red Edition" width="100%" />

<br />
<br />

<!-- Selector de Idioma -->
<a href="./README.md">
  <img src="https://img.shields.io/badge/Language-English-272930?style=for-the-badge&labelColor=0B0C0F" alt="English" />
</a>
<a href="./README.es.md">
  <img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-FF3B30?style=for-the-badge&labelColor=13151B" alt="Español" />
</a>

<br />
<br />

<!-- Badges del Stack -->
<img src="https://img.shields.io/badge/Arch_Linux-1793D1?style=flat-square&logo=arch-linux&logoColor=white&labelColor=13151B" alt="Arch Linux" />
<img src="https://img.shields.io/badge/Hyprland-Lua_Config-FF3B30?style=flat-square&logo=hyprland&logoColor=white&labelColor=13151B" alt="Hyprland Lua" />
<img src="https://img.shields.io/badge/Wayland-Nativo-F5F5F7?style=flat-square&logo=wayland&logoColor=black&labelColor=13151B" alt="Wayland" />
<img src="https://img.shields.io/badge/Shell-Fish-30D158?style=flat-square&logo=gnubash&logoColor=white&labelColor=13151B" alt="Fish Shell" />
<a href="https://github.com/4ndr3s-00/dotfiles/stargazers">
  <img src="https://img.shields.io/github/stars/4ndr3s-00/dotfiles?style=flat-square&color=FF3B30&labelColor=13151B" alt="GitHub Stars" />
</a>
<a href="https://github.com/4ndr3s-00/dotfiles/commits/main">
  <img src="https://img.shields.io/github/last-commit/4ndr3s-00/dotfiles?style=flat-square&color=A1A1AA&labelColor=13151B" alt="Último Commit" />
</a>

<br />
<br />

**Entorno de escritorio monocromático de vidrio ahumado inspirado en macOS para Arch Linux y Hyprland.**<br />
Diseñado con acento quirúrgico rojo carmesí (`#FF3B30`), iconografía vectorial limpia (cero emojis en UI)<br />
y **tres ramas dedicadas** que escalan desde equipos modernos hasta PCs con `<= 4 GB de RAM`.

<br />

[Galería](#galer%C3%ADa) &nbsp;&middot;&nbsp;
[Ediciones](#elige-tu-edici%C3%B3n) &nbsp;&middot;&nbsp;
[Sistema de Diseño](#sistema-de-dise%C3%B1o) &nbsp;&middot;&nbsp;
[Instalación](#instalaci%C3%B3n-r%C3%A1pida) &nbsp;&middot;&nbsp;
[Atajos](#atajos-de-teclado) &nbsp;&middot;&nbsp;
[Estructura](#estructura-del-repositorio)

</div>

---

## Galería

<div align="center">
  <img src="./assets/desktop-preview.png" alt="Vista previa del escritorio Cupertino Obsidian" width="100%" />
  <br />
  <sub><b>Edición Main</b> &mdash; Hyprland (Lua), barra superior Waybar de 28 px estilo vidrio ahumado, módulo MPRIS y visualizador ligero de audio en escritorio.</sub>
</div>

<br />

<table>
  <tr>
    <td width="42%" align="center">
      <img src="./assets/control-center.png" alt="Centro de Control GTK4 bajo demanda" width="320" />
    </td>
    <td width="58%" valign="top">
      <h3>Centro de Control GTK4 / Libadwaita bajo demanda</h3>
      <p>Consume <b>0 MB de RAM en reposo</b> — se abre al instante con <code>Super + N</code> o al hacer clic en el reloj de Waybar, y se cierra por completo al salir.</p>
      <ul>
        <li><b>Controles Rápidos:</b> Panel Wi-Fi, Bluetooth, Modo AFK / Café, Luz Nocturna (<code>hyprsunset</code>), No Molestar (<code>mako</code>) y selector de pantallas.</li>
        <li><b>Sliders de Precisión:</b> Volumen (<code>wpctl</code>) y brillo con autodetección de hardware (<code>/sys/class/backlight/*</code>).</li>
        <li><b>Multimedia y Rendimiento:</b> Controles MPRIS, historial de notificaciones y monitor en vivo de CPU / GPU / RAM / Disco.</li>
        <li><b>Ecosistema Unificado:</b> Temas Cupertino Obsidian para GTK 3/4, Qt 5/6, Foot, Fish, Rofi, Mako, Hyprlock, Wlogout, Btop, Yazi, Neovim, VS Code, Vesktop y Firefox.</li>
      </ul>
    </td>
  </tr>
</table>

---

## Elige tu Edición

Cada rama conserva intacta la identidad visual **Cupertino Obsidian (Red Edition)** mientras adapta efectos del compositor, daemons y ajustes de memoria al hardware de tu PC.

<div align="center">
  <img src="./assets/editions-comparison.svg" alt="Comparativa de consumo de RAM por rama" width="100%" />
</div>

<br />

| Rama | Hardware objetivo | RAM del escritorio | Enfoque | Clonar |
| :--- | :--- | :--- | :--- | :--- |
| **`main`** *(actual)* | PCs modernos (`>= 8 GB RAM`) | **~100–120 MB** | Blur 2 pasadas, sombras suaves, curvas *Apple Fluid Light*, `awww`, `desktop-cava`, Control Center y Wi-Fi en GTK4 | `git clone https://github.com/4ndr3s-00/dotfiles.git` |
| **[`minimal`](../../tree/minimal)** | Bajo rendimiento (`4–8 GB`) y minimalismo extremo | **~50–65 MB** | Blur de 1 pasada solo en capas, 0 sombras, `vfr=true`, `swaybg`, Waybar esencial de 24 px, menús Rofi `0 MB` en reposo (sin Python/GTK4) | `git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git` |
| **[`ultra-low`](../../tree/ultra-low)** | Ultrabajo rendimiento (`<= 4 GB RAM`) | **~25–40 MB** *(~12–18 MB sin barra)* | 0 blur/sombras/animaciones (ahorra ~80–150 MB en iGPU), grafito sólido, `fuzzel`, prompt Fish nativo, barra ocultable `Super+Shift+B`, HUD `Super+I`, kit ZRAM + `earlyoom` | `git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git` |

---

## Sistema de Diseño

<div align="center">
  <img src="./assets/palette.svg" alt="Paleta de colores Cupertino Obsidian" width="100%" />
</div>

<br />

| Capa | Elección | Detalles |
| :--- | :--- | :--- |
| **Tipografía UI** | `Inter` (`400`–`700`) | Waybar, Rofi, Mako, Control Center, Hyprlock, GTK/Qt |
| **Monospace y Glifos** | `JetBrainsMono Nerd Font` | Terminal Foot, reloj, métricas tabulares, Starship, Btop, Neovim |
| **Iconos y Tema** | `WhiteSur-dark` · `adw-gtk3-dark` | Glifos vectoriales limpios en todo el sistema — cero emojis en UI |
| **Animaciones** | Curvas Bézier *Apple Fluid Light* | Desaceleración suave (`0.22, 1, 0.36, 1`) sin rebotes bruscos |

---

## Instalación Rápida

> [!IMPORTANT]
> El instalador crea automáticamente un respaldo con fecha de tus configuraciones actuales en `~/.config/backups_cupertino_obsidian_<fecha>` antes de sobrescribir archivos.

```bash
# 1. Clona el repositorio (agrega `-b minimal` o `-b ultra-low` para las ediciones ligeras)
git clone https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# 2. Despliega configuraciones base + apps GTK4 + scripts
./install.sh

# 3. Opcional: instalar automáticamente paquetes de Arch (pacman + AUR)
./install.sh --packages

# 4. Opcional: instalación completa con Firefox, VS Code, Vesktop, Neovim y tuning ZRAM
./install.sh --packages --all --system-ram
```

> [!TIP]
> Si ya utilizas Fish shell, también puedes ejecutar `./install.fish` con exactamente las mismas banderas.

### Opciones del Instalador

| Bandera | Acción |
| :--- | :--- |
| `--packages` | Instala dependencias oficiales (`pacman`) y paquetes AUR (`paru`/`yay`). |
| `--firefox` | Aplica `user.js` (ahorro RAM + VA-API) y `userChrome.css` (Safari Obsidian) en tu perfil `*.default-release`. |
| `--vscode` | Instala la extensión local del tema **Cupertino Obsidian (Red)** y `code-flags.conf` para Wayland. |
| `--vesktop` | Copia el tema transparente obsidian y flags Wayland para Vesktop. |
| `--nvim` | Despliega la configuración y tema de Neovim. |
| `--system-ram` | *(Opcional, requiere `sudo`)* Aplica tuning de ZRAM (`sysctl`) y limita la RAM de `systemd-journald`. |
| `--all` | Activa `--firefox --vscode --vesktop --nvim` en un solo comando. |

<details>
<summary><b>Instalación Manual de Dependencias (Arch Linux / EndeavourOS / CachyOS)</b></summary>

<br />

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

</details>

<details>
<summary><b>Ajustes Recomendados Post-Instalación</b></summary>

<br />

1. **Distribución de teclado:** Edita `kb_layout` en `~/.config/hypr/hyprland.lua` (por defecto `"latam"` — cámbialo a `"us"`, `"es"`, etc.).
2. **Wallpapers:** Guarda tus fondos en `~/Pictures/Wallpapers` (o define `WALLPAPER_DIR`) y abre el selector con `rofi -show wallpaper`.
3. **Avatar del Lockscreen:** Coloca una imagen cuadrada en `~/.config/hypr/avatar.png` para `hyprlock`.
4. **Shell predeterminado (opcional):**
   ```bash
   chsh -s "$(which fish)"
   ```

</details>

---

## Atajos de Teclado

<table>
  <tr>
    <th align="left">Atajo</th>
    <th align="left">Acción</th>
    <th align="left">Atajo</th>
    <th align="left">Acción</th>
  </tr>
  <tr>
    <td><code>Super + T</code></td>
    <td>Terminal (<code>footclient</code>)</td>
    <td><code>Super + N</code> / <code>M</code></td>
    <td>Centro de Control GTK4</td>
  </tr>
  <tr>
    <td><code>Super + D</code></td>
    <td>Lanzador de apps (<code>rofi</code>)</td>
    <td><code>Super + Shift + M</code></td>
    <td>Selector de pantallas</td>
  </tr>
  <tr>
    <td><code>Super + B</code></td>
    <td>Navegador (<code>firefox</code>)</td>
    <td><code>Super + L</code></td>
    <td>Bloquear pantalla (<code>hyprlock</code>)</td>
  </tr>
  <tr>
    <td><code>Super + E</code></td>
    <td>Archivos (<code>thunar</code>)</td>
    <td><code>Super + Escape</code></td>
    <td>Menú de energía (<code>wlogout</code>)</td>
  </tr>
  <tr>
    <td><code>Super + Y</code></td>
    <td>Archivos en terminal (<code>yazi</code>)</td>
    <td><code>Super + C</code></td>
    <td>Cerrar ventana activa</td>
  </tr>
  <tr>
    <td><code>Super + F</code></td>
    <td>Pantalla completa</td>
    <td><code>Super + V</code> / <code>W</code></td>
    <td>Flotante / Fijar (pin)</td>
  </tr>
  <tr>
    <td><code>Super + 1..5</code></td>
    <td>Cambiar workspace</td>
    <td><code>Super + Shift + 1..5</code></td>
    <td>Mover ventana a workspace</td>
  </tr>
</table>

---

## Estructura del Repositorio

<details>
<summary><b>Ver árbol completo de archivos</b></summary>

```text
dotfiles/
├── assets/                  # Banners SVG, tarjeta de paleta, comparativa RAM y capturas
├── apps/
│   ├── control-center/      # Centro de Control bajo demanda en Python + GTK4/Libadwaita
│   ├── desktop-cava/        # Visualizador de audio ligero para escritorio
│   └── wifi-panel/          # Selector Wi-Fi nativo en GTK4
├── configs/
│   ├── btop/                # Tema Cupertino Obsidian para btop
│   ├── fastfetch/           # Configuración minimalista de fastfetch
│   ├── firefox/             # user.js optimizado + userChrome.css (Safari Obsidian)
│   ├── fish/                # Configuración Fish, alias y paleta FZF
│   ├── foot/                # Terminal Foot en modo servidor
│   ├── gtk-3.0/ & gtk-4.0/  # Estilos GTK unificados
│   ├── hypr/                # hyprland.lua, hyprlock.conf, hypridle.conf
│   ├── mako/                # Daemon de notificaciones y OSD sin RAM extra
│   ├── neowall/             # Shaders GLSL opcionales
│   ├── nvim/                # Configuración y tema de Neovim
│   ├── qt5ct/ & qt6ct/      # Paleta Qt unificada
│   ├── rofi/                # Tema Spotlight + selector de wallpapers
│   ├── starship/            # Prompt minimalista
│   ├── swayosd/             # Estilo OSD
│   ├── system/              # Tuning opcional de ZRAM y límite de RAM en journald
│   ├── vesktop/             # Tema transparente Vesktop + flags Wayland
│   ├── vscode/              # Extensión local Cupertino Obsidian (Red) para VS Code
│   ├── waybar/              # Barra superior multi-monitor + CSS + cava.conf
│   ├── wlogout/             # Estilo del menú de apagado/sesión
│   └── yazi/                # Tema del gestor de archivos Yazi
├── scripts/                 # afk-mode, monitor-layout, osd-control, toggle-pin-float, waybar-cava, wifi-menu
├── install.sh               # Instalador portable en Bash con respaldos automáticos
├── install.fish             # Wrapper nativo para Fish shell
├── README.md                # Documentación en inglés
└── README.es.md             # Documentación en español
```

</details>

---

<div align="center">

Si estos dotfiles te resultan útiles, considera dejar una **Estrella** en el repositorio.

**MIT / Uso libre para compartir, adaptar y modificar.**<br />
Creado por [@4ndr3s-00](https://github.com/4ndr3s-00)

</div>
