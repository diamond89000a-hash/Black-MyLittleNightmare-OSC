#!/usr/bin/env python3
"""
Black - My Little Nightmare OSC Controller
Envoie des paramètres OSC vers VRChat (port 9000 par défaut)
Thème : My Little Nightmare / Black (dieu des cauchemars)
"""

from pythonosc import udp_client
import time
import argparse

# Configuration par défaut VRChat
VRCHAT_IP = "127.0.0.1"
VRCHAT_PORT = 9000

class BlackOSC:
    def __init__(self, ip=VRCHAT_IP, port=VRCHAT_PORT):
        self.client = udp_client.SimpleUDPClient(ip, port)
        print(f"[Black] Connecté à {ip}:{port}")

    def send(self, address: str, value):
        """Envoie une valeur OSC"""
        self.client.send_message(address, value)
        print(f"  → {address} = {value}")

    # === Paramètres thématiques Black ===

    def set_nightmare_intensity(self, value: float):
        """0.0 → 1.0 : intensité globale du cauchemar"""
        self.send("/avatar/parameters/NightmareIntensity", float(value))

    def set_eye_glow(self, value: float):
        """0.0 → 1.0 : lueur des yeux rouges"""
        self.send("/avatar/parameters/EyeGlow", float(value))

    def set_signal_active(self, active: bool):
        """Active le mode SIGNAL"""
        self.send("/avatar/parameters/SignalActive", bool(active))

    def set_observe(self, active: bool):
        """Mode observation (yeux qui fixent)"""
        self.send("/avatar/parameters/Observe", bool(active))

    def set_dream_entity(self, active: bool):
        """Forme complète Dieu des Cauchemars"""
        self.send("/avatar/parameters/DreamEntity", bool(active))

    def set_shadow_presence(self, value: float):
        """0.0 → 1.0 : présence d'ombre"""
        self.send("/avatar/parameters/ShadowPresence", float(value))

    def set_faille(self, value: float):
        """0.0 → 1.0 : ouverture de la faille onirique"""
        self.send("/avatar/parameters/Faille", float(value))

    def set_archive_mode(self, mode: int):
        """0 = normal, 1 = dossier, 2 = transmission, 3 = signal"""
        self.send("/avatar/parameters/ArchiveMode", int(mode))

    def set_red_bow(self, active: bool):
        """Toggle du nœud papillon rouge"""
        self.send("/avatar/parameters/RedBow", bool(active))

    def set_emote(self, emote_id: int):
        """VRCEmote (1-16)"""
        self.send("/avatar/parameters/VRCEmote", int(emote_id))

    # === Séquences thématiques ===

    def sequence_apparition(self):
        """Séquence d'apparition progressive de Black"""
        print("\n[Séquence] Apparition de Black...")
        self.set_signal_active(True)
        time.sleep(0.3)
        self.set_eye_glow(0.3)
        time.sleep(0.4)
        self.set_shadow_presence(0.4)
        time.sleep(0.5)
        self.set_nightmare_intensity(0.6)
        time.sleep(0.6)
        self.set_eye_glow(1.0)
        self.set_shadow_presence(0.8)
        self.set_nightmare_intensity(1.0)
        self.set_observe(True)
        print("[Séquence] Black est là.")

    def sequence_disparition(self):
        """Séquence de disparition"""
        print("\n[Séquence] Disparition...")
        self.set_observe(False)
        self.set_nightmare_intensity(0.4)
        self.set_eye_glow(0.4)
        time.sleep(0.5)
        self.set_shadow_presence(0.2)
        self.set_eye_glow(0.1)
        time.sleep(0.4)
        self.set_nightmare_intensity(0.0)
        self.set_shadow_presence(0.0)
        self.set_eye_glow(0.0)
        self.set_signal_active(False)
        print("[Séquence] Signal dormant.")

    def sequence_cauchemar(self):
        """Montée progressive en intensité cauchemar"""
        print("\n[Séquence] Entrée en cauchemar...")
        for i in range(0, 11):
            v = i / 10.0
            self.set_nightmare_intensity(v)
            self.set_eye_glow(v)
            self.set_shadow_presence(v * 0.9)
            time.sleep(0.25)
        self.set_dream_entity(True)
        self.set_observe(True)
        print("[Séquence] Cauchemars actifs.")

def main():
    parser = argparse.ArgumentParser(description="Black - My Little Nightmare OSC")
    parser.add_argument("--ip", default=VRCHAT_IP, help="IP de VRChat")
    parser.add_argument("--port", type=int, default=VRCHAT_PORT, help="Port OSC (défaut 9000)")
    args = parser.parse_args()

    black = BlackOSC(ip=args.ip, port=args.port)

    print("""
╔════════════════════════════════════════════╗
║     BLACK — My Little Nightmare OSC        ║
║     « Ne vous souvenez-vous pas de         ║
║        m’avoir déjà rencontré ? »          ║
╚════════════════════════════════════════════╝
""")

    while True:
        print("""
Commandes disponibles :
  1  - Apparition
  2  - Disparition
  3  - Séquence Cauchemars
  4  - EyeGlow max
  5  - Tout à zéro
  6  - Mode Archive (1)
  7  - Signal ON
  8  - Signal OFF
  q  - Quitter
""")
        choice = input("Choix > ").strip().lower()

        if choice == "1":
            black.sequence_apparition()
        elif choice == "2":
            black.sequence_disparition()
        elif choice == "3":
            black.sequence_cauchemar()
        elif choice == "4":
            black.set_eye_glow(1.0)
            black.set_observe(True)
        elif choice == "5":
            black.set_nightmare_intensity(0.0)
            black.set_eye_glow(0.0)
            black.set_shadow_presence(0.0)
            black.set_faille(0.0)
            black.set_signal_active(False)
            black.set_observe(False)
            black.set_dream_entity(False)
            print("Tout remis à zéro.")
        elif choice == "6":
            black.set_archive_mode(1)
        elif choice == "7":
            black.set_signal_active(True)
        elif choice == "8":
            black.set_signal_active(False)
        elif choice in ("q", "quit", "exit"):
            print("Signal dormant. À bientôt.")
            break
        else:
            print("Commande inconnue.")

if __name__ == "__main__":
    main()
