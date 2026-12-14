import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors

############################
# Plot barres horizontales #
############################
def tracer_barres_hbplot(
    axe,                            # axe du graphique sur lequel dessiner les barres
    data_frame,                     # data frame contenant les données
    col_chiffres,                   # colonne de la data frame contenant les valeurs chiffrées
    col_libelles,                   # colonne de la data frame contenant les libellés correspondants
    titre = "titre du graphique",   # titre du graphique
    x_label = "titre axe des x",    # titre sur l'axe des x en bas
    suffixe = "",                   # suffixe pour les unités (exemple K€, M etc.)
    facteur = 1.0,                  # facteur à appliquer aux valeurs chiffrées (ex diviser par 1e6 pour avoir des valeurs en millions)
    decimales = 2,                  # nombre de décimales à afficher dans les libellés des valeurs
    inverser = False                # inverse les valeurs à afficher (par defaut du bas vers le haut)
):
    # on récupères les valeurs et les noms pour le graph
    valeurs = data_frame[col_chiffres].to_numpy() / facteur
    libelles = data_frame[col_libelles].astype(str).to_numpy()

    # création d'un gradiant / palette de couleur dégradé (en fonction du min et du max des valeurs)
    couleurs_normalisees = colors.Normalize(
        vmin=valeurs.min(),
        vmax=valeurs.max()
    )
    palette = plt.get_cmap("inferno")  # "viridis", "cividis", "plasma", "inferno", "YlGnBu"
    couleurs_gradient = [palette(couleurs_normalisees(val)) for val in valeurs]

    barres = axe.barh(                      # objet contenant les barres horizontales
        libelles,                           # libellés
        valeurs,                            # valeurs
        color=couleurs_gradient,            # couleur
        edgecolor="none",                   # couleur du contour
        height=0.68,                        # épaisseur de la barre jusque 1.0 (qui occuperait 100%, sans interlignes)
    )

    axe.set_title(                          # titre du graphique
        titre,                              # libellé
        fontsize=14,                        # taille de police
        fontweight="bold",                  # style : bold = gras
        loc="left",                         # alignement
        pad=14,                             # espacement entre titre et zone de tracé
        color="#f1f5f9",                  # couleur
    )

    axe.set_xlabel(                         # titre axe horizontal
        x_label,                            # libellé
        fontsize=12,                        # taille police
        color="#cbd5e1",                  # couleur
        labelpad=8                          # espacement avec la zone de tracé
    )

    axe.set_ylabel("")                      # pas de libellés sur les Y (le numpy contient déjà les libellés)

    axe.tick_params(                        # graduations
      axis="both",                          # pour les deux axes
      colors="#e2e8f0",                   # couleur
      labelsize=10                          # taille de police 
    )

    axe.set_xlim(0, valeurs.max() * 1.10)                                 # ajuste les borne mini et maxi de l'échelle des valeurs sur les x + un espacement à droite de 10% de la plus grande
    axe.xaxis.grid(True, linestyle="--", alpha=0.22, color="#94a3b8")   # affiche une "grille" de fond par rapport à l'échelle des x
    axe.set_axisbelow(True)                                               # permet à la grille d'être déssinée en dessous des barres
    
    # le graphique se remplis de bas en haut, en fonction de la données fournie et l'affichage souhaité il faut inversé l'odre ici
    if inverser == True:
        axe.invert_yaxis()

    for spine in ["top", "right"]:                  # parcours des lignes haut et droite du cadre de la zone ax
        axe.spines[spine].set_visible(False)        # rendue invisibles
    for spine in ["left", "bottom"]:                # parcours des lignes gauche et bas du cadre de la zone ax
        axe.spines[spine].set_color("#334155")    # défini une couleur plus sombre que le blanc par défaut

    for barre, val in zip(barres, valeurs):                 # pour toutes les barres du graph
        axe.text(                                           # on détermine le texte
            val + valeurs.max() * 0.015,                                     # à une distance horizontale de 0.05 après la barre (selon sa valeur)
            barre.get_y() + barre.get_height() / 2,         # à une distance verticale au milieu de la barre
            f"{val:.{decimales}f}{suffixe}",                # la valeur arrondi (décimales) + indication de l'unité
            va="center",                                    # texte aligné verticalement au centre
            ha="left",                                      # texte aligné horizontalement à gauche
            fontsize=10.0,                                  # taille de police
            color="#e2e8f0",                              # couleur de police
        )


def hbplot_simple(
    data_frame,                                     # data frame contenant les données
    col_chiffres,                                   # colonne de la data frame contenant les valeurs chiffrées
    col_libelles,                                   # colonne de la data frame contenant les libellés correspondants
    titre = "titre du graphique",                   # titre du graphique
    x_label = "titre axe des x",                    # titre sur l'axe des x en bas
    suffixe = "",                                   # suffixe pour les unités (exemple K€, M etc.)
    facteur = 1.0,                                  # facteur à appliquer aux valeurs chiffrées (ex diviser par 1e6 pour avoir des valeurs en millions)
    decimales = 2,                                  # nombre de décimales à afficher dans les libellés des valeurs
    inverser = False                                # inverse les valeurs à afficher (par defaut du bas vers le haut)
):
    # parémétrage du graphique
    with plt.style.context("dark_background"):
        fig, ax = plt.subplots(figsize=(8, 4))      # fig = zone globale du graph, ax = zone du tracé
        fig.patch.set_facecolor("#111317")        # couleur du fond externe
        ax.set_facecolor("#16191f")               # couleur du fond interne (ou il y a les barres)

        tracer_barres_hbplot(
            ax,
            data_frame,
            col_chiffres,
            col_libelles,
            titre,
            x_label,
            suffixe,
            facteur,
            decimales,
            inverser
        )

        plt.tight_layout()
        plt.show()


def hbplot_double(
    data_frame_g1,                                     # data frame contenant les données
    col_chiffres_g1,                                   # colonne de la data frame contenant les valeurs chiffrées
    col_libelles_g1,                                   # colonne de la data frame contenant les libellés correspondants
    data_frame_g2,                                     # data frame contenant les données
    col_chiffres_g2,                                   # colonne de la data frame contenant les valeurs chiffrées
    col_libelles_g2,                                   # colonne de la data frame contenant les libellés correspondants
    titre_g1 = "titre du graphique 1",                 # titre du graphique
    x_label_g1 = "titre axe des x graph 1",            # titre sur l'axe des x en bas
    suffixe_g1 = "",                                   # suffixe pour les unités (exemple K€, M etc.)
    facteur_g1 = 1.0,                                  # facteur à appliquer aux valeurs chiffrées (ex diviser par 1e6 pour avoir des valeurs en millions)
    decimales_g1 = 2,                                  # nombre de décimales à afficher dans les libellés des valeurs
    inverser_g1 = False,                               # inverse les valeurs à afficher (par defaut du bas vers le haut)
    titre_g2 = "titre du graphique 2",                 # titre du graphique
    x_label_g2 = "titre axe des x graph 2",            # titre sur l'axe des x en bas
    suffixe_g2 = "",                                   # suffixe pour les unités (exemple K€, M etc.)
    facteur_g2 = 1.0,                                  # facteur à appliquer aux valeurs chiffrées (ex diviser par 1e6 pour avoir des valeurs en millions)
    decimales_g2 = 2,                                  # nombre de décimales à afficher dans les libellés des valeurs
    inverser_g2 = False                                # inverse les valeurs à afficher (par defaut du bas vers le haut)
):
    # parémétrage du graphique
    with plt.style.context("dark_background"):
        fig, (ax_gauche, ax_droite) = plt.subplots(1, 2, figsize=(16, 8))      # fig = zone globale du graph, ax = zone du tracé
        fig.patch.set_facecolor("#111317")                  # couleur du fond externe
        ax_gauche.set_facecolor("#16191f")                  # couleur du fond interne (ou il y a les barres)
        ax_droite.set_facecolor("#16191f")                  # couleur du fond interne (ou il y a les barres)

        tracer_barres_hbplot(
            ax_gauche,
            data_frame_g1,
            col_chiffres_g1,
            col_libelles_g1,
            titre_g1,
            x_label_g1,
            suffixe_g1,
            facteur_g1,
            decimales_g1,
            inverser_g1
        )

        tracer_barres_hbplot(
            ax_droite,
            data_frame_g2,
            col_chiffres_g2,
            col_libelles_g2,
            titre_g2,
            x_label_g2,
            suffixe_g2,
            facteur_g2,
            decimales_g2,
            inverser_g2
        )

        plt.tight_layout()
        plt.show()


############
# Box plot #
############
def tracer_boxplot_h(
    axe,                                    # axe du graphique sur lequel dessiner les boîtes
    data_frame,                             # data frame non agrégé contenant les données brutes
    col_chiffres,                           # nom de la colonne contenant les valeurs numériques
    col_libelles,                           # nom de la colonne contenant les catégories / libellés
    titre = "titre du graphique",           # titre du graphique
    x_label = "titre axe des x",            # titre sur l'axe des x en bas
    facteur = 1.0,                          # facteur à appliquer aux valeurs (ex: 1e6 pour passer en millions)
    echelle_log = False,                    # active ou non une échelle logarithmique sur l'axe des x
    inverser = False                        # inverse l'ordre des catégories sur l'axe vertical
):
    # sélection des deux colonnes utiles et suppression des lignes où l'une des deux est manquante (NaN)
    df_propre = data_frame[[col_libelles, col_chiffres]].dropna().copy()

    # conversion des catégories en chaîne de caractères pour éviter les soucis de type (ex: codes numériques)
    df_propre[col_libelles] = df_propre[col_libelles].astype(str)

    # mise à l'échelle des valeurs numériques (ex: division par 1e6 pour afficher en millions)
    df_propre["val_echelle"] = df_propre[col_chiffres] / facteur

    # en échelle logarithmique, seules les valeurs strictement positives sont autorisées (log10(<=0) impossible)
    if echelle_log == True:
        df_propre = df_propre[df_propre["val_echelle"] > 0]

    # détermination de l'ordre des catégories sur l'axe vertical selon la médiane des valeurs mises à l'échelle
    ordre_categories = (
        df_propre.groupby(col_libelles)["val_echelle"]
        .median()
        .sort_values(ascending=False)
        .index
        .tolist()
    )

    # extraction d'un tableau numpy de valeurs par catégorie, dans l'ordre défini
    groupes = [
        df_propre.loc[df_propre[col_libelles] == cat, "val_echelle"].to_numpy()
        for cat in ordre_categories
    ]

    # calcul de la médiane de chaque groupe pour piloter le dégradé de couleurs comme dans hbplot
    medianes = np.array([np.median(g) for g in groupes])

    # création d'un dégradé normalisé entre la médiane minimale et la médiane maximale
    couleurs_normalisees = colors.Normalize(
        vmin=medianes.min(),                                            # borne basse du dégradé
        vmax=medianes.max()                                             # borne haute du dégradé
    )
    palette = plt.get_cmap("inferno")                                   # "viridis", "cividis", "plasma", "inferno", "YlGnBu"
    couleurs_gradient = [palette(couleurs_normalisees(med)) for med in medianes]  # couleur attribuée à chaque boîte

    # tracé des boîtes à moustaches horizontales avec les vraies données et les points excentrés
    boites = axe.boxplot(
        groupes,                                                        # liste des tableaux de valeurs (une entrée par catégorie)
        vert=False,                                                     # False = orientation horizontale (comme barh dans hbplot)
        tick_labels=ordre_categories,                                   # étiquettes des catégories sur l'axe Y
        patch_artist=True,                                              # indispensable pour colorier l'intérieur des boîtes
        widths=0.68,                                                    # épaisseur verticale de chaque boîte
        showfliers=True,                                                # affiche les petits ronds correspondant aux valeurs excentrées
        boxprops=dict(edgecolor="#e2e8f0", linewidth=1.5),                  # contour des boîtes (q25 à q75)
        whiskerprops=dict(color="#cbd5e1", linestyle="-", linewidth=1.5),   # traits des moustaches
        capprops=dict(color="#cbd5e1", linewidth=1.5),                  # petites barres transversales aux extrémités des moustaches
        medianprops=dict(color="#ab3737", linewidth=2.0),               # trait épais pour la médiane
        flierprops=dict(                                                # apparence des petits ronds des valeurs excentrées
            marker="o",                                                 # forme en cercle ("petit rond")
            markersize=5.0,                                             # taille du cercle
            markerfacecolor="#94a3b8",                                # couleur de remplissage gris bleuté clair
            markeredgecolor="none",                                     # sans bordure autour du point
            alpha=1.0,                                                  # demi-transparence pour mieux lire les zones denses de points
        ),
    )

    # application de la couleur du dégradé sur chaque boîte
    for patch, couleur in zip(boites["boxes"], couleurs_gradient):
        patch.set_facecolor(couleur)                                    # remplissage de la boîte
        patch.set_alpha(1.0)                                            # transparence

    axe.set_title(                                                      # titre du graphique
        titre,                                                          # libellé du titre
        fontsize=14,                                                    # taille de police
        fontweight="bold",                                              # style en gras
        loc="left",                                                     # aligné à gauche (comme hbplot)
        pad=14,                                                         # espace entre le titre et la zone de tracé
        color="#f1f5f9",                                              # couleur blanc cassé
    )

    axe.set_xlabel(                                                     # titre de l'axe horizontal en bas
        x_label,                                                        # libellé de l'axe X
        fontsize=12,                                                    # taille de police
        color="#cbd5e1",                                                # couleur gris très clair
        labelpad=8                                                      # espace entre l'axe X et son titre
    )

    axe.set_ylabel("")                                                  # pas de titre sur l'axe Y (les libellés des catégories suffisent)

    axe.tick_params(                                                    # style des graduations sur les deux axes
        axis="both",                                                    # appliqué aux axes X et Y
        colors="#e2e8f0",                                             # couleur claire des graduations
        labelsize=10                                                    # taille de police des graduations
    )

    # passage de l'axe horizontal en échelle logarithmique si demandé
    if echelle_log == True:
        axe.set_xscale("log")

    axe.xaxis.grid(True, linestyle="--", alpha=0.22, color="#94a3b8")     # grille verticale en pointillés discrets
    axe.set_axisbelow(True)                                                 # place la grille derrière les boîtes et les points

    # inversion de l'axe vertical pour placer le premier élément en haut du graphique
    if inverser == True:
        axe.invert_yaxis()

    for spine in ["top", "right"]:                                      # bordures haute et droite du cadre
        axe.spines[spine].set_visible(False)                            # rendues invisibles pour alléger le graphique
    for spine in ["left", "bottom"]:                                    # bordures gauche et basse du cadre
        axe.spines[spine].set_color("#334155")                        # couleur sombre assortie au thème


def boxplot_simple(
    data_frame,                                     # data frame non agrégé contenant les données brutes
    col_chiffres,                                   # nom de la colonne contenant les valeurs numériques
    col_libelles,                                   # nom de la colonne contenant les catégories / libellés
    titre = "titre du graphique",                   # titre du graphique
    x_label = "titre axe des x",                    # titre sur l'axe des x en bas
    facteur = 1.0,                                  # facteur à appliquer aux valeurs (ex: 1e6 pour passer en millions)
    echelle_log = False,                            # active ou non une échelle logarithmique sur l'axe des x
    inverser = False                                # inverse l'ordre des catégories sur l'axe vertical
):
    # paramétrage du graphique dans un contexte sombre temporaire
    with plt.style.context("dark_background"):
        fig, ax = plt.subplots(figsize=(8, 4))      # fig = zone globale du graph, ax = zone du tracé
        fig.patch.set_facecolor("#111317")        # couleur du fond externe
        ax.set_facecolor("#16191f")               # couleur du fond interne (zone de tracé)

        # appel de la fonction de tracé sur l'axe ax
        tracer_boxplot_h(
            ax,
            data_frame,
            col_chiffres,
            col_libelles,
            titre,
            x_label,
            facteur,
            echelle_log,
            inverser
        )

        plt.tight_layout()                          # ajuste automatiquement les marges
        plt.show()                                  # affiche le graphique


def boxplot_double(
    data_frame_g1,                                     # data frame non agrégé contenant les données brutes
    col_chiffres_g1,                                   # nom de la colonne contenant les valeurs numériques
    col_libelles_g1,                                   # nom de la colonne contenant les catégories / libellés
    data_frame_g2,                                     # data frame non agrégé contenant les données brutes
    col_chiffres_g2,                                   # nom de la colonne contenant les valeurs numériques
    col_libelles_g2,                                   # nom de la colonne contenant les catégories / libellés
    titre_g1 = "titre du graphique 1",                 # titre du graphique
    x_label_g1 = "titre axe des x graph 1",            # titre sur l'axe des x en bas
    facteur_g1 = 1.0,                                  # facteur à appliquer aux valeurs (ex: 1e6 pour passer en millions)
    echelle_log_g1 = False,                            # active ou non une échelle logarithmique sur l'axe des x
    inverser_g1 = False,                               # inverse l'ordre des catégories sur l'axe vertical
    titre_g2 = "titre du graphique 2",                 # titre du graphique
    x_label_g2 = "titre axe des x graph 2",            # titre sur l'axe des x en bas
    facteur_g2 = 1.0,                                  # facteur à appliquer aux valeurs (ex: 1e6 pour passer en millions)
    echelle_log_g2 = False,                            # active ou non une échelle logarithmique sur l'axe des x
    inverser_g2 = False                                # inverse l'ordre des catégories sur l'axe vertical
):
    # paramétrage du graphique dans un contexte sombre temporaire
    with plt.style.context("dark_background"):
        fig, (ax_gauche, ax_droite) = plt.subplots(1, 2, figsize=(16, 8))      # fig = zone globale du graph, les ax = zones du tracé
        fig.patch.set_facecolor("#111317")                  # couleur du fond externe
        ax_gauche.set_facecolor("#16191f")                  # couleur du fond interne (ou il y a les barres)
        ax_droite.set_facecolor("#16191f")                  # couleur du fond interne (ou il y a les barres)

        # appel de la fonction de tracé sur l'axe de gauche
        tracer_boxplot_h(
            ax_gauche,
            data_frame_g1,
            col_chiffres_g1,
            col_libelles_g1,
            titre_g1,
            x_label_g1,
            facteur_g1,
            echelle_log_g1,
            inverser_g1
        )

        # appel de la fonction de tracé sur l'axe de droite
        tracer_boxplot_h(
            ax_droite,
            data_frame_g2,
            col_chiffres_g2,
            col_libelles_g2,
            titre_g2,
            x_label_g2,
            facteur_g2,
            echelle_log_g2,
            inverser_g2
        )

        plt.tight_layout()                          # ajuste automatiquement les marges
        plt.show()                                  # affiche le graphique