# 📚 Application de gestion de bibliothèque

## Présentation

Application de bureau développée en Python avec PySide6 permettant de gérer une bibliothèque de livres.

Ce projet a été réalisé dans le cadre de mon apprentissage du développement logiciel et de la programmation orientée objet (POO).

L'objectif est de construire une application structurée, évolutive et maintenable, en appliquant plusieurs principes de conception logicielle.

## Fonctionnalités

- Ajouter un livre.
- Modifier les informations d'un livre.
- Supprimer un livre.
- Rechercher un livre.
- Emprunter un livre.
- Retourner un livre.
- Consulter la disponibilité des livres.
- Sauvegarder les données dans une base de données SQLite.
- Conserver les données après fermeture de l'application.

## Technologies utilisées

- **Python** : langage de programmation.
- **PySide6** : création de l'interface graphique.
- **SQLite** : stockage des données.
- **Git et GitHub** : gestion des versions du projet.

## Architecture du projet

L'application repose sur une architecture MVC (Model - View - Controller), complétée par le Repository Pattern et le pattern Observer.

```text
PythonProject/
│
├── main.py
├── model.py
├── view.py
├── controller.py
├── repository.py
├── .gitignore
└── README.md
```

### Organisation des responsabilités

- **Model** : gère les données et les règles métier de la bibliothèque.
- **View** : affiche l'interface graphique avec PySide6.
- **Controller** : coordonne les interactions entre la vue et le modèle.
- **Repository** : gère les échanges avec la base de données SQLite.
- **Observer** : utilise les signaux et slots de PySide6 pour notifier les changements du modèle.

## Installation

### 1. Cloner le projet

```bash
git clone URL_DU_DEPOT
```

### 2. Accéder au dossier

```bash
cd application-bibliotheque-python
```

### 3. Créer un environnement virtuel

```bash
python -m venv .venv
```

### 4. Activer l'environnement virtuel

Sous Windows :

```bash
.venv\Scripts\activate
```

Sous Linux et macOS :

```bash
source .venv/bin/activate
```

### 5. Installer PySide6

```bash
pip install PySide6
```

### 6. Lancer l'application

```bash
python main.py
```

La base de données SQLite est créée automatiquement au lancement si elle n'existe pas.

## Objectifs pédagogiques

Ce projet m'a permis de travailler sur :

- La programmation orientée objet.
- La séparation des responsabilités avec MVC.
- La persistance des données avec SQLite.
- Le Repository Pattern.
- Le pattern Observer avec les signaux et slots de PySide6.
- La structuration et la maintenance d'un projet Python.

## Évolutions envisagées

- Amélioration de l'interface graphique.
- Ajout de fonctionnalités de recherche et de filtrage.
- Gestion des utilisateurs et des emprunts.
- Approfondissement des Design Patterns.

## Auteur
S Vanschoor

Projet personnel réalisé dans le cadre de mon apprentissage du développement logiciel avec Python.
