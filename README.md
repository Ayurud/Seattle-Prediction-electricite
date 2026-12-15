# Seattle : prédire la consommation d'énergie et les émissions de CO2 des bâtiments

Projet de groupe (groupe 7) : Megane La Rocca, Rudy Ronsain, Théo Provost Petrusa.

## Contexte

La ville de Seattle vise la neutralité carbone en 2050. Les agents de la ville ont relevé en 2016 la consommation et les émissions des bâtiments non destinés à l'habitation, mais ces relevés sont coûteux. L'objectif est de prédire, à partir des caractéristiques d'un bâtiment, deux grandeurs pour les bâtiments non encore mesurés :

- `SiteEnergyUse(kBtu)` : la consommation totale d'énergie ;
- `TotalGHGEmissions` : les émissions de gaz à effet de serre.

## Données

- Source : relevés 2016 du benchmarking énergétique des bâtiments de Seattle (`2016-building-energy-benchmarking-....csv`), à placer dans `dataset/`.
- Périmètre retenu : bâtiments non résidentiels, conformes (`ComplianceStatus = Compliant`) et ayant reçu un `ENERGYSTARScore`.
- Après nettoyage, le dataset de modélisation contient 973 bâtiments.

## Contenu du notebook `EDA_final.ipynb`

1. Librairies et chargement des données.
2. Nettoyage et analyse exploratoire :
   - suppression des colonnes constantes, inutiles ou trop vides ;
   - correction et regroupement de `BuildingType` et `PrimaryPropertyType` après vérification des adresses et des valeurs extrêmes (boxplots du `SiteEUI(kBtu/sf)`) ;
   - suppression des bâtiments de logement (`Multifamily`), comme demandé par le brief ;
   - choix de la variable géographique, contrôle sur cartes ;
   - traitement de `NumberofBuildings`, `NumberofFloors` et `YearBuilt` (regroupement en décennies) ;
   - suppression des valeurs aberrantes sur les cibles (Bullitt Center, bâtiment 700).
3. Dataset final.
4. Modélisation :
   - 4.1 préparation (features, split 80/20, preprocessor) ;
   - 4.2 quatre modèles sans échelle logarithmique ;
   - 4.3 trois modèles avec cible en échelle logarithmique ;
   - 4.4 réglage de l'hyperparamètre `alpha` du Ridge ;
   - 4.5 features engineering ;
   - 4.6 modèle final.
5. Conclusion et difficultés rencontrées.

Chaque choix de nettoyage est justifié dans une cellule de texte placée avant le code correspondant.

## Méthode de modélisation

- Un modèle est entraîné séparément pour chaque cible.
- Split train/test : 80 % / 20 %, `random_state=42`.
- Preprocessing : `StandardScaler` sur les variables numériques, `OneHotEncoder` sur les catégorielles, dans un `Pipeline` scikit-learn.
- Métriques : R², MAE et RMSE, calculées sur l'échelle d'origine.
- Modèles comparés : `LinearRegression`, `RandomForestRegressor`, `HistGradientBoostingRegressor`, `Ridge`.

## Résultats

R² sur le jeu de test.

| Étape | Énergie | Émissions |
|---|---|---|
| LinearRegression | 0,629 | 0,530 |
| RandomForestRegressor | 0,391 | 0,356 |
| HistGradientBoostingRegressor | 0,332 | 0,224 |
| Ridge (alpha = 10) | 0,583 | 0,545 |
| LinearRegression, cible en log | 0,708 | 0,925 |
| RandomForestRegressor, cible en log | 0,274 | 0,160 |
| Ridge, cible en log (alpha = 10) | 0,703 | 0,854 |
| Ridge, cible en log, alpha = 1 | 0,754 | 0,943 |
| Ridge, cible en log, alpha = 1 + features engineering (modèle final) | 0,818 | 0,942 |

Erreurs du modèle final : MAE de 4 330 716 kBtu et RMSE de 18 049 250 kBtu pour l'énergie ; MAE de 107,8 et RMSE de 339,4 pour les émissions.

Enseignements :

- Les modèles linéaires font mieux que les modèles à base d'arbres sur ce jeu de 973 bâtiments.
- Passer la cible en échelle logarithmique est le plus gros gain, surtout pour les émissions (0,854 contre 0,545 avec le même Ridge).
- Passer `alpha` de 10 à 1 améliore l'énergie (+0,05) et les émissions (+0,09).
- Le features engineering (clé `geo` = quartier + district, indicateur `a_un_parking`, `log1p` sur les surfaces) améliore surtout l'énergie (+0,06) sans multiplier les dimensions.

## Limites et pistes

- Pas de réduction de dimension par ACP : les dimensions sont limitées par des regroupements de catégories et par la clé `geo`.
- Le réglage de `alpha` ne compare que deux valeurs (10 et 1) dans le code. Une recherche systématique avec validation croisée reste à ajouter.
- L'`ENERGYSTARScore` sert de filtre sur les lignes mais n'est pas une variable du modèle.
- Les émissions sont mieux prédites que la consommation. Le type d'énergie utilisé (gaz, vapeur, électricité) n'est pas décrit dans les variables explicatives.
- La qualité des données a demandé un long travail de nettoyage. Un référent métier aurait permis de trancher plus vite sur les cas ambigus.

## Installation et exécution

1. Cloner le dépôt.
2. Installer les bibliothèques : `pip install numpy pandas matplotlib seaborn plotly scikit-learn jupyter`. La fonction `scatter_map` de plotly demande une version récente.
3. Placer le fichier CSV dans `dataset/`.
4. Ouvrir `EDA_final.ipynb` dans VS Code ou Jupyter et exécuter toutes les cellules dans l'ordre.
