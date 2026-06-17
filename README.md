# EZShop - E-Commerce Platform

EZShop is a complete Django-based e-commerce application that allows users to browse products, manage a shopping cart, place orders, and leave reviews. It also includes an admin dashboard for monitoring sales, products, orders, and users.

## 1. Vue d'ensemble

Ce projet a été conçu comme une plateforme e-commerce modulaire et extensible avec une architecture Django claire. Les principales fonctionnalités sont :

- navigation sur les produits par catégorie
- recherche et filtrage des produits
- gestion du panier d'achat
- processus de commande
- suivi des commandes
- gestion du profil utilisateur
- système d'avis clients
- tableau de bord administrateur avec statistiques

## 2. Fonctionnalités principales

### Côté client
- consultation des produits en vedette et des derniers produits
- recherche par nom ou description
- filtrage par catégorie et fourchette de prix
- visualisation du détail d'un produit avec images multiples
- ajout, mise à jour et suppression d'articles dans le panier
- validation du panier et création de commande
- consultation de l'historique des commandes
- modification du profil utilisateur
- publication de commentaires et évaluations produits

### Côté administrateur
- accès au tableau de bord d'administration
- statistiques globales (ventes, commandes, utilisateurs, produits)
- répartition des commandes par statut
- graphiques des ventes sur plusieurs mois
- gestion des commandes et mise à jour du statut
- gestion des produits via les vues dédiées
- administration via l'interface Django standard

## 3. Stack technique

- **Backend** : Django 6.0+
- **Base de données** : SQLite (compatible PostgreSQL/MySQL en production)
- **Frontend** : HTML, CSS, Bootstrap 5, JavaScript
- **Graphiques** : Chart.js
- **Stockage média** : gestion des images produits et profils
- **Architecture** : applications Django modulaires

## 4. Structure du projet

```text
E_COMMERCE/
├── manage.py
├── db.sqlite3
├── E_COMMERCE/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── wsgi.py
│   └── asgi.py
├── users/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── signals.py
│   └── migrations/
├── products/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── management/
│   └── migrations/
├── categories/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
├── cart/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── migrations/
├── orders/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
├── payments/
│   ├── models.py
│   ├── views.py
│   └── migrations/
├── reviews/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── migrations/
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── dashboard.html
│   ├── about.html
│   ├── contact.html
│   ├── products/
│   ├── users/
│   ├── cart/
│   ├── orders/
│   ├── categories/
│   └── reviews/
├── static/
└── media/
```

## 5. Modèles principaux

| Domaine | Modèle | Rôle |
|---|---|---|
| Utilisateur | `UserProfile` | stocke les informations complémentaires de l'utilisateur |
| Produits | `Product` | décrit un produit (nom, prix, stock, image, catégorie) |
| Catégories | `Category` | organise les produits |
| Panier | `Cart` | panier utilisateur |
| Articles du panier | `CartItem` | articles ajoutés au panier |
| Commandes | `Order` | commande finale liée à un utilisateur |
| Lignes de commande | `OrderItem` | détails d'une commande |
| Paiement | `Payment` | suivi du paiement |
| Avis | `Review` | notation et commentaire sur un produit |

## 6. Installation et configuration

### Prérequis
- Python 3.10+
- pip
- un environnement virtuel recommandé

### 6.1. Cloner le projet
```bash
git clone <url-du-projet>
cd E_COMMERCE
```

### 6.2. Créer l'environnement virtuel
```bash
python -m venv venv
venv\Scripts\activate
```

### 6.3. Installer les dépendances
Le projet utilise principalement Django et Pillow pour la gestion des images.

```bash
pip install django pillow
```

> Remarque : il n'existe pas encore de fichier `requirements.txt` dans ce dépôt, donc les dépendances doivent être installées explicitement.

### 6.4. Appliquer les migrations
```bash
python manage.py migrate
```

### 6.5. Créer un superutilisateur
```bash
python manage.py createsuperuser
```

### 6.6. Charger les données de démonstration (optionnel)
Une commande dédiée existe pour peupler la base avec des catégories, produits et un administrateur par défaut.

```bash
python manage.py populate_db
```

Cette commande crée notamment :
- un utilisateur admin avec les identifiants
  - nom d'utilisateur : `admin`
  - mot de passe : `admin123456`
- plusieurs catégories
- plusieurs produits d'exemple

## 7. Lancer l'application

```bash
python manage.py runserver
```

Puis ouvrez l'adresse suivante dans votre navigateur :

```text
http://127.0.0.1:8000/
```

## 8. Routes principales

| Groupe | URL | Description |
|---|---|---|
| Accueil | `/` | page d'accueil |
| Tableau de bord | `/dashboard/` | statistiques admin |
| À propos | `/about/` | page informative |
| Contact | `/contact/` | formulaire de contact |
| Produits | `/products/` | liste des produits |
| Détail produit | `/products/product/<slug>/` | page produit |
| Catégories | `/categories/` | liste des catégories |
| Inscription | `/users/register/` | création de compte |
| Connexion | `/users/login/` | connexion |
| Profil | `/users/profile/` | profil utilisateur |
| Panier | `/cart/` | panier |
| Paiement / checkout | `/cart/checkout/` | finalisation de commande |
| Commandes | `/orders/` | historique des commandes |
| Administration | `/admin/` | interface Django admin |

## 9. Flux utilisateur typique

1. Un utilisateur visite la page d'accueil et consulte les produits.
2. Il peut rechercher des produits ou filtrer par catégorie.
3. Il ajoute des articles au panier.
4. Il valide le panier depuis la page checkout.
5. Une commande est créée avec un statut initial `pending`.
6. L'utilisateur peut consulter ses commandes dans son espace personnel.
7. Les clients peuvent laisser un avis sur les produits.

## 10. Gestion des fichiers médias

Le projet configure les dossiers suivants :
- `media/products/` pour les images des produits
- `media/categories/` pour les images des catégories
- `media/profile_pictures/` pour les photos de profil

En mode développement, les fichiers médias sont servis automatiquement par Django.

## 11. Sécurité et bonnes pratiques

Le projet intègre plusieurs protections de base :
- protection CSRF sur les formulaires
- hachage des mots de passe via Django
- validation des formulaires côté serveur
- contrôle d'accès pour les pages sensibles
- utilisation du ORM Django pour éviter les injections SQL

## 12. Déploiement en production

Avant un déploiement réel, il est recommandé de :

1. mettre `DEBUG = False`
2. définir correctement `ALLOWED_HOSTS`
3. utiliser des variables d'environnement pour la clé secrète
4. basculer la base de données vers PostgreSQL ou MySQL
5. configurer HTTPS
6. collecter les fichiers statiques avec :

```bash
python manage.py collectstatic
```

7. configurer un backend d'e-mail pour les notifications
8. mettre en place un système de logs et de monitoring

## 13. Dépannage rapide

### Problème : la commande `populate_db` ne fonctionne pas
Vérifiez que vous êtes bien dans le répertoire du projet et que l'environnement virtuel est activé.

### Problème : les images n'apparaissent pas
Assurez-vous que le dossier `media/` est bien accessible et que les migrations ont été exécutées.

### Problème : l'admin ne peut pas accéder au tableau de bord
Vérifiez que l'utilisateur est soit `is_staff` soit dispose d'un profil avec le rôle `admin`.

## 14. Contribution

Les contributions sont les bienvenues. Pour proposer une amélioration :
1. créer une branche dédiée
2. effectuer les changements
3. tester les fonctionnalités concernées
4. soumettre une pull request

## 15. Licence

Ce projet est fourni à des fins éducatives et de démonstration. Les droits d'utilisation peuvent être ajustés selon la politique de l'équipe propriétaire du projet.

---

Version du projet : 1.0.0
Dernière mise à jour : 2026-06-17
