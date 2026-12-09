import pandas as pd

ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype="str")
ival = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";", dtype="str"
)

# Je centre l'analyse sur les Pays de la Loire et l'année 2025
ival = ival[(ival["libelle_region"] == "PAYS DE LA LOIRE") & (ival["annee"] == "2025")]
ips = ips[
    (ips["region_academique"] == "PAYS DE LA LOIRE")
    & (ips["rentree_scolaire"] == "2024-2025")
]

# Je garde uniquement les colonnes utiles
ival = ival[["uai", "secteur", "taux_men_total", "va_men_total"]]
ips = ips[["uai", "secteur", "ips_voie_gt"]]

print(ival.columns)
print(ips.columns)
