# Compte rendu – Analyse des ventes d'un magasin

**ENSA Khouribga – MGSI | Programmation en Python & Analyse de données**

Script : `analyse_ventes.py` (exécution : `python analyse_ventes.py`).
Bibliothèques : NumPy, Pandas, Matplotlib, Seaborn.

## Démarche

1. **Chargement et exploration** : lecture de `ventes.csv` (60 lignes, 6 colonnes), affichage de `head()`, `shape`,
   `info()`, `describe()`, extraction de la Series `Quantite` et filtrage de la catégorie Informatique.
2. **Nettoyage** : 3 valeurs manquantes détectées (2 quantités, 1 prix). Les 3 lignes concernées sont supprimées
   avec `dropna()` : il reste 57 ventes. Ajout de `Montant = Quantite × Prix_unitaire`, tri décroissant et export
   dans `ventes_propres.csv`.
3. **Statistiques NumPy** : 438 unités vendues, chiffre d'affaires total de **34 870 DH**.
   Montant moyen 611,75 DH, minimum 40 DH, maximum 2 250 DH, écart-type 557,05 DH.
4. **Analyse** :

   | Mois    | CA (DH) |   | Catégorie    | CA (DH) |   | Produit | Quantité |
   |---------|--------:|---|--------------|--------:|---|---------|---------:|
   | 2026-01 |   2 870 |   | Audio        |  16 140 |   | Cahier  |      114 |
   | 2026-02 |   3 840 |   | Informatique |  15 350 |   | Stylo   |      110 |
   | 2026-03 |   6 380 |   | Papeterie    |   3 380 |   | Souris  |       68 |
   | 2026-04 |   4 750 |   |              |         |   |         |          |
   | 2026-05 |   7 910 |   |              |         |   |         |          |
   | 2026-06 |   9 120 |   |              |         |   |         |          |

## Graphiques et interprétations

- **`courbe_ca_mensuel.png` (Matplotlib)** : le CA est globalement croissant, de 2 870 DH en janvier à 9 120 DH en
  juin, avec une baisse ponctuelle en avril suivie d'une forte reprise en mai et juin.
- **`barres_ca_categorie.png` (Pandas)** : Audio et Informatique réalisent ensemble plus de 90 % du CA. La Papeterie
  pèse peu à cause de ses prix unitaires faibles.
- **`histogramme_montants.png` (Seaborn)** : la distribution est asymétrique à droite. La plupart des ventes sont
  inférieures à 1 000 DH (médiane 400 DH), et quelques grosses ventes dépassent 2 000 DH.
- **`boxplot_montants_categorie.png` (Seaborn)** : les montants Audio et Informatique sont élevés et très dispersés
  (de 150 à plus de 2 000 DH). Ceux de la Papeterie sont faibles et concentrés (de 40 à 400 DH).

## Synthèse des résultats

1. **Meilleur mois** : juin 2026, avec 9 120 DH.
2. **Catégorie au CA le plus élevé** : Audio, avec 16 140 DH (devant Informatique, 15 350 DH).
3. **Trois produits les plus vendus** : Cahier (114 unités), Stylo (110), Souris (68).
4. **Montants concentrés ou dispersés ?** Plutôt dispersés : l'écart-type (≈ 557 DH) est proche de la moyenne
   (≈ 612 DH) et les montants vont de 40 à 2 250 DH. L'histogramme montre beaucoup de petites ventes et peu de grosses.
   Le boxplot montre que cette dispersion vient de l'Audio et de l'Informatique, alors que la Papeterie reste
   concentrée sur de petits montants.
5. **Recommandation** : les produits les plus vendus en volume (Cahier, Stylo) rapportent peu, alors que l'Audio et
   l'Informatique font l'essentiel du CA. Le magasin devrait garder un stock suffisant de casques, claviers et souris
   et les mettre en avant (promotions, offres groupées « clavier + souris »), en gardant la papeterie comme produit
   d'appel. Il faut aussi fiabiliser la saisie des ventes pour éviter les valeurs manquantes.
