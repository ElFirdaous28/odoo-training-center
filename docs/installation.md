# Documentation d'installation

## 1. Présentation

Ce projet utilise **Odoo 19 Community** installé depuis les sources sur Windows à travers **WSL2 + Ubuntu 24.04**.

L'environnement de développement utilise :

- Windows
- WSL2
- Ubuntu 24.04 LTS
- Python 3.12
- PostgreSQL 16
- Odoo 19 Community
- Git
- Visual Studio Code

Odoo s'exécute à l'intérieur de WSL2, tandis que VS Code et le navigateur peuvent rester installés sur Windows.

---

## 2. Architecture de l'environnement

```text
Windows
│
├── VS Code
├── Navigateur Web
│
└── WSL2
    │
    └── Ubuntu 24.04
        ├── Python 3.12
        ├── PostgreSQL
        ├── Git
        ├── Odoo 19
        └── Python Virtual Environment
```

---

## 3. Prérequis

Avant l'installation, les éléments suivants sont nécessaires :

* Windows avec la virtualisation activée
* WSL2
* Ubuntu 24.04 LTS
* Connexion Internet
* Git
* Visual Studio Code

---

## 4. Installation de WSL2 et Ubuntu

Ouvrir PowerShell en tant qu'administrateur :

```bash
wsl --install -d Ubuntu-24.04
```

Redémarrer Windows si nécessaire.

Lancer ensuite **Ubuntu 24.04** depuis le menu Démarrer et créer un utilisateur Linux.

Vérifier l'installation :

```bash
lsb_release -a
```

Vérifier Python :

```bash
python3 --version
```

Python 3.12 doit être disponible.

---

## 5. Mise à jour d'Ubuntu

```bash
sudo apt update
sudo apt upgrade -y
```

---

## 6. Installation de Python

Installer les outils nécessaires :

```bash
sudo apt install -y python3 python3-pip python3-dev python3-venv
```

Vérifier :

```bash
python3 --version
python3 -m pip --version
```

---

## 7. Installation de PostgreSQL

Odoo utilise PostgreSQL comme système de gestion de base de données.

Installer PostgreSQL :

```bash
sudo apt install -y postgresql postgresql-client
```

Vérifier :

```bash
psql --version
```

Vérifier que le service fonctionne :

```bash
sudo systemctl status postgresql
```

Le service doit être indiqué comme :

```text
Active: active (running)
```

---

## 8. Création de l'utilisateur PostgreSQL

Créer un utilisateur PostgreSQL correspondant à l'utilisateur Ubuntu :

```bash
sudo -u postgres createuser -d -R -S $USER
```

Créer ensuite une base de données :

```bash
createdb $USER
```

Vérifier :

```bash
psql -l
```

Une base portant le nom de l'utilisateur Ubuntu doit apparaître.

---

## 9. Installation des dépendances système

Installer les dépendances nécessaires à Odoo :

```bash
sudo apt install -y \
    git \
    build-essential \
    libxml2-dev \
    libxslt1-dev \
    libldap2-dev \
    libsasl2-dev \
    libtiff-dev \
    libjpeg-dev \
    libopenjp2-7-dev \
    zlib1g-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    libxcb1-dev \
    libpq-dev \
    node-less \
    npm
```

Vérifier Git :

```bash
git --version
```

---

## 10. Installation d'Odoo 19

Créer le répertoire de développement :

```bash
mkdir -p ~/odoo-dev
cd ~/odoo-dev
```

Cloner Odoo 19 :

```bash
git clone [https://github.com/odoo/odoo.git](https://github.com/odoo/odoo.git) \
    --depth 1 \
    --branch 19.0 \
    --single-branch \
    odoo
```

Vérifier :

```bash
cd ~/odoo-dev/odoo
ls
```

Le répertoire doit notamment contenir :

```text
addons/
odoo/
odoo-bin
requirements.txt
setup.py
```

---

## 11. Création de l'environnement virtuel Python

Retourner dans le répertoire de développement :

```bash
cd ~/odoo-dev
```

Créer l'environnement virtuel :

```bash
python3 -m venv odoo-venv
```

L'activer :

```bash
source ~/odoo-dev/odoo-venv/bin/activate
```

Le terminal doit afficher :

```text
(odoo-venv)
```

Vérifier :

```bash
python --version
```

---

## 12. Installation des dépendances Python d'Odoo

Activer l'environnement virtuel :

```bash
source ~/odoo-dev/odoo-venv/bin/activate
```

Aller dans Odoo :

```bash
cd ~/odoo-dev/odoo
```

Mettre pip à jour :

```bash
pip install --upgrade pip
```

Installer wheel :

```bash
pip install wheel
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

Vérifier le driver PostgreSQL :

```bash
pip show psycopg2
```

---

## 13. Configuration d'Odoo

Créer le fichier :

```bash
nano ~/odoo-dev/odoo.conf
```

Exemple :

```ini
[options]
admin_passwd = admin
db_user = YOUR_USERNAME
addons_path = /home/YOUR_USERNAME/odoo-dev/odoo/addons,/home/YOUR_USERNAME/odoo-dev/custom-addons
http_port = 8069
```

Remplacer `YOUR_USERNAME` par le nom de l'utilisateur Ubuntu.

---

## 14. Initialisation de la base de données

Activer l'environnement virtuel :

```bash
source ~/odoo-dev/odoo-venv/bin/activate
```

Aller dans Odoo :

```bash
cd ~/odoo-dev/odoo
```

Initialiser la base :

```bash
python odoo-bin -c ~/odoo-dev/odoo.conf -d YOUR_USERNAME -i base
```

---

## 15. Démarrage d'Odoo

Démarrer Odoo :

```bash
python odoo-bin -c ~/odoo-dev/odoo.conf
```

Odoo doit être disponible sur le port `8069`.

Depuis Windows, ouvrir :

```text
http://localhost:8069
```

---

## 16. Configuration de VS Code

Installer l'extension **WSL** dans Visual Studio Code.

Depuis Ubuntu :

```bash
cd ~/odoo-dev
code .
```

VS Code se connectera à l'environnement Ubuntu via WSL.

---

## 17. Installation du module Training Center

Créer le dossier dédié aux modules personnalisés :

```bash
mkdir -p ~/odoo-dev/custom-addons
cd ~/odoo-dev/custom-addons
```

Cloner le dépôt du module **Training Center** :

```bash
git clone URL_DE_VOTRE_DEPOT_GIT.git
```

*(Remplacer `URL_DE_VOTRE_DEPOT_GIT.git` par l'URL officielle de votre dépôt Git).*

Vérifier la structure du projet :

```text
custom-addons/
└── training_center/
    ├── __init__.py
    ├── __manifest__.py
    ├── models/
    ├── security/
    └── views/
```

Assurez-vous que le chemin vers vos modules personnalisés est bien inclus dans le fichier `~/odoo-dev/odoo.conf` :

```ini
addons_path = /home/YOUR_USERNAME/odoo-dev/odoo/addons,/home/YOUR_USERNAME/odoo-dev/custom-addons
```

Redémarrer Odoo pour appliquer la configuration.

Dans l'interface web d'Odoo :

1. Aller dans **Apps**
2. Activer le mode développeur (dans Settings/Paramètres si nécessaire)
3. Cliquer sur **Update Apps List**
4. Rechercher `Training Center`
5. Cliquer sur **Install**

---

## 18. Commandes principales

Activer l'environnement virtuel :

```bash
source ~/odoo-dev/odoo-venv/bin/activate
```

Démarrer Odoo :

```bash
cd ~/odoo-dev/odoo
python odoo-bin -c ~/odoo-dev/odoo.conf
```

Arrêter Odoo :

```text
Ctrl + C
```

Accéder à Odoo :

```text
http://localhost:8069
```

---

## 19. Résultat

À la fin de l'installation, l'environnement suivant est disponible :

```text
Windows
│
└── WSL2
    │
    └── Ubuntu 24.04
        ├── Python 3.12
        ├── PostgreSQL
        ├── Git
        ├── Odoo 19
        ├── odoo-venv
        └── custom-addons/
            └── training_center/
```

L'application est accessible depuis :

```text
http://localhost:8069
```