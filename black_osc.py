#!/usr/bin/env python3
"""
Black — My Little Nightmare
OSC Controller for VRChat

Inspiré uniquement du site :
https://mylittlenm-zzeo4fam.manus.space/
"""

from pythonosc import udp_client
import time
import argparse

VRCHAT_IP = "127.0.0.1"
VRCHAT_PORT = 9000

class Black:
    def __init__(self, ip=VRCHAT_IP, port=VRCHAT_PORT):
        self.client = udp_client.SimpleUDPClient(ip, port)
        print(f"[SIGNAL] Connecté à VRChat ({ip}:{port})")

    def send(self, name, value):
        address = f"/avatar/parameters/{name}"
        self.client.send_message(address, value)
        print(f"  → {name} = {value}")

    # === Paramètres tirés du site ===

    def signal(self, active: bool):
        """Ouvrir / fermer le Signal"""
        self.send("Signal", bool(active))

    def actif(self, active: bool):
        """BLACK · ACTIF"""
        self.send("Actif", bool(active))

    def observe(self, active: bool):
        """Mode observation"""
        self.send("Observe", bool(active))

    def yeux(self, value: float):
        """Lueur des yeux rouges (0.0 → 1.0)"""
        self.send("Yeux", float(max(0.0, min(1.0, value))))

    def cauchemar(self, value: float):
        """Intensité des cauchemars (0.0 → 1.0)"""
        self.send("Cauchemar", float(max(0.0, min(1.0, value))))

    def faille(self, value: float):
        """Ouverture de la faille (0.0 → 1.0)"""
        self.send("Faille", float(max(0.0, min(1.0, value))))

    def dossier(self, mode: int):
        """
        0 = Fermé
        1 = Dossier ouvert
        2 = Preuves
        3 = Archive
        """
        self.send("Dossier", int(mode))

    def noeud(self, active: bool):
        """Nœud papillon rouge"""
        self.send("Noeud", bool(active))

    # === Séquences inspirées du site ===

    def ouvrir_le_signal(self):
        print("\n[SIGNAL] Ouverture du Signal...")
        self.signal(True)
        time.sleep(0.4)
        self.yeux(0.4)
        time.sleep(0.5)
        self.actif(True)
        self.yeux(0.8)
        time.sleep(0.4)
        self.observe(True)
        self.yeux(1.0)
        print("[SIGNAL] Black est actif.")

    def fermer_le_signal(self):
        print("\n[SIGNAL] Fermeture...")
        self.observe(False)
        self.yeux(0.3)
        time.sleep(0.4)
        self.cauchemar(0.0)
        self.faille(0.0)
        self.yeux(0.0)
        self.actif(False)
        self.signal(False)
        print("[SIGNAL] Signal dormant.")

    def entrer_dans_le_dossier(self):
        print("\n[DOSSIER] Entrée dans le dossier...")
        self.dossier(1)
        self.signal(True)
        time.sleep(0.3)
        self.yeux(0.6)
        self.actif(True)

    def montee_cauchemar(self):
        print("\n[CAUCHEMAR] Montée...")
        self.signal(True)
        self.actif(True)
        for i in range(0, 11):
            v = i / 10.0
            self.cauchemar(v)
            self.yeux(v)
            self.faille(v * 0.7)
            time.sleep(0.22)
        self.observe(True)
        print("[CAUCHEMAR] Intensité maximale.")

def main():
    parser = argparse.ArgumentParser(description="Black — My Little Nightmare OSC (VRChat)")
    parser.add_argument("--ip", default=VRCHAT_IP)
    parser.add_argument("--port", type=int, default=VRCHAT_PORT)
    args = parser.parse_args()

    black = Black(ip=args.ip, port=args.port)

    print("""
╔════════════════════════════════════════════╗
║   BLACK — My Little Nightmare OSC         ║
║   « La nuit a un visage. »                 ║
╚════════════════════════════════════════════╝
""")

    while True:
        print("""
  1  Ouvrir le Signal
  2  Fermer le Signal (dormant)
  3  Entrer dans le Dossier
  4  Montée Cauchemars
  5  Yeux au maximum
  6  Tout éteindre
  q  Quitter
""")
        choice = input("  > ").strip().lower()

        if choice == "1":
            black.ouvrir_le_signal()
        elif choice == "2":
            black.fermer_le_signal()
        elif choice == "3":
            black.entrer_dans_le_dossier()
        elif choice == "4":
            black.montee_cauchemar()
        elif choice == "5":
            black.yeux(1.0)
            black.observe(True)
        elif choice == "6":
            black.fermer_le_signal()
            black.dossier(0)
            black.noeud(False)
            print("Tout éteint.")
        elif choice in ("q", "quit", "exit"):
            print("Signal dormant.")
            break
        else:
            print("Commande inconnue.")

if __name__ == "__main__":
    main()
