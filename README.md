# Cupertino Obsidian (Red Edition) — Rama `ultra-low` (<= 4 GB RAM)

Edición diseñada específicamente para **PCs de ultrabajo rendimiento con 2–4 GB de RAM** que quieren conservar intacta la identidad visual **Cupertino Obsidian (Red Edition)** (`#0B0C0F`, `#13151B`, bordes especulares `1 px`, esquinas redondeadas, `Inter` + `JetBrainsMono Nerd Font`, acento `#FF3B30`) reduciendo al máximo la memoria RAM del sistema y la VRAM compartida de la GPU integrada.

---

## Ramas disponibles en este repositorio

| Rama | Perfil objetivo | Consumo estimado (escritorio) | Enfoque |
| :--- | :--- | :--- | :--- |
| [`main`](../../tree/main) | PCs modernos (>= 8 GB RAM) | ~100–120 MB | Experiencia completa: blur 2 pasadas, sombras, Control Center GTK4, `desktop-cava`, `awww` |
| [`minimal`](../../tree/minimal) | Bajo rendimiento / Minimalismo extremo (4–8 GB RAM) | ~50–65 MB | 0 ruido visual, sin sombras ni Python/GTK4, `swaybg`, Waybar esencial, menús Rofi `0 MB` en reposo |
| **`ultra-low`** *(esta rama)* | **Ultrabajo rendimiento (<= 4 GB RAM)** | **~25–40 MB** *(o **~12–18 MB** sin barra)* | **0 blur / 0 sombras / 0 animaciones** (ahorra ~80–150 MB en iGPU), `fuzzel`, Fish nativo, modo barra `0 MB` + HUD, kit ZRAM + `earlyoom` |

---

## Cómo mantiene el estilo consumiendo mínima RAM

1. **Ahorro masivo de RAM compartida en iGPU (~80–150 MB):**
   - En laptops de <= 4 GB, la GPU integrada comparte la memoria RAM principal. Desactivar `blur`, `shadow` y `animations` en `hyprland.lua` elimina buffers offscreen (FBOs) por ventana y capa.
   - El estilo Cupertino Obsidian se mantiene intacto mediante **superficies de grafito sólido** (`#0B0C0F` / `#0E0F14` / `#13151B`), **bordes especulares de `1 px`** (`#272930`), **esquinas redondeadas (`8 px`)** y **acento carmesí `#FF3B30`** en foco activo.
   - `misc.vfr = true`, `misc.disable_autoreload = true` y `render.direct_scanout = 1` reducen ciclos de CPU y copias de compositor en pantalla completa.
2. **Launcher y menús en C puro (`fuzzel` en lugar de Rofi/GTK):**
   - `fuzzel` (repos oficiales de Arch) usa **~5 MB al abrirse y 0 MB en reposo**, con estética idéntica (`#0E0F14`, bordes `#272930`, selección `#281416`, acento `#FF3B30`).
   - Todos los menús (`quick-menu`, `wifi-menu`, `power-menu`, `wallpaper-selector`, `monitor-layout`) corren con `fuzzel --dmenu` (cero Python, cero GTK4, cero procesos residentes).
3. **Barra bajo demanda (`Super + Shift + B`) + HUD instantáneo (`Super + I`):**
   - Waybar ultra-ligera (`22 px`, sólido, sin transiciones CSS, con indicador de RAM en vivo que cambia a `#FF3B30` si supera 85%).
   - Cuando necesites liberar ~35–45 MB extra para el navegador o compilar, pulsa **`Super + Shift + B`** para cerrar Waybar por completo (**0 MB**) y consulta hora, RAM, volumen, batería y Wi-Fi en cualquier momento con **`Super + I`** mediante un HUD instantáneo en `mako`.
4. **Prompt nativo de Fish (0 KB extra) y `foot` sólido:**
   - Elimina `starship` y `fastfetch` automático: incluye `fish_prompt.fish` nativo con la misma paleta (`#F5F5F7` + `#FF3B30` `❯`), sin lanzar binarios externos en cada comando.
   - `foot --server` con `alpha = 1.0`, sin parpadeo y scrollback de `1000` líneas.
5. **Fondo de pantalla `0 MB` opcional:**
   - Por defecto usa el lienzo sólido nativo de Hyprland (`#0B0C0F` = **0 MB** de daemon), y si eliges una imagen en `wallpaper-selector`, usa `swaybg` (~3 MB).
6. **Kit de Supervivencia para <= 4 GB RAM (`--system-ram`):**
   - **`zram-generator`** (`zstd`, `zram-size = ram`): convierte 4 GB físicos en ~6–7 GB útiles comprimidos en memoria.
   - **`sysctl` óptimo para ZRAM** (`vm.swappiness = 180`, `vm.page-cluster = 0`, `vm.watermark_boost_factor = 0`).
   - **`journald` en RAM limitado a `8 MB`**.
   - **`earlyoom`** configurado para evitar congelamientos totales si una pestaña del navegador se desborda (protegiendo `Hyprland`, `foot` y `fish`).
   - **Firefox `user.js` extremo** (`--firefox`): 1 proceso de contenido, descarga de pestañas inactivas a los 60 s y caché en RAM acotada a 32 MB.

---

## Instalación rápida (cero paquetes AUR obligatorios)

```bash
git clone -b ultra-low https://github.com/4ndr3s-00/dotfiles.git ~/dotfiles
cd ~/dotfiles

# Recomendado para <= 4 GB RAM: paquetes oficiales + configuraciones + ZRAM/earlyoom + Firefox ultra-low
./install.sh --packages --system-ram --firefox

# O solo desplegar las configuraciones (con respaldo automático en ~/.config/)
./install.sh
```

> Si usas Fish shell, también puedes ejecutar `./install.fish` con las mismas banderas.

---

## Atajos principales (`Super`)

| Atajo | Acción |
| :--- | :--- |
| `Super + T` | Terminal (`footclient`) |
| `Super + D` | Lanzador de apps (`fuzzel`) |
| `Super + Shift + B` | **Ocultar / mostrar Waybar** (libera ~35–45 MB al instante) |
| `Super + I` | **HUD rápido en Mako** (hora, RAM, volumen, batería, Wi-Fi — 0 MB residentes) |
| `Super + N` / `Super + M` | Menú de control rápido (`quick-menu` en Fuzzel) |
| `Super + Shift + W` | Selector de Wi-Fi (`wifi-menu` en Fuzzel) |
| `Super + Shift + M` | Selector de pantallas (`monitor-layout` en Fuzzel) |
| `Super + Escape` | Menú de energía (`power-menu` en Fuzzel) |
| `Super + L` | Bloquear pantalla (`hyprlock` 0-blur) |
| `Super + Shift + R` | Recargar `hyprland.lua` manualmente (`autoreload` desactivado) |
| `Super + E` / `Super + Y` | Gestor de archivos en terminal (`yazi`) |
| `Super + B` | Navegador (`firefox`) |
| `Super + C` / `F` / `V` / `W` | Cerrar / Fullscreen / Flotante / Pin |
