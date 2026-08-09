# Training Center — Module Odoo 19

Module personnalisé Odoo 19 Community développé pour la gestion globale d'un centre de formation (étudiants, formateurs, cours, inscriptions).

---

## 📌 Fonctionnalités principales

- **Gestion des étudiants** (création, modification, statut)
- **Gestion des formateurs** (spécialisations, coordonnées)
- **Gestion des cours** (durée, association à un formateur)
- **Inscriptions** (suivi du statut, gestion des contraintes d'unicité)

---

## 🛠️ Stack technique

- **ERP :** Odoo 19 (Community)
- **Langages :** Python 3.12, XML
- **Base de données :** PostgreSQL 16
- **Environnement :** WSL2 (Ubuntu 24.04) sur Windows

---

## 📚 Documentation

La documentation détaillée est découpée en 3 parties dans le dossier `docs/` :

1. [⚙️ Documentation d'installation](docs/installation.md) — Configuration de l'environnement (WSL2, PostgreSQL, Odoo 19, dépendances) et installation du module.
2. [👤 Guide Utilisateur](docs/user-guide.md) — Prise en main de l'interface, gestion des données et scénario d'utilisation complet.

---

## 🚀 Démarrage rapide

```bash
# 1. Activer l'environnement virtuel
source ~/odoo-dev/odoo-venv/bin/activate

# 2. Lancer Odoo
cd ~/odoo-dev/odoo
python odoo-bin -c ~/odoo-dev/odoo.conf