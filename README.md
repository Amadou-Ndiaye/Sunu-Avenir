# SUNU AVENIR

### Une passerelle entre les talents, les entreprises et les opportunités professionnelles.

## 1. Présentation du projet

Sunu Avenir est une plateforme web de gestion des stages et des offres d'emploi.

Elle a pour objectif de faciliter l'insertion professionnelle des étudiants et des jeunes diplômés en mettant en relation les candidats et les entreprises.

La plateforme permet aux étudiants de consulter les offres et de postuler, aux entreprises de publier et gérer leurs offres, et à l'administrateur de superviser la plateforme.

## 2. Objectifs du projet

- Faciliter l'accès aux offres de stage et d'emploi.
- Permettre aux entreprises de publier leurs offres.
- Simplifier la gestion des candidatures.
- Permettre aux étudiants de suivre leurs candidatures.
- Centraliser la gestion des utilisateurs et des offres.

## 3. Les différents utilisateurs

La plateforme possède trois types de comptes :

### Étudiant
- Créer un compte et se connecter.
- Compléter et modifier son profil.
- Consulter les offres disponibles.
- Rechercher des offres par titre ou localisation.
- Filtrer les offres par type (stage ou emploi).
- Postuler à une offre.
- Consulter ses candidatures et leurs statuts.

### Entreprise
- Créer un compte et se connecter.
- Compléter et modifier son profil.
- Ajouter des offres de stage et d'emploi.
- Consulter ses offres.
- Modifier et supprimer ses offres.
- Consulter les candidatures reçues.
- Modifier le statut des candidatures.

### Administrateur
- Accéder à son tableau de bord.
- Superviser les utilisateurs.
- Suivre les offres et les candidatures.

## 4. Fonctionnalités principales

- Inscription et authentification.
- Gestion des profils étudiants et entreprises.
- Gestion des offres d'emploi et de stage.
- Recherche et filtrage des offres.
- Gestion des candidatures.
- Suivi des statuts des candidatures.
- Tableaux de bord selon le type de compte.
- Fermeture automatique des offres dont la date limite est dépassée.

## 5. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| Django 6.1.3 | Framework web |
| HTML | Structure des pages |
| CSS | Mise en forme |
| Bootstrap 5 | Design et mise en page |
| JavaScript | Interactions dynamiques |
| SQLite3 | Base de données |

## 6. Organisation du projet

```text
projetPYTHON/
│
├── candidatures/
│   ├── migrations/
│   ├── templates/
│   │   └── candidatures/
│   │       ├── candidatures_recues.html
│   │       └── mes_candidatures.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── offres/
│   ├── migrations/
│   ├── templates/
│   │   └── offres/
│   │       ├── ajouter_offre.html
│   │       ├── confirmer_suppression.html
│   │       ├── liste_offres.html
│   │       ├── mes_offres.html
│   │       └── modifier_offre.html
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── utilisateur/
│   ├── migrations/
│   ├── templates/
│   │   └── utilisateur/
│   │       ├── connexion.html
│   │       ├── inscription.html
│   │       ├── modifier_profil.html
│   │       ├── modifier_profil_entreprise.html
│   │       ├── profil_etudiant.html
│   │       ├── profil_entreprise.html
│   │       ├── tableau_bord_admin.html
│   │       ├── tableau_bord_entreprise.html
│   │       └── tableau_bord_etudiant.html
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── utilisateur_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
└── README.md
```

## 7. Installation et lancement du projet

### Prérequis
- Python installé.
- Django 6.1.3.
- Visual Studio Code (recommandé).

### Étape 1 : Accéder au projet

```bash
cd projetPYTHON
```

### Étape 2 : Activer l'environnement virtuel

Sous Windows :

```bash
env\Scripts\activate
```

### Étape 3 : Installer Django

```bash
pip install Django==6.1.3
```

### Étape 4 : Appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Étape 5 : Créer un compte administrateur

```bash
python manage.py createsuperuser
```

### Étape 6 : Vérifier le projet

```bash
python manage.py check
```

### Étape 7 : Lancer le serveur

```bash
python manage.py runserver
```

Ouvrir ensuite le navigateur à l'adresse :

http://127.0.0.1:8000/

## 8. Interface d'administration

L'administrateur peut accéder à l'interface Django Admin à l'adresse :

http://127.0.0.1:8000/admin/

## 9. Base de données

Le projet utilise SQLite3 pour stocker les informations relatives aux utilisateurs, aux profils, aux offres et aux candidatures.

## 10. Auteur et cadre académique

**Projet :** Plateforme de Gestion des Stages et des Offres d'Emploi

**Nom de la plateforme :** Sunu Avenir

**Formation :** Licence 3 Informatique de Gestion

**Établissement :** UCAB

**Année académique :** 2025-2026