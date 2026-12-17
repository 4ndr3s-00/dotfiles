-- ==============================================================================
-- Hyprland (Lua) — Cupertino Obsidian: Ultra-Low RAM Edition (<= 4 GB RAM)
-- Zero blur, zero shadows, zero animations, VFR, direct scanout, solid obsidian
-- ==============================================================================

local mainMod = "SUPER"
local home = os.getenv("HOME")
local binDir = home .. "/.local/bin"
local terminal = "footclient"
local fileManager = "footclient -e yazi"
local menu = "fuzzel"
local browser = "firefox"

-- Monitors configuration persistence
pcall(dofile, home .. "/.config/hypr/monitors.lua")

-- Universal fallback for any display
hl.monitor({
    output = "",
    mode = "preferred",
    position = "auto-right",
    scale = 1.0,
})

hl.env("XCURSOR_THEME", "DMZ-Black")
hl.env("XCURSOR_SIZE", "14")
hl.env("LD_LIBRARY_PATH", home .. "/.local/lib")
hl.env("GTK_THEME", "adw-gtk3-dark")

hl.on("hyprland.start", function()
    hl.exec_cmd("hyprctl setcursor DMZ-Black 14")
    hl.exec_cmd(binDir .. "/set-wallpaper --restore")
    hl.exec_cmd("foot --server")
    hl.exec_cmd("waybar")
    hl.exec_cmd("mako")
    hl.exec_cmd("hypridle")
end)

hl.config({
    input = {
        kb_layout = "latam", -- Change to your keyboard layout (e.g. "us", "es", "latam")
        kb_variant = "",
        follow_mouse = 1,
        touchpad = {
            natural_scroll = true,
        },
        sensitivity = 0,
    },
})

hl.config({
    general = {
        gaps_in = 3,
        gaps_out = 4,
        border_size = 1,
        col = {
            active_border = "rgba(ff3b30cc)",
            inactive_border = "rgba(272930ff)",
        },
        layout = "dwindle",
        resize_on_border = true,
    },
})

-- Zero blur + zero shadows saves ~80-150 MB of shared GPU framebuffer RAM on iGPUs
-- Cupertino Obsidian style is preserved via solid obsidian surfaces, 1px specular borders, rounding & #FF3B30 accents
hl.config({
    decoration = {
        rounding = 8,
        active_opacity = 1.0,
        fullscreen_opacity = 1.0,
        inactive_opacity = 1.0,
        dim_inactive = false,
        shadow = {
            enabled = false,
        },
        blur = {
            enabled = false,
        },
    },
})

hl.config({
    animations = {
        enabled = false,
    },
})

hl.config({
    dwindle = {
        preserve_split = true,
    },
})

hl.config({
    misc = {
        vfr = true,
        disable_hyprland_logo = true,
        disable_splash_rendering = true,
        disable_autoreload = true,
        background_color = "0x0B0C0F",
    },
})

hl.config({
    render = {
        direct_scanout = 1,
    },
})

hl.config({
    binds = {
        allow_pin_fullscreen = true,
    },
})

-- Keybinds
hl.bind(mainMod .. " + T", hl.dsp.exec_cmd(terminal))
hl.bind(mainMod .. " + D", hl.dsp.exec_cmd(menu))
hl.bind(mainMod .. " + B", hl.dsp.exec_cmd(browser))
hl.bind(mainMod .. " + E", hl.dsp.exec_cmd(fileManager))
hl.bind(mainMod .. " + Y", hl.dsp.exec_cmd("footclient -e yazi"))
hl.bind(mainMod .. " + C", hl.dsp.window.close())
hl.bind(mainMod .. " + F", hl.dsp.window.fullscreen())
hl.bind(mainMod .. " + V", hl.dsp.window.float({ action = "toggle" }))
hl.bind(mainMod .. " + W", hl.dsp.exec_cmd(binDir .. "/toggle-pin-float"))
hl.bind(mainMod .. " + SHIFT + E", hl.dsp.exit())
hl.bind(mainMod .. " + SHIFT + R", hl.dsp.exec_cmd("hyprctl reload"))

hl.bind(mainMod .. " + left",  hl.dsp.focus({ direction = "left" }))
hl.bind(mainMod .. " + right", hl.dsp.focus({ direction = "right" }))
hl.bind(mainMod .. " + up",    hl.dsp.focus({ direction = "up" }))
hl.bind(mainMod .. " + down",  hl.dsp.focus({ direction = "down" }))

hl.bind(mainMod .. " + SHIFT + left",  hl.dsp.exec_cmd("hyprctl dispatch movewindow l"))
hl.bind(mainMod .. " + SHIFT + right", hl.dsp.exec_cmd("hyprctl dispatch movewindow r"))
hl.bind(mainMod .. " + SHIFT + up",    hl.dsp.exec_cmd("hyprctl dispatch movewindow u"))
hl.bind(mainMod .. " + SHIFT + down",  hl.dsp.exec_cmd("hyprctl dispatch movewindow d"))

hl.bind(mainMod .. " + ALT + left",  hl.dsp.exec_cmd("hyprctl dispatch resizeactive -30 0"), { repeating = true })
hl.bind(mainMod .. " + ALT + right", hl.dsp.exec_cmd("hyprctl dispatch resizeactive 30 0"), { repeating = true })
hl.bind(mainMod .. " + ALT + up",    hl.dsp.exec_cmd("hyprctl dispatch resizeactive 0 -30"), { repeating = true })
hl.bind(mainMod .. " + ALT + down",  hl.dsp.exec_cmd("hyprctl dispatch resizeactive 0 30"), { repeating = true })

hl.bind(mainMod .. " + 1", hl.dsp.focus({ workspace = 1 }))
hl.bind(mainMod .. " + 2", hl.dsp.focus({ workspace = 2 }))
hl.bind(mainMod .. " + 3", hl.dsp.focus({ workspace = 3 }))
hl.bind(mainMod .. " + 4", hl.dsp.focus({ workspace = 4 }))
hl.bind(mainMod .. " + 5", hl.dsp.focus({ workspace = 5 }))
hl.bind(mainMod .. " + SHIFT + 1", hl.dsp.window.move({ workspace = 1 }))
hl.bind(mainMod .. " + SHIFT + 2", hl.dsp.window.move({ workspace = 2 }))
hl.bind(mainMod .. " + SHIFT + 3", hl.dsp.window.move({ workspace = 3 }))
hl.bind(mainMod .. " + SHIFT + 4", hl.dsp.window.move({ workspace = 4 }))
hl.bind(mainMod .. " + SHIFT + 5", hl.dsp.window.move({ workspace = 5 }))
hl.bind(mainMod .. " + CTRL + right", hl.dsp.focus({ workspace = "e+1" }))
hl.bind(mainMod .. " + CTRL + left",  hl.dsp.focus({ workspace = "e-1" }))

hl.bind("XF86AudioRaiseVolume", hl.dsp.exec_cmd(binDir .. "/osd-control vol-up"), { repeating = true })
hl.bind("XF86AudioLowerVolume", hl.dsp.exec_cmd(binDir .. "/osd-control vol-down"), { repeating = true })
hl.bind("XF86AudioMute", hl.dsp.exec_cmd(binDir .. "/osd-control vol-mute"))

hl.bind("XF86MonBrightnessUp", hl.dsp.exec_cmd(binDir .. "/osd-control bri-up"), { repeating = true })
hl.bind("XF86MonBrightnessDown", hl.dsp.exec_cmd(binDir .. "/osd-control bri-down"), { repeating = true })

hl.bind(mainMod .. " + L", hl.dsp.exec_cmd("hyprlock"))
hl.bind(mainMod .. " + N", hl.dsp.exec_cmd(binDir .. "/quick-menu"))
hl.bind(mainMod .. " + M", hl.dsp.exec_cmd(binDir .. "/quick-menu"))
hl.bind(mainMod .. " + I", hl.dsp.exec_cmd(binDir .. "/system-hud"))
hl.bind(mainMod .. " + SHIFT + B", hl.dsp.exec_cmd(binDir .. "/toggle-bar"))
hl.bind(mainMod .. " + SHIFT + W", hl.dsp.exec_cmd(binDir .. "/wifi-menu"))
hl.bind(mainMod .. " + SHIFT + M", hl.dsp.exec_cmd(binDir .. "/monitor-layout"))
hl.bind("XF86Display", hl.dsp.exec_cmd(binDir .. "/monitor-layout"))
hl.bind(mainMod .. " + Escape", hl.dsp.exec_cmd(binDir .. "/power-menu"))

hl.bind(mainMod .. " + mouse:272", hl.dsp.window.drag(),   { mouse = true })
hl.bind(mainMod .. " + mouse:273", hl.dsp.window.resize(), { mouse = true })

-- Window Rules (100% solid windows for zero alpha-blending overhead)
hl.window_rule({
    name = "auto-float-modals",
    match = { modal = true },
    float = true,
    center = true,
})

hl.window_rule({
    name = "system-auth-portals",
    match = { class = ".*(polkit.*|pinentry.*|xdg-desktop-portal.*|org.kde.polkit.*)" },
    float = true,
    center = true,
})

hl.window_rule({
    name = "picture-in-picture-float",
    match = { title = "^(Picture-in-Picture|Picture in picture)$" },
    float = true,
    pin = true,
})
