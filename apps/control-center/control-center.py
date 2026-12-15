#!/usr/bin/env python3
"""
Cupertino Obsidian Control Center (Red Edition)
On-demand GTK4/Libadwaita Control Center for Hyprland (0 MB idle RAM).
Features: Wallpaper banner, live toggles (Wi-Fi, BT, AFK, Mic, Displays, Night Light),
capsule sliders, MPRIS player with album art & wavy Cairo progress bar,
expandable notifications, and Utility Dock (Calendar, Live Performance, Quick Apps).
"""

import calendar
from concurrent.futures import ThreadPoolExecutor
import datetime
import json
import math
import os
import shutil
import subprocess
import threading
import urllib.parse
import urllib.request
import warnings
import gi

warnings.filterwarnings("ignore", category=DeprecationWarning)
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, GdkPixbuf, GLib, Gtk

CSS = """
window.cc-window {
    background-color: transparent;
}

.cc-container {
    background-color: rgba(14, 15, 20, 0.97);
    border: 1px solid rgba(255, 255, 255, 0.13);
    border-radius: 12px;
    padding: 12px;
}

/* ── Top Wallpaper Banner & Profile ── */
.cc-banner-frame {
    border-radius: 12px;
    background-color: #16171E;
    border: 1px solid rgba(255, 255, 255, 0.08);
}

.cc-banner-scrim {
    background: linear-gradient(180deg, rgba(14, 15, 20, 0.12) 0%, rgba(14, 15, 20, 0.85) 100%);
    border-radius: 12px;
}

.cc-avatar-ring {
    background-color: #1C1D25;
    border: 2.5px solid #0E0F14;
    border-radius: 999px;
    color: #F5F5F7;
}

.cc-user-name {
    font-family: "Inter", sans-serif;
    font-size: 12.5px;
    font-weight: 700;
    color: #F5F5F7;
}

.cc-user-sub {
    font-family: "JetBrainsMono Nerd Font", monospace;
    font-size: 10px;
    color: #8E8E93;
}

button.cc-ghost-btn {
    background-color: transparent;
    background-image: none;
    border: none;
    box-shadow: none;
    outline: none;
    border-radius: 999px;
    min-width: 28px;
    min-height: 28px;
    padding: 0;
    margin: 0;
    color: #C7C7CC;
    transition: all 140ms ease;
}

button.cc-ghost-btn:hover {
    background-color: rgba(255, 255, 255, 0.10);
    color: #FFFFFF;
}

button.cc-ghost-btn.danger:hover {
    background-color: rgba(255, 59, 48, 0.22);
    color: #FF6961;
}

/* ── Bento Quick-Toggles ── */
button.cc-pill-tile {
    background-color: rgba(255, 255, 255, 0.065);
    background-image: none;
    border: 1px solid rgba(255, 255, 255, 0.06);
    box-shadow: none;
    outline: none;
    border-radius: 14px;
    padding: 7px 11px;
    margin: 0;
    min-height: 42px;
    color: #F5F5F7;
    transition: all 140ms ease;
}

button.cc-pill-tile:hover {
    background-color: rgba(255, 255, 255, 0.11);
    border-color: rgba(255, 255, 255, 0.15);
}

button.cc-pill-tile.active {
    background-color: rgba(255, 59, 48, 0.22);
    border-color: rgba(255, 59, 48, 0.55);
}

button.cc-pill-tile.active .cc-tile-icon {
    color: #FF554A;
}

button.cc-sq-toggle {
    background-color: rgba(255, 255, 255, 0.065);
    background-image: none;
    border: 1px solid rgba(255, 255, 255, 0.06);
    box-shadow: none;
    outline: none;
    border-radius: 14px;
    min-width: 46px;
    min-height: 42px;
    padding: 0;
    margin: 0;
    color: #E5E5EA;
    transition: all 140ms ease;
}

button.cc-sq-toggle:hover {
    background-color: rgba(255, 255, 255, 0.11);
    border-color: rgba(255, 255, 255, 0.15);
}

button.cc-sq-toggle.active {
    background-color: #FF3B30;
    border-color: #FF3B30;
    color: #FFFFFF;
}

.cc-tile-title {
    font-family: "Inter", sans-serif;
    font-size: 11.5px;
    font-weight: 600;
    color: #F5F5F7;
}

.cc-tile-sub {
    font-family: "Inter", sans-serif;
    font-size: 10px;
    font-weight: 500;
    color: #8E8E93;
}

/* ── Capsule Sliders ── */
.cc-card {
    background-color: rgba(255, 255, 255, 0.045);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 14px;
    padding: 9px 11px;
}

button.cc-slider-icon-btn {
    background-color: rgba(255, 255, 255, 0.08);
    background-image: none;
    border: none;
    box-shadow: none;
    outline: none;
    border-radius: 10px;
    min-width: 30px;
    min-height: 26px;
    padding: 0;
    margin: 0;
    color: #F5F5F7;
}

button.cc-slider-icon-btn:hover {
    background-color: rgba(255, 255, 255, 0.15);
}

button.cc-slider-icon-btn.muted {
    background-color: rgba(255, 59, 48, 0.22);
    color: #FF554A;
}

scale.cc-capsule {
    padding: 0;
    margin: 0;
}

scale.cc-capsule trough {
    background-color: rgba(255, 255, 255, 0.09);
    border: none;
    border-radius: 10px;
    min-height: 24px;
}

scale.cc-capsule highlight {
    background: linear-gradient(90deg, #C8101E, #FF3B30);
    border-radius: 10px;
    min-height: 24px;
}

scale.cc-capsule slider {
    background-color: #FFFFFF;
    border: none;
    border-radius: 99px;
    min-width: 4px;
    min-height: 16px;
    margin: 4px 2px;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.6);
}

.cc-slider-pct {
    font-family: "JetBrainsMono Nerd Font", monospace;
    font-size: 10.5px;
    font-weight: 600;
    color: #AEAEB2;
}

/* ── MPRIS Media Card ── */
.cc-media-art-box {
    background-color: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 11px;
    color: #8E8E93;
}

.cc-media-art-box.playing {
    background-color: rgba(255, 59, 48, 0.14);
    border-color: rgba(255, 59, 48, 0.35);
    color: #FF3B30;
}

.cc-media-title {
    font-family: "Inter", sans-serif;
    font-size: 12px;
    font-weight: 700;
    color: #F5F5F7;
}

.cc-media-artist {
    font-family: "Inter", sans-serif;
    font-size: 10.5px;
    color: #8E8E93;
}

.cc-media-time {
    font-family: "JetBrainsMono Nerd Font", monospace;
    font-size: 9.5px;
    color: #8E8E93;
}

button.cc-media-play {
    background-color: rgba(255, 255, 255, 0.10);
    background-image: none;
    border: none;
    box-shadow: none;
    outline: none;
    border-radius: 999px;
    min-width: 32px;
    min-height: 32px;
    padding: 0;
    margin: 0;
    color: #F5F5F7;
    transition: all 140ms ease;
}

button.cc-media-play:hover {
    background-color: rgba(255, 255, 255, 0.18);
}

button.cc-media-play.playing {
    background-color: #FF3B30;
    color: #FFFFFF;
}

button.cc-media-skip {
    background-color: transparent;
    background-image: none;
    border: none;
    box-shadow: none;
    outline: none;
    border-radius: 999px;
    min-width: 24px;
    min-height: 24px;
    padding: 0;
    margin: 0;
    color: #C7C7CC;
}

button.cc-media-skip:hover {
    background-color: rgba(255, 255, 255, 0.10);
    color: #FFFFFF;
}

/* ── Notifications Bar ── */
.cc-notif-bar {
    background-color: rgba(255, 255, 255, 0.045);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 12px;
    padding: 5px 9px;
}

button.cc-mini-btn {
    background-color: transparent;
    background-image: none;
    border: none;
    box-shadow: none;
    outline: none;
    border-radius: 8px;
    min-width: 24px;
    min-height: 24px;
    padding: 0;
    margin: 0;
    color: #A1A1AA;
}

button.cc-mini-btn:hover {
    background-color: rgba(255, 255, 255, 0.10);
    color: #FFFFFF;
}

button.cc-mini-btn.active {
    background-color: rgba(255, 59, 48, 0.25);
    color: #FF554A;
}

.cc-notif-item {
    background-color: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 10px;
    padding: 6px 9px;
}

/* ── Bottom Utility Dock ── */
.cc-dock {
    background-color: rgba(255, 255, 255, 0.045);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 14px;
    padding: 9px;
}

button.cc-dock-tab {
    background-color: transparent;
    background-image: none;
    border: none;
    box-shadow: none;
    outline: none;
    border-radius: 11px;
    padding: 7px 6px;
    margin: 0;
    color: #8E8E93;
    transition: all 140ms ease;
}

button.cc-dock-tab:hover {
    background-color: rgba(255, 255, 255, 0.06);
    color: #E5E5EA;
}

button.cc-dock-tab.active {
    background-color: rgba(255, 59, 48, 0.18);
    color: #FFFFFF;
}

.cc-dock-tab-lbl {
    font-family: "Inter", sans-serif;
    font-size: 9.5px;
    font-weight: 600;
}

/* ── Calendar ── */
.cc-cal-month {
    font-family: "Inter", sans-serif;
    font-size: 12px;
    font-weight: 700;
    color: #F5F5F7;
}

.cc-cal-wd {
    font-family: "Inter", sans-serif;
    font-size: 9.5px;
    font-weight: 600;
    color: #6E6E73;
}

.cc-cal-day {
    font-family: "JetBrainsMono Nerd Font", monospace;
    font-size: 10.5px;
    font-weight: 500;
    color: #D1D1D6;
    border-radius: 7px;
}

.cc-cal-day.other {
    color: #48484A;
}

.cc-cal-day.today {
    background-color: #FF3B30;
    color: #FFFFFF;
    font-weight: 700;
}

/* ── Performance Bars ── */
.cc-mono {
    font-family: "JetBrainsMono Nerd Font", monospace;
    font-size: 10.5px;
    color: #E5E5EA;
}

.cc-mono-dim {
    font-family: "JetBrainsMono Nerd Font", monospace;
    font-size: 10px;
    color: #8E8E93;
}

progressbar.cc-bar trough {
    background-color: rgba(255, 255, 255, 0.09);
    border-radius: 999px;
    min-height: 5px;
}

progressbar.cc-bar progress {
    background-color: #FF3B30;
    border-radius: 999px;
    min-height: 5px;
}

/* ── Quick Apps inside Dock ── */
button.cc-app-btn {
    background-color: rgba(255, 255, 255, 0.05);
    background-image: none;
    border: 1px solid rgba(255, 255, 255, 0.07);
    box-shadow: none;
    outline: none;
    border-radius: 10px;
    padding: 8px 9px;
    margin: 0;
    color: #F5F5F7;
}

button.cc-app-btn:hover {
    background-color: rgba(255, 59, 48, 0.16);
    border-color: rgba(255, 59, 48, 0.42);
}
"""

MONTH_NAMES_ES = [
    "", "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]


def run_cmd(cmd, timeout=2):
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return res.stdout.strip()
    except Exception:
        return ""


def spawn_bg(cmd):
    subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def make_centered_icon(icon_name, size=16):
    img = Gtk.Image.new_from_icon_name(icon_name)
    img.set_pixel_size(size)
    img.set_halign(Gtk.Align.CENTER)
    img.set_valign(Gtk.Align.CENTER)
    return img


def read_uptime_str():
    try:
        with open("/proc/uptime", "r", encoding="utf-8") as f:
            secs = int(float(f.read().split()[0]))
        hrs, rem = divmod(secs, 3600)
        mins = rem // 60
        if hrs > 0:
            return f"Up · {hrs}h {mins}m"
        return f"Up · {mins}m"
    except Exception:
        return "Activo"


def read_cpu_sample():
    try:
        with open("/proc/stat", "r", encoding="utf-8") as f:
            parts = f.readline().split()[1:]
        vals = [int(x) for x in parts[:8]]
        idle = vals[3] + vals[4]
        total = sum(vals)
        return idle, total
    except Exception:
        return 0, 1


def read_mem_info():
    info = {}
    try:
        with open("/proc/meminfo", "r", encoding="utf-8") as f:
            for line in f:
                k, v = line.split(":", 1)
                info[k] = int(v.strip().split()[0])
        total = info.get("MemTotal", 1)
        avail = info.get("MemAvailable", 0)
        used = total - avail
        return round(used / 1048576, 1), round(total / 1048576, 1), int((used / total) * 100)
    except Exception:
        return 0.0, 0.0, 0


def read_gpu_usage():
    for path in ("/sys/class/drm/card0/device/gpu_busy_percent", "/sys/class/drm/card1/device/gpu_busy_percent"):
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    return int(f.read().strip())
            except Exception:
                pass
    return 0


def read_hwmon_temps():
    temps = {}
    try:
        for entry in sorted(os.listdir("/sys/class/hwmon")):
            base = os.path.join("/sys/class/hwmon", entry)
            name_p = os.path.join(base, "name")
            temp_p = os.path.join(base, "temp1_input")
            if os.path.exists(name_p) and os.path.exists(temp_p):
                with open(name_p, encoding="utf-8") as f1, open(temp_p, encoding="utf-8") as f2:
                    name = f1.read().strip()
                    val = int(f2.read().strip()) // 1000
                    temps[name] = val
    except Exception:
        pass
    return temps


def fmt_time(sec):
    sec = max(0, int(sec))
    m, s = divmod(sec, 60)
    h, m = divmod(m, 60)
    if h > 0:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:02d}"


def resolve_wallpaper_path():
    cache_file = os.path.expanduser("~/.cache/current_wallpaper")
    if os.path.exists(cache_file):
        try:
            with open(cache_file, "r", encoding="utf-8") as f:
                p = f.read().strip()
            if p and os.path.exists(p):
                return p
        except Exception:
            pass
    fallback = os.path.expanduser("~/.config/hypr/wallpapers/monochrome.jpg")
    return fallback if os.path.exists(fallback) else None


class CoverImage(Gtk.DrawingArea):
    """Exact-size cropped cover image (ContentFit.COVER) without GTK4 natural-size inflation."""

    def __init__(self, width, height, radius=12):
        super().__init__()
        self.pixbuf = None
        self.radius = radius
        self.set_size_request(width, height)
        if width > 0:
            self.set_hexpand(False)
        else:
            self.set_hexpand(True)
        self.set_vexpand(False)
        self.set_draw_func(self._draw)

    def set_file(self, path):
        if path and os.path.exists(path):
            try:
                self.pixbuf = GdkPixbuf.Pixbuf.new_from_file(path)
            except Exception:
                self.pixbuf = None
        else:
            self.pixbuf = None
        self.queue_draw()

    def set_pixbuf(self, pixbuf):
        self.pixbuf = pixbuf
        self.queue_draw()

    def _draw(self, _area, cr, width, height):
        if width <= 0 or height <= 0:
            return
        r = min(self.radius, width / 2.0, height / 2.0)
        cr.new_sub_path()
        cr.arc(width - r, r, r, -math.pi / 2, 0)
        cr.arc(width - r, height - r, r, 0, math.pi / 2)
        cr.arc(r, height - r, r, math.pi / 2, math.pi)
        cr.arc(r, r, r, math.pi, 3 * math.pi / 2)
        cr.close_path()
        cr.clip()

        if not self.pixbuf:
            return
        pw = self.pixbuf.get_width()
        ph = self.pixbuf.get_height()
        if pw <= 0 or ph <= 0:
            return
        scale = max(width / pw, height / ph)
        dw = pw * scale
        dh = ph * scale
        dx = (width - dw) / 2.0
        dy = (height - dh) / 2.0
        cr.save()
        cr.translate(dx, dy)
        cr.scale(scale, scale)
        Gdk.cairo_set_source_pixbuf(cr, self.pixbuf, 0, 0)
        cr.paint()
        cr.restore()


class WavyProgressBar(Gtk.DrawingArea):
    """Material-inspired wavy progress indicator rendered natively with Cairo."""

    def __init__(self, on_seek=None):
        super().__init__()
        self.fraction = 0.0
        self.playing = False
        self.phase = 0.0
        self.on_seek = on_seek
        self.set_size_request(-1, 16)
        self.set_hexpand(True)
        self.set_draw_func(self._draw)

        click = Gtk.GestureClick()
        click.connect("pressed", self._on_click)
        self.add_controller(click)

    def set_progress(self, fraction, playing):
        self.fraction = max(0.0, min(1.0, fraction))
        self.playing = playing
        self.queue_draw()

    def advance_phase(self):
        if self.playing:
            self.phase = (self.phase + 0.28) % (2 * math.pi)
            self.queue_draw()
            return True
        return False

    def _on_click(self, _gesture, _n, x, _y):
        if self.on_seek and self.get_width() > 0:
            ratio = max(0.0, min(1.0, x / self.get_width()))
            self.on_seek(ratio)

    def _draw(self, _area, cr, width, height):
        if width < 8:
            return
        cy = height / 2.0
        pad = 3.0
        usable = max(1.0, width - 2 * pad)
        split_x = pad + usable * self.fraction

        # Remaining straight track
        if split_x < width - pad:
            cr.set_source_rgba(1.0, 1.0, 1.0, 0.18)
            cr.set_line_width(2.0)
            cr.set_line_cap(1)
            cr.move_to(min(width - pad, split_x + 4.0), cy)
            cr.line_to(width - pad, cy)
            cr.stroke()

        # Played wavy segment
        if self.fraction > 0.01:
            cr.set_source_rgba(1.0, 0.231, 0.188, 1.0)  # #FF3B30
            cr.set_line_width(2.2)
            cr.set_line_cap(1)
            amp = 2.6 if self.playing else 1.8
            freq = 0.26
            x = pad
            cr.move_to(x, cy + amp * math.sin((x - pad) * freq - self.phase))
            while x <= split_x:
                y = cy + amp * math.sin((x - pad) * freq - self.phase)
                cr.line_to(x, y)
                x += 2.0
            cr.stroke()

            # Playhead vertical cap
            cr.set_source_rgba(0.96, 0.96, 0.97, 0.95)
            cr.set_line_width(2.2)
            cr.move_to(split_x, cy - 5.0)
            cr.line_to(split_x, cy + 5.0)
            cr.stroke()


class ControlCenterWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app, title="Centro de Control")
        self.set_default_size(380, -1)
        self.set_resizable(False)
        self.set_decorated(False)
        self.add_css_class("cc-window")

        self.prev_idle, self.prev_total = read_cpu_sample()
        self._updating_sliders = False
        self.media_length_sec = 0.0
        self.media_playing = False
        self.last_art_url = None
        self.notifs_expanded = False
        self.notifs_count = 0
        self.perf_timer_id = None
        self.wave_timer_id = None
        self.cal_today = datetime.date.today()
        self.cal_year = self.cal_today.year
        self.cal_month = self.cal_today.month

        key_ctrl = Gtk.EventControllerKey()
        key_ctrl.connect("key-pressed", self.on_key_pressed)
        self.add_controller(key_ctrl)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=9)
        root.add_css_class("cc-container")
        self.set_child(root)

        self._build_header_banner(root)
        self._build_bento_toggles(root)
        self._build_sliders(root)
        self._build_media_card(root)
        self._build_notifications_bar(root)
        self._build_utility_dock(root)

        self._async_bootstrap()

    def _build_header_banner(self, root):
        top_overlay = Gtk.Overlay()
        top_overlay.set_vexpand(False)

        stack_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)

        # Wallpaper Banner (strictly 58px tall)
        banner_box = Gtk.Overlay()
        banner_box.add_css_class("cc-banner-frame")
        banner_box.set_size_request(-1, 58)
        banner_box.set_vexpand(False)
        banner_box.set_overflow(Gtk.Overflow.HIDDEN)

        wp_path = resolve_wallpaper_path()
        banner_img = CoverImage(-1, 58, radius=12)
        banner_img.set_file(wp_path)
        banner_box.set_child(banner_img)

        scrim = Gtk.Box()
        scrim.add_css_class("cc-banner-scrim")
        scrim.set_hexpand(True)
        scrim.set_vexpand(True)
        banner_box.add_overlay(scrim)
        stack_box.append(banner_box)

        # User + Action row right below banner
        user_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        user_row.set_margin_top(5)
        user_row.set_margin_start(52)

        user_info = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0, hexpand=True, valign=Gtk.Align.CENTER)
        host = os.uname().nodename
        name_lbl = Gtk.Label(label=f"{os.getenv('USER', 'user')}@{host}", xalign=0, ellipsize=3)
        name_lbl.add_css_class("cc-user-name")
        self.uptime_lbl = Gtk.Label(label=read_uptime_str(), xalign=0)
        self.uptime_lbl.add_css_class("cc-user-sub")
        user_info.append(name_lbl)
        user_info.append(self.uptime_lbl)
        user_row.append(user_info)

        refresh_btn = self._make_ghost_btn("view-refresh-symbolic", "Actualizar estado", self.on_refresh_all)
        lock_btn = self._make_ghost_btn("system-lock-screen-symbolic", "Bloquear (Super+L)", lambda *_: (self.close(), spawn_bg(["hyprlock"])))
        power_btn = self._make_ghost_btn("system-shutdown-symbolic", "Sesión (Super+Esc)", lambda *_: (self.close(), spawn_bg(["wlogout", "-b", "5"])), danger=True)

        user_row.append(refresh_btn)
        user_row.append(lock_btn)
        user_row.append(power_btn)
        stack_box.append(user_row)

        top_overlay.set_child(stack_box)

        # Overlapping Avatar Circle anchored cleanly over bottom-left edge of 58px banner
        avatar = Gtk.CenterBox()
        avatar.add_css_class("cc-avatar-ring")
        avatar.set_size_request(38, 38)
        avatar.set_halign(Gtk.Align.START)
        avatar.set_valign(Gtk.Align.START)
        avatar.set_margin_start(8)
        avatar.set_margin_top(40)
        avatar.set_center_widget(make_centered_icon("avatar-default-symbolic", 18))
        top_overlay.add_overlay(avatar)

        root.append(top_overlay)

    def _make_ghost_btn(self, icon_name, tooltip, callback, danger=False):
        btn = Gtk.Button(tooltip_text=tooltip)
        btn.add_css_class("cc-ghost-btn")
        btn.set_size_request(28, 28)
        btn.set_hexpand(False)
        btn.set_vexpand(False)
        if danger:
            btn.add_css_class("danger")
        cb = Gtk.CenterBox()
        cb.set_center_widget(make_centered_icon(icon_name, 15))
        btn.set_child(cb)
        btn.connect("clicked", callback)
        return btn

    def _build_bento_toggles(self, root):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=7)
        self.wide_group = Gtk.SizeGroup(mode=Gtk.SizeGroupMode.HORIZONTAL)

        # Row 1: Wi-Fi + Bluetooth + AFK
        row1 = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=7)
        self.wifi_tile, self.wifi_sub, self.wifi_icon = self._make_pill_tile(
            "Wi-Fi", "Conectando...", "network-wireless-symbolic",
            on_left=lambda: (self.close(), spawn_bg([os.path.expanduser("~/.local/bin/wifi-menu")])),
            tooltip="Clic: menú Wi-Fi",
        )
        self.bt_tile, self.bt_sub, self.bt_icon = self._make_pill_tile(
            "Bluetooth", "Inactivo", "bluetooth-active-symbolic",
            on_left=lambda: (self.close(), spawn_bg(["blueman-manager"])),
            on_right=self.on_toggle_bt_power,
            tooltip="Clic: abrir Bluetooth · Clic derecho: encender/apagar",
        )
        self.afk_btn = Gtk.Button(tooltip_text="Modo AFK / Café")
        self.afk_btn.add_css_class("cc-sq-toggle")
        self.afk_btn.set_size_request(46, 42)
        self.afk_btn.set_hexpand(False)
        afk_cb = Gtk.CenterBox()
        afk_cb.set_center_widget(make_centered_icon("preferences-desktop-screensaver-symbolic", 17))
        self.afk_btn.set_child(afk_cb)
        self.afk_btn.connect("clicked", self.on_toggle_afk)

        self.wide_group.add_widget(self.wifi_tile)
        self.wide_group.add_widget(self.bt_tile)
        row1.append(self.wifi_tile)
        row1.append(self.bt_tile)
        row1.append(self.afk_btn)
        box.append(row1)

        # Row 2: Mic Mute + Displays + Night Light
        row2 = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=7)
        self.mic_btn = Gtk.Button(tooltip_text="Silenciar micrófono")
        self.mic_btn.add_css_class("cc-sq-toggle")
        self.mic_btn.set_size_request(46, 42)
        self.mic_btn.set_hexpand(False)
        self.mic_icon = make_centered_icon("audio-input-microphone-symbolic", 17)
        mic_cb = Gtk.CenterBox()
        mic_cb.set_center_widget(self.mic_icon)
        self.mic_btn.set_child(mic_cb)
        self.mic_btn.connect("clicked", self.on_toggle_mic)

        self.disp_tile, self.disp_sub, _ = self._make_pill_tile(
            "Pantallas", "Configurar", "video-display-symbolic",
            on_left=lambda: (self.close(), spawn_bg([os.path.expanduser("~/.local/bin/monitor-layout")])),
            tooltip="Configuración de pantallas (Super+Shift+M)",
        )
        self.night_tile, self.night_sub, self.night_icon = self._make_pill_tile(
            "Luz Nocturna", "Inactiva", "weather-clear-night-symbolic",
            on_left=self.on_toggle_night_light,
            tooltip="Filtro de luz azul (hyprsunset 4200K)",
        )

        self.wide_group.add_widget(self.disp_tile)
        self.wide_group.add_widget(self.night_tile)
        row2.append(self.mic_btn)
        row2.append(self.disp_tile)
        row2.append(self.night_tile)
        box.append(row2)

        root.append(box)

    def _make_pill_tile(self, title_text, sub_text, icon_name, on_left, on_right=None, tooltip=None):
        btn = Gtk.Button(tooltip_text=tooltip or title_text)
        btn.add_css_class("cc-pill-tile")
        btn.set_hexpand(True)

        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=9)
        row.set_valign(Gtk.Align.CENTER)

        icon = Gtk.Image.new_from_icon_name(icon_name)
        icon.set_pixel_size(17)
        icon.set_halign(Gtk.Align.CENTER)
        icon.set_valign(Gtk.Align.CENTER)
        icon.add_css_class("cc-tile-icon")
        row.append(icon)

        text_col = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0, hexpand=True, valign=Gtk.Align.CENTER)
        t_lbl = Gtk.Label(label=title_text, xalign=0, ellipsize=3)
        t_lbl.add_css_class("cc-tile-title")
        s_lbl = Gtk.Label(label=sub_text, xalign=0, ellipsize=3)
        s_lbl.add_css_class("cc-tile-sub")
        text_col.append(t_lbl)
        text_col.append(s_lbl)
        row.append(text_col)

        btn.set_child(row)
        btn.connect("clicked", lambda *_: on_left())

        if on_right:
            rclick = Gtk.GestureClick(button=3)
            rclick.connect("pressed", lambda *_: on_right())
            btn.add_controller(rclick)

        return btn, s_lbl, icon

    def _build_sliders(self, root):
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=7)
        card.add_css_class("cc-card")

        # Brightness
        bri_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        bri_icon_btn = Gtk.Button(tooltip_text="Brillo de pantalla")
        bri_icon_btn.add_css_class("cc-slider-icon-btn")
        bri_icon_btn.set_size_request(32, 26)
        bri_icon_btn.set_hexpand(False)
        bri_cb = Gtk.CenterBox()
        bri_cb.set_center_widget(make_centered_icon("display-brightness-symbolic", 15))
        bri_icon_btn.set_child(bri_cb)
        bri_row.append(bri_icon_btn)

        self.bri_scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 5, 100, 1)
        self.bri_scale.add_css_class("cc-capsule")
        self.bri_scale.set_hexpand(True)
        self.bri_scale.set_draw_value(False)
        self.bri_scale.connect("value-changed", self.on_brightness_changed)
        bri_row.append(self.bri_scale)

        self.bri_pct_lbl = Gtk.Label(label="--%", xalign=1)
        self.bri_pct_lbl.add_css_class("cc-slider-pct")
        self.bri_pct_lbl.set_size_request(34, -1)
        bri_row.append(self.bri_pct_lbl)
        card.append(bri_row)

        # Volume
        vol_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.vol_mute_btn = Gtk.Button(tooltip_text="Silenciar audio")
        self.vol_mute_btn.add_css_class("cc-slider-icon-btn")
        self.vol_mute_btn.set_size_request(32, 26)
        self.vol_mute_btn.set_hexpand(False)
        self.vol_icon = make_centered_icon("audio-volume-high-symbolic", 15)
        vol_cb = Gtk.CenterBox()
        vol_cb.set_center_widget(self.vol_icon)
        self.vol_mute_btn.set_child(vol_cb)
        self.vol_mute_btn.connect("clicked", self.on_toggle_sink_mute)
        vol_row.append(self.vol_mute_btn)

        self.vol_scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, 100, 1)
        self.vol_scale.add_css_class("cc-capsule")
        self.vol_scale.set_hexpand(True)
        self.vol_scale.set_draw_value(False)
        self.vol_scale.connect("value-changed", self.on_volume_changed)
        vol_row.append(self.vol_scale)

        self.vol_pct_lbl = Gtk.Label(label="--%", xalign=1)
        self.vol_pct_lbl.add_css_class("cc-slider-pct")
        self.vol_pct_lbl.set_size_request(34, -1)
        vol_row.append(self.vol_pct_lbl)
        card.append(vol_row)

        root.append(card)

    def _build_media_card(self, root):
        card = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        card.add_css_class("cc-card")

        # Rounded 64x64 Album Art / Fallback Icon
        self.media_art_frame = Gtk.CenterBox()
        self.media_art_frame.add_css_class("cc-media-art-box")
        self.media_art_frame.set_size_request(64, 64)
        self.media_art_frame.set_hexpand(False)
        self.media_art_frame.set_vexpand(False)
        self.media_art_frame.set_halign(Gtk.Align.START)
        self.media_art_frame.set_valign(Gtk.Align.CENTER)
        self.media_art_frame.set_overflow(Gtk.Overflow.HIDDEN)

        self.media_art_fallback = make_centered_icon("audio-x-generic-symbolic", 24)
        self.media_art_frame.set_center_widget(self.media_art_fallback)
        card.append(self.media_art_frame)

        # Right Stack
        right_col = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3, hexpand=True, valign=Gtk.Align.CENTER)

        top_line = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        text_col = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0, hexpand=True, valign=Gtk.Align.CENTER)
        self.media_title = Gtk.Label(label="Sin reproducción", xalign=0, ellipsize=3)
        self.media_title.add_css_class("cc-media-title")
        self.media_artist = Gtk.Label(label="MPRIS inactivo", xalign=0, ellipsize=3)
        self.media_artist.add_css_class("cc-media-artist")
        text_col.append(self.media_title)
        text_col.append(self.media_artist)
        top_line.append(text_col)

        self.play_btn = Gtk.Button(tooltip_text="Reproducir / Pausar")
        self.play_btn.add_css_class("cc-media-play")
        self.play_btn.set_size_request(32, 32)
        self.play_btn.set_hexpand(False)
        self.play_btn.set_valign(Gtk.Align.CENTER)
        self.play_icon = make_centered_icon("media-playback-start-symbolic", 15)
        play_cb = Gtk.CenterBox()
        play_cb.set_center_widget(self.play_icon)
        self.play_btn.set_child(play_cb)
        self.play_btn.connect("clicked", lambda *_: (spawn_bg(["playerctl", "play-pause"]), GLib.timeout_add(220, self.refresh_media)))
        top_line.append(self.play_btn)
        right_col.append(top_line)

        self.media_time_lbl = Gtk.Label(label="0:00 / 0:00", xalign=0)
        self.media_time_lbl.add_css_class("cc-media-time")
        right_col.append(self.media_time_lbl)

        ctrl_line = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        prev_btn = Gtk.Button(tooltip_text="Anterior")
        prev_btn.add_css_class("cc-media-skip")
        prev_btn.set_size_request(24, 24)
        prev_cb = Gtk.CenterBox()
        prev_cb.set_center_widget(make_centered_icon("media-skip-backward-symbolic", 13))
        prev_btn.set_child(prev_cb)
        prev_btn.connect("clicked", lambda *_: (spawn_bg(["playerctl", "previous"]), GLib.timeout_add(240, self.refresh_media)))

        self.wavy_bar = WavyProgressBar(on_seek=self.on_media_seek)

        next_btn = Gtk.Button(tooltip_text="Siguiente")
        next_btn.add_css_class("cc-media-skip")
        next_btn.set_size_request(24, 24)
        next_cb = Gtk.CenterBox()
        next_cb.set_center_widget(make_centered_icon("media-skip-forward-symbolic", 13))
        next_btn.set_child(next_cb)
        next_btn.connect("clicked", lambda *_: (spawn_bg(["playerctl", "next"]), GLib.timeout_add(240, self.refresh_media)))

        ctrl_line.append(prev_btn)
        ctrl_line.append(self.wavy_bar)
        ctrl_line.append(next_btn)
        right_col.append(ctrl_line)

        card.append(right_col)
        root.append(card)

    def _build_notifications_bar(self, root):
        wrap = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)

        bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        bar.add_css_class("cc-notif-bar")

        bell = Gtk.Image.new_from_icon_name("notifications-symbolic")
        bell.set_pixel_size(14)
        bell.set_valign(Gtk.Align.CENTER)
        bar.append(bell)

        self.notif_summary_lbl = Gtk.Label(label="Sin notificaciones", xalign=0, hexpand=True)
        self.notif_summary_lbl.add_css_class("cc-tile-sub")
        bar.append(self.notif_summary_lbl)

        self.dnd_btn = Gtk.Button(tooltip_text="No molestar (DND)")
        self.dnd_btn.add_css_class("cc-mini-btn")
        self.dnd_btn.set_size_request(24, 24)
        self.dnd_btn.set_child(make_centered_icon("notifications-disabled-symbolic", 13))
        self.dnd_btn.connect("clicked", self.on_toggle_dnd)
        bar.append(self.dnd_btn)

        self.notif_expand_btn = Gtk.Button(tooltip_text="Mostrar historial")
        self.notif_expand_btn.add_css_class("cc-mini-btn")
        self.notif_expand_btn.set_size_request(24, 24)
        self.notif_expand_icon = make_centered_icon("pan-down-symbolic", 13)
        self.notif_expand_btn.set_child(self.notif_expand_icon)
        self.notif_expand_btn.connect("clicked", self.on_toggle_notif_drawer)
        bar.append(self.notif_expand_btn)

        clr_btn = Gtk.Button(tooltip_text="Limpiar notificaciones")
        clr_btn.add_css_class("cc-mini-btn")
        clr_btn.set_size_request(24, 24)
        clr_btn.set_child(make_centered_icon("user-trash-symbolic", 13))
        clr_btn.connect("clicked", lambda *_: (run_cmd(["makoctl", "dismiss", "-a"]), self.refresh_notifs()))
        bar.append(clr_btn)

        wrap.append(bar)

        self.notif_drawer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        self.notif_drawer.set_visible(False)
        wrap.append(self.notif_drawer)

        root.append(wrap)

    def _build_utility_dock(self, root):
        dock = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        dock.add_css_class("cc-dock")

        # Left Tab Rail
        rail = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5, valign=Gtk.Align.CENTER)
        rail.set_size_request(76, -1)

        self.dock_tabs = {}
        tab_defs = [
            ("calendar", "Calendario", "x-office-calendar-symbolic"),
            ("perf", "Sistema", "utilities-system-monitor-symbolic"),
            ("apps", "Accesos", "view-grid-symbolic"),
        ]
        for key, label, icon_name in tab_defs:
            btn = Gtk.Button()
            btn.add_css_class("cc-dock-tab")
            col = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3, halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
            col.append(make_centered_icon(icon_name, 16))
            lbl = Gtk.Label(label=label)
            lbl.add_css_class("cc-dock-tab-lbl")
            col.append(lbl)
            btn.set_child(col)
            btn.connect("clicked", lambda _, k=key: self.switch_dock_tab(k))
            rail.append(btn)
            self.dock_tabs[key] = btn

        dock.append(rail)

        # Right Content Stack
        self.dock_stack = Gtk.Stack(hexpand=True)
        self.dock_stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
        self.dock_stack.set_transition_duration(150)

        self.dock_stack.add_named(self._build_calendar_page(), "calendar")
        self.dock_stack.add_named(self._build_perf_page(), "perf")
        self.dock_stack.add_named(self._build_apps_page(), "apps")

        dock.append(self.dock_stack)
        root.append(dock)

        self.switch_dock_tab("calendar")

    def _build_calendar_page(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)

        hdr = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        self.cal_title_btn = Gtk.Button(tooltip_text="Volver a hoy")
        self.cal_title_btn.add_css_class("cc-mini-btn")
        self.cal_title_lbl = Gtk.Label(label="", xalign=0, hexpand=True)
        self.cal_title_lbl.add_css_class("cc-cal-month")
        self.cal_title_btn.set_child(self.cal_title_lbl)
        self.cal_title_btn.set_hexpand(True)
        self.cal_title_btn.connect("clicked", self._cal_reset_today)

        prev_m = Gtk.Button(tooltip_text="Mes anterior")
        prev_m.add_css_class("cc-mini-btn")
        prev_m.set_size_request(22, 22)
        prev_m.set_child(make_centered_icon("go-previous-symbolic", 12))
        prev_m.connect("clicked", lambda *_: self._cal_shift(-1))

        next_m = Gtk.Button(tooltip_text="Mes siguiente")
        next_m.add_css_class("cc-mini-btn")
        next_m.set_size_request(22, 22)
        next_m.set_child(make_centered_icon("go-next-symbolic", 12))
        next_m.connect("clicked", lambda *_: self._cal_shift(1))

        hdr.append(self.cal_title_btn)
        hdr.append(prev_m)
        hdr.append(next_m)
        box.append(hdr)

        self.cal_grid = Gtk.Grid(column_spacing=2, row_spacing=2, column_homogeneous=True)
        box.append(self.cal_grid)
        self._render_calendar()
        return box

    def _cal_reset_today(self, *_):
        self.cal_today = datetime.date.today()
        self.cal_year = self.cal_today.year
        self.cal_month = self.cal_today.month
        self._render_calendar()

    def _cal_shift(self, delta):
        m = self.cal_month + delta
        y = self.cal_year
        if m < 1:
            m = 12
            y -= 1
        elif m > 12:
            m = 1
            y += 1
        self.cal_year, self.cal_month = y, m
        self._render_calendar()

    def _render_calendar(self):
        while child := self.cal_grid.get_first_child():
            self.cal_grid.remove(child)

        self.cal_title_lbl.set_text(f"{MONTH_NAMES_ES[self.cal_month]} {self.cal_year}")
        for idx, wd in enumerate(("Lu", "Ma", "Mi", "Ju", "Vi", "Sá", "Do")):
            lbl = Gtk.Label(label=wd, halign=Gtk.Align.CENTER)
            lbl.add_css_class("cc-cal-wd")
            self.cal_grid.attach(lbl, idx, 0, 1, 1)

        cal = calendar.Calendar(firstweekday=0)
        weeks = cal.monthdatescalendar(self.cal_year, self.cal_month)
        for r, week in enumerate(weeks[:6], start=1):
            for c, d in enumerate(week):
                lbl = Gtk.Label(label=str(d.day), halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
                lbl.set_size_request(24, 21)
                lbl.add_css_class("cc-cal-day")
                if d.month != self.cal_month:
                    lbl.add_css_class("other")
                if d == self.cal_today:
                    lbl.add_css_class("today")
                self.cal_grid.attach(lbl, c, r, 1, 1)

    def _build_perf_page(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=7, valign=Gtk.Align.CENTER)
        self.cpu_val, self.cpu_bar = self._make_metric_row("CPU", box)
        self.gpu_val, self.gpu_bar = self._make_metric_row("GPU", box)
        self.mem_val, self.mem_bar = self._make_metric_row("RAM", box)
        self.disk_val, self.disk_bar = self._make_metric_row("Disco /", box)
        return box

    def _make_metric_row(self, name, parent):
        block = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3)
        top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        lbl = Gtk.Label(label=name, xalign=0, hexpand=True)
        lbl.add_css_class("cc-mono-dim")
        val = Gtk.Label(label="--%", xalign=1)
        val.add_css_class("cc-mono")
        top.append(lbl)
        top.append(val)

        bar = Gtk.ProgressBar()
        bar.add_css_class("cc-bar")
        bar.set_fraction(0.0)
        block.append(top)
        block.append(bar)
        parent.append(block)
        return val, bar

    def _build_apps_page(self):
        grid = Gtk.Grid(column_spacing=7, row_spacing=7, column_homogeneous=True, row_homogeneous=True, valign=Gtk.Align.CENTER)
        apps = [
            ("Monitor", "utilities-system-monitor-symbolic", ["footclient", "-e", "btop"]),
            ("Wallpapers", "preferences-desktop-wallpaper-symbolic", ["rofi", "-show", "wallpaper"]),
            ("Terminal", "utilities-terminal-symbolic", ["footclient"]),
            ("Archivos", "system-file-manager-symbolic", ["thunar"]),
        ]
        for idx, (label, icon_name, cmd) in enumerate(apps):
            btn = Gtk.Button()
            btn.add_css_class("cc-app-btn")
            col = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4, halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
            col.append(make_centered_icon(icon_name, 18))
            lbl = Gtk.Label(label=label, ellipsize=3)
            lbl.add_css_class("cc-tile-title")
            col.append(lbl)
            btn.set_child(col)
            btn.connect("clicked", lambda _, c=cmd: (self.close(), spawn_bg(c)))
            grid.attach(btn, idx % 2, idx // 2, 1, 1)
        return grid

    def switch_dock_tab(self, key):
        self.dock_stack.set_visible_child_name(key)
        for k, btn in self.dock_tabs.items():
            if k == key:
                btn.add_css_class("active")
            else:
                btn.remove_css_class("active")

        if key == "perf":
            self.update_perf()
            if not self.perf_timer_id:
                self.perf_timer_id = GLib.timeout_add(1500, self.update_perf)
        elif self.perf_timer_id:
            GLib.source_remove(self.perf_timer_id)
            self.perf_timer_id = None

    def _async_bootstrap(self):
        self._updating_sliders = True
        try:
            bl_base = "/sys/class/backlight"
            bl_devs = sorted(os.listdir(bl_base)) if os.path.isdir(bl_base) else []
            if bl_devs:
                bl_path = os.path.join(bl_base, bl_devs[0])
                with open(os.path.join(bl_path, "brightness")) as f1, open(os.path.join(bl_path, "max_brightness")) as f2:
                    cur_b, max_b = int(f1.read().strip()), int(f2.read().strip())
                    if max_b > 0:
                        pct = int((cur_b / max_b) * 100)
                        self.bri_scale.set_value(pct)
                        self.bri_pct_lbl.set_text(f"{pct}%")
        except Exception:
            pass
        self._updating_sliders = False

        def worker():
            tasks = {
                "dnd": ["makoctl", "mode"],
                "afk": [os.path.expanduser("~/.local/bin/afk-mode"), "status"],
                "night": ["pgrep", "-x", "hyprsunset"],
                "vol": ["wpctl", "get-volume", "@DEFAULT_AUDIO_SINK@"],
                "mic": ["wpctl", "get-volume", "@DEFAULT_AUDIO_SOURCE@"],
                "wifi": ["nmcli", "-t", "-f", "TYPE,STATE,CONNECTION", "dev", "status"],
                "bt": ["bluetoothctl", "show"],
                "mon": ["hyprctl", "monitors", "-j"],
                "meta": ["playerctl", "metadata", "--format", "{{status}}\n{{title}}\n{{artist}}\n{{mpris:length}}\n{{mpris:artUrl}}"],
                "pos": ["playerctl", "position"],
                "hist": ["makoctl", "history"],
            }
            with ThreadPoolExecutor(max_workers=8) as pool:
                futs = {k: pool.submit(run_cmd, cmd) for k, cmd in tasks.items()}
                res = {k: fut.result() for k, fut in futs.items()}

            dnd = "dnd" in res["dnd"]
            afk = any(w in res["afk"].lower() for w in ("active", "on", "true", "1"))
            night = bool(res["night"])
            vol_raw = res["vol"]
            mic_raw = res["mic"]
            wifi_raw = res["wifi"]
            bt_raw = res["bt"]
            mon_raw = res["mon"]
            m_meta = res["meta"]
            m_pos = res["pos"]
            hist_raw = res["hist"]

            def apply_ui():
                self.uptime_lbl.set_text(read_uptime_str())
                self._apply_dnd_state(dnd)
                self._apply_afk_state(afk)
                self._apply_night_state(night)
                self._apply_mic_state("MUTED" in mic_raw)

                active_ssid = ""
                for line in wifi_raw.splitlines():
                    parts = line.split(":", 2)
                    if len(parts) == 3 and parts[0] == "wifi" and parts[1] == "connected":
                        active_ssid = parts[2].strip()
                        break
                if active_ssid:
                    self.wifi_tile.add_css_class("active")
                    self.wifi_sub.set_text(active_ssid)
                else:
                    self.wifi_tile.remove_css_class("active")
                    self.wifi_sub.set_text("Desconectado")

                if "Powered: yes" in bt_raw:
                    self.bt_tile.add_css_class("active")
                    self.bt_sub.set_text("Activo")
                else:
                    self.bt_tile.remove_css_class("active")
                    self.bt_sub.set_text("Inactivo")

                try:
                    mons = json.loads(mon_raw)
                    if len(mons) == 1:
                        m0 = mons[0]
                        self.disp_sub.set_text(f"{m0['width']}×{m0['height']}")
                    elif len(mons) > 1:
                        self.disp_sub.set_text(f"{len(mons)} pantallas")
                except Exception:
                    pass

                self._apply_sink_state(vol_raw)
                self._apply_media_raw(m_meta, m_pos)
                self._render_notifs_raw(hist_raw)
                return False

            GLib.idle_add(apply_ui)

        threading.Thread(target=worker, daemon=True).start()
        return False

    def on_refresh_all(self, *_):
        self._async_bootstrap()
        if self.dock_stack.get_visible_child_name() == "perf":
            self.update_perf()

    def _apply_dnd_state(self, dnd):
        if dnd:
            self.dnd_btn.add_css_class("active")
        else:
            self.dnd_btn.remove_css_class("active")

    def _apply_afk_state(self, afk):
        if afk:
            self.afk_btn.add_css_class("active")
        else:
            self.afk_btn.remove_css_class("active")

    def _apply_night_state(self, active):
        if active:
            self.night_tile.add_css_class("active")
            self.night_sub.set_text("4200K activa")
        else:
            self.night_tile.remove_css_class("active")
            self.night_sub.set_text("Inactiva")

    def _apply_mic_state(self, muted):
        if muted:
            self.mic_btn.remove_css_class("active")
            self.mic_icon.set_from_icon_name("microphone-sensitivity-muted-symbolic")
        else:
            self.mic_btn.add_css_class("active")
            self.mic_icon.set_from_icon_name("audio-input-microphone-symbolic")

    def _apply_sink_state(self, vol_raw):
        if "Volume:" in vol_raw:
            try:
                pct = int(min(100, max(0, float(vol_raw.split("Volume:")[1].strip().split()[0]) * 100)))
                self._updating_sliders = True
                self.vol_scale.set_value(pct)
                self._updating_sliders = False
                self.vol_pct_lbl.set_text(f"{pct}%")
            except Exception:
                self._updating_sliders = False
        muted = "MUTED" in vol_raw
        if muted:
            self.vol_mute_btn.add_css_class("muted")
            self.vol_icon.set_from_icon_name("audio-volume-muted-symbolic")
        else:
            self.vol_mute_btn.remove_css_class("muted")
            self.vol_icon.set_from_icon_name("audio-volume-high-symbolic")

    def _apply_media_raw(self, meta_raw, pos_raw):
        lines = meta_raw.splitlines() if meta_raw else []
        if len(lines) < 2 or not lines[1].strip():
            self.media_playing = False
            self.media_length_sec = 0.0
            self.media_title.set_text("Sin reproducción")
            self.media_artist.set_text("MPRIS inactivo")
            self.media_time_lbl.set_text("0:00 / 0:00")
            self.play_btn.remove_css_class("playing")
            self.play_icon.set_from_icon_name("media-playback-start-symbolic")
            self.media_art_frame.remove_css_class("playing")
            self.wavy_bar.set_progress(0.0, False)
            self._set_album_art(None)
            return

        status = lines[0].strip()
        title = lines[1].strip()
        artist = lines[2].strip() if len(lines) > 2 and lines[2].strip() else "Reproduciendo"
        length_us = int(lines[3].strip()) if len(lines) > 3 and lines[3].strip().isdigit() else 0
        art_url = lines[4].strip() if len(lines) > 4 else ""

        self.media_length_sec = length_us / 1_000_000.0
        try:
            pos_sec = float(pos_raw) if pos_raw else 0.0
        except ValueError:
            pos_sec = 0.0

        self.media_playing = status.lower() == "playing"
        self.media_title.set_text(title)
        self.media_artist.set_text(artist)

        if self.media_length_sec > 0:
            self.media_time_lbl.set_text(f"{fmt_time(pos_sec)} / {fmt_time(self.media_length_sec)}")
            frac = pos_sec / self.media_length_sec
        else:
            self.media_time_lbl.set_text(fmt_time(pos_sec))
            frac = 0.0

        self.wavy_bar.set_progress(frac, self.media_playing)

        if self.media_playing:
            self.play_btn.add_css_class("playing")
            self.play_icon.set_from_icon_name("media-playback-pause-symbolic")
            self.media_art_frame.add_css_class("playing")
            if not self.wave_timer_id:
                self.wave_timer_id = GLib.timeout_add(90, self._tick_media_wave)
        else:
            self.play_btn.remove_css_class("playing")
            self.play_icon.set_from_icon_name("media-playback-start-symbolic")
            self.media_art_frame.remove_css_class("playing")
            if self.wave_timer_id:
                GLib.source_remove(self.wave_timer_id)
                self.wave_timer_id = None

        if art_url != self.last_art_url:
            self.last_art_url = art_url
            self._load_art_async(art_url)

    def _tick_media_wave(self):
        if not self.media_playing or not self.is_visible():
            self.wave_timer_id = None
            return False
        return self.wavy_bar.advance_phase()

    def _load_art_async(self, art_url):
        if not art_url:
            self._set_album_art(None)
            return
        if art_url.startswith("file://"):
            path = urllib.parse.unquote(art_url[7:])
            if os.path.exists(path):
                self._set_album_art(path)
                return
        if art_url.startswith("http://") or art_url.startswith("https://"):
            def fetch():
                try:
                    req = urllib.request.Request(art_url, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=2) as resp:
                        data = resp.read()
                    loader = GdkPixbuf.PixbufLoader()
                    loader.write(data)
                    loader.close()
                    pix = loader.get_pixbuf()
                    GLib.idle_add(lambda: self._set_album_art_pixbuf(pix))
                except Exception:
                    GLib.idle_add(lambda: self._set_album_art(None))
            threading.Thread(target=fetch, daemon=True).start()
            return
        self._set_album_art(None)

    def _set_album_art(self, local_path):
        if local_path and os.path.exists(local_path):
            art = CoverImage(64, 64, radius=11)
            art.set_file(local_path)
            self.media_art_frame.set_center_widget(art)
        else:
            self.media_art_frame.set_center_widget(make_centered_icon("audio-x-generic-symbolic", 24))

    def _set_album_art_pixbuf(self, pixbuf):
        if not pixbuf:
            return False
        art = CoverImage(64, 64, radius=11)
        art.set_pixbuf(pixbuf)
        self.media_art_frame.set_center_widget(art)
        return False

    def on_media_seek(self, ratio):
        if self.media_length_sec > 0:
            target = round(self.media_length_sec * ratio, 1)
            spawn_bg(["playerctl", "position", str(target)])
            self.wavy_bar.set_progress(ratio, self.media_playing)
            self.media_time_lbl.set_text(f"{fmt_time(target)} / {fmt_time(self.media_length_sec)}")

    def refresh_media(self):
        m_meta = run_cmd(["playerctl", "metadata", "--format", "{{status}}\n{{title}}\n{{artist}}\n{{mpris:length}}\n{{mpris:artUrl}}"])
        m_pos = run_cmd(["playerctl", "position"])
        self._apply_media_raw(m_meta, m_pos)
        return False

    def on_key_pressed(self, _ctrl, keyval, _keycode, _state):
        if keyval == Gdk.KEY_Escape:
            self.close()
            return True
        return False

    def on_toggle_dnd(self, *_):
        run_cmd(["makoctl", "mode", "-t", "dnd"])
        self._apply_dnd_state("dnd" in run_cmd(["makoctl", "mode"]))

    def on_toggle_afk(self, *_):
        afk_bin = os.path.expanduser("~/.local/bin/afk-mode")
        run_cmd([afk_bin, "toggle"])
        run_cmd(["pkill", "-SIGRTMIN+8", "waybar"])
        afk = any(w in run_cmd([afk_bin, "status"]).lower() for w in ("active", "on", "true", "1"))
        self._apply_afk_state(afk)

    def on_toggle_mic(self, *_):
        run_cmd(["wpctl", "set-mute", "@DEFAULT_AUDIO_SOURCE@", "toggle"])
        mic_raw = run_cmd(["wpctl", "get-volume", "@DEFAULT_AUDIO_SOURCE@"])
        self._apply_mic_state("MUTED" in mic_raw)

    def on_toggle_sink_mute(self, *_):
        run_cmd(["wpctl", "set-mute", "@DEFAULT_AUDIO_SINK@", "toggle"])
        vol_raw = run_cmd(["wpctl", "get-volume", "@DEFAULT_AUDIO_SINK@"])
        self._apply_sink_state(vol_raw)

    def on_toggle_bt_power(self):
        bt_raw = run_cmd(["bluetoothctl", "show"])
        if "Powered: yes" in bt_raw:
            run_cmd(["bluetoothctl", "power", "off"])
            self.bt_tile.remove_css_class("active")
            self.bt_sub.set_text("Inactivo")
        else:
            run_cmd(["bluetoothctl", "power", "on"])
            self.bt_tile.add_css_class("active")
            self.bt_sub.set_text("Activo")

    def on_toggle_night_light(self):
        if run_cmd(["pgrep", "-x", "hyprsunset"]):
            run_cmd(["pkill", "-x", "hyprsunset"])
            self._apply_night_state(False)
        else:
            spawn_bg(["hyprsunset", "-t", "4200"])
            self._apply_night_state(True)

    def on_volume_changed(self, scale):
        val = int(scale.get_value())
        self.vol_pct_lbl.set_text(f"{val}%")
        if not self._updating_sliders:
            spawn_bg(["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@", f"{val}%"])

    def on_brightness_changed(self, scale):
        val = int(scale.get_value())
        self.bri_pct_lbl.set_text(f"{val}%")
        if not self._updating_sliders:
            spawn_bg(["brightnessctl", "set", f"{val}%"])

    def update_perf(self):
        if self.dock_stack.get_visible_child_name() != "perf" or not self.is_visible():
            self.perf_timer_id = None
            return False
        idle, total = read_cpu_sample()
        d_idle = idle - self.prev_idle
        d_total = max(1, total - self.prev_total)
        cpu_pct = max(0, min(100, int(100 * (1 - d_idle / d_total))))
        self.prev_idle, self.prev_total = idle, total

        gpu_pct = max(0, min(100, read_gpu_usage()))
        used_g, tot_g, mem_pct = read_mem_info()
        r_u = shutil.disk_usage("/")
        r_pct = int((r_u.used / r_u.total) * 100)

        temps = read_hwmon_temps()
        cpu_t = temps.get("k10temp") or temps.get("coretemp") or temps.get("acpitz_0")
        gpu_t = temps.get("amdgpu") or temps.get("nouveau") or temps.get("radeon") or temps.get("i915")

        self.cpu_val.set_text(f"{cpu_pct}% · {cpu_t}°C" if cpu_t else f"{cpu_pct}%")
        self.cpu_bar.set_fraction(cpu_pct / 100.0)

        self.gpu_val.set_text(f"{gpu_pct}% · {gpu_t}°C" if gpu_t else f"{gpu_pct}%")
        self.gpu_bar.set_fraction(gpu_pct / 100.0)

        self.mem_val.set_text(f"{used_g}/{tot_g}G ({mem_pct}%)")
        self.mem_bar.set_fraction(mem_pct / 100.0)

        self.disk_val.set_text(f"{r_pct}%")
        self.disk_bar.set_fraction(r_pct / 100.0)
        return True

    def on_toggle_notif_drawer(self, *_):
        self.notifs_expanded = not self.notifs_expanded
        self.notif_drawer.set_visible(self.notifs_expanded and self.notifs_count > 0)
        self.notif_expand_icon.set_from_icon_name(
            "pan-up-symbolic" if self.notifs_expanded else "pan-down-symbolic"
        )

    def refresh_notifs(self):
        self._render_notifs_raw(run_cmd(["makoctl", "history"]))

    def _render_notifs_raw(self, raw):
        while child := self.notif_drawer.get_first_child():
            self.notif_drawer.remove(child)
        items = []
        if raw:
            try:
                data = json.loads(raw)
                for n in data.get("data", [[]])[0][:3]:
                    items.append((
                        n.get("summary", {}).get("data", "Notificación"),
                        n.get("body", {}).get("data", ""),
                    ))
            except Exception:
                cur_sum = None
                cur_app = ""
                for line in raw.splitlines():
                    if line.startswith("Notification "):
                        if cur_sum:
                            items.append((cur_sum, cur_app))
                        cur_sum = line.split(":", 1)[1].strip() if ":" in line else line
                        cur_app = ""
                    elif line.strip().startswith("App name:") and not cur_app:
                        cur_app = line.split(":", 1)[1].strip()
                if cur_sum:
                    items.append((cur_sum, cur_app))
                items = items[:3]
        self.notifs_count = len(items)
        if not items:
            self.notif_summary_lbl.set_text("Sin notificaciones")
            self.notif_drawer.set_visible(False)
            return

        noun = "notificación" if len(items) == 1 else "notificaciones"
        self.notif_summary_lbl.set_text(f"{len(items)} {noun}")
        for summary, body in items:
            box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1)
            box.add_css_class("cc-notif-item")
            s_lbl = Gtk.Label(label=summary, xalign=0, ellipsize=3)
            s_lbl.add_css_class("cc-tile-title")
            box.append(s_lbl)
            if body and body != summary:
                b_lbl = Gtk.Label(label=body, xalign=0, ellipsize=3)
                b_lbl.add_css_class("cc-tile-sub")
                box.append(b_lbl)
            self.notif_drawer.append(box)

        self.notif_drawer.set_visible(self.notifs_expanded)


class ControlCenterApp(Adw.Application):
    def __init__(self):
        super().__init__(application_id="com.cupertino.controlcenter")

    def do_activate(self):
        win = self.get_active_window()
        if win:
            win.close()
            return
        Adw.StyleManager.get_default().set_color_scheme(Adw.ColorScheme.FORCE_DARK)
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_USER
        )
        win = ControlCenterWindow(self)
        win.present()


if __name__ == "__main__":
    app = ControlCenterApp()
    app.run(None)
