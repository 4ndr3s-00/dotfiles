local mainMod = "SUPER"
local home = os.getenv("HOME")
local binDir = home .. "/.local/bin"
local terminal = "footclient"
local fileManager = "thunar"
local menu = "rofi -show drun"
local browser = "firefox"

-- Monitors configuration persistence
pcall(dofile, home .. "/.config/hypr/monitors.lua")

-- Fallback universal: cualquier pantalla externa nueva se adapta automáticamente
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
    hl.exec_cmd("awww-daemon --format xrgb")
    hl.exec_cmd("bash -c 'sleep 0.4 && if [ -f ~/.cache/current_wallpaper ]; then awww img \"$(cat ~/.cache/current_wallpaper)\"; else awww restore || true; fi'")
    hl.exec_cmd("foot --server")
    hl.exec_cmd("waybar")
    hl.exec_cmd("mako")
    hl.exec_cmd(binDir .. "/desktop-cava")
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
        gaps_in = 5,
        gaps_out = 8,
        border_size = 1,
        col = {
            active_border = {
                colors = { "rgba(ffffff38)", "rgba(ffffff14)" },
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
        rounding = 12,
        active_opacity = 1.0,
        fullscreen_opacity = 1.0,
        inactive_opacity = 1.0,
        dim_inactive = true,
        dim_strength = 0.08,
        screen_shader = "",
        shadow = {
            enabled = true,
            range = 12,
            render_power = 3,
            color = "rgba(00000044)",
        },
        blur = {
            enabled = true,
            size = 5,
            passes = 2,
            new_optimizations = true,
            xray = true,
            ignore_opacity = true,
            vibrancy = 0.18,
            contrast = 0.96,
            brightness = 0.86,
        },
    },
})

hl.config({
    animations = {
        enabled = true,
    },
})

-- Apple Fluid Light Bezier Curves
hl.curve("appleEase",   { type = "bezier", points = { {0.22, 1.00}, {0.36, 1.00} } })
hl.curve("appleSpring", { type = "bezier", points = { {0.16, 1.00}, {0.30, 1.00} } })
hl.curve("appleSlide",  { type = "bezier", points = { {0.25, 1.00}, {0.50, 1.00} } })
hl.curve("appleFade",   { type = "bezier", points = { {0.33, 1.00}, {0.68, 1.00} } })

hl.animation({ leaf = "windowsIn",   enabled = true, speed = 2.4, bezier = "appleSpring", style = "popin 92%" })
hl.animation({ leaf = "windowsOut",  enabled = true, speed = 1.8, bezier = "appleEase",   style = "popin 92%" })
hl.animation({ leaf = "windowsMove", enabled = true, speed = 2.2, bezier = "appleEase" })
hl.animation({ leaf = "fadeIn",      enabled = true, speed = 1.8, bezier = "appleFade" })
hl.animation({ leaf = "fadeOut",     enabled = true, speed = 1.6, bezier = "appleFade" })
hl.animation({ leaf = "layersIn",    enabled = true, speed = 1.8, bezier = "appleSpring", style = "popin 96%" })
hl.animation({ leaf = "layersOut",   enabled = true, speed = 1.5, bezier = "appleFade",   style = "fade" })
hl.animation({ leaf = "workspaces",  enabled = true, speed = 2.6, bezier = "appleSlide",  style = "slide" })
hl.animation({ leaf = "border",      enabled = false })

hl.config({
    dwindle = {
        preserve_split = true,
    },
})

hl.config({
    misc = {
        disable_hyprland_logo = true,
        disable_splash_rendering = true,
    },
})

hl.config({
    binds = {
        allow_pin_fullscreen = true,
    },
})

-- Keybinds (100% preservados)
hl.bind(mainMod .. " + T", hl.dsp.exec_cmd(terminal))
hl.bind(mainMod .. " + D", hl.dsp.exec_cmd(menu))
hl.bind(mainMod .. " + B", hl.dsp.exec_cmd(browser))
hl.bind(mainMod .. " + E", hl.dsp.exec_cmd(fileManager))
hl.bind(mainMod .. " + C", hl.dsp.window.close())
hl.bind(mainMod .. " + F", hl.dsp.window.fullscreen())
hl.bind(mainMod .. " + V", hl.dsp.window.float({ action = "toggle" }))
hl.bind(mainMod .. " + SHIFT + E", hl.dsp.exit())
hl.bind(mainMod .. " + S", hl.dsp.exec_cmd("spotify"))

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

hl.bind("Print", hl.dsp.exec_cmd("io.elementary.screenshot"))
hl.bind("SHIFT + Print", hl.dsp.exec_cmd("io.elementary.screenshot -f"))

hl.bind("XF86AudioRaiseVolume", hl.dsp.exec_cmd(binDir .. "/osd-control vol-up"), { repeating = true })
hl.bind("XF86AudioLowerVolume", hl.dsp.exec_cmd(binDir .. "/osd-control vol-down"), { repeating = true })
hl.bind("XF86AudioMute", hl.dsp.exec_cmd(binDir .. "/osd-control vol-mute"))

hl.bind("XF86MonBrightnessUp", hl.dsp.exec_cmd(binDir .. "/osd-control bri-up"), { repeating = true })
hl.bind("XF86MonBrightnessDown", hl.dsp.exec_cmd(binDir .. "/osd-control bri-down"), { repeating = true })

hl.bind(mainMod .. " + L", hl.dsp.exec_cmd("hyprlock"))
hl.bind(mainMod .. " + M", hl.dsp.exec_cmd(binDir .. "/control-center"))
hl.bind(mainMod .. " + W", hl.dsp.exec_cmd(binDir .. "/toggle-pin-float"))
hl.bind(mainMod .. " + mouse:272", hl.dsp.window.drag(),   { mouse = true })
hl.bind(mainMod .. " + mouse:273", hl.dsp.window.resize(), { mouse = true })

hl.bind(mainMod .. " + SHIFT + M", hl.dsp.exec_cmd(binDir .. "/monitor-layout"))
hl.bind("XF86Display", hl.dsp.exec_cmd(binDir .. "/monitor-layout"))

hl.bind(mainMod .. " + Escape", hl.dsp.exec_cmd("wlogout -b 5"))
hl.bind(mainMod .. " + N", hl.dsp.exec_cmd(binDir .. "/control-center"))
hl.bind(mainMod .. " + Y", hl.dsp.exec_cmd("footclient -e yazi"))

-- ==============================================================================
-- Opacidad Selectiva (Solo superficies Glass)
-- ==============================================================================
hl.window_rule({
    name = "foot-glass",
    match = { class = "footclient|foot" },
    opacity = 0.88,
})

hl.window_rule({
    name = "code-glass",
    match = { class = "code|Code" },
    opacity = 0.90,
})

hl.window_rule({
    name = "vesktop-glass",
    match = { class = "vesktop|discord" },
    opacity = 0.85,
})

hl.window_rule({
    name = "antigravity-glass",
    match = { class = "antigravity|Antigravity" },
    opacity = 0.88,
})

hl.window_rule({
    name = "zapzap-glass",
    match = { class = "com.rtosta.zapzap|zapzap|ZapZap" },
    opacity = 0.88,
})

hl.window_rule({
    name = "spotify-glass",
    match = { class = "spotify|Spotify" },
    opacity = 0.88,
})

hl.window_rule({
    name = "thunar-opacity",
    match = { class = "thunar" },
    opacity = 0.95,
})

hl.window_rule({
    name = "logseq-translucency",
    match = { class = "Logseq" },
    opacity = 0.94,
})

-- ==============================================================================
-- Semi-Mosaico / Ventanas Flotantes Inteligentes
-- ==============================================================================
hl.window_rule({
    name = "control-center-float",
    match = { class = "com.cupertino.controlcenter" },
    float = true,
    pin = true,
    move = "monitor_w-window_w-8 38",
})

hl.window_rule({
    name = "wifi-panel-float",
    match = { class = "com.cupertino.wifipanel" },
    float = true,
    pin = true,
    move = "monitor_w-window_w-110 38",
})

hl.window_rule({
    name = "auto-float-modals",
    match = { modal = true },
    float = true,
    center = true,
})

hl.window_rule({
    name = "oauth-google-auth-popups",
    match = {
        title = ".*([Gg]oogle [Aa]ccounts|[Cc]uentas de Google|[Ss]ign [Ii]n|[Ll]og [Ii]n|[Ii]niciar [Ss]esi[oó]n|OAuth|[Aa]uthentication|[Aa]utenticaci[oó]n|[Aa]ccount [Cc]hooser).*",
    },
    float = true,
    center = true,
    size = "580 700",
})

hl.window_rule({
    name = "file-dialogs",
    match = {
        title = ".*([Aa]brir [Aa]rchivo|[Gg]uardar [Aa]rchivo|[Ss]elect a [Ff]ile|[Oo]pen [Ff]ile|[Ss]ave [Ff]ile|[Ff]ile [Uu]pload|[Cc]argar [Aa]rchivo|[Ee]xportar|[Ii]mportar).*",
    },
    float = true,
    center = true,
    size = "900 600",
})

hl.window_rule({
    name = "system-auth-portals",
    match = {
        class = ".*(polkit.*|pinentry.*|xdg-desktop-portal.*|org.kde.polkit.*)",
    },
    float = true,
    center = true,
})

hl.window_rule({
    name = "pavucontrol-float",
    match = { class = ".*pavucontrol.*" },
    float = true,
    center = true,
    size = "750 500",
})

hl.window_rule({
    name = "network-bluetooth-float",
    match = { class = "nm-connection-editor|.*blueman.*" },
    float = true,
    center = true,
    size = "650 480",
})

hl.window_rule({
    name = "picture-in-picture-float",
    match = { title = "^(Picture-in-Picture|Picture in picture)$" },
    float = true,
    pin = true,
})

hl.window_rule({
    name = "thunar-dialogs-float",
    match = {
        class = "thunar",
        title = ".*([Pp]rogres|[Cc]opying|[Mm]oving|[Pp]ropiedades|[Pp]roperties|[Ff]ile [Oo]peration|[Aa]tenci[oó]n|[Cc]onfirm).*",
    },
    float = true,
    center = true,
})

hl.window_rule({
    name = "display-layout-float",
    match = { title = ".*([Mm]onitor [Ll]athlon|[Mm]onitor [Ll]ayout|[Cc]onfiguraci[oó]n de [Pp]antallas).*" },
    float = true,
    center = true,
})

-- ==============================================================================
-- Reglas de Capas (Layer Rules)
-- ==============================================================================
hl.layer_rule({ name = "waybar-blur",         match = { namespace = "waybar" },         blur = true, ignore_alpha = 0.1 })
hl.layer_rule({ name = "rofi-blur",           match = { namespace = "rofi" },           blur = true, ignore_alpha = 0.1 })
hl.layer_rule({ name = "notifications-blur",  match = { namespace = "notifications" },  blur = true, ignore_alpha = 0.1 })
hl.layer_rule({ name = "swayosd-blur",        match = { namespace = "swayosd" },        blur = true, ignore_alpha = 0.1 })
hl.layer_rule({ name = "wlogout-blur",        match = { namespace = "wlogout" },        blur = true })
hl.layer_rule({ name = "logout-dialog-blur",  match = { namespace = "logout_dialog" },  blur = true })
hl.layer_rule({ name = "gtk4-layer-blur",     match = { namespace = "gtk4-layer-shell" }, blur = true })
