#!/usr/bin/env bash
# ==============================================================================
# Cupertino Obsidian (Red Edition) — Ultra-Low RAM Branch Installer (<= 4 GB RAM)
# Arch Linux + Hyprland (0 blur/shadows/anim) + Fuzzel + Native Fish + ZRAM Kit
# ==============================================================================
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TS="$(date +%Y%m%d_%H%M%S)"
BACKUP_DIR="$HOME/.config/backups_cupertino_ultralow_$TS"

WITH_PACKAGES=false
WITH_FIREFOX=false
WITH_VSCODE=false
WITH_VESKTOP=false
WITH_NVIM=false
WITH_SYSTEM_RAM=false

usage() {
    cat <<EOF
Uso: ./install.sh [opciones]

Opciones (rama ultra-low para <= 4 GB RAM):
  --packages       Instala dependencias ultra-ligeras desde repos oficiales (0 AUR obligatorio)
  --firefox        Aplica perfil extremo <= 4 GB RAM (user.js) + tema Safari Obsidian
  --vscode         Instala el tema Cupertino Obsidian (Red) en VS Code + flags Wayland
  --vesktop        Instala el tema Cupertino Obsidian y flags Wayland para Vesktop
  --nvim           Copia la configuración de Neovim
  --system-ram     RECOMENDADO en <= 4 GB: Instala zram-generator (zstd), sysctl, journald 8M y earlyoom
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
    echo ">>> Instalando paquetes ultra-ligeros (repos oficiales de Arch)..."
    local official_pkgs=(
        hyprland hyprlock hypridle hyprsunset
        waybar mako fuzzel foot fish swaybg
        btop yazi eza fzf jq
        wireplumber brightnessctl networkmanager wlr-randr
        inter-font ttf-jetbrains-mono-nerd
        qt5ct qt6ct kvantum libnotify
        zram-generator earlyoom
    )
    sudo pacman -S --needed --noconfirm "${official_pkgs[@]}"
}

if [ "$WITH_PACKAGES" = true ]; then
    install_packages
fi

echo ">>> Creando respaldo de configuraciones existentes en: $BACKUP_DIR"
mkdir -p "$BACKUP_DIR"
for dir in hypr waybar mako fuzzel foot fish gtk-3.0 gtk-4.0 qt5ct qt6ct yazi; do
    if [ -e "$HOME/.config/$dir" ]; then
        cp -a "$HOME/.config/$dir" "$BACKUP_DIR/"
    fi
done

echo ">>> Desplegando configuraciones ultra-low..."
mkdir -p \
    "$HOME/.config/hypr" \
    "$HOME/.config/waybar" \
    "$HOME/.config/mako" \
    "$HOME/.config/fuzzel" \
    "$HOME/.config/foot" \
    "$HOME/.config/fish/functions" \
    "$HOME/.config/gtk-3.0" \
    "$HOME/.config/gtk-4.0" \
    "$HOME/.config/btop/themes" \
    "$HOME/.config/yazi" \
    "$HOME/.config/qt5ct/colors" \
    "$HOME/.config/qt6ct/colors" \
    "$HOME/.local/bin"

cp "$REPO_DIR/configs/hypr/hyprland.lua" "$HOME/.config/hypr/hyprland.lua"
cp "$REPO_DIR/configs/hypr/hyprlock.conf" "$HOME/.config/hypr/hyprlock.conf"
cp "$REPO_DIR/configs/hypr/hypridle.conf" "$HOME/.config/hypr/hypridle.conf"
cp "$REPO_DIR/configs/waybar/config.jsonc" "$HOME/.config/waybar/config.jsonc"
cp "$REPO_DIR/configs/waybar/style.css" "$HOME/.config/waybar/style.css"
cp "$REPO_DIR/configs/mako/config" "$HOME/.config/mako/config"
cp "$REPO_DIR/configs/fuzzel/fuzzel.ini" "$HOME/.config/fuzzel/fuzzel.ini"
cp "$REPO_DIR/configs/foot/foot.ini" "$HOME/.config/foot/foot.ini"
cp "$REPO_DIR/configs/fish/config.fish" "$HOME/.config/fish/config.fish"
cp "$REPO_DIR/configs/fish/functions/fish_prompt.fish" "$HOME/.config/fish/functions/fish_prompt.fish"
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

echo ">>> Instalando scripts zero-RAM en ~/.local/bin..."
for script in toggle-bar system-hud set-wallpaper wallpaper-selector quick-menu power-menu wifi-menu osd-control toggle-pin-float afk-mode monitor-layout; do
    cp "$REPO_DIR/scripts/$script" "$HOME/.local/bin/$script"
    chmod +x "$HOME/.local/bin/$script"
done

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
        echo ">>> Aplicando perfil Firefox ultra-low (<= 4 GB RAM) en $FF_PROF..."
        mkdir -p "$FF_PROF/chrome"
        cp "$REPO_DIR/configs/firefox/user.js" "$FF_PROF/user.js"
        cp "$REPO_DIR/configs/firefox/userChrome.css" "$FF_PROF/chrome/userChrome.css"
    else
        echo ">>> Aviso: No se encontró un perfil *.default-release de Firefox."
    fi
fi

if [ "$WITH_SYSTEM_RAM" = true ]; then
    echo ">>> Aplicando Kit de Supervivencia RAM (<= 4 GB): ZRAM zstd + sysctl + journald 8M + earlyoom..."
    sudo install -Dm644 "$REPO_DIR/configs/system/zram-generator.conf" /etc/systemd/zram-generator.conf
    sudo install -Dm644 "$REPO_DIR/configs/system/99-zram-ultra-low.conf" /etc/sysctl.d/99-zram-ultra-low.conf
    sudo install -Dm644 "$REPO_DIR/configs/system/00-journald-ultra-low.conf" /etc/systemd/journald.conf.d/00-journald-ultra-low.conf
    sudo sysctl --system >/dev/null
    sudo systemctl daemon-reload
    sudo systemctl restart systemd-journald
    sudo systemctl start systemd-zram-setup@zram0.service 2>/dev/null || true

    if command -v earlyoom >/dev/null 2>&1; then
        sudo install -Dm644 "$REPO_DIR/configs/system/earlyoom.conf" /etc/default/earlyoom
        sudo systemctl enable --now earlyoom
    fi
fi

if [ -n "${HYPRLAND_INSTANCE_SIGNATURE:-}" ]; then
    echo ">>> Recargando sesión actual de Hyprland..."
    pkill awww-daemon 2>/dev/null || true
    pkill desktop-cava 2>/dev/null || true
    pkill waybar 2>/dev/null || true
    pkill mako 2>/dev/null || true
    pkill foot 2>/dev/null || true
    "$HOME/.local/bin/set-wallpaper" --restore
    setsid -f foot --server >/dev/null 2>&1
    setsid -f mako >/dev/null 2>&1
    setsid -f waybar >/dev/null 2>&1
    hyprctl reload >/dev/null 2>&1 || true
fi

echo ""
echo ">>> Instalación de rama ultra-low completada."
echo ">>> Respaldo anterior guardado en: $BACKUP_DIR"
echo ">>> Consejos <= 4 GB RAM:"
echo "    - Pulsa Super+Shift+B para apagar/encender Waybar (modo 0 MB de barra)."
echo "    - Pulsa Super+I para ver reloj, RAM, batería y Wi-Fi en el HUD instantáneo."
echo "    - Si editas hyprland.lua, recarga manualmente con Super+Shift+R (autoreload desactivado)."
