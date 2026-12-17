#!/usr/bin/env bash
# Cupertino Obsidian Minimal — Rofi Wallpaper Selector (swaybg)

wallDIR="${WALLPAPER_DIR:-$HOME/Pictures/Wallpapers}"
if [ ! -d "$wallDIR" ] && [ -d "$HOME/Desktop/Wallpapers" ]; then
  wallDIR="$HOME/Desktop/Wallpapers"
fi

if [ ! -d "$wallDIR" ]; then
  echo "Error: $wallDIR does not exist"
  exit 1
fi

mapfile -d '' PICS < <(find -L "$wallDIR" -type f \( \
  -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" -o -iname "*.webp" \) -print0)

if [ ${#PICS[@]} -eq 0 ]; then
  echo "No images found in $wallDIR"
  exit 1
fi

if [ $# -ge 1 ]; then
  selected_text="$*"

  if [ "$selected_text" = ". solid obsidian (#0B0C0F)" ]; then
    "$HOME/.local/bin/set-wallpaper" --solid
    exit 0
  elif [ "$selected_text" = ". random" ]; then
    selected_file="${PICS[$((RANDOM % ${#PICS[@]}))]}"
  else
    selected_file=$(find "$wallDIR" -iname "$selected_text" -print -quit 2>/dev/null)
    if [ -z "$selected_file" ]; then
      selected_file=$(find "$wallDIR" -iname "${selected_text%.*}.*" -print -quit 2>/dev/null)
    fi
  fi

  if [ -n "$selected_file" ] && [ -f "$selected_file" ]; then
    "$HOME/.local/bin/set-wallpaper" "$selected_file"
  fi
  exit 0
fi

printf "%s\n" ". solid obsidian (#0B0C0F)"
RANDOM_PIC="${PICS[$((RANDOM % ${#PICS[@]}))]}"
printf "%s\x00icon\x1f%s\n" ". random" "$RANDOM_PIC"

for pic_path in "${PICS[@]}"; do
  pic_name=$(basename "$pic_path")
  printf "%s\x00icon\x1f%s\n" "$pic_name" "$pic_path"
done
