# Documentation utilisateur

## 1. Présentation

**Training Center** est un module Odoo destiné à la gestion d'un centre de formation.

L'application permet de gérer :

- Les étudiants
- Les formateurs
- Les formations
- Les inscriptions

Les différents éléments sont liés entre eux afin de faciliter la gestion des formations.

---

## 2. Accès à l'application

Après le démarrage d'Odoo, accéder à :

```text
http://localhost:8069
```

Se connecter avec un compte utilisateur Odoo.

Depuis le menu principal, ouvrir :

```text
Training Center
```

Le menu contient :

```text
Training Center
├── Students
├── Trainers
├── Courses
└── Enrollments
```

---

## 3. Gestion des étudiants

### 3.1 Consulter les étudiants

Ouvrir :

```text
Training Center → Students
```

Une liste des étudiants enregistrés est affichée.

Les informations principales sont :

* Nom complet
* Email
* Téléphone
* Date de naissance
* Statut actif

---

### 3.2 Ajouter un étudiant

Cliquer sur :

```text
New
```

Renseigner les informations :

* Full Name
* Email
* Phone
* Date of Birth
* Active

Puis cliquer sur :

```text
Save
```

L'étudiant apparaît ensuite dans la liste.

---

### 3.3 Modifier un étudiant

Depuis la liste des étudiants :

1. Cliquer sur l'étudiant.
2. Modifier les informations nécessaires.
3. Cliquer sur **Save**.

---

## 4. Gestion des formateurs

### 4.1 Consulter les formateurs

Ouvrir :

```text
Training Center → Trainers
```

La liste affiche notamment :

* Nom
* Email
* Téléphone
* Spécialisation
* Statut

---

### 4.2 Ajouter un formateur

Cliquer sur :

```text
New
```

Renseigner :

```text
Full Name
Email
Phone
Specialization
Active
```

Puis enregistrer.

---

## 5. Gestion des formations

### 5.1 Consulter les formations

Ouvrir :

```text
Training Center → Courses
```

La liste présente :

* Nom de la formation
* Formateur
* Durée
* Statut

---

### 5.2 Créer une formation

Cliquer sur :

```text
New
```

Renseigner :

* Course Name
* Description
* Duration
* Trainer
* Active

Le champ **Trainer** permet de sélectionner un formateur existant.

Une formation est donc liée à un formateur.

---

## 6. Gestion des inscriptions

### 6.1 Consulter les inscriptions

Ouvrir :

```text
Training Center → Enrollments
```

La liste affiche :

* Étudiant
* Formation
* Date d'inscription
* Statut

---

### 6.2 Créer une inscription

Cliquer sur :

```text
New
```

Sélectionner :

```text
Student
Course
Enrollment Date
Status
```

Le statut peut être :

* Active
* Completed
* Cancelled

Puis cliquer sur **Save**.

---

### 6.3 Exemple

Un étudiant :

```text
John Doe
```

peut être inscrit à :

```text
Python Development
```

avec :

```text
Status: Active
```

Le système crée alors une relation entre l'étudiant et la formation via l'inscription.

---

## 7. Relations entre les données

Le fonctionnement général est le suivant :

```text
Student
   │
   │
   ▼
Enrollment
   ▲
   │
   │
Course
   │
   ▼
Trainer
```

Un étudiant peut être inscrit à plusieurs formations.

Une formation peut avoir plusieurs inscriptions.

Une formation est associée à un formateur.

---

## 8. Gestion des doublons

Le système empêche un même étudiant d'être inscrit plusieurs fois à la même formation.

Exemple :

```text
John Doe → Python Development
```

ne peut pas être créé une deuxième fois avec la même combinaison étudiant/formation.

---

## 9. Scénario d'utilisation complet

Pour créer une nouvelle inscription :

### Étape 1

Créer un étudiant :

```text
Students → New
```

### Étape 2

Créer un formateur :

```text
Trainers → New
```

### Étape 3

Créer une formation :

```text
Courses → New
```

Sélectionner le formateur.

### Étape 4

Créer l'inscription :

```text
Enrollments → New
```

Sélectionner :

```text
Student
Course
Status
```

### Étape 5

Enregistrer.

L'inscription apparaît alors dans la liste des inscriptions.

---

## 10. Résultat

Le module permet ainsi de gérer le cycle principal d'un centre de formation :

```text
Étudiant
   ↓
Inscription
   ↓
Formation
   ↓
Formateur
```

L'ensemble des données est centralisé dans Odoo.