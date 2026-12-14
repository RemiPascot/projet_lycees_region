# Projet Lycées Région
Ce projet a pour but de sélectionner une région et de répondre à la question "Les lycées privés font-ils mieux que les lycées publics ?". Cette dernière question nécessitant un recadrage métier figurant ci-dessous.

## Le Besoin
Quels lycées sont pris en compte dans l'analyse ? -> Nous allons centrer l'analyse sur les lycées généraux et technologiques des Pays de la Loire, promotion 2025.
Mieux en quoi ? -> Nous utiliserons le concept de valeur ajoutée
A élèves comparables ? -> Nous prendrons en compte l'IPS comme critère de segmentation

## Les Données
Fichier des résultats : une ligne par lycée, avec le secteur, le taux de mentions et la valeur ajoutée
Jeu : fr-en-indicateurs-de-resultat-des-lycees-gt_v2 (DEPP, data.education.gouv.fr), session 2012 à 2025
Licence Ouverte 2.0
A copier ou récupérer dans data

Fichier des IPS : une ligne par lycée, IPS de la voie générale et technologique, post 2023
Jeu : fr-en-indicateurs-de-resultat-des-lycees-gt_v2 (DEPP, data.education.gouv.fr), session post 2023
Licence Ouverte 2.0
A copier ou récupérer dans data

## Installer 
pip install pandas
pip install matplotlib

## Lancer

'''powershell
python main.py

(projet_lycees_region_V2) PS C:\projet_lycees_region_V2> python main.py

Nombre de valeurs manquantes dans ival pour uai : 0
Nombre de valeurs manquantes dans ival pour secteur : 0
Nombre de valeurs manquantes dans ival pour taux_men_total : 0
Nombre de valeurs manquantes dans ival pour va_men_total : 3

Nombre de valeurs manquantes dans ips pour uai : 0
Nombre de valeurs manquantes dans ips pour ips_voie_gt : 53

% UAI dans IVAL pas dans IPS : 132 / 133
% UAI dans IPS pas dans IVAL : 132 / 191

Etablissement dans IVAL mais absent de IPS : 
            uai secteur taux_men_total va_men_total
12694  0720896H  public           80.0         -2.0

Nombre d'établissement avant fusion 132
Pertes après fusion par la gauche : -1

Décompte des établissements : secteur
privé sous contrat    63
public                69
dtype: int64

Taux de mention moyen : secteur
privé sous contrat    72.5
public                61.1
Name: taux_men_total, dtype: float64

IPS moyen : secteur
privé sous contrat    125.6
public                115.4
Name: ips_voie_gt, dtype: float64

VA moyenne : secteur
privé sous contrat   -1.7
public               -4.1
Name: va_men_total, dtype: float64

Indice de corrélation entre l'IPS et le taux de mention : 0.68


Quelques trucs dont j'ai besoin pour la partie Restitution du main.py

Quartiles d'IPS : 90.9
Quartiles d'IPS : 111.9
Quartiles d'IPS : 119.4
Quartiles d'IPS : 128.3
Quartiles d'IPS : 152.1

Taux moyens public par quartiles : quartile_ips
Q1_IPS    55.4
Q2_IPS    62.4
Q3_IPS    63.8
Q4_IPS    74.6
Name: taux_men_total, dtype: float64

Valeur moyens public par quartiles : quartile_ips
Q1_IPS   -3.0
Q2_IPS   -5.0
Q3_IPS   -6.0
Q4_IPS   -4.0
Name: va_men_total, dtype: float64

Taux moyens prive par quartiles : quartile_ips
Q1_IPS    52.7
Q2_IPS    69.3
Q3_IPS    72.8
Q4_IPS    76.6
Name: taux_men_total, dtype: float64

Valeur moyens prive par quartiles : quartile_ips
Q1_IPS   -6.0
Q2_IPS    2.0
Q3_IPS   -2.0
Q4_IPS   -3.0
Name: va_men_total, dtype: float64

![Nuage de points](figures/taux_mentions_ips_scatter.png)
![Nuage de points](taux_mentions_ips_bar.png)


'''

## Restitution
Notre analyse porte sur les 132 lycées généraux et technologiques des Pays de la Loire recensés en 2025. L'établissement 0720896H est exclu pour cause de valeur absente. Le taux de mentions moyen est de 72.5 % pour les 63 lycées privés sous contrat  et de 61.1 % pour les 69 lycées publics ; à IPS comparable (Q2_IPS soit un IPS entre 111.8 et 119.4), l'écart entre les deux secteurs est de 6.9 points ; la valeur ajoutée moyenne est différente dans les deux secteurs (-5 en public et 2 en privé).
Avec un peu plus de temps, l'analyse devrait être relancée en remplacant l'approche par quartile pour donner quatre tranches plus homogènes en terme d'effectifs privé/public.

