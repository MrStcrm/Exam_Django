<h1>INSTRUCTIONS POUR CONFIGURER ET LANCER LE PROJET</h1>

Bonjour, voici les étapes par lesquelles je suis passé pour configurer le projet et le lancer.

<h3>Pour le backend(Django): </h3>

1) J'ai d'abord créé le dossier backend et après j'y ai implémenté le module en faisant:

python3 -m venv venv

2) Puis j'ai activer le venv avec la commande:

venv\Scripts\activate

3) S'en suit l'installation de Django:

python -m pip install Django

5) J'ai crée le projet:

django-admin startproject ESMT .

6) Puis l'application:

 django-admin startapp gestion

7) Ensuite j'ai mis le nom de l'application dans Installed Apps de settings.py

8) Pour voir si ça marchait, j'ai ajouté la vue suivante:

def accueil(request):
    return HttpResponse("<h1>Salut</h1>")

dans views.py de gestion

9) Et j'ai ajouté la route dans l'URL:

dans urls.py de ESMT

10) Et j'ai enfin lancé le serveur avec python manage.py runserver pour voir si ça marchait.


<h3>Pour le frontend(Angular):</h3>

1) J'ai d'abord installé Angular CLI avec la commande:

npm install -g @angular/cli

2) Ensuite j'ai créé le projet "gestion-frontend" à la racine de mon dossier frontend en faisant:

ng new gestion-frontend

3) Enfin, je me suis déplacé dans le projet que je venais de créer et j'y ai lancé le serveur:

cd ../frontend/gestion-frontend

ng serve


<h1>Explication des modèles de données et des routes API disponibles</h1>

<h2>Pour les modèles de données:</h2>

![alt text](image-1.png)
![alt text](image-2.png)

Nous avons 3 modèles de données qui sont: User, Project et Task

<h3> 1-Modèle User</h3>

Le modèle **User** représente les utilisateurs de la plateforme.
Il nous permet d'étendre le modèle utilisateur par défaut de Django (`AbstractUser`) afin d’ajouter des informations supplémentaires.

<h4>Attributs:</h4>

| Champ    | Type   | Description                                 |
| -------- | ------ | ------------------------------------------- |
| username | String | Nom d'utilisateur utilisé pour se connecter |
| password | String | Mot de passe de l'utilisateur               |
| email    | String | Adresse email de l'utilisateur              |
| role     | String | Rôle de l'utilisateur (Student ou Teacher)  |
| avatar   | Image  | Image de profil de l'utilisateur            |

<h4>Rôles possibles:</h4>

* **Student**  
* **Teacher** 

<h3> 2-Modèle Project</h3>

Le modèle **Project** représente un projet créé par un utilisateur.

Un projet peut contenir plusieurs tâches et plusieurs membres peuvent participer à un même projet.

<h4>Attributs:</h4>

| Champ       | Type             | Description                             |
| ----------- | ---------------- | --------------------------------------- |
| id          | Integer          | Identifiant unique du projet            |
| name        | String           | Nom du projet                           |
| description | Text             | Description du projet                   |
| creator     | ForeignKey(User) | Utilisateur qui a créé le projet        |
| members     | ManyToMany(User) | Liste des membres participant au projet |
| created_at  | DateTime         | Date de création du projet              |

<h4>Relations présentes:</h4>

* Un **projet est créé par un utilisateur**
* Un **projet peut avoir plusieurs membres**
* Un **projet peut contenir plusieurs tâches**


<h3>3-Modèle Task</h3>

Le modèle **Task** représente une tâche associée à un projet.

Chaque tâche appartient à un projet et peut être assignée à un utilisateur.

<h4>Attributs:</h4>

| Champ        | Type                | Description                         |
| ------------ | ------------------- | ----------------------------------- |
| id           | Integer             | Identifiant unique de la tâche      |
| project      | ForeignKey(Project) | Projet auquel appartient la tâche   |
| title        | String              | Titre de la tâche                   |
| description  | Text                | Description de la tâche             |
| deadline     | Date                | Date limite de la tâche             |
| status       | String              | Statut de la tâche                  |
| assigned_to  | ForeignKey(User)    | Utilisateur responsable de la tâche |
| created_at   | DateTime            | Date de création                    |
| completed_at | DateTime            | Date de finalisation                |

<h4>Statuts possibles pour une tâche:</h4>

* **todo** : tâche à faire
* **in_progress** : tâche en cours
* **done** : tâche terminée

<h2>Pour les API disponibles:</h2>

Nous avons:

<h3>1-L'authentification</h3>

### Connexion

```id="loginapi"
POST /api/login/
```

Permet à un utilisateur de se connecter.

Paramètres :

```id="loginparams"
username
password
```

### Inscription

```id="registerapi"
POST /api/register/
```

Permet de créer un nouvel utilisateur.

Paramètres :

```id="registerparams"
username
email
password
role
```

<h3>2-Gestion du tableau de bord</h3>

### Dashboard

```id="dashboardapi"
GET /api/dashboard/
```

Retourne les informations principales affichées sur le tableau de bord.

<h3>3-Gestion des projets</h3>

### Récupérer les projets

```id="projectsapi"
GET /api/projects/
```

Retourne la liste des projets.

### Créer un projet

```id="createprojectapi"
POST /api/projects/create/
```

Paramètres :

```id="createprojectparams"
name
description
members
```

---

### Supprimer un projet

```id="deleteprojectapi"
DELETE /api/projects/delete/{id}/
```

Supprime un projet spécifique.

---

<h3>4-Gestion des tâches</h3>

### Récupérer les tâches

```id="tasksapi"
GET /api/tasks/
```

Retourne toutes les tâches.

---

### Créer une tâche

```id="createtaskapi"
POST /api/tasks/create/
```

Paramètres :

```id="createtaskparams"
title
description
deadline
project
assigned_to
```

---

### Supprimer une tâche

```id="deletetaskapi"
DELETE /api/tasks/delete/{id}/
```

Supprime une tâche.

---

<h3>5-Gestion du profil utilisateur</h3>

### Récupérer le profil

```id="profileapi"
GET /api/profile/
```

Retourne les informations du profil de l'utilisateur connecté.

---

### Modifier le profil

```id="updateprofileapi"
PUT /api/profile/update/
```

Permet de modifier les informations de l'utilisateur.

---

<h3>6-Gestion des utilisateurs</h3>

### Liste des utilisateurs

```id="usersapi"
GET /api/users/
```

Retourne la liste des utilisateurs de la plateforme.

---

<h3>7-Statistiques</h3>

### Statistiques globales

```id="statsapi"
GET /api/stats/
```

Retourne différentes statistiques sur l'application, par exemple :

* nombre total de projets
* nombre total de tâches
* nombre de tâches terminées
* nombre de tâches en cours

Notes au professeur:
Je tiens à m'excuser car suite à ma mauvaise compréhension du projet, je n'ai pas pu implémenter à temps un frontend fonctionnel avec Angular qui présente toutes les fonctionnalités demandées dans le projet. A défaut, je présenterai les fonctionnalités grâce au semblant de frontend présent dans les templates de Django. Je comprends que celà n'excuse rien mais je tenais quand même à vous prévenir.

Merci



