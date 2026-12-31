# Black — My Little Nightmare OSC (VRChat)

Contrôleur OSC pour VRChat inspiré **uniquement** du site [My Little Nightmare](https://mylittlenm-zzeo4fam.manus.space/).

> « La nuit a un visage. »

---

## ⬇️ Télécharger

**[Télécharger le ZIP](https://github.com/diamond89000a-hash/Black-MyLittleNightmare-OSC/archive/refs/heads/main.zip)**

```bash
git clone https://github.com/diamond89000a-hash/Black-MyLittleNightmare-OSC.git
```

---

## Paramètres (inspirés du site)

| Paramètre   | Type  | Origine sur le site              |
|-------------|-------|----------------------------------|
| `Signal`    | Bool  | « Ouvrir le Signal »             |
| `Actif`     | Bool  | « BLACK · ACTIF »                |
| `Observe`   | Bool  | Mode observation                 |
| `Yeux`      | Float | Yeux rouges de Black             |
| `Cauchemar` | Float | Section Cauchemars               |
| `Faille`    | Float | « une faille s’est ouverte »     |
| `Dossier`   | Int   | « Entrer dans le Dossier »       |
| `Noeud`     | Bool  | Nœud papillon rouge              |

---

## Installation

```bash
pip install python-osc
```

## Utilisation

1. Dans VRChat : Action Menu → **OSC** → **Enabled**
2. Lance le script :

```bash
python black_osc.py
```

### Commandes du menu

- `1` → Ouvrir le Signal
- `2` → Fermer le Signal (dormant)
- `3` → Entrer dans le Dossier
- `4` → Montée Cauchemars
- `5` → Yeux au maximum
- `6` → Tout éteindre

---

## Config avatar (optionnel)

Fichier fourni : `example_avatar_config.json`

À placer dans :
```
%AppData%\LocalLow\VRChat\VRChat\OSC\{userId}\Avatars\
```

---

Inspiré de **My Little Nightmare** — Black / Dream Entity
