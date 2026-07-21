# WebP Converter

Une application développée avec **Streamlit** permettant de convertir des images **JPG** et **PNG** au format **WebP** afin d'optimiser leur chargement sur le Web.

Le projet est développé avec **uv** pour la gestion des dépendances et peut être déployé sur **Streamlit Community Cloud** grâce à un fichier `requirements.txt` généré automatiquement.

## Fonctionnalités

* Conversion de fichiers JPG, JPEG et PNG vers WebP
* Compression optimisée
* Aperçu des images
* Affichage de la taille avant/après conversion
* Calcul du gain de compression
* Téléchargement des images converties

## Technologies

* Python 3.11+
* Streamlit
* Pillow
* uv

## Installation (Développement)

Cloner le dépôt :

```bash
git clone https://github.com/Grt1812/image-webp-app.git
cd image-webp-app
```

Installer les dépendances avec uv :

```bash
uv sync
```

Lancer l'application :

```bash
uv run streamlit run app.py
```

## Déploiement sur Streamlit Community Cloud

Avant le déploiement, générer le fichier `requirements.txt` à partir du verrouillage des dépendances :

```bash
uv export --format requirements-txt --output-file requirements.txt
```

Puis pousser les fichiers suivants sur GitHub :

* `app.py`
* `converter/`
* `pyproject.toml`
* `uv.lock`
* `requirements.txt`

Streamlit Community Cloud utilisera automatiquement le fichier `requirements.txt` pour installer les dépendances.

## Mise à jour des dépendances

Après avoir ajouté ou modifié une dépendance :

```bash
uv sync
```

Puis régénérer le fichier `requirements.txt` :

```bash
uv export --format requirements-txt --output-file requirements.txt
```

## Structure du projet

```text
image-webp-app/
├── app.py
├── converter/
│   ├── __init__.py
│   └── engine.py
├── assets/
├── .streamlit/
│   └── config.toml
├── pyproject.toml
├── uv.lock
├── requirements.txt
├── README.md
└── .gitignore
```

## Licence

Distribué sous licence MIT.
