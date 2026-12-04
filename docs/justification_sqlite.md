
# Justification du choix de SQLite pour le projet CheckIt.AI

## 1. Contexte et besoins du projet

Dans le cadre du projet CheckIt.AI, une pipeline ETL multimodale a été développée afin de collecter, transformer et stocker des données provenant de quatre sources distinctes : Fakeddit, FakeNewsNet, NewsData.io et Cimple.

L'architecture repose sur Apache Airflow pour orchestrer les différentes étapes du pipeline, Python pour l'extraction et la transformation des données, SQLite pour leur stockage et Streamlit pour leur visualisation.

Le choix du système de gestion de base de données devait répondre à plusieurs besoins :

- Centraliser les données issues des différentes sources.
- Garantir la cohérence et l'intégrité des données.
- Permettre les opérations d'insertion et de mise à jour sans doublons.
- Faciliter l'exploitation des données par le tableau de bord Streamlit.
- Limiter la complexité de déploiement et de maintenance.
- Assurer la protection des données stockées.

## 2. Pourquoi SQLite a été retenu

SQLite a été choisi car il répond aux besoins fonctionnels et techniques du projet, tout en offrant une architecture simple et adaptée à son environnement d'exécution.

### 2.1. Une solution adaptée au volume de données

Le projet traite actuellement un volume de données relativement limité, provenant de quatre sources distinctes.

SQLite permet de gérer efficacement ce volume sans nécessiter l'installation ou l'administration d'un serveur de base de données dédié.

Il offre les fonctionnalités relationnelles nécessaires au projet, notamment :

- La création de tables structurées.
- Les relations entre les différentes entités.
- Les contraintes d'intégrité.
- Les transactions.
- Les opérations d'insertion et de mise à jour.

### 2.2. Une architecture simple et centralisée

SQLite fonctionne à partir d'un fichier de base de données unique.

Dans CheckIt.AI, ce fichier est situé dans le répertoire :

```text
processed/checkitai.db
```

Cette organisation présente plusieurs avantages :

- Aucun serveur PostgreSQL ou MariaDB supplémentaire à installer.
- Une configuration réduite.
- Une intégration directe avec Python.
- Une exploitation simple depuis le tableau de bord Streamlit.
- Une maintenance facilitée dans le contexte du projet.

Cette simplicité permet également de limiter le nombre de composants techniques à administrer.

### 2.3. Une bonne intégration avec Python et Airflow

SQLite est directement compatible avec l'écosystème Python utilisé dans le projet.

Le module de stockage centralise les connexions à la base de données et permet aux différentes étapes du pipeline d'utiliser le même mécanisme d'accès.

Apache Airflow orchestre les tâches d'extraction, de transformation et de chargement. La tâche de chargement exécute le module Python :

```python
checkitai.storage.sqlite_loader
```

Le tableau de bord Streamlit utilise également cette base pour consulter les données.

Cette organisation assure une séparation claire entre :

- L'extraction des données.
- Leur transformation.
- Leur stockage.
- Leur exploitation et leur visualisation.

## 3. Comparaison avec PostgreSQL et MariaDB

Plusieurs systèmes de gestion de bases de données relationnelles ont été envisagés.

| Critère | SQLite | PostgreSQL | MariaDB |
|:---|:---|:---|:---|
| Architecture | Fichier embarqué | Serveur de base de données | Serveur de base de données |
| Installation | Très simple | Serveur à installer | Serveur à installer |
| Administration | Faible | Plus importante | Plus importante |
| Gestion relationnelle | Oui | Oui | Oui |
| Transactions | Oui | Oui | Oui |
| Écritures concurrentes | Limitées | Très bonnes | Très bonnes |
| Adaptation au projet actuel | Très bonne | Possible, mais plus complexe | Possible, mais plus complexe |

### PostgreSQL

PostgreSQL constitue une solution particulièrement intéressante pour des applications nécessitant :

- Plusieurs utilisateurs effectuant simultanément des écritures.
- Des volumes de données importants.
- Des traitements distribués.
- Des mécanismes avancés de gestion des accès.
- Une architecture évolutive.

Cependant, pour les besoins actuels de CheckIt.AI, son installation et son administration représenteraient une complexité supplémentaire qui n'est pas indispensable.

### MariaDB

MariaDB est également un système relationnel robuste, adapté aux applications multi-utilisateurs et aux environnements nécessitant un serveur de données centralisé.

Il aurait pu convenir au projet, mais aurait impliqué la mise en place et l'administration d'un service supplémentaire, sans apporter de bénéfice déterminant au regard du volume et de l'architecture actuels.

## 4. Sécurisation de la base de données

Le choix de SQLite ne signifie pas que la sécurité des données a été négligée.

Dans le cadre du projet, plusieurs mesures ont été mises en place.

### 4.1. Chiffrement avec SQLCipher

La base de données est protégée par SQLCipher, qui permet de chiffrer les données stockées dans le fichier de base.

La clé de chiffrement est générée localement et conservée dans un fichier `.env`, qui n'est pas destiné à être publié sur GitHub.

Les connexions à la base sont centralisées dans le module :

```text
src/checkitai/storage/database.py
```

Ce module utilise SQLCipher pour ouvrir la base chiffrée et vérifier son intégrité.

### 4.2. Contrôle des permissions système

Les permissions du système de fichiers ont également été renforcées :

- Le fichier de base de données est accessible uniquement à son propriétaire.
- Les répertoires contenant les données sont protégés.
- Le fichier `.env` possède des permissions restrictives.

### 4.3. Accès en lecture seule

Le tableau de bord Streamlit utilise une connexion en lecture seule à la base de données.

Cela permet de limiter les risques de modification accidentelle des données lors de leur consultation.

## 5. Limites et perspectives d'évolution

SQLite répond aux besoins actuels du projet, mais présente certaines limites.

Il est notamment moins adapté aux architectures comportant de nombreuses écritures simultanées ou plusieurs applications réparties sur différents serveurs.

Si CheckIt.AI devait évoluer vers :

- Une augmentation importante du volume de données.
- Plusieurs pipelines ETL exécutés simultanément.
- Plusieurs utilisateurs effectuant des opérations d'écriture.
- Une architecture distribuée.
- Des exigences élevées de disponibilité et de montée en charge.

Une migration vers PostgreSQL pourrait alors être envisagée.

Cette évolution permettrait de conserver une architecture relationnelle tout en bénéficiant d'une meilleure gestion des accès concurrents et d'une administration centralisée.

## 6. Conclusion

SQLite a été retenu pour CheckIt.AI car il représente un compromis pertinent entre simplicité, efficacité, intégration technique et facilité de maintenance.

Compte tenu du volume actuel de données, de l'architecture centralisée et des besoins fonctionnels du projet, l'utilisation d'un serveur PostgreSQL ou MariaDB aurait introduit une complexité supplémentaire sans avantage suffisamment significatif.

La mise en place de SQLCipher, le renforcement des permissions système et l'utilisation de connexions en lecture seule pour le tableau de bord permettent de compléter ce choix par des mesures de sécurité adaptées.

Le choix de SQLite est donc un choix technique raisonné, correspondant au périmètre actuel de CheckIt.AI, tout en laissant la possibilité d'une évolution vers PostgreSQL si les besoins futurs du projet le justifient.

