# Black — My Little Nightmare OSC (VRChat)

**Contrôleur OSC pour VRChat** thématique **Black** (dieu des cauchemars) issu de [My Little Nightmare](https://mylittlenm-zzeo4fam.manus.space/).

Ce script envoie des messages OSC vers **VRChat** pour contrôler les paramètres d'un avatar (yeux rouges, intensité de cauchemar, signal, ombre, etc.).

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

## Prérequis VRChat

1. Ouvre VRChat
2. Ouvre le **Action Menu** (bouton menu)
3. Va dans **OSC** → active **Enabled**
4. (Optionnel) Tu peux laisser les ports par défaut :
   - VRChat écoute sur le port **9000**
   - VRChat envoie sur le port **9001**

---

## Installation du script

```bash
pip install -r requirements.txt
# ou simplement :
pip install python-osc
```

## Utilisation

```bash
python black_osc.py
```

Le script se connecte automatiquement à `127.0.0.1:9000` (VRChat en local).

### Options

```bash
python black_osc.py --ip 127.0.0.1 --port 9000
```

---

## Paramètres OSC (Avatar Parameters)

Ces paramètres doivent exister dans ton avatar VRChat (Animator + VRC Avatar Descriptor) :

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

---

## Séquences disponibles dans le script

- **Apparition** : montée progressive (Signal → yeux → ombre → intensité)
- **Disparition** : retour au silence
- **Cauchemar** : montée complète en intensité

---

## Fichier de configuration OSC avatar (optionnel)

Un exemple est fourni : `example_avatar_config.json`

Emplacement sur Windows :
```
%AppData%\LocalLow\VRChat\VRChat\OSC\{ton_user_id}\Avatars\
```

Remplace le fichier généré automatiquement par VRChat (ou édite-le) avec celui fourni.

---

## Crédits

Thème inspiré de **My Little Nightmare** — Black, dieu des cauchemars.

« Ne vous souvenez-vous pas de m’avoir déjà rencontré ? »
