if status is-interactive
    set fish_greeting

    if command -v starship &>/dev/null
        starship init fish | source
    end

    alias celar "printf '\033[2J\033[3J\033[1;1H'"
    alias claer "printf '\033[2J\033[3J\033[1;1H'"
    if command -v eza &>/dev/null
        alias ls 'eza --icons'
    end

    # FZF Cupertino Obsidian Palette
    set -gx FZF_DEFAULT_OPTS "--color=bg+:#181A20,bg:-1,spinner:#FF3B30,hl:#FF3B30 --color=fg:#A1A1AA,header:#6E6E73,info:#FF3B30,pointer:#FF3B30 --color=marker:#FF3B30,fg+:#F5F5F7,prompt:#FF3B30,hl+:#FF3B30 --border=rounded --border-label='' --prompt='❯ ' --pointer='▸'"
end

fish_add_path $HOME/.local/bin
fish_add_path $HOME/.npm-global/bin
