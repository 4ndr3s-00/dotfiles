function fish_prompt
    set -l last_status $status
    set -l cwd (prompt_pwd)

    set_color F5F5F7 --bold
    echo -n "$cwd"

    set -l git_branch (command git symbolic-ref --short HEAD 2>/dev/null)
    if test -n "$git_branch"
        set_color A1A1AA
        echo -n " ($git_branch)"
    end

    if test $last_status -eq 0
        set_color FF3B30 --bold
    else
        set_color FF453A --bold
    end
    echo -n " ❯ "
    set_color normal
end
