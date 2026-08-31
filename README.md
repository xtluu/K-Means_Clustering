# K-Means Clustering

Projet de clustering non supervisé qui utilise l'algorithme K-Means afin de regrouper les données en plusieurs clusters similaires.

<div align="center">
   <img src="img/img0.jpg" style="width:600px; height:auto;"/>
</div>

---

## 📖 Table des matières

* [Présentation](#-présentation)
* [Prérequis](#-prérequis)
* [Build](#-build)
* [Installation des dépendances](#-installation-des-dependances)
* [Exécution](#-exécution)
* [Processus du programme](#-processus-du-programme)
* [Résultats](#-résultats)
* [Connexion aux conteneurs](#-connexion-aux-conteneurs)
* [Documentation](#-documentation)
* [Nettoyage](#-nettoyage)

---

## 📊 Présentation

Ce projet utilise une base de données de clients afin de **segmenter la clientèle en différents groupes** selon différents statuts, tels que **Or, Argent, Platine, etc.**

La segmentation est basée principalement sur deux critères :

* **La fréquence** des transactions
* **La valeur monétaire** des transactions

### ✨ Points clés

* Utiliser un **environnement virtuel Python** afin d'isoler les dépendances du projet.
* Utiliser les conteneurs **PostgreSQL** et **pgAdmin** pour la gestion et l'administration de la base de données.
* Utiliser la **méthode du coude** (*Elbow Method*) afin de déterminer le nombre optimal de clusters `k`.
* Appliquer l'algorithme des **k-moyennes (K-Means)** pour regrouper les clients présentant des comportements similaires.
* Identifier les différents **segments de clientèle** à partir des résultats du clustering.

---

## 🚩 Prérequis

### 1. Logiciels / bibliothèques

Le projet nécessite les logiciels et bibliothèques suivants :

| Logiciel / Bibliothèque     | Version minimale | Utilisation dans le projet                                 |
| --------------------------- | ---------------: | ---------------------------------------------------------- |
| **Python**                  |         `3.10.2` | Langage principal du projet                                |
| **pandas**                  |          `2.3.3` | Manipulation et analyse des données                        |
| **NumPy**                   |          `2.2.6` | Calcul numérique et manipulation des données               |
| **scikit-learn**            |          `1.7.2` | Standardisation des données et algorithme K-Means          |
| **SQLAlchemy**              |         `2.0.52` | Connexion et interaction avec PostgreSQL                   |
| **psycopg2-binary**         |         `2.9.12` | Connexion Python à PostgreSQL                              |
| **Matplotlib**              |         `3.10.9` | Visualisation des données et des clusters                  |
| **PyQt5**                   |        `5.15.11` | Interface graphique de l'application                       |
| **Docker / Docker Compose** |         `29.6.2` | Conteneurisation de PostgreSQL et pgAdmin                  |
| **pgAdmin4**                 |           `9.16` | Administration et gestion de la base de données PostgreSQL |
| **PostgreSQL**              |             `17` | Stockage des données clients                               |

### 2. Fichiers de configuration

⚠️ Le projet nécessite les fichiers de configuration suivants :

| Fichier         | Utilisation dans le projet                                                          |
| --------------- | ----------------------------------------------------------------------------------- |
| `.env`          | Contient les variables d’environnement utilisées par les conteneurs.                |
| `database.init` | Contient les informations nécessaires à la connexion au serveur de base de données. |

#### Configuration automatique :

Pour générer automatiquement les fichiers de configuration, exécutez :

```bash
make config
```

#### Configuration manuelle :

Vous pouvez également créer les fichiers manuellement à partir des exemples fournis :

```bash
cp -f config/.env.example config/.env
cp -f config/database.init.example config/database.init
```

Après cette étape, vérifiez et adaptez les valeurs de configuration dans les fichiers .env et database.init si nécessaire.

---

## 🧩 Build

### 1. Créer l'environnement virtuel Python

```bash
# Créez un environnement virtuel Python nommé `myenv`
python3 -m venv myenv

# Activez l'environnement virtuel
source myenv/bin/activate
```

### 2. Construire et démarrer les conteneurs PostgreSQL et pgAdmin

```bash
make up
```

---

## 📦 Installation des dépendances

Pour installer les dépendances Python du projet, exécutez :

```bash
make requirements
```

### Installation manuelle :

Vous pouvez également installer les dépendances directement avec pip :

```bash
pip install --upgrade pip
pip install -r ./config/requirements.txt
```

---

## 🚀 Exécution

Une fois l'environnement virtuel activé et les dépendances installées, lancez le programme avec :

```bash
python3 src/main.py
```

---

## 🧭 Processus du programme

Le programme exécute les étapes suivantes :

### 1. Chargement et sélection des données

Charge les données des clients depuis la base de données et sélectionne les variables `frequency` et `monetary` utilisées pour le clustering.

<div align="center">
   <img src="img/img1.png" style="width:600px; height:auto;"/>
</div>

### 2. Standardiser les données

Standardise les variables sélectionnées à l'aide de `StandardScaler` afin de placer les caractéristiques sur une échelle comparable.

<div align="center">
   <img src="img/img2.png" style="width:600px; height:auto;"/>
</div>

### 3. Appliquer la méthode du coude

Calcule les valeurs de **distorsion** et d'**inertie (WCSS)** pour différents nombres de clusters `k`, puis visualise les résultats afin d'évaluer un nombre pertinent de clusters.

<div align="center">
   <img src="img/img3.png" style="width:600px; height:auto;"/>
</div>

### 4. Déterminer le nombre optimal de clusters et appliquer K-Means

Analyse les résultats de la **méthode du coude (*Elbow Method*)** afin de déterminer le nombre optimal de clusters `k`, puis applique l'algorithme **K-Means** aux données standardisées.

Enfin, il visualise les résultats afin d'analyser la répartition et la séparation des différents clusters obtenus.

<div align="center">
   <img src="img/img4.png" style="width:600px; height:auto;"/>
</div>

---

## 🏆​ Résultats

Le programme permet d'obtenir une **segmentation automatique de la clientèle** en plusieurs groupes selon leur fréquence de transaction et leur valeur monétaire.

Les résultats permettent notamment de :

* Identifier le **nombre pertinent de clusters `k`** à l'aide de la méthode du coude.
* Regrouper les clients présentant des **comportements similaires** grâce à l'algorithme K-Means.
* Attribuer un **statut à chaque groupe de clients** (par exemple : Argent, Or, Platine).
* Visualiser les différents segments afin de faciliter leur **analyse et leur interprétation**.

---

## 🔌 Connexion aux conteneurs

### 1. Conteneur PostgreSQL

Pour vous connecter directement à la base de données PostgreSQL à partir du conteneur, utilisez :

```bash
docker exec -ti postgres psql -U user_name -d postgres -h localhost -W
```

> Remplacez `user_name` par la valeur définie dans `POSTGRES_USER`.

Pour quitter le client PostgreSQL :

```bash
exit
```

### 2. pgAdmin

#### 2.1 Accéder à pgAdmin

Ouvrez votre navigateur et accédez à :

```text
http://localhost:8080
```

#### 2.2 Se connecter à pgAdmin

Utilisez les valeurs définies dans les variables d'environnement suivantes :

```text
PGADMIN_DEFAULT_EMAIL
PGADMIN_DEFAULT_PASSWORD
```

#### 2.3 Ajouter le serveur PostgreSQL

Dans pgAdmin :

**Add New Server** → **General**

Renseignez le champ :

| Champ | Valeur  |
| ----- | ------- |
| Name  | `my_db` |

Puis, allez dans l'onglet **Connection** et renseignez :

| Champ               | Valeur                        |
| ------------------- | ----------------------------- |
| Host name / address | `postgres_container`          |
| Username            | Valeur de `POSTGRES_USER`     |
| Password            | Valeur de `POSTGRES_PASSWORD` |

> ⚠️ Le nom du conteneur PostgreSQL (`postgres_container`) doit correspondre au nom ou à l'alias utilisé dans votre configuration Docker/Compose.

Cliquez ensuite sur **Save** pour enregistrer la connexion.

---

## 📚 Documentation

- https://www.geeksforgeeks.org/elbow-method-for-optimal-value-of-k-in-kmeans/
- https://www.youtube.com/watch?v=GZj6ikx8PAc&t=321s
- https://www.w3schools.com/python/python_ml_k-means.asp
- https://www.geeksforgeeks.org/python/matplotlib-pyplot-axvline-in-python/

---

## 🧹 Nettoyage

### Quitter l'environnement virtuel

Pour quitter l'environnement virtuel Python `myenv`, exécutez :

```bash
deactivate
```

### Supprimer les conteneurs et l'environnement virtuel

Pour supprimer les conteneurs ainsi que l'environnement virtuel du projet, exécutez :

```bash
make clean
```

---

<div align="center">

**Réalisé par Tien LUU**

[⬆ Back to Top](#-table-des-matières)

</div>
