<div align="center">

<img src="./assets/banner.svg" alt="Cupertino Obsidian — Edición Ultra-Low RAM" width="100%" />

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

<img src="https://img.shields.io/badge/Rama-ultra--low-FF3B30?style=flat-square&labelColor=13151B" alt="Rama ultra-low" />
<img src="https://img.shields.io/badge/Objetivo-%3C%3D_4_GB_RAM-FF3B30?style=flat-square&labelColor=13151B" alt="Objetivo <= 4 GB RAM" />
<img src="https://img.shields.io/badge/RAM_Escritorio-~25--40_MB-30D158?style=flat-square&labelColor=13151B" alt="RAM Escritorio ~25-40 MB" />
<img src="https://img.shields.io/badge/Sin_Barra-~12--18_MB-F5F5F7?style=flat-square&labelColor=13151B" alt="Sin Barra ~12-18 MB" />
<img src="https://img.shields.io/badge/AUR_Obligatorio-Cero-A1A1AA?style=flat-square&labelColor=13151B" alt="Cero AUR Obligatorio" />

<br />
<br />

**Cupertino Obsidian (rama `ultra-low`) — Diseñada para PCs de `2–4 GB de RAM` sin perder el estilo.**<br />
Cero blur/sombras/animaciones (ahorra ~80–150 MB de RAM compartida en iGPU), grafito sólido, `fuzzel`,<br />
prompt Fish nativo, barra ocultable `0 MB` + HUD instantáneo y kit completo de ZRAM + `earlyoom`.

<br />

[Ediciones](#comparativa-de-ediciones) &nbsp;&middot;&nbsp;
[Ingeniería RAM](#c%C3%B3mo-mantiene-el-estilo-en--4-gb-ram) &nbsp;&middot;&nbsp;
[Paleta](#sistema-de-dise%C3%B1o) &nbsp;&middot;&nbsp;
[Instalación](#instalaci%C3%B3n-r%C3%A1pida-cero-aur-obligatorio) &nbsp;&middot;&nbsp;
[Atajos](#atajos-de-teclado)

</div>

---

## Comparativa de Ediciones

<div align="center">
  <img src="./assets/editions-comparison.svg" alt="Comparativa de consumo de RAM por rama" width="100%" />
</div>

<br />

| Rama | Hardware objetivo | RAM del escritorio | Clonar |
| :--- | :--- | :--- | :--- |
| **[`main`](../../tree/main)** | PCs modernos (`>= 8 GB RAM`) | ~100–120 MB | `git clone https://github.com/4ndr3s-00/dotfiles.git` |
| **[`minimal`](../../tree/minimal)** | Bajo rendimiento (`4–8 GB`) y minimalismo extremo | ~50–65 MB | `git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git` |
| **`ultra-low`** *(actual)* | **Ultrabajo rendimiento (`<= 4 GB RAM`)** | **~25–40 MB** *(~12–18 MB sin barra)* | `git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git` |

---

## Cómo Mantiene el Estilo en `<= 4 GB RAM`

1. **Ahorro real de RAM compartida en iGPU (~80–150 MB):**
   - En laptops de `<= 4 GB`, la GPU integrada comparte la memoria RAM del sistema. Desactivar `blur`, `shadow` y `animations` elimina buffers offscreen (FBOs) por ventana y capa.
   - La identidad Cupertino Obsidian se mantiene intacta mediante **superficies de grafito sólido** (`#0B0C0F` / `#0E0F14` / `#13151B`), **bordes especulares de `1 px`** (`#272930`), **esquinas redondeadas (`8 px`)** y **acento `#FF3B30`** en foco activo.
   - `misc.vfr = true`, `misc.disable_autoreload = true` y `render.direct_scanout = 1` reducen ciclos de CPU y copias del compositor.
2. **Launcher y menús en C puro (`fuzzel`):**
   - Reemplaza Rofi y todas las apps Python/GTK4 por **`fuzzel`** (~5 MB al abrir, **0 MB en reposo**) para apps, `quick-menu`, `wifi-menu`, `power-menu`, `wallpaper-selector` y `monitor-layout`.
3. **Modo Barra `0 MB` (`Super + Shift + B`) + HUD Instantáneo (`Super + I`):**
   - Waybar ultracompacta (`22 px`) sin transiciones CSS y con indicador de RAM en vivo (cambia a `#FF3B30` si supera 85%).
   - Pulsa **`Super + Shift + B`** cuando abras un navegador o IDE para cerrar Waybar por completo (**libera ~35–45 MB al instante**), y pulsa **`Super + I`** en cualquier momento para ver hora, RAM, volumen, batería y Wi-Fi en un HUD minimalista de Mako.
4. **Prompt Nativo de Fish (0 KB extra) y Foot Sólido:**
   - Reemplaza Starship por **`fish_prompt.fish` nativo** (cero procesos externos por comando) con la misma paleta `#F5F5F7` + `#FF3B30 ❯`.
   - `foot --server` sólido (`alpha = 1.0`), sin parpadeo y scrollback de `1000` líneas.
5. **Fondo `0 MB` por defecto:**
   - Usa el lienzo nativo de Hyprland (`background_color = 0x0B0C0F` = **0 MB** de daemon), con `swaybg` (~3 MB) opcional si eliges una imagen.
6. **Kit de Supervivencia `<= 4 GB RAM` (`--system-ram` + `--firefox`):**
   - **`zram-generator`** (`zstd`, `zram-size = ram`) expande 4 GB físicos a ~6–7 GB útiles comprimidos en RAM.
   - **`sysctl` óptimo para ZRAM** (`vm.swappiness = 180`, `vm.page-cluster = 0`, `vm.watermark_boost_factor = 0`).
   - **`journald` limitado a `8 MB`** en RAM.
   - **`earlyoom`** evita congelamientos totales si una pestaña se desborda, protegiendo `Hyprland`, `foot` y `fish`.
   - **Firefox `user.js` extremo:** 1 proceso de contenido, descarga de pestañas inactivas a los 60 s y caché en RAM acotada a 32 MB.

---

## Sistema de Diseño

<div align="center">
  <img src="./assets/palette.svg" alt="Paleta de colores Cupertino Obsidian" width="100%" />
</div>

---

## Instalación Rápida (Cero AUR Obligatorio)

> [!IMPORTANT]
> Se crea un respaldo automático de tus configuraciones actuales en `~/.config/backups_cupertino_ultralow_<fecha>`.

```bash
git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# Recomendado para <= 4 GB RAM: paquetes oficiales + configs + ZRAM/earlyoom + Firefox ultra-low
./install.sh --packages --system-ram --firefox

# O solo desplegar configuraciones
./install.sh
```

> [!TIP]
> Si ya usas Fish shell, puedes ejecutar `./install.fish` con las mismas banderas.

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
    <td><code>Super + Shift + B</code></td>
    <td><b>Ocultar / mostrar Waybar</b> (modo <code>0 MB</code>)</td>
  </tr>
  <tr>
    <td><code>Super + D</code></td>
    <td>Lanzador de apps (<code>fuzzel</code>)</td>
    <td><code>Super + I</code></td>
    <td><b>HUD Instantáneo</b> (Hora, RAM, Bat, Wi-Fi)</td>
  </tr>
  <tr>
    <td><code>Super + N</code> / <code>M</code></td>
    <td>Menú rápido (<code>fuzzel</code>)</td>
    <td><code>Super + Shift + W</code></td>
    <td>Selector Wi-Fi (<code>fuzzel</code>)</td>
  </tr>
  <tr>
    <td><code>Super + E</code> / <code>Y</code></td>
    <td>Archivos en terminal (<code>yazi</code>)</td>
    <td><code>Super + Shift + M</code></td>
    <td>Selector de pantallas</td>
  </tr>
  <tr>
    <td><code>Super + L</code></td>
    <td>Bloquear pantalla (<code>hyprlock</code> 0-blur)</td>
    <td><code>Super + Escape</code></td>
    <td>Menú de energía (<code>fuzzel</code>)</td>
  </tr>
  <tr>
    <td><code>Super + Shift + R</code></td>
    <td>Recargar Hyprland (<code>autoreload</code> off)</td>
    <td><code>Super + C</code> / <code>F</code> / <code>V</code> / <code>W</code></td>
    <td>Cerrar / Fullscreen / Flotante / Pin</td>
  </tr>
</table>

---

<div align="center">

**MIT / Uso libre para compartir, adaptar y modificar.** &middot; Creado por [@4ndr3s-00](https://github.com/4ndr3s-00)

</div>
