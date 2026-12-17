<div align="center">

<img src="./assets/banner.svg" alt="Cupertino Obsidian — Edición Minimal" width="100%" />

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

<img src="https://img.shields.io/badge/Rama-minimal-FF3B30?style=flat-square&labelColor=13151B" alt="Rama minimal" />
<img src="https://img.shields.io/badge/Objetivo-4--8_GB_RAM-F5F5F7?style=flat-square&labelColor=13151B" alt="Objetivo 4-8 GB RAM" />
<img src="https://img.shields.io/badge/RAM_Escritorio-~50--65_MB-30D158?style=flat-square&labelColor=13151B" alt="RAM Escritorio ~50-65 MB" />
<img src="https://img.shields.io/badge/Cero_Apps_GTK4-Rofi_0MB_Reposo-A1A1AA?style=flat-square&labelColor=13151B" alt="Cero Apps GTK4" />

<br />
<br />

**Cupertino Obsidian (rama `minimal`) — Para PCs de bajo rendimiento (`4–8 GB RAM`) y minimalismo casi extremo.**<br />
Cero ruido visual, sin daemons Python/GTK4, sin sombras, `swaybg` y menús Rofi con `0 MB` en reposo.

<br />

[Ediciones](#comparativa-de-ediciones) &nbsp;&middot;&nbsp;
[Optimizaciones](#qu%C3%A9-cambia-en-minimal) &nbsp;&middot;&nbsp;
[Paleta](#sistema-de-dise%C3%B1o) &nbsp;&middot;&nbsp;
[Instalación](#instalaci%C3%B3n-r%C3%A1pida) &nbsp;&middot;&nbsp;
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
| **`minimal`** *(actual)* | Bajo rendimiento (`4–8 GB`) y minimalismo extremo | **~50–65 MB** | `git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git` |
| **[`ultra-low`](../../tree/ultra-low)** | Ultrabajo rendimiento (`<= 4 GB RAM`) | ~25–40 MB *(~12–18 MB sin barra)* | `git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git` |

---

## Qué cambia en `minimal`

- **Compositor ultraligero (`hyprland.lua`):** `misc.vfr = true` (GPU en reposo cuando la pantalla está estática), **sin sombras ni `dim_inactive`**, ventanas sólidas (`opacity = 1.0`, `foot` al `0.94`), blur ligero de **1 sola pasada** solo en capas UI (`waybar`, `rofi`, `mako`) y borde activo con acento carmesí `#FF3B30`.
- **Sin daemons pesados:** Reemplaza `awww-daemon` por **`swaybg`** (~3 MB, con modo sólido `#0B0C0F`). Elimina `desktop-cava`, `neowall`, `swayosd`, `wlogout` y todas las apps Python/GTK4.
- **Menús Rofi `0 MB` en reposo:** `quick-menu` (`Super + N`), `wifi-menu` (`Super + Shift + W`) y `power-menu` (`Super + Escape`) estilizados en Cupertino Obsidian.
- **Waybar esencial (`24 px`):** Solo workspaces, reloj/calendario, red, volumen, batería y energía — sin `tray`, `mpris`, `bluetooth` ni polling innecesario.
- **Mako tipográfico (`icons = 0`) y Fish instantáneo:** Notificaciones limpias sin iconos, `foot --server` sin parpadeo (`1500` líneas) y terminal al instante sin `fastfetch` automático.

---

## Sistema de Diseño

<div align="center">
  <img src="./assets/palette.svg" alt="Paleta de colores Cupertino Obsidian" width="100%" />
</div>

---

## Instalación Rápida

> [!IMPORTANT]
> Se crea un respaldo automático de tus configuraciones actuales en `~/.config/backups_cupertino_minimal_<fecha>`.

```bash
git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# Desplegar configuraciones y scripts
./install.sh

# Desplegar configuraciones + instalar paquetes ligeros de Arch
./install.sh --packages

# Stack completo opcional (Firefox low-RAM, VS Code, Vesktop, Neovim y ZRAM)
./install.sh --packages --all --system-ram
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
    <td><code>Super + N</code> / <code>M</code></td>
    <td>Menú rápido en Rofi (<code>0 MB</code> reposo)</td>
  </tr>
  <tr>
    <td><code>Super + D</code></td>
    <td>Lanzador de apps (<code>rofi</code>)</td>
    <td><code>Super + Shift + W</code></td>
    <td>Selector Wi-Fi (<code>wifi-menu</code>)</td>
  </tr>
  <tr>
    <td><code>Super + B</code> / <code>E</code> / <code>Y</code></td>
    <td>Firefox / Thunar / Yazi</td>
    <td><code>Super + Shift + M</code></td>
    <td>Selector de pantallas</td>
  </tr>
  <tr>
    <td><code>Super + L</code></td>
    <td>Bloquear pantalla (<code>hyprlock</code>)</td>
    <td><code>Super + Escape</code></td>
    <td>Menú de energía en Rofi</td>
  </tr>
  <tr>
    <td><code>Super + C</code> / <code>F</code></td>
    <td>Cerrar / Pantalla completa</td>
    <td><code>Super + V</code> / <code>W</code></td>
    <td>Flotante / Fijar ventana</td>
  </tr>
</table>

---

<div align="center">

**MIT / Uso libre para compartir, adaptar y modificar.** &middot; Creado por [@4ndr3s-00](https://github.com/4ndr3s-00)

</div>
