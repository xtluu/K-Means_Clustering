# K-Means Clustering

Projet de clustering non supervisé qui utilise l'algorithme K-Means afin de regrouper les données en plusieurs clusters similaires.

<div align="center">
   <img src="img/img0.jpg" style="width:600px; height:auto;"/>
</div>

---

## 📖 Table des matières

* [Présentation](#-présentation)
* [Processus du programme](#-processus-du-programme)
* [Prérequis](#-prérequis)
* [Exécution](#-exécution)
* [Résultats](#-résultats)
* [Documentation](#-documentation)
* [Nettoyage](#-nettoyage)

---

## 📊 Présentation

Ce projet utilise une base de données de clients afin de **segmenter la clientèle en différents groupes** selon différents statuts, tels que **Or, Argent, Platine, etc.**

La segmentation est basée principalement sur deux critères :

* **La fréquence** des transactions
* **La valeur monétaire** des transactions

### ✨ Points clés

* Utiliser la **méthode du coude** (*Elbow Method*) afin de déterminer le nombre optimal de clusters `k`.
* Appliquer l'algorithme des **k-moyennes (K-Means)** pour regrouper les clients présentant des comportements similaires.
* Identifier les différents **segments de clientèle** à partir des résultats du clustering.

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

## 🚩 Prérequis

### 1. Installation l'environnement et des dépendances:

```bash
# Générer les fichiers de configuration
make config

# Installation l'environnement
python3 -m venv myenv
source myenv/bin/activate

# Installation des dépendances
make requirements
```

### 2. Configuration des variables d’environnement 

⚠️ Le projet nécessite les fichiers de configuration suivants:

| Fichier         | Utilisation dans le projet                                                          |
| --------------- | ----------------------------------------------------------------------------------- |
| `.env`          | Contient les variables d’environnement utilisées par les conteneurs.                |
| `database.init` | Contient les informations nécessaires à la connexion au serveur de base de données. |

### 3. Construire et démarrer les conteneurs PostgreSQL et pgAdmin

```bash
make up
```

---

## 🚀 Exécution

Une fois l'environnement virtuel activé et les dépendances installées, lancez le programme avec :

```bash
python3 src/main.py
```

---

## 🏆​ Résultats

Le programme permet d'obtenir une **segmentation automatique de la clientèle** en plusieurs groupes selon leur fréquence de transaction et leur valeur monétaire.

Les résultats permettent notamment de :

* Identifier le **nombre pertinent de clusters `k`** à l'aide de la méthode du coude.
* Regrouper les clients présentant des **comportements similaires** grâce à l'algorithme K-Means.
* Attribuer un **statut à chaque groupe de clients** (par exemple : Argent, Or, Platine).
* Visualiser les différents segments afin de faciliter leur **analyse et leur interprétation**.

---

## 📚 Documentation

- https://www.geeksforgeeks.org/elbow-method-for-optimal-value-of-k-in-kmeans/
- https://medium.com/@jeffzyme/understanding-inertia-distortion-and-silhouette-scores-and-their-differences-key-metrics-for-458fe28ce2aa
- https://medium.com/@abolarinwaotun/major-metrics-used-in-clustering-analysis-understanding-the-key-differences-between-inertia-75f739fd2b36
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
