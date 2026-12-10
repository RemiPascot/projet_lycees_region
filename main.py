import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

print()
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype="str")
ival = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";", dtype="str"
)

# Je centre l'analyse sur les Pays de la Loire et l'année 2025 et les établissements privés sous contrat ou public
print()
print(
    "Je centre l'analyse sur les Pays de la Loire et l'année 2025 et les établissements privés sous contrat ou public"
)
print()
ival = ival[
    (ival["libelle_region"] == "PAYS DE LA LOIRE")
    & (ival["annee"] == "2025")
    & ((ival["secteur"] == "privé sous contrat") | (ival["secteur"] == "public"))
]
ips = ips[
    (ips["region_academique"] == "PAYS DE LA LOIRE")
    & (ips["rentree_scolaire"] == "2024-2025")
    & ((ips["secteur"] == "privé sous contrat") | (ips["secteur"] == "public"))
]

# Je garde uniquement les colonnes utiles
print()
print("Je garde uniquement les colonnes utiles")
print()
ival = ival[["uai", "secteur", "taux_men_total", "va_men_total"]]
ips = ips[["uai", "ips_voie_gt"]]

# Je compte les valeurs manquantes de chaque colonne, je les affiche puis je vérifie que les uai des deux fichiers correspondent
print()
print(
    "Je compte les valeurs manquantes de chaque colonne, je les affiche puis je vérifie que les uai des deux fichiers correspondent"
)
print()
for colonnes in ival.columns:
    print(
        f"Nombre de valeurs manquantes dans ival pour {colonnes} : {ival[colonnes].isna().sum()}"
    )
print()
for colonnes in ips.columns:
    print(
        f"Nombre de valeurs manquantes dans ips pour {colonnes} : {ips[colonnes].isna().sum()}"
    )
print()
check_uai_1 = ival["uai"].isin(ips["uai"])
check_uai_2 = ips["uai"].isin(ival["uai"])

print(f"% UAI dans IVAL pas dans IPS : {check_uai_1.sum()} / {len(ival)}")
print(f"% UAI dans IPS pas dans IVAL : {check_uai_2.sum()} / {len(ips)}")
print()
print(f"Etablissement dans IVAL mais absent de IPS : \n{ival[~check_uai_1]}")

# Je fusionne mais deux dataframe
print()
print("Je fusionne mais deux dataframe")
print()
fusion = pd.merge(ival, ips, on="uai")
print(f"Nombre d'établissement avant fusion {len(fusion)}")
print(f"Pertes après fusion par la gauche : {len(fusion) - len(ival)}")
print()
nb_etab_par_secteur = fusion.groupby("secteur").size()
print(f"Décompte des établissements : {nb_etab_par_secteur}")
print()
fusion["taux_men_total"] = pd.to_numeric(fusion["taux_men_total"])
pct_mention_par_secteur = fusion.groupby("secteur")["taux_men_total"].mean()
print(f"Taux de mention moyen : {round(pct_mention_par_secteur, 1)}")
print()
fusion["ips_voie_gt"] = pd.to_numeric(fusion["ips_voie_gt"])
ips_moyen_par_secteur = fusion.groupby("secteur")["ips_voie_gt"].mean()
print(f"IPS moyen : {round(ips_moyen_par_secteur, 1)}")
print()
fusion["va_men_total"] = pd.to_numeric(fusion["va_men_total"])
va_moyenne_par_secteur = fusion.groupby("secteur")["va_men_total"].mean()
print(f"VA moyenne : {round(va_moyenne_par_secteur, 1)}")
print()
correlation_IPS_mention = fusion["taux_men_total"].corr(fusion["ips_voie_gt"])
print(
    f"Indice de corrélation entre l'IPS et le taux de mention : {round(correlation_IPS_mention, 2)}"
)
# Affichage de IPS et taux de mentions en nuage de points par secteur
print()
print("Affichage de IPS et taux de mentions en nuage de points par secteur")
print()
fusion_prive = fusion[fusion["secteur"] == "privé sous contrat"]
fusion_public = fusion[fusion["secteur"] == "public"]

plt.scatter(
    fusion_prive["taux_men_total"],
    fusion_prive["ips_voie_gt"],
    color="blue",
    label="Privé sous contrat",
)
plt.scatter(
    fusion_public["taux_men_total"],
    fusion_public["ips_voie_gt"],
    color="red",
    label="public",
)
plt.title(" Coorélation entre IPS et Taux de mentions | Pays de la Loire | 2025")
plt.xlabel("Taux de mentions, en %")
plt.ylabel("IPS de la voie générale et technologique")
plt.legend()
plt.savefig("figures/taux_mentions_ips_scatter.png")
plt.show()

# Affichage de taux de mentions par tranches de IPS par secteur
print()
print("Affichage de taux de mentions par tranches de IPS par secteur")
print()

categ = ["Q1_IPS", "Q2_IPS", "Q3_IPS", "Q4_IPS"]
fusion["quartile_ips"] = pd.qcut(fusion["ips_voie_gt"], q=4, labels=categ)
fusion_prive = fusion[fusion["secteur"] == "privé sous contrat"]
fusion_public = fusion[fusion["secteur"] == "public"]

moyenne_prive = (
    fusion_prive.groupby("quartile_ips")["taux_men_total"].mean().reindex(categ)
)
moyenne_public = (
    fusion_public.groupby("quartile_ips")["taux_men_total"].mean().reindex(categ)
)

effectif_prive = fusion_prive.groupby("quartile_ips")["uai"].size().reindex(categ)
effectif_public = fusion_public.groupby("quartile_ips")["uai"].size().reindex(categ)

x = np.arange(len(categ))
largeur = 0.38

barres_prive = plt.bar(
    x - largeur / 2,
    moyenne_prive,
    width=largeur,
    color="blue",
    label="prive",
)
barres_public = plt.bar(
    fusion_public["quartile_ips"].unique(),
    moyenne_public,
    width=largeur,
    color="red",
    label="public",
)

plt.bar_label(
    barres_prive,
    labels=[f"n={n}" for n in effectif_prive],
    padding=3,
    fontsize=9,
)
plt.bar_label(
    barres_public,
    labels=[f"n={n}" for n in effectif_public],
    padding=3,
    fontsize=9,
)

plt.xticks(x, categ)
plt.title(" Coorélation entre IPS et Taux de mentions | Pays de la Loire | 2025")
plt.xlabel("Taux de mentions, en %")
plt.ylabel("IPS de la voie générale et technologique")
plt.legend()
plt.savefig("figures/taux_mentions_ips_bar.png")
plt.show()

# Quelques trucs dont j'ai besoin pour la partie Restitution du main.py
print()
print("Quelques trucs dont j'ai besoin pour la partie Restitution du main.py")
print()
for quartiles in [0, 0.25, 0.50, 0.75, 1]:
    print(f"Quartiles d'IPS : {round(fusion['ips_voie_gt'].quantile(quartiles), 1)}")
print()
print(
    f"Taux moyens public par quartiles : {round(fusion_public.groupby('quartile_ips')['taux_men_total'].mean(), 1)}"
)
print()
print(
    f"Valeur moyens public par quartiles : {round(fusion_public.groupby('quartile_ips')['va_men_total'].mean())}"
)
print()
print(
    f"Taux moyens prive par quartiles : {round(fusion_prive.groupby('quartile_ips')['taux_men_total'].mean(), 1)}"
)
print()
print(
    f"Valeur moyens prive par quartiles : {round(fusion_prive.groupby('quartile_ips')['va_men_total'].mean())}"
)
