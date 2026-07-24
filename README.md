# STEP - Dimensionnement — Version installable

Ce dossier contient ton application Streamlit + tout ce qu'il faut pour
qu'elle devienne **installable** :
- **PWA** : icône ajoutée depuis le navigateur (PC et mobile).
- **.exe Windows** : application de bureau autonome, construite automatiquement.

## Structure des fichiers

```
step_app/
├── app.py                     ← ton application (avec l'injection PWA ajoutée)
├── launcher.py                ← lance Streamlit + ouvre une fenêtre native (pour le .exe)
├── requirements.txt
├── build_exe.bat              ← pour compiler le .exe toi-même sur Windows
├── .streamlit/config.toml     ← active le service des fichiers statiques
├── static/
│   ├── manifest.json          ← identité de la PWA (nom, icônes, couleur)
│   ├── sw.js                  ← service worker (mise en cache des icônes)
│   └── icons/icon-192.png, icon-512.png
└── .github/workflows/build-windows.yml   ← build automatique du .exe sur GitHub
```

## 1) Tester en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 2) Rendre l'app installable comme PWA (icône sur le bureau/téléphone)

La PWA a besoin d'un site en **HTTPS** pour être installable (ça ne marche pas
en local `localhost` sur mobile, mais ça marche en local sur PC/Chrome pour tester).

Étapes :
1. Pousse ce dossier sur un repo GitHub.
2. Va sur https://share.streamlit.io (Streamlit Community Cloud, gratuit) et connecte
   ton repo → il te donne une URL du style `https://ton-app.streamlit.app`.
3. Ouvre cette URL avec Chrome (PC ou Android) → une icône d'installation apparaît
   dans la barre d'adresse (ou "Ajouter à l'écran d'accueil" sur mobile / Safari iOS).
4. L'utilisateur clique "Installer" → l'app apparaît comme une icône normale,
   s'ouvre dans sa propre fenêtre, sans barre d'adresse.

## 3) Générer le .exe Windows (2 façons)

### Option A — Automatique via GitHub Actions (recommandé, pas besoin de PC Windows)

1. Crée un repo GitHub et pousse ce dossier dedans (le fichier
   `.github/workflows/build-windows.yml` est déjà prêt).
2. À chaque `git push`, GitHub construit le `.exe` tout seul sur un serveur Windows.
3. Va dans l'onglet **Actions** de ton repo → clique sur le dernier run →
   télécharge l'artefact **STEP-Dimensionnement-Windows** → dedans se trouve
   `STEP-Dimensionnement.exe`.
4. Donne ce fichier à n'importe qui avec Windows : double-clic, ça s'ouvre en
   fenêtre d'application (aucune installation de Python requise).

### Option B — Construire toi-même sur un PC Windows

```
pip install -r requirements.txt
build_exe.bat
```

Le fichier `STEP-Dimensionnement.exe` sera dans le dossier `dist\`.

## Remarques importantes

- Le `.exe` est assez volumineux (~200-300 Mo) car Streamlit embarque son propre
  serveur web et son frontend — c'est normal.
- Le premier lancement du `.exe` peut prendre 5-10 secondes (démarrage du
  serveur interne) avant que la fenêtre n'affiche l'application.
- Si Windows Defender/SmartScreen bloque le `.exe` (fichier non signé), il faut
  cliquer sur "Informations complémentaires" → "Exécuter quand même".
