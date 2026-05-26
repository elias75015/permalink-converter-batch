# Conversion Geoportail → cartes.gouv.fr

Interface web permettant de convertir des permaliens Geoportail (`geoportail.gouv.fr`) en permaliens `cartes.gouv.fr`.

L’application accepte :

- un fichier `.csv`
- un fichier `.txt`
- une chaîne de caractères contenant plusieurs permaliens séparés par des espaces

Le résultat est exporté automatiquement au format CSV.

---

# Fonctionnalités

## Entrées supportées

### 1. Fichier CSV

Format recommandé :

```csv
permalien_gp
"https://www.geoportail.gouv.fr/carte?c=2.49,46.82..."
"https://www.geoportail.gouv.fr/carte?c=6.12,43.06..."
```

---

### 2. Fichier TXT

Format :

```txt
https://www.geoportail.gouv.fr/carte?... https://www.geoportail.gouv.fr/carte?...
```

ou :

```txt
https://www.geoportail.gouv.fr/carte?...

https://www.geoportail.gouv.fr/carte?...
```

---

### 3. Saisie directe

Collage d’une liste de permaliens séparés par des espaces.

---

# Fonctionnement

L’interface web :

1. upload le fichier ou le texte
2. appelle une API Flask
3. Flask exécute :
   `convert_permalinks_list.py`
4. le script convertit les URLs
5. un CSV est généré automatiquement
6. le navigateur télécharge le résultat

---

# Structure du projet

```text
mon-projet/

├── server.py
├── convert_permalinks_list.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── app.js
│
├── requirements.txt
│
└── README.md
```

---

# Installation

## 1. Cloner le projet

```bash
git clone <repo>
cd mon-projet
```

---

## 2. Créer un environnement virtuel (recommandé)

```bash
python3 -m venv venv
```

### Linux / Mac

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

# requirements.txt

```txt
flask
requests
```

---

# Lancement

## Linux / Mac

```bash
python3 server.py
```

## Windows

```bash
python server.py
```

---

# Accès interface

Ouvrir :

```text
http://127.0.0.1:5000
```

---

# Utilisation

## Étape 1

Choisir un format d’entrée :

- CSV
- TXT
- Chaîne de caractères

---

## Étape 2

Importer un fichier ou coller les permaliens.

---

## Étape 3

Cliquer sur :

```text
Convertir
```

---

## Étape 4

Le fichier :

```text
cartes_gouv_permalinks.csv
```

sera téléchargé automatiquement.

---

# API

## Endpoint

```http
POST /api/convert
```

---

## Paramètres

### Upload fichier

FormData :

```text
file=<fichier>
```

---

### Texte brut

FormData :

```text
raw_input=<liste de permaliens>
```

---

# Frontend

## Technologies

- HTML
- CSS
- JavaScript Vanilla

---

# Backend

## Technologies

- Python
- Flask
- subprocess

---

# Sécurité

Contrôles intégrés :

- type de fichier obligatoire
- extensions limitées :
  - `.csv`
  - `.txt`
- contrôle de formulaire
- gestion erreurs Flask
- gestion timeout subprocess

---

# Important

Le frontend ne lance jamais directement le script Python.

Flux réel :

```text
Frontend JS
    ↓
POST /api/convert
    ↓
Flask server.py
    ↓
subprocess.run(...)
    ↓
convert_permalinks_list.py
    ↓
génération CSV
    ↓
download navigateur
```

---

# Développement

## Relancer Flask automatiquement

Mode debug activé :

```python
debug=True
```

dans :

```python
app.run()
```

---

# Debug

## Erreur : python not found

Utiliser :

```python
sys.executable
```

dans :

```python
subprocess.run()
```

---

## Erreur : convert_permalinks_list.py introuvable

Utiliser :

```python
Path(__file__).parent.resolve()
```

pour construire le chemin absolu du script.

---

## Erreur : Not Found

Vérifier la route Flask :

```python
@app.route("/api/convert", methods=["POST"])
```

---

## CSS / JS non chargés

Vérifier :

```html
{{ url_for('static', filename='style.css') }}
```

et :

```html
{{ url_for('static', filename='app.js') }}
```

---

# Auteur

Projet de conversion Geoportail → cartes.gouv.fr
