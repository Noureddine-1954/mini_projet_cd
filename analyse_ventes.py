"""Mini-projet – Analyse des ventes d'un magasin.

ENSA Khouribga – MGSI | Programmation en Python & Analyse de données
Exécution : python analyse_ventes.py  (depuis le dossier contenant ventes.csv)
"""

import matplotlib

matplotlib.use("Agg")  # pas de fenêtre : les graphiques sont enregistrés en PNG

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")


def titre(texte):
    print(f"\n{'=' * 60}\n{texte}\n{'=' * 60}")


# ------------------------------------------------------------------
# Étape 1 – Chargement et exploration (Pandas)
# ------------------------------------------------------------------
titre("Étape 1 – Chargement et exploration")

df = pd.read_csv("ventes.csv")

print("Cinq premières lignes :\n", df.head())
print("\nDimensions :", df.shape)
print("\nTypes et valeurs non nulles :")
df.info()
print("\nStatistiques descriptives :\n", df.describe())

# Colonne Quantite sous forme de Series
quantite = df["Quantite"]
print("\nType de la colonne Quantite :", type(quantite))

print("\nVentes de la catégorie Informatique :")
print(df[df["Categorie"] == "Informatique"])

# ------------------------------------------------------------------
# Étape 2 – Nettoyage et transformation (Pandas)
# ------------------------------------------------------------------
titre("Étape 2 – Nettoyage et transformation")

print("Valeurs manquantes par colonne :\n", df.isna().sum())
print("Total des valeurs manquantes :", df.isna().sum().sum())
print("\nLignes concernées :\n", df[df.isna().any(axis=1)])

nb_avant = len(df)
ventes = df.dropna(subset=["Quantite", "Prix_unitaire"]).copy()
print("\nLignes supprimées :", nb_avant - len(ventes))
print("Lignes restantes  :", len(ventes))

# Les colonnes étaient en float à cause des NaN : on les remet en entier
ventes["Quantite"] = ventes["Quantite"].astype(int)
ventes["Prix_unitaire"] = ventes["Prix_unitaire"].astype(int)

# Colonne Montant (opération vectorisée)
ventes["Montant"] = ventes["Quantite"] * ventes["Prix_unitaire"]

# Tri par montant décroissant puis export sans l'index
ventes = ventes.sort_values("Montant", ascending=False)
ventes.to_csv("ventes_propres.csv", index=False)
print("\nDix plus grosses ventes :\n", ventes.head(10))
print("\nFichier ventes_propres.csv exporté.")

# ------------------------------------------------------------------
# Étape 3 – Calculs et statistiques (NumPy)
# ------------------------------------------------------------------
titre("Étape 3 – Calculs et statistiques (NumPy)")

quantites = ventes["Quantite"].to_numpy()
prix = ventes["Prix_unitaire"].to_numpy()
montants = ventes["Montant"].to_numpy()

print("Quantité totale vendue   :", np.sum(quantites), "unités")
print("Chiffre d'affaires total :", np.sum(montants), "DH")
print("Montant moyen            :", round(np.mean(montants), 2), "DH")
print("Montant minimum          :", np.min(montants), "DH")
print("Montant maximum          :", np.max(montants), "DH")
print("Écart-type des montants  :", round(np.std(montants), 2), "DH")

# ------------------------------------------------------------------
# Étape 4 – Analyse des ventes (Pandas)
# ------------------------------------------------------------------
titre("Étape 4 – Analyse des ventes")

ca_mois = ventes.groupby("Mois")["Montant"].sum().sort_index()
print("Chiffre d'affaires par mois :\n", ca_mois)

ca_categorie = ventes.groupby("Categorie")["Montant"].sum().sort_values(ascending=False)
print("\nChiffre d'affaires par catégorie :\n", ca_categorie)

qte_produit = ventes.groupby("Produit")["Quantite"].sum().sort_values(ascending=False)
print("\nQuantité vendue par produit :\n", qte_produit)
print("\nTop 3 des produits les plus vendus (en unités) :\n", qte_produit.head(3))

print(f"\nMeilleur mois : {ca_mois.idxmax()} avec {ca_mois.max()} DH")

# ------------------------------------------------------------------
# Étape 5 – Visualisation graphique
# ------------------------------------------------------------------
titre("Étape 5 – Visualisation graphique")

# Courbe – évolution du CA mensuel (Matplotlib)
plt.figure(figsize=(8, 5))
plt.plot(ca_mois.index, ca_mois.values, marker="o", color="tab:blue")
plt.title("Évolution du chiffre d'affaires mensuel")
plt.xlabel("Mois")
plt.ylabel("Chiffre d'affaires (DH)")
plt.tight_layout()
plt.savefig("courbe_ca_mensuel.png", dpi=150)
plt.close()

# Barres – CA total par catégorie (Pandas)
ax = ca_categorie.plot(kind="bar", figsize=(8, 5), color=["tab:blue", "tab:orange", "tab:green"], rot=0)
ax.set_title("Chiffre d'affaires total par catégorie")
ax.set_xlabel("Catégorie")
ax.set_ylabel("Chiffre d'affaires (DH)")
plt.tight_layout()
plt.savefig("barres_ca_categorie.png", dpi=150)
plt.close()

# Histogramme – distribution des montants (Seaborn)
plt.figure(figsize=(8, 5))
sns.histplot(data=ventes, x="Montant", bins=10, kde=True, color="tab:purple")
plt.title("Distribution des montants des transactions")
plt.xlabel("Montant (DH)")
plt.ylabel("Nombre de transactions")
plt.tight_layout()
plt.savefig("histogramme_montants.png", dpi=150)
plt.close()

# Boxplot – dispersion des montants par catégorie (Seaborn)
plt.figure(figsize=(8, 5))
sns.boxplot(data=ventes, x="Categorie", y="Montant", hue="Categorie", legend=False)
plt.title("Dispersion des montants par catégorie")
plt.xlabel("Catégorie")
plt.ylabel("Montant (DH)")
plt.tight_layout()
plt.savefig("boxplot_montants_categorie.png", dpi=150)
plt.close()

print("Graphiques enregistrés : courbe_ca_mensuel.png, barres_ca_categorie.png,")
print("histogramme_montants.png, boxplot_montants_categorie.png")
