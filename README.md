# Black — My Little Nightmare OSC

Script Python pour contrôler un avatar VRChat thématique **Black** (dieu des cauchemars) issu de [My Little Nightmare](https://mylittlenm-zzeo4fam.manus.space/).

---

## ⬇️ Télécharger

### Téléchargement direct (ZIP)

**[⬇ Télécharger le projet (ZIP)](https://github.com/diamond89000a-hash/Black-MyLittleNightmare-OSC/archive/refs/heads/main.zip)**

### Ou cloner avec Git

```bash
git clone https://github.com/diamond89000a-hash/Black-MyLittleNightmare-OSC.git
cd Black-MyLittleNightmare-OSC
```

---

## Paramètres supportés

| Paramètre | Type | Description |
|-----------|------|-------------|
| `NightmareIntensity` | Float | Intensité globale du cauchemar (0→1) |
| `EyeGlow` | Float | Lueur des yeux rouges |
| `SignalActive` | Bool | Mode SIGNAL |
| `Observe` | Bool | Mode observation |
| `DreamEntity` | Bool | Forme Dieu des Cauchemars |
| `ShadowPresence` | Float | Présence d'ombre |
| `Faille` | Float | Ouverture de la faille onirique |
| `ArchiveMode` | Int | 0=normal, 1=dossier, 2=transmission... |
| `RedBow` | Bool | Nœud papillon rouge |

## Installation

```bash
pip install -r requirements.txt
# ou simplement :
pip install python-osc
```

## Utilisation

1. Active OSC dans VRChat (Action Menu → OSC → Enabled)
2. Lance le script :

```bash
python black_osc.py
```

### Options

```bash
python black_osc.py --ip 127.0.0.1 --port 9000
```

## Séquences disponibles

- **Apparition** : montée progressive (Signal → yeux → ombre → intensité)
- **Disparition** : retour au silence
- **Cauchemar** : montée complète en intensité

## Fichier de config OSC avatar

Un exemple de fichier JSON est fourni dans `example_avatar_config.json`.

Place-le dans :  
`%AppData%\LocalLow\VRChat\VRChat\OSC\{userId}\Avatars\`

## Crédits

Thème inspiré de **My Little Nightmare** — Black, dieu des cauchemars.

« Ne vous souvenez-vous pas de m’avoir déjà rencontré ? »
