import pandas as pd

ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype="str")
ival = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";", dtype="str"
)

# Je centre l'analyse sur les Pays de la Loire et l'année 2025 et les établissements privés sous contrat ou public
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
ival = ival[["uai", "secteur", "taux_men_total", "va_men_total"]]
ips = ips[["uai", "secteur", "ips_voie_gt"]]

# Je compte les valeurs manquantes de chaque colonne, je les affiche puis je vérifie que les uai des deux fichiers correspondent
for colonnes in ival.columns:
    print(
        f"Nombre de valeurs manquantes dans {colonnes} : {ival[colonnes].isna().sum()}"
    )
for colonnes in ips.columns:
    print(
        f"Nombre de valeurs manquantes dans {colonnes} : {ips[colonnes].isna().sum()}"
    )
check_uai_1 = ival["uai"].isin(ips["uai"])
check_uai_2 = ips["uai"].isin(ival["uai"])

print(f"% UAI dans IVAL pas dans IPS : {check_uai_1.sum()} / {len(ival)}")
print(f"% UAI dans IPS pas dans IVAL : {check_uai_2.sum()} / {len(ips)}")
print(f"Etablissement dans IVAL mais absent de IPS : {ival[~check_uai_1]}")

# Je fusionne mais deux dataframe
fusion = pd.merge(ival, ips, on="uai")
print(f"Nombre d'établissement avant fusion {len(fusion)}")
print(f"Pertes après fusion par la gauche : {len(fusion) - len(ival)}")
