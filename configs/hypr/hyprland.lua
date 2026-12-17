-- ==============================================================================
-- Hyprland (Lua) — Cupertino Obsidian: Minimal Edition
-- Low-spec & Extreme Minimalism (VFR, 0 shadows, 1-pass layer blur, swaybg)
-- ==============================================================================

local mainMod = "SUPER"
local home = os.getenv("HOME")
local binDir = home .. "/.local/bin"
local terminal = "footclient"
local fileManager = "thunar"
local menu = "rofi -show drun"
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
        gaps_out = 5,
        border_size = 1,
        col = {
            active_border = {
                colors = { "rgba(ff3b3088)", "rgba(ffffff24)" },
                angle = 45,
            },
            inactive_border = "rgba(ffffff0d)",
        },
        layout = "dwindle",
        resize_on_border = true,
    },
})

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
            enabled = true,
            size = 3,
            passes = 1,
            new_optimizations = true,
            xray = true,
            ignore_opacity = false,
        },
    },
})

hl.config({
    animations = {
        enabled = true,
    },
})

-- Snappy Minimal Bezier Curves (fast, low frame budget)
hl.curve("minEase",  { type = "bezier", points = { {0.22, 1.00}, {0.36, 1.00} } })
hl.curve("minSlide", { type = "bezier", points = { {0.25, 1.00}, {0.50, 1.00} } })

hl.animation({ leaf = "windowsIn",   enabled = true,  speed = 1.6, bezier = "minEase",  style = "popin 95%" })
hl.animation({ leaf = "windowsOut",  enabled = true,  speed = 1.4, bezier = "minEase",  style = "popin 95%" })
hl.animation({ leaf = "windowsMove", enabled = true,  speed = 1.6, bezier = "minEase" })
hl.animation({ leaf = "fadeIn",      enabled = true,  speed = 1.4, bezier = "minEase" })
hl.animation({ leaf = "fadeOut",     enabled = true,  speed = 1.2, bezier = "minEase" })
hl.animation({ leaf = "fadeDim",     enabled = false })
hl.animation({ leaf = "layersIn",    enabled = true,  speed = 1.4, bezier = "minEase",  style = "fade" })
hl.animation({ leaf = "layersOut",   enabled = true,  speed = 1.2, bezier = "minEase",  style = "fade" })
hl.animation({ leaf = "workspaces",  enabled = true,  speed = 2.0, bezier = "minSlide", style = "slide" })
hl.animation({ leaf = "border",      enabled = false })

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
hl.bind(mainMod .. " + SHIFT + W", hl.dsp.exec_cmd(binDir .. "/wifi-menu"))
hl.bind(mainMod .. " + SHIFT + M", hl.dsp.exec_cmd(binDir .. "/monitor-layout"))
hl.bind("XF86Display", hl.dsp.exec_cmd(binDir .. "/monitor-layout"))
hl.bind(mainMod .. " + Escape", hl.dsp.exec_cmd(binDir .. "/power-menu"))

hl.bind(mainMod .. " + mouse:272", hl.dsp.window.drag(),   { mouse = true })
hl.bind(mainMod .. " + mouse:273", hl.dsp.window.resize(), { mouse = true })

-- Window Rules (solid windows by default for crisp text and minimal GPU overdraw)
hl.window_rule({
    name = "foot-subtle",
    match = { class = "footclient|foot" },
    opacity = 0.94,
})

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
    name = "pavucontrol-float",
    match = { class = ".*pavucontrol.*" },
    float = true,
    center = true,
    size = "720 480",
})

hl.window_rule({
    name = "network-bluetooth-float",
    match = { class = "nm-connection-editor|.*blueman.*" },
    float = true,
    center = true,
    size = "640 460",
})

hl.window_rule({
    name = "picture-in-picture-float",
    match = { title = "^(Picture-in-Picture|Picture in picture)$" },
    float = true,
    pin = true,
})

-- Layer Rules (light 1-pass blur only on UI overlays)
hl.layer_rule({ name = "waybar-blur",        match = { namespace = "waybar" },        blur = true, ignore_alpha = 0.1 })
hl.layer_rule({ name = "rofi-blur",          match = { namespace = "rofi" },          blur = true, ignore_alpha = 0.1 })
hl.layer_rule({ name = "notifications-blur", match = { namespace = "notifications" }, blur = true, ignore_alpha = 0.1 })
