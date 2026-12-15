#!/usr/bin/env bash
# ==============================================================================
# Cupertino Obsidian (Red Edition) — Portable Installer
# Arch Linux + Hyprland (Lua) + Waybar + Mako + Foot + Fish + GTK4 Control Center
# ==============================================================================
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TS="$(date +%Y%m%d_%H%M%S)"
BACKUP_DIR="$HOME/.config/backups_cupertino_obsidian_$TS"

WITH_PACKAGES=false
WITH_FIREFOX=false
WITH_VSCODE=false
WITH_VESKTOP=false
WITH_NVIM=false
WITH_SYSTEM_RAM=false

usage() {
    cat <<EOF
Uso: ./install.sh [opciones]

Opciones:
  --packages       Instala dependencias base con pacman y yay/paru (Arch Linux)
  --firefox        Aplica optimización user.js y tema Safari Obsidian (userChrome.css)
  --vscode         Instala el tema Cupertino Obsidian (Red) en VS Code + flags Wayland
  --vesktop        Instala el tema Cupertino Obsidian y flags Wayland para Vesktop
  --nvim           Copia la configuración de Neovim
  --system-ram     Aplica optimizaciones opcionales de ZRAM y journald (requiere sudo)
  --all            Activa --firefox --vscode --vesktop --nvim
  -h, --help       Muestra esta ayuda
EOF
}

for arg in "$@"; do
    case "$arg" in
        --packages)   WITH_PACKAGES=true ;;
        --firefox)    WITH_FIREFOX=true ;;
        --vscode)     WITH_VSCODE=true ;;
        --vesktop)    WITH_VESKTOP=true ;;
        --nvim)       WITH_NVIM=true ;;
        --system-ram) WITH_SYSTEM_RAM=true ;;
        --all)
            WITH_FIREFOX=true
            WITH_VSCODE=true
            WITH_VESKTOP=true
            WITH_NVIM=true
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "Opción desconocida: $arg" >&2
            usage
            exit 1
            ;;
    esac
done

install_packages() {
    echo ">>> Instalando paquetes oficiales con pacman..."
    local official_pkgs=(
        hyprland hyprlock hypridle hyprsunset
        waybar mako rofi foot fish starship fastfetch
        btop yazi eza fzf jq
        thunar pavucontrol wireplumber brightnessctl playerctl
        networkmanager network-manager-applet blueman wlr-randr
        inter-font ttf-jetbrains-mono-nerd
        gtk4 libadwaita python-gobject python-cairo
        qt5ct qt6ct kvantum
        cava libnotify
    )
    sudo pacman -S --needed --noconfirm "${official_pkgs[@]}"

    local aur_helper=""
    if command -v paru >/dev/null 2>&1; then
        aur_helper="paru"
    elif command -v yay >/dev/null 2>&1; then
        aur_helper="yay"
    fi

    if [ -n "$aur_helper" ]; then
        echo ">>> Instalando paquetes AUR con $aur_helper..."
        "$aur_helper" -S --needed --noconfirm \
            wlogout swayosd-git awww adw-gtk-theme whitesur-icon-theme
    else
        echo ">>> Aviso: No se detectó yay ni paru. Instala manualmente los paquetes AUR:"
        echo "    wlogout swayosd-git awww adw-gtk-theme whitesur-icon-theme"
    fi
}

if [ "$WITH_PACKAGES" = true ]; then
    install_packages
fi

echo ">>> Creando respaldo de configuraciones existentes en: $BACKUP_DIR"
mkdir -p "$BACKUP_DIR"
for dir in hypr waybar mako rofi foot fish fastfetch wlogout gtk-3.0 gtk-4.0 swayosd neowall qt5ct qt6ct yazi; do
    if [ -e "$HOME/.config/$dir" ]; then
        cp -a "$HOME/.config/$dir" "$BACKUP_DIR/"
    fi
done
if [ -f "$HOME/.config/starship.toml" ]; then
    cp -a "$HOME/.config/starship.toml" "$BACKUP_DIR/"
fi

echo ">>> Desplegando configuraciones de escritorio..."
mkdir -p \
    "$HOME/.config/hypr" \
    "$HOME/.config/waybar" \
    "$HOME/.config/mako" \
    "$HOME/.config/rofi/scripts" \
    "$HOME/.config/foot" \
    "$HOME/.config/fish" \
    "$HOME/.config/fastfetch" \
    "$HOME/.config/wlogout" \
    "$HOME/.config/gtk-3.0" \
    "$HOME/.config/gtk-4.0" \
    "$HOME/.config/btop/themes" \
    "$HOME/.config/yazi" \
    "$HOME/.config/qt5ct/colors" \
    "$HOME/.config/qt6ct/colors" \
    "$HOME/.config/swayosd" \
    "$HOME/.config/neowall/shaders" \
    "$HOME/.local/bin"

cp "$REPO_DIR/configs/hypr/hyprland.lua" "$HOME/.config/hypr/hyprland.lua"
cp "$REPO_DIR/configs/hypr/hyprlock.conf" "$HOME/.config/hypr/hyprlock.conf"
cp "$REPO_DIR/configs/hypr/hypridle.conf" "$HOME/.config/hypr/hypridle.conf"
cp "$REPO_DIR/configs/waybar/config.jsonc" "$HOME/.config/waybar/config.jsonc"
cp "$REPO_DIR/configs/waybar/style.css" "$HOME/.config/waybar/style.css"
cp "$REPO_DIR/configs/waybar/cava.conf" "$HOME/.config/waybar/cava.conf"
cp "$REPO_DIR/configs/mako/config" "$HOME/.config/mako/config"
cp "$REPO_DIR/configs/rofi/config.rasi" "$HOME/.config/rofi/config.rasi"
cp "$REPO_DIR/configs/rofi/wallpaper-selector.sh" "$HOME/.config/rofi/scripts/wallpaper-selector.sh"
chmod +x "$HOME/.config/rofi/scripts/wallpaper-selector.sh"
cp "$REPO_DIR/configs/wlogout/style.css" "$HOME/.config/wlogout/style.css"
cp "$REPO_DIR/configs/foot/foot.ini" "$HOME/.config/foot/foot.ini"
cp "$REPO_DIR/configs/fish/config.fish" "$HOME/.config/fish/config.fish"
cp "$REPO_DIR/configs/starship/starship.toml" "$HOME/.config/starship.toml"
cp "$REPO_DIR/configs/fastfetch/config.jsonc" "$HOME/.config/fastfetch/config.jsonc"
cp "$REPO_DIR/configs/gtk-3.0/settings.ini" "$HOME/.config/gtk-3.0/settings.ini"
cp "$REPO_DIR/configs/gtk-3.0/gtk.css" "$HOME/.config/gtk-3.0/gtk.css"

if [ -L "$HOME/.config/gtk-4.0" ]; then
    rm "$HOME/.config/gtk-4.0"
    mkdir -p "$HOME/.config/gtk-4.0"
fi
cp "$REPO_DIR/configs/gtk-4.0/gtk.css" "$HOME/.config/gtk-4.0/gtk.css"

cp "$REPO_DIR/configs/btop/cupertino-obsidian.theme" "$HOME/.config/btop/themes/cupertino-obsidian.theme"
if [ -f "$HOME/.config/btop/btop.conf" ]; then
    sed -i "s|^color_theme = .*|color_theme = \"$HOME/.config/btop/themes/cupertino-obsidian.theme\"|" "$HOME/.config/btop/btop.conf"
fi

cp "$REPO_DIR/configs/yazi/theme.toml" "$HOME/.config/yazi/theme.toml"

cp "$REPO_DIR/configs/qt6ct/CupertinoObsidian.conf" "$HOME/.config/qt6ct/colors/CupertinoObsidian.conf"
cp "$REPO_DIR/configs/qt6ct/CupertinoObsidian.conf" "$HOME/.config/qt5ct/colors/CupertinoObsidian.conf"
sed "s|__HOME__|$HOME|g" "$REPO_DIR/configs/qt6ct/qt6ct.conf" > "$HOME/.config/qt6ct/qt6ct.conf"
sed "s|__HOME__|$HOME|g; s|qt6ct|qt5ct|g" "$REPO_DIR/configs/qt6ct/qt6ct.conf" > "$HOME/.config/qt5ct/qt5ct.conf"

cp "$REPO_DIR/configs/swayosd/style.css" "$HOME/.config/swayosd/style.css"
cp "$REPO_DIR/configs/neowall/config.vibe" "$HOME/.config/neowall/config.vibe"
cp "$REPO_DIR/configs/neowall/shaders/"*.glsl "$HOME/.config/neowall/shaders/"

echo ">>> Instalando aplicaciones GTK4 y scripts en ~/.local/bin..."
cp "$REPO_DIR/apps/control-center/control-center.py" "$HOME/.local/bin/control-center"
cp "$REPO_DIR/apps/wifi-panel/wifi-panel.py" "$HOME/.local/bin/wifi-menu"
cp "$REPO_DIR/apps/desktop-cava/desktop-cava.py" "$HOME/.local/bin/desktop-cava"
cp "$REPO_DIR/scripts/osd-control" "$HOME/.local/bin/osd-control"
cp "$REPO_DIR/scripts/toggle-pin-float" "$HOME/.local/bin/toggle-pin-float"
cp "$REPO_DIR/scripts/waybar-cava" "$HOME/.local/bin/waybar-cava"
cp "$REPO_DIR/scripts/afk-mode" "$HOME/.local/bin/afk-mode"
cp "$REPO_DIR/scripts/monitor-layout" "$HOME/.local/bin/monitor-layout"
chmod +x \
    "$HOME/.local/bin/control-center" \
    "$HOME/.local/bin/wifi-menu" \
    "$HOME/.local/bin/desktop-cava" \
    "$HOME/.local/bin/osd-control" \
    "$HOME/.local/bin/toggle-pin-float" \
    "$HOME/.local/bin/waybar-cava" \
    "$HOME/.local/bin/afk-mode" \
    "$HOME/.local/bin/monitor-layout"

if [ "$WITH_NVIM" = true ]; then
    echo ">>> Instalando configuración de Neovim..."
    [ -e "$HOME/.config/nvim" ] && cp -a "$HOME/.config/nvim" "$BACKUP_DIR/"
    mkdir -p "$HOME/.config/nvim"
    cp -r "$REPO_DIR/configs/nvim/"* "$HOME/.config/nvim/"
fi

if [ "$WITH_VSCODE" = true ]; then
    echo ">>> Instalando tema Cupertino Obsidian (Red) en VS Code y flags Wayland..."
    mkdir -p "$HOME/.vscode/extensions/4ndr3s-00.cupertino-obsidian-theme-1.0.0"
    cp -r "$REPO_DIR/configs/vscode/cupertino-obsidian-theme/"* "$HOME/.vscode/extensions/4ndr3s-00.cupertino-obsidian-theme-1.0.0/"
    printf -- "--enable-features=UseOzonePlatform\n--ozone-platform=wayland\n--enable-wayland-ime\n" > "$HOME/.config/code-flags.conf"
fi

if [ "$WITH_VESKTOP" = true ]; then
    echo ">>> Instalando tema Cupertino Obsidian en Vesktop..."
    mkdir -p "$HOME/.config/vesktop/themes"
    cp "$REPO_DIR/configs/vesktop/cupertino-obsidian.theme.css" "$HOME/.config/vesktop/themes/cupertino-obsidian.theme.css"
    cp "$REPO_DIR/configs/vesktop/vesktop-flags.conf" "$HOME/.config/vesktop-flags.conf"
fi

if [ "$WITH_FIREFOX" = true ]; then
    echo ">>> Buscando perfil de Firefox..."
    FF_PROF=""
    for base in "$HOME/.mozilla/firefox" "$HOME/.config/mozilla/firefox"; do
        if [ -d "$base" ]; then
            FF_PROF="$(find "$base" -maxdepth 1 -type d -name '*.default-release' | head -n 1 || true)"
            [ -n "$FF_PROF" ] && break
        fi
    done
    if [ -n "$FF_PROF" ] && [ -d "$FF_PROF" ]; then
        echo ">>> Aplicando user.js y userChrome.css en $FF_PROF..."
        mkdir -p "$FF_PROF/chrome"
        cp "$REPO_DIR/configs/firefox/user.js" "$FF_PROF/user.js"
        cp "$REPO_DIR/configs/firefox/userChrome.css" "$FF_PROF/chrome/userChrome.css"
    else
        echo ">>> Aviso: No se encontró un perfil *.default-release de Firefox."
    fi
fi

if [ "$WITH_SYSTEM_RAM" = true ]; then
    echo ">>> Aplicando tuning opcional de ZRAM y journald..."
    sudo install -Dm644 "$REPO_DIR/configs/system/99-zram-tuning.conf" /etc/sysctl.d/99-zram-tuning.conf
    sudo install -Dm644 "$REPO_DIR/configs/system/00-journald-ram.conf" /etc/systemd/journald.conf.d/00-journald-ram.conf
    sudo sysctl --system >/dev/null
    sudo systemctl restart systemd-journald
fi

if [ -n "${HYPRLAND_INSTANCE_SIGNATURE:-}" ]; then
    echo ">>> Recargando daemons ligeros en la sesión actual de Hyprland..."
    pkill waybar 2>/dev/null || true
    pkill mako 2>/dev/null || true
    pkill foot 2>/dev/null || true
    setsid -f foot --server >/dev/null 2>&1
    setsid -f mako >/dev/null 2>&1
    setsid -f waybar >/dev/null 2>&1
    hyprctl reload >/dev/null 2>&1 || true
fi

echo ""
echo ">>> Instalación completada."
echo ">>> Respaldo anterior guardado en: $BACKUP_DIR"
echo ">>> Consejo: Crea ~/Pictures/Wallpapers y ajusta kb_layout en ~/.config/hypr/hyprland.lua si usas otro teclado."
