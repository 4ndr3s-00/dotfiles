#!/usr/bin/env python3
"""
Cupertino Obsidian — Edge-to-Edge Desktop Audio Visualizer + Top-Left Desktop Clock
Shared single GTK4 + Gtk4LayerShell + Cairo process (~0-5 MB extra for the clock).
Features:
- 60fps instant-attack bars with Peak Hold caps
- Top-left English 12h AM/PM clock + date (Layer.BOTTOM, click-through)
- Independent adaptive light/dark contrast per region (bottom & top-left)
"""

import ctypes
import datetime
import os
import signal
import subprocess
import threading
import time
import cairo
import gi

for lib in ("libgtk4-layer-shell.so", "libgtk4-layer-shell.so.0"):
    try:
        ctypes.CDLL(lib, mode=ctypes.RTLD_GLOBAL)
        break
    except OSError:
        pass

gi.require_version("Gtk", "4.0")
gi.require_version("Gtk4LayerShell", "1.0")
gi.require_version("GdkPixbuf", "2.0")
gi.require_version("Pango", "1.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Gdk, GdkPixbuf, GLib, Gtk, Gtk4LayerShell, Pango, PangoCairo

BARS_COUNT = 48
CONF_PATH = os.path.expanduser("~/.config/waybar/cava.conf")
WALLPAPER_LINK = os.path.expanduser("~/.config/hypr/current_wallpaper")

DAYS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

CSS = """
window, drawingarea {
    background-color: transparent;
}
"""


def sample_wallpaper_contrast():
    try:
        target = os.path.realpath(WALLPAPER_LINK)
        if not os.path.isfile(target):
            return False, False
        pix = GdkPixbuf.Pixbuf.new_from_file_at_scale(target, 32, 18, False)
        pixels = pix.get_pixels()
        n_ch = pix.get_n_channels()
        rowstride = pix.get_rowstride()

        def avg_lum(x0, x1, y0, y1):
            tot, cnt = 0.0, 0
            for y in range(y0, y1):
                ro = y * rowstride
                for x in range(x0, x1):
                    i = ro + x * n_ch
                    r, g, b = pixels[i], pixels[i + 1], pixels[i + 2]
                    tot += (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
                    cnt += 1
            return (tot / max(1, cnt)) > 0.55

        return avg_lum(0, 32, 13, 18) > 0.44, avg_lum(0, 9, 1, 5) > 0.42
    except Exception:
        return False, False


class DesktopWidgets(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="com.cupertino.desktopcava")
        self.bars = [0.0] * BARS_COUNT
        self.peaks = [0.0] * BARS_COUNT
        self.target_bars = [0.0] * BARS_COUNT
        self.last_sound = 0.0
        self.visible_alpha = 0.0
        self.bottom_light = False
        self.top_left_light = False
        self.area = None
        self.clock_area = None
        self.last_minute = -1

    def do_activate(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        # 1. Bottom Cava Visualizer
        win = Gtk.ApplicationWindow(application=self)
        win.set_decorated(False)
        win.set_default_size(-1, 130)

        Gtk4LayerShell.init_for_window(win)
        Gtk4LayerShell.set_layer(win, Gtk4LayerShell.Layer.BOTTOM)
        Gtk4LayerShell.set_namespace(win, "desktop-cava")
        Gtk4LayerShell.set_exclusive_zone(win, 0)
        Gtk4LayerShell.set_anchor(win, Gtk4LayerShell.Edge.BOTTOM, True)
        Gtk4LayerShell.set_anchor(win, Gtk4LayerShell.Edge.LEFT, True)
        Gtk4LayerShell.set_anchor(win, Gtk4LayerShell.Edge.RIGHT, True)
        Gtk4LayerShell.set_keyboard_mode(win, Gtk4LayerShell.KeyboardMode.NONE)

        self.area = Gtk.DrawingArea()
        self.area.set_content_height(130)
        self.area.set_hexpand(True)
        self.area.set_draw_func(self.on_draw_cava)
        win.set_child(self.area)
        win.connect("realize", self._click_through)
        win.present()

        # 2. Top-Left Minimalist English Clock
        cwin = Gtk.ApplicationWindow(application=self)
        cwin.set_decorated(False)
        cwin.set_default_size(540, 150)

        Gtk4LayerShell.init_for_window(cwin)
        Gtk4LayerShell.set_layer(cwin, Gtk4LayerShell.Layer.BOTTOM)
        Gtk4LayerShell.set_namespace(cwin, "desktop-clock")
        Gtk4LayerShell.set_exclusive_zone(cwin, 0)
        Gtk4LayerShell.set_anchor(cwin, Gtk4LayerShell.Edge.TOP, True)
        Gtk4LayerShell.set_anchor(cwin, Gtk4LayerShell.Edge.LEFT, True)
        Gtk4LayerShell.set_margin(cwin, Gtk4LayerShell.Edge.TOP, 44)
        Gtk4LayerShell.set_margin(cwin, Gtk4LayerShell.Edge.LEFT, 26)
        Gtk4LayerShell.set_keyboard_mode(cwin, Gtk4LayerShell.KeyboardMode.NONE)

        self.clock_area = Gtk.DrawingArea()
        self.clock_area.set_content_width(540)
        self.clock_area.set_content_height(150)
        self.clock_area.set_draw_func(self.on_draw_clock)
        cwin.set_child(self.clock_area)
        cwin.connect("realize", self._click_through)
        cwin.present()

        self.refresh_contrast()
        GLib.unix_signal_add(GLib.PRIORITY_DEFAULT, signal.SIGUSR1, self._on_sigusr1)
        threading.Thread(target=self.cava_reader, daemon=True).start()
        GLib.timeout_add(16, self.tick_cava)
        GLib.timeout_add_seconds(5, self.tick_clock)

    def _click_through(self, win):
        surf = win.get_surface()
        if surf:
            surf.set_input_region(cairo.Region())

    def _on_sigusr1(self):
        self.refresh_contrast()
        return True

    def refresh_contrast(self):
        def worker():
            b_l, tl_l = sample_wallpaper_contrast()
            self.bottom_light = b_l
            self.top_left_light = tl_l
            if self.clock_area:
                GLib.idle_add(self.clock_area.queue_draw)
        threading.Thread(target=worker, daemon=True).start()

    def cava_reader(self):
        proc = subprocess.Popen(
            ["cava", "-p", CONF_PATH],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            bufsize=1,
        )
        for line in proc.stdout:
            parts = [p for p in line.strip().rstrip(";").split(";") if p.isdigit()]
            if len(parts) == BARS_COUNT:
                vals = [min(100, max(0, int(x))) / 100.0 for x in parts]
                self.target_bars = vals
                if any(v > 0.01 for v in vals):
                    self.last_sound = time.monotonic()

    def tick_clock(self):
        now = datetime.datetime.now()
        if now.minute != self.last_minute:
            self.last_minute = now.minute
            if self.clock_area:
                self.clock_area.queue_draw()
        return True

    def tick_cava(self):
        now = time.monotonic()
        active = (now - self.last_sound) < 1.5
        if active:
            self.visible_alpha = min(1.0, self.visible_alpha + 0.14)
        else:
            self.visible_alpha = max(0.0, self.visible_alpha - 0.06)

        if self.visible_alpha <= 0.001 and not active:
            return True

        changed = False
        for i in range(BARS_COUNT):
            target = self.target_bars[i] ** 0.82
            diff = target - self.bars[i]
            if abs(diff) > 0.002:
                factor = 0.92 if diff > 0 else 0.48
                self.bars[i] += diff * factor
                changed = True
            if self.bars[i] >= self.peaks[i]:
                self.peaks[i] = self.bars[i]
                changed = True
            elif self.peaks[i] > 0.0:
                self.peaks[i] = max(0.0, self.peaks[i] - 0.012)
                changed = True

        if changed or self.visible_alpha > 0.0:
            self.area.queue_draw()
        return True

    def on_draw_clock(self, _area, cr, _width, _height):
        now = datetime.datetime.now()
        self.last_minute = now.minute
        time_str = now.strftime("%I:%M %p").lstrip("0")
        date_str = f"{DAYS_EN[now.weekday()]}, {MONTHS_EN[now.month - 1]} {now.day:02d}"

        if self.top_left_light:
            fr, fg, fb, fa = 0.06, 0.07, 0.09, 0.78
            sr, sg, sb, sa = 0.96, 0.96, 0.98, 0.45
        else:
            fr, fg, fb, fa = 0.96, 0.96, 0.97, 0.62
            sr, sg, sb, sa = 0.03, 0.03, 0.05, 0.28

        # Time (12h AM/PM)
        layout = PangoCairo.create_layout(cr)
        layout.set_font_description(Pango.FontDescription("Inter Bold 64"))
        layout.set_text(time_str, -1)

        cr.move_to(2, 2)
        PangoCairo.layout_path(cr, layout)
        cr.set_source_rgba(fr, fg, fb, fa)
        cr.fill_preserve()
        cr.set_source_rgba(sr, sg, sb, sa)
        cr.set_line_width(0.9)
        cr.stroke()

        # Date in English
        d_layout = PangoCairo.create_layout(cr)
        d_layout.set_font_description(Pango.FontDescription("Inter Medium 18"))
        d_layout.set_text(date_str, -1)

        cr.move_to(6, 102)
        PangoCairo.layout_path(cr, d_layout)
        cr.set_source_rgba(fr, fg, fb, fa * 0.85)
        cr.fill_preserve()
        cr.set_source_rgba(sr, sg, sb, sa * 0.85)
        cr.set_line_width(0.7)
        cr.stroke()

    def on_draw_cava(self, _area, cr, width, height):
        if self.visible_alpha <= 0.01:
            return

        pad_x = 10.0
        usable_w = max(1.0, width - 2 * pad_x)
        slot = usable_w / BARS_COUNT
        bar_w = max(3.0, slot * 0.56)
        max_h = height - 8.0

        if self.bottom_light:
            fr, fg, fb = 0.07, 0.08, 0.10
            sr, sg, sb, sa = 0.96, 0.96, 0.98, 0.34
        else:
            fr, fg, fb = 0.96, 0.96, 0.97
            sr, sg, sb, sa = 0.04, 0.04, 0.06, 0.28

        for i, val in enumerate(self.bars):
            bh = max(3.0, val * max_h)
            x = pad_x + i * slot + (slot - bar_w) / 2.0
            y = height - bh

            cr.rectangle(x, y, bar_w, bh)
            grad = cairo.LinearGradient(x, height, x, y)
            top_a = (0.35 + 0.32 * val) * self.visible_alpha
            bot_a = 0.14 * self.visible_alpha
            grad.add_color_stop_rgba(0.0, fr, fg, fb, bot_a)
            grad.add_color_stop_rgba(1.0, fr, fg, fb, top_a)
            cr.set_source(grad)
            cr.fill_preserve()
            cr.set_source_rgba(sr, sg, sb, sa * self.visible_alpha)
            cr.set_line_width(0.9)
            cr.stroke()

            pk = self.peaks[i]
            if pk > 0.02:
                py = height - max(3.0, pk * max_h) - 3.0
                cr.rectangle(x, max(0.0, py), bar_w, 2.0)
                cr.set_source_rgba(fr, fg, fb, 0.78 * self.visible_alpha)
                cr.fill()


if __name__ == "__main__":
    app = DesktopWidgets()
    app.run(None)
