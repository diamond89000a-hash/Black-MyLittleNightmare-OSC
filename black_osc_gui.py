#!/usr/bin/env python3
"""
Black — My Little Nightmare
OSC Controller for VRChat (GUI)

S'ouvre sur une page sombre inspirée du site.
"""

import tkinter as tk
from tkinter import ttk
from pythonosc import udp_client
import threading
import time

VRCHAT_IP = "127.0.0.1"
VRCHAT_PORT = 9000

# Couleurs inspirées du site
BG = "#0d0d12"
BG_CARD = "#16161f"
RED = "#c41e3a"
RED_DIM = "#8b1528"
TEXT = "#e8e0d5"
TEXT_DIM = "#9a8f84"
ACCENT = "#ff2a4a"

class BlackOSC:
    def __init__(self):
        self.client = udp_client.SimpleUDPClient(VRCHAT_IP, VRCHAT_PORT)

    def send(self, name, value):
        self.client.send_message(f"/avatar/parameters/{name}", value)

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Black — My Little Nightmare")
        self.geometry("480x640")
        self.configure(bg=BG)
        self.resizable(False, False)

        self.osc = BlackOSC()
        self.yeux_var = tk.DoubleVar(value=0.0)
        self.cauchemar_var = tk.DoubleVar(value=0.0)
        self.faille_var = tk.DoubleVar(value=0.0)

        self._build_ui()

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=24, pady=(28, 8))

        tk.Label(
            header,
            text="MY LITTLE NIGHTMARE",
            font=("Segoe UI", 9, "bold"),
            fg=RED,
            bg=BG
        ).pack(anchor="w")

        tk.Label(
            header,
            text="BLACK  /  DREAM ENTITY",
            font=("Segoe UI", 16, "bold"),
            fg=TEXT,
            bg=BG
        ).pack(anchor="w", pady=(2, 0))

        tk.Label(
            header,
            text="« La nuit a un visage. »",
            font=("Segoe UI", 10, "italic"),
            fg=TEXT_DIM,
            bg=BG
        ).pack(anchor="w", pady=(6, 0))

        # Séparateur
        tk.Frame(self, bg=RED_DIM, height=1).pack(fill="x", padx=24, pady=16)

        # Boutons principaux
        btn_frame = tk.Frame(self, bg=BG)
        btn_frame.pack(fill="x", padx=24)

        self._make_button(btn_frame, "OUVRIR LE SIGNAL", self.ouvrir_signal, primary=True).pack(fill="x", pady=4)
        self._make_button(btn_frame, "FERMER LE SIGNAL", self.fermer_signal).pack(fill="x", pady=4)
        self._make_button(btn_frame, "ENTRER DANS LE DOSSIER", self.entrer_dossier).pack(fill="x", pady=4)
        self._make_button(btn_frame, "MONTÉE CAUCHEMARS", self.montee_cauchemar).pack(fill="x", pady=4)

        # Séparateur
        tk.Frame(self, bg=RED_DIM, height=1).pack(fill="x", padx=24, pady=18)

        # Sliders
        slider_frame = tk.Frame(self, bg=BG)
        slider_frame.pack(fill="x", padx=24)

        self._make_slider(slider_frame, "YEUX", self.yeux_var, self.on_yeux)
        self._make_slider(slider_frame, "CAUCHEMAR", self.cauchemar_var, self.on_cauchemar)
        self._make_slider(slider_frame, "FAILLE", self.faille_var, self.on_faille)

        # Status
        self.status = tk.Label(
            self,
            text="SIGNAL DORMANT",
            font=("Segoe UI", 9),
            fg=TEXT_DIM,
            bg=BG
        )
        self.status.pack(side="bottom", pady=20)

    def _make_button(self, parent, text, command, primary=False):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 10, "bold"),
            fg=TEXT if not primary else "#ffffff",
            bg=RED if primary else BG_CARD,
            activebackground=ACCENT if primary else "#1f1f2a",
            activeforeground="#ffffff",
            relief="flat",
            padx=12,
            pady=10,
            cursor="hand2"
        )
        return btn

    def _make_slider(self, parent, label, variable, command):
        frame = tk.Frame(parent, bg=BG)
        frame.pack(fill="x", pady=8)

        top = tk.Frame(frame, bg=BG)
        top.pack(fill="x")

        tk.Label(top, text=label, font=("Segoe UI", 9, "bold"), fg=TEXT_DIM, bg=BG).pack(side="left")
        value_label = tk.Label(top, text="0.00", font=("Segoe UI", 9), fg=TEXT, bg=BG)
        value_label.pack(side="right")

        def on_change(v):
            value_label.config(text=f"{float(v):.2f}")
            command(float(v))

        scale = tk.Scale(
            frame,
            from_=0.0,
            to=1.0,
            resolution=0.01,
            orient="horizontal",
            variable=variable,
            command=on_change,
            bg=BG,
            fg=TEXT,
            highlightthickness=0,
            troughcolor=BG_CARD,
            activebackground=RED,
            showvalue=False
        )
        scale.pack(fill="x")

    def set_status(self, text):
        self.status.config(text=text)

    # === Actions ===

    def ouvrir_signal(self):
        def run():
            self.set_status("OUVERTURE DU SIGNAL...")
            self.osc.send("Signal", True)
            time.sleep(0.3)
            self.osc.send("Yeux", 0.4)
            self.yeux_var.set(0.4)
            time.sleep(0.4)
            self.osc.send("Actif", True)
            self.osc.send("Yeux", 0.85)
            self.yeux_var.set(0.85)
            time.sleep(0.3)
            self.osc.send("Observe", True)
            self.osc.send("Yeux", 1.0)
            self.yeux_var.set(1.0)
            self.set_status("SIGNAL ACTIF  ·  BLACK OBSERVE")
        threading.Thread(target=run, daemon=True).start()

    def fermer_signal(self):
        def run():
            self.set_status("FERMETURE...")
            self.osc.send("Observe", False)
            self.osc.send("Yeux", 0.2)
            self.yeux_var.set(0.2)
            time.sleep(0.3)
            self.osc.send("Cauchemar", 0.0)
            self.osc.send("Faille", 0.0)
            self.cauchemar_var.set(0.0)
            self.faille_var.set(0.0)
            self.osc.send("Yeux", 0.0)
            self.yeux_var.set(0.0)
            self.osc.send("Actif", False)
            self.osc.send("Signal", False)
            self.set_status("SIGNAL DORMANT")
        threading.Thread(target=run, daemon=True).start()

    def entrer_dossier(self):
        self.osc.send("Dossier", 1)
        self.osc.send("Signal", True)
        self.osc.send("Actif", True)
        self.set_status("DOSSIER OUVERT  ·  MLN / 001")

    def montee_cauchemar(self):
        def run():
            self.set_status("MONTÉE EN CAUCHEMAR...")
            self.osc.send("Signal", True)
            self.osc.send("Actif", True)
            for i in range(0, 11):
                v = i / 10.0
                self.osc.send("Cauchemar", v)
                self.osc.send("Yeux", v)
                self.osc.send("Faille", v * 0.7)
                self.cauchemar_var.set(v)
                self.yeux_var.set(v)
                self.faille_var.set(v * 0.7)
                time.sleep(0.18)
            self.osc.send("Observe", True)
            self.set_status("CAUCHEMAR  ·  INTENSITÉ MAXIMALE")
        threading.Thread(target=run, daemon=True).start()

    def on_yeux(self, value):
        self.osc.send("Yeux", value)

    def on_cauchemar(self, value):
        self.osc.send("Cauchemar", value)

    def on_faille(self, value):
        self.osc.send("Faille", value)

if __name__ == "__main__":
    app = App()
    app.mainloop()
