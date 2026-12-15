#!/usr/bin/env bash

wallDIR="${WALLPAPER_DIR:-$HOME/Pictures/Wallpapers}"
if [ ! -d "$wallDIR" ] && [ -d "$HOME/Desktop/Wallpapers" ]; then
  wallDIR="$HOME/Desktop/Wallpapers"
fi

if [ ! -d "$wallDIR" ]; then
  echo "Error: $wallDIR does not exist"
  exit 1
fi

mapfile -d '' PICS < <(find -L "$wallDIR" -type f \( \
  -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.gif" -o \
  -iname "*.bmp" -o -iname "*.tiff" -o -iname "*.webp" -o -iname "*.avif" \) -print0)

if [ ${#PICS[@]} -eq 0 ]; then
  echo "No images found in $wallDIR"
  exit 1
fi

if [ $# -ge 1 ]; then
  selected_text="$*"

  if [ "$selected_text" = ". random" ]; then
    selected_file="${PICS[$((RANDOM % ${#PICS[@]}))]}"
  else
    selected_file=$(find "$wallDIR" -iname "$selected_text" -print -quit 2>/dev/null)
    if [ -z "$selected_file" ]; then
      selected_file=$(find "$wallDIR" -iname "${selected_text%.*}.*" -print -quit 2>/dev/null)
    fi
  fi

  if [ -n "$selected_file" ] && [ -f "$selected_file" ]; then
    awww img "$selected_file" --transition-bezier .22,1,.36,1 --transition-type grow --transition-duration 0.35 --transition-fps 60 --invert-y &
    mkdir -p "$HOME/.cache"
    echo "$selected_file" > "$HOME/.cache/current_wallpaper"
    ln -sf "$selected_file" "$HOME/.config/hypr/current_wallpaper"
    cp "$selected_file" /usr/share/sddm/themes/Corners/assets/background.png 2>/dev/null || true
    cp "$selected_file" /usr/share/sddm/themes/Corners/backgrounds/bg.png 2>/dev/null || true
    pkill -SIGUSR1 -f 'desktop-cava' 2>/dev/null || true
    notify-send "Wallpaper" "$(basename "$selected_file")"
  fi
  exit 0
fi

RANDOM_PIC="${PICS[$((RANDOM % ${#PICS[@]}))]}"
printf "%s\x00icon\x1f%s\n" ". random" "$RANDOM_PIC"

for pic_path in "${PICS[@]}"; do
  pic_name=$(basename "$pic_path")
  printf "%s\x00icon\x1f%s\n" "$pic_name" "$pic_path"
done
