# Cupertino Obsidian (Red Edition) — Rama `minimal`

Edición enfocada en **PCs de bajo rendimiento (4–8 GB RAM)** y usuarios que buscan **minimalismo casi extremo** sin sacrificar la identidad visual de Cupertino Obsidian (`#0B0C0F` + `#FF3B30`).

---

## Ramas disponibles en este repositorio

| Rama | Perfil objetivo | Consumo estimado (escritorio) | Enfoque |
| :--- | :--- | :--- | :--- |
| [`main`](../../tree/main) | PCs modernos (>= 8 GB RAM) | ~100–120 MB | Experiencia completa: blur 2 pasadas, sombras, Control Center GTK4, `desktop-cava`, `awww` |
| **`minimal`** *(esta rama)* | Bajo rendimiento / Minimalismo extremo (4–8 GB RAM) | ~50–65 MB | 0 ruido visual, sin sombras ni Python/GTK4, `swaybg`, Waybar esencial, menús Rofi `0 MB` en reposo |
| [`ultra-low`](../../tree/ultra-low) | Ultrabajo rendimiento (<= 4 GB RAM) | ~25–40 MB *(o ~12–18 MB sin barra)* | Sin blur/animaciones (ahorra ~80–150 MB en iGPU), `fuzzel`, prompt Fish nativo, kit ZRAM + `earlyoom` |

---

## Qué cambia en `minimal` respecto a `main`

- **Compositor (`hyprland.lua`):**
  - `misc.vfr = true` (Variable Frame Rate: GPU en reposo cuando la pantalla está estática).
  - **Sin sombras ni `dim_inactive`** y ventanas sólidas (`opacity = 1.0`, excepto `foot` al `0.94`) para cero sobre-dibujo y máxima nitidez.
  - Blur ligero de **1 sola pasada** exclusivo en capas UI (`waybar`, `rofi`, `mako`) y animaciones rápidas sin rebotes.
  - Borde activo sutil con acento carmesí (`#FF3B30`) para foco inmediato sin distracciones.
- **Sin daemons pesados:**
  - Reemplaza `awww-daemon` por **`swaybg`** (~3 MB estático, con soporte para lienzo sólido `#0B0C0F`).
  - Elimina `desktop-cava`, `neowall`, `swayosd`, `wlogout` y las apps GTK4/Python (`control-center`, `wifi-panel`).
  - En su lugar incluye menús instantáneos en Rofi (**0 MB en reposo**): `quick-menu` (`Super + N`), `wifi-menu` (`Super + Shift + W`) y `power-menu` (`Super + Escape`).
- **Waybar minimalista (`24 px`):** Solo workspaces, reloj con calendario, red, volumen, batería y botón de energía. Sin `tray`, `mpris`, `bluetooth` ni polling innecesario.
- **Mako tipográfico (`icons = 0`):** Notificaciones y OSD de brillo/volumen ultracompactos.
- **Shell instantánea:** `foot --server` sin parpadeo de cursor (`1500` líneas de scrollback) y `fish` sin ejecución automática de `fastfetch`.

---

## Instalación rápida

```bash
git clone -b minimal https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# Instalar configuraciones base (con respaldo automático en ~/.config/)
./install.sh

# Instalar configuraciones + paquetes ligeros (Arch Linux)
./install.sh --packages

# Incluir temas opcionales (Firefox low-RAM, VS Code, Vesktop, Neovim) + tuning ZRAM
./install.sh --packages --all --system-ram
```

> Si usas Fish shell, también puedes ejecutar `./install.fish` con las mismas opciones.

---

## Atajos principales (`Super`)

| Atajo | Acción |
| :--- | :--- |
| `Super + T` | Terminal (`footclient`) |
| `Super + D` | Lanzador de apps (`rofi`) |
| `Super + N` / `Super + M` | Menú rápido de control (`quick-menu` en Rofi) |
| `Super + Shift + W` | Selector de redes Wi-Fi (`wifi-menu`) |
| `Super + Shift + M` | Selector de pantallas (`monitor-layout`) |
| `Super + Escape` | Menú de energía (`power-menu` en Rofi) |
| `Super + L` | Bloquear pantalla (`hyprlock`) |
| `Super + B` / `E` / `Y` | Firefox / Thunar / Yazi |
| `Super + C` / `F` / `V` / `W` | Cerrar / Fullscreen / Flotante / Pin |
