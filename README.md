# Seattle-Prediction-electricite
Seattle : Prédiction d'électricité

# Prédiction de la consommation énergétique et des émissions de CO₂ des bâtiments à Seattle

## À quoi sert ce projet ?

La ville de Seattle s'est fixé l'objectif d'atteindre la **neutralité carbone d'ici 2050**. Pour y parvenir, il est essentiel de mieux comprendre et réduire l'énergie consommée et les gaz à effet de serre (CO₂) émis par les bâtiments (notamment ceux qui ne sont pas de simples logements individuels, comme les bureaux, commerces, hôtels ou écoles).

En 2016, les services de la ville ont collecté des relevés détaillés sur de nombreux bâtiments. Comme ces mesures sur le terrain sont coûteuses et longues à obtenir, ce projet vise à :
1. **Explorer et nettoyer les données** issues du relevé de 2016 afin de repérer les erreurs, doublons ou incohérences.
2. **Préparer les données pour la modélisation** (sélection des variables utiles, regroupement de catégories, réduction de dimension).
3. **Prédire la consommation totale d'énergie et les émissions de CO₂** de bâtiments pour lesquels ces mesures ne sont pas disponibles.
4. **Évaluer l'utilité du « ENERGY STAR Score »** (une note d'efficacité énergétique complexe à calculer avec la méthode actuelle de l'équipe) pour voir s'il améliore vraiment les prédictions.

---

## Ce que contient déjà le notebook

Le notebook joint représente une **nouvelle itération** suite à un premier essai jugé peu concluant. À ce stade, il couvre le travail d'exploration et de nettoyage initial :

* **Chargement et diagnostic des données** : lecture du fichier CSV de référence (`2016-building-energy-benchmarking...`) et affichage d'un tableau récapitulatif par colonne (type de donnée, nombre de valeurs manquantes, pourcentage de manquants, doublons).
* **Hypothèse de filtrage sur `ENERGYSTARScore`** : conservation des **2 533 lignes** disposant d'un score ENERGY STAR renseigné (sur 3 376 au départ) afin de disposer d'une base plus complète pour l'entraînement.
* **Nettoyage des colonnes** :
  * Suppression des colonnes constantes ou jugées non pertinentes pour l'objectif (`DataYear`, `City`, `State`, `TaxParcelIdentificationNumber`, `Comments`).
  * Conservation des consommations énergétiques en **kBtu** uniquement, en retirant les doublons d'unités (`Electricity(kWh)`, `NaturalGas(therms)`).
  * Suppression de `ListOfAllPropertyUseTypes` ainsi que des colonnes d'usages secondaires et tertiaires (`SecondLargest...`, `ThirdLargest...`) qui comportent plus de 50 % de valeurs manquantes.
* **Harmonisation et correction des types de bâtiments (`BuildingType` / `PrimaryPropertyType`)** :
  * Rattachement de `Nonresidential COS` (*City of Seattle*) à `NonResidential`.
  * Regroupement de `BuildingType` en trois grandes familles : `Multifamily`, `NonResidential` et `School`.
  * Vérification d'adresses via Google Maps et correction d'incohérences de classement (un hôtel reclassé en `NonResidential` et des établissements `Senior Care Community` rattachés à `Multifamily`).

---

## Étapes prévues dans la mission

* [ ] Poursuivre l'analyse exploratoire (valeurs aberrantes, distributions, corrélations).
* [ ] Appliquer une réduction de dimension si pertinent.
* [ ] Comparer plusieurs modèles de prédiction (régression / machine learning) et vérifier qu'ils ne sont ni sous-entraînés ni sur-entraînés.
* [ ] Optimiser les hyperparamètres du modèle final retenu.
* [ ] Conclure sur l'apport réel du `ENERGY STAR Score` par rapport au coût de son calcul.

---

## Prérequis et environnement

Le projet s'appuie sur un environnement **Python** avec les bibliothèques classiques d'analyse et de visualisation de données :
* `pandas` et `numpy` (manipulation de tableaux et calculs)
* `matplotlib`, `seaborn` et `plotly` (graphiques et visualisations)

Pour ouvrir et exécuter le notebook localement, il suffit de lancer **Jupyter Notebook** ou **VS Code** dans le dossier du dépôt après avoir installé ces dépendances et placé le jeu de données dans le dossier `./dataset/`.