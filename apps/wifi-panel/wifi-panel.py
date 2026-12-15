#!/usr/bin/env python3
"""
Cupertino Obsidian — macOS-style Wi-Fi Panel (GTK4/Libadwaita)
Zero idle RAM: opens on Waybar Wi-Fi click or Control Center, closes on Escape.
"""

import subprocess
import threading
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, GLib, Gtk

CSS = """
window.wifi-window {
    background-color: transparent;
}

.wifi-container {
    background-color: rgba(14, 15, 20, 0.88);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 16px;
    padding: 14px;
    margin: 4px;
}

.wifi-title {
    font-family: "Inter", sans-serif;
    font-size: 13px;
    font-weight: 700;
    color: #F5F5F7;
}

.wifi-section {
    font-family: "Inter", sans-serif;
    font-size: 11px;
    font-weight: 600;
    color: #6E6E73;
    margin-top: 4px;
}

.wifi-row {
    background-color: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 10px;
    padding: 8px 10px;
    color: #F5F5F7;
    transition: all 140ms ease;
}

.wifi-row:hover {
    background-color: rgba(255, 255, 255, 0.09);
    border-color: rgba(255, 255, 255, 0.16);
}

.wifi-row.connected {
    background-color: rgba(255, 255, 255, 0.09);
    border-color: rgba(255, 255, 255, 0.18);
}

.wifi-ssid {
    font-family: "Inter", sans-serif;
    font-size: 12px;
    font-weight: 600;
    color: #F5F5F7;
}

.wifi-sub {
    font-family: "Inter", sans-serif;
    font-size: 10.5px;
    color: #A1A1AA;
}

.wifi-dot {
    color: #FF3B30;
    font-size: 10px;
}

.wifi-icon-btn {
    background-color: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 999px;
    min-width: 28px;
    min-height: 28px;
    color: #F5F5F7;
}

.wifi-icon-btn:hover {
    background-color: rgba(255, 255, 255, 0.12);
}

.wifi-footer-btn {
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.09);
    border-radius: 9px;
    padding: 6px 10px;
    font-family: "Inter", sans-serif;
    font-size: 11px;
    font-weight: 600;
    color: #A1A1AA;
}

.wifi-footer-btn:hover {
    background-color: rgba(255, 255, 255, 0.10);
    color: #F5F5F7;
}

.wifi-pass-box {
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 59, 48, 0.45);
    border-radius: 10px;
    padding: 8px 10px;
}

.wifi-connect-btn {
    background-color: #FF3B30;
    border-radius: 8px;
    padding: 5px 12px;
    font-family: "Inter", sans-serif;
    font-size: 11px;
    font-weight: 600;
    color: #FFFFFF;
}

switch:checked {
    background-color: #FF3B30;
}
"""


def run_cmd(cmd, timeout=4):
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return res.returncode, res.stdout.strip(), res.stderr.strip()
    except Exception as exc:
        return 1, "", str(exc)


def signal_icon(sig):
    if sig >= 75:
        return "network-wireless-signal-excellent-symbolic"
    if sig >= 50:
        return "network-wireless-signal-good-symbolic"
    if sig >= 25:
        return "network-wireless-signal-ok-symbolic"
    return "network-wireless-signal-weak-symbolic"


def scan_networks():
    _, radio, _ = run_cmd(["nmcli", "radio", "wifi"])
    if radio.lower() != "enabled":
        return False, [], set()

    _, saved_raw, _ = run_cmd(["nmcli", "-t", "-f", "NAME,TYPE", "connection", "show"])
    saved = set()
    for line in saved_raw.splitlines():
        parts = line.rsplit(":", 1)
        if len(parts) == 2 and parts[1] == "802-11-wireless":
            saved.add(parts[0])

    _, raw, _ = run_cmd(["nmcli", "-t", "-f", "IN-USE,SSID,SECURITY,SIGNAL", "dev", "wifi", "list"], timeout=6)
    nets = {}
    for line in raw.splitlines():
        parts = line.split(":")
        if len(parts) < 4:
            continue
        in_use = parts[0].strip() == "*"
        sig = int(parts[-1]) if parts[-1].isdigit() else 0
        sec = parts[-2].strip()
        ssid = ":".join(parts[1:-2])
        if not ssid.strip():
            continue
        if ssid not in nets:
            nets[ssid] = {"ssid": ssid, "sec": sec, "sig": sig, "in_use": in_use}
        else:
            nets[ssid]["in_use"] = nets[ssid]["in_use"] or in_use
            if sig > nets[ssid]["sig"]:
                nets[ssid]["sig"] = sig

    ordered = sorted(nets.values(), key=lambda x: (not x["in_use"], x["ssid"] not in saved, -x["sig"]))
    return True, ordered, saved


class WifiPanelWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app, title="Wi-Fi")
        self.set_default_size(320, -1)
        self.set_resizable(False)
        self.add_css_class("wifi-window")

        self.target_ssid = None

        key_ctrl = Gtk.EventControllerKey()
        key_ctrl.connect("key-pressed", self.on_key_pressed)
        self.add_controller(key_ctrl)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        root.add_css_class("wifi-container")
        self.set_child(root)

        # Header
        hdr = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        hdr.append(Gtk.Image.new_from_icon_name("network-wireless-symbolic"))
        lbl = Gtk.Label(label="Wi-Fi", xalign=0, hexpand=True)
        lbl.add_css_class("wifi-title")
        hdr.append(lbl)

        self.refresh_btn = Gtk.Button(icon_name="view-refresh-symbolic", tooltip_text="Buscar redes")
        self.refresh_btn.add_css_class("wifi-icon-btn")
        self.refresh_btn.connect("clicked", self.on_rescan)
        hdr.append(self.refresh_btn)

        self.wifi_switch = Gtk.Switch(valign=Gtk.Align.CENTER)
        self.wifi_switch.connect("state-set", self.on_toggle_wifi)
        hdr.append(self.wifi_switch)
        root.append(hdr)

        # Status line
        self.status_lbl = Gtk.Label(label="", xalign=0)
        self.status_lbl.add_css_class("wifi-sub")
        self.status_lbl.set_visible(False)
        root.append(self.status_lbl)

        # Inline password box
        self.pass_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.pass_box.add_css_class("wifi-pass-box")
        self.pass_box.set_visible(False)
        self.pass_title = Gtk.Label(label="Contraseña", xalign=0)
        self.pass_title.add_css_class("wifi-ssid")
        self.pass_box.append(self.pass_title)

        pass_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        self.pass_entry = Gtk.PasswordEntry(show_peek_icon=True, hexpand=True)
        self.pass_entry.connect("activate", self.on_submit_password)
        pass_row.append(self.pass_entry)
        conn_btn = Gtk.Button(label="Conectar")
        conn_btn.add_css_class("wifi-connect-btn")
        conn_btn.connect("clicked", self.on_submit_password)
        pass_row.append(conn_btn)
        self.pass_box.append(pass_row)
        root.append(self.pass_box)

        # Scrollable networks
        scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER, vscrollbar_policy=Gtk.PolicyType.AUTOMATIC)
        scroll.set_max_content_height(290)
        scroll.set_propagate_natural_height(True)
        self.list_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        scroll.set_child(self.list_box)
        root.append(scroll)

        # Footer
        adv_btn = Gtk.Button(label="Ajustes avanzados de red...")
        adv_btn.add_css_class("wifi-footer-btn")
        adv_btn.connect("clicked", lambda *_: (self.close(), subprocess.Popen(["nm-connection-editor"])))
        root.append(adv_btn)

        self.set_status("Cargando redes...")
        threading.Thread(target=lambda: GLib.idle_add(self._apply_scan, *scan_networks()), daemon=True).start()

    def _apply_scan(self, enabled, nets, saved):
        self._populate_ui(enabled, nets, saved)
        return False

    def on_key_pressed(self, _ctrl, keyval, _keycode, _state):
        if keyval == Gdk.KEY_Escape:
            self.close()
            return True
        return False

    def set_status(self, text):
        self.status_lbl.set_text(text)
        self.status_lbl.set_visible(bool(text))

    def on_toggle_wifi(self, _switch, state):
        run_cmd(["nmcli", "radio", "wifi", "on" if state else "off"])
        GLib.timeout_add(500, lambda: (self.reload_ui(rescan=state), False)[1])
        return False

    def on_rescan(self, _btn):
        self.set_status("Escaneando redes...")
        def worker():
            run_cmd(["nmcli", "dev", "wifi", "rescan"], timeout=6)
            GLib.idle_add(self.reload_ui, False)
        threading.Thread(target=worker, daemon=True).start()

    def reload_ui(self, rescan=False):
        def worker():
            res = scan_networks()
            GLib.idle_add(self._apply_scan, *res)
        threading.Thread(target=worker, daemon=True).start()

    def _populate_ui(self, enabled, nets, saved):
        self.wifi_switch.handler_block_by_func(self.on_toggle_wifi)
        self.wifi_switch.set_active(enabled)
        self.wifi_switch.handler_unblock_by_func(self.on_toggle_wifi)

        while child := self.list_box.get_first_child():
            self.list_box.remove(child)

        if not enabled:
            self.set_status("Wi-Fi desactivado")
            return

        self.set_status("")
        for net in nets:
            ssid = net["ssid"]
            btn = Gtk.Button()
            btn.add_css_class("wifi-row")
            if net["in_use"]:
                btn.add_css_class("connected")

            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            row.append(Gtk.Image.new_from_icon_name(signal_icon(net["sig"])))

            info = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=1, hexpand=True)
            name_lbl = Gtk.Label(label=ssid, xalign=0, ellipsize=3)
            name_lbl.add_css_class("wifi-ssid")
            info.append(name_lbl)

            if net["in_use"]:
                sub = Gtk.Label(label=f"Conectada · {net['sig']}%", xalign=0)
                sub.add_css_class("wifi-sub")
                info.append(sub)
            elif ssid in saved:
                sub = Gtk.Label(label=f"Guardada · {net['sig']}%", xalign=0)
                sub.add_css_class("wifi-sub")
                info.append(sub)
            row.append(info)

            if net["in_use"]:
                dot = Gtk.Image.new_from_icon_name("object-select-symbolic")
                dot.add_css_class("wifi-dot")
                row.append(dot)
            elif net["sec"] and net["sec"] != "--":
                row.append(Gtk.Image.new_from_icon_name("network-wireless-encrypted-symbolic"))

            btn.set_child(row)
            btn.connect("clicked", lambda _, n=net, is_saved=(ssid in saved): self.on_select_network(n, is_saved))
            self.list_box.append(btn)

    def on_select_network(self, net, is_saved):
        ssid = net["ssid"]
        if net["in_use"]:
            self.set_status(f"Desconectando {ssid}...")
            def worker():
                run_cmd(["nmcli", "connection", "down", "id", ssid], timeout=6)
                GLib.idle_add(self.reload_ui)
            threading.Thread(target=worker, daemon=True).start()
            return

        if is_saved:
            self.pass_box.set_visible(False)
            self.connect_saved(ssid)
        elif net["sec"] and net["sec"] != "--":
            self.target_ssid = ssid
            self.pass_title.set_text(f"Contraseña para {ssid}")
            self.pass_entry.set_text("")
            self.pass_box.set_visible(True)
            self.pass_entry.grab_focus()
        else:
            self.connect_with_password(ssid, None)

    def on_submit_password(self, *_):
        if not self.target_ssid:
            return
        pwd = self.pass_entry.get_text()
        if not pwd:
            return
        self.pass_box.set_visible(False)
        self.connect_with_password(self.target_ssid, pwd)

    def connect_saved(self, ssid):
        self.set_status(f"Conectando a {ssid}...")
        def worker():
            rc, _, err = run_cmd(["nmcli", "connection", "up", "id", ssid], timeout=12)
            def done():
                if rc == 0:
                    self.reload_ui()
                else:
                    self.target_ssid = ssid
                    self.pass_title.set_text(f"Contraseña para {ssid}")
                    self.pass_box.set_visible(True)
                    self.set_status("No se pudo conectar, verifica contraseña")
            GLib.idle_add(done)
        threading.Thread(target=worker, daemon=True).start()

    def connect_with_password(self, ssid, pwd):
        self.set_status(f"Conectando a {ssid}...")
        def worker():
            cmd = ["nmcli", "dev", "wifi", "connect", ssid]
            if pwd:
                cmd += ["password", pwd]
            rc, _, err = run_cmd(cmd, timeout=15)
            def done():
                if rc == 0:
                    self.reload_ui()
                else:
                    self.set_status(f"Error al conectar: {err or 'credenciales inválidas'}")
            GLib.idle_add(done)
        threading.Thread(target=worker, daemon=True).start()


class WifiPanelApp(Adw.Application):
    def __init__(self):
        super().__init__(application_id="com.cupertino.wifipanel")

    def do_activate(self):
        win = self.get_active_window()
        if win:
            win.close()
            return
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )
        win = WifiPanelWindow(self)
        win.present()


if __name__ == "__main__":
    app = WifiPanelApp()
    app.run(None)
