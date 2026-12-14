# 📊 Projet Lycées Région — Pays de la Loire

Ce projet analyse les performances des établissements scolaires d'une région donnée afin de répondre à la problématique suivante :  
> **« Les lycées privés font-ils mieux que les lycées publics ? »**

---

## 🎯 Le Besoin (Recadrage métier)

Pour apporter une réponse objective et nuancée, la question initiale a été recadrée selon trois axes :

* **Périmètre géographique et temporel :** Lycées généraux et technologiques (GT) des **Pays de la Loire**, promotion **2025**.
* **Critère de performance (*« Mieux en quoi ? »*) :** Utilisation de la **valeur ajoutée (VA)** plutôt que du seul taux brut de réussite ou de mentions.
* **Comparabilité des profils (*« À élèves comparables ? »*) :** Segmentation des établissements selon l'**Indice de Position Sociale (IPS)**.

---

## 📁 Les Données

Les jeux de données proviennent de la **DEPP** (`data.education.gouv.fr`) sous **Licence Ouverte 2.0** et doivent être placés dans le dossier `data/` :

1. **Fichier des résultats (IVAL)**  
   * **Contenu :** Une ligne par lycée (secteur, taux de mentions, valeur ajoutée).
   * **Source :** `fr-en-indicateurs-de-resultat-des-lycees-gt_v2` (sessions 2012 à 2025).
2. **Fichier des IPS**  
   * **Contenu :** Une ligne par lycée (IPS de la voie générale et technologique).
   * **Source :** `fr-en-indicateurs-de-resultat-des-lycees-gt_v2` (session post-2023).

---

## ⚙️ Installation et Lancement

### Prérequis
Installez les bibliothèques Python nécessaires :

```powershell
pip install pandas matplotlib
```

### Exécution
Lancez le script principal depuis la racine du projet :

```powershell
python main.py
```

---

## 📈 Résultats de l'analyse

### 1. Contrôle qualité et fusion des données
* **Valeurs manquantes (`ival`) :** `uai` (0), `secteur` (0), `taux_men_total` (0), `va_men_total` (3).
* **Valeurs manquantes (`ips`) :** `uai` (0), `ips_voie_gt` (53).
* **Correspondance des UAI :** `132 / 133` UAI d'IVAL présents dans IPS (`132 / 191` UAI d'IPS dans IVAL).
* **Établissement exclu lors de la fusion :** `0720896H` (secteur *public*, taux de mentions : `80.0 %`, VA : `-2.0`) — absent de la base IPS.
* **Effectif final retenu :** **132 lycées** (perte de 1 établissement après jointure à gauche).

### 2. Comparaison globale par secteur

| Secteur | Nombre d'établissements | Taux de mentions moyen | IPS moyen | Valeur ajoutée moyenne |
| :--- | :---: | :---: | :---: | :---: |
| **Privé sous contrat** | 63 | 72,5 % | 125,6 | -1,7 |
| **Public** | 69 | 61,1 % | 115,4 | -4,1 |

> 💡 **Corrélation IPS / Taux de mentions :** **0,68** (forte corrélation positive entre l'origine sociale des élèves et le taux de mentions).

![Corrélation IPS et taux de mentions](image-1.png)


### 3. Analyse par quartiles d'IPS

* **Bornes des quartiles d'IPS :** `90,9` | `111,9` | `119,4` | `128,3` | `152,1`

| Quartile IPS | Taux mentions (Public) | Taux mentions (Privé) | VA moyenne (Public) | VA moyenne (Privé) |
| :--- | :---: | :---: | :---: | :---: |
| **Q1_IPS** | 55,4 % | 52,7 % | -3,0 | -6,0 |
| **Q2_IPS** | 62,4 % | 69,3 % | -5,0 | +2,0 |
| **Q3_IPS** | 63,8 % | 72,8 % | -6,0 | -2,0 |
| **Q4_IPS** | 74,6 % | 76,6 % | -4,0 | -3,0 |

*Des graphiques en **nuages de points** sont également générés lors de l'exécution du script pour visualiser ces distributions.*

---

## 📝 Restitution et Perspectives

Notre analyse porte sur les **132 lycées généraux et technologiques** des Pays de la Loire recensés en 2025 (l'établissement `0720896H` étant exclu en raison d'une donnée IPS manquante).

* **Écart global :** Le taux de mentions moyen s'élève à **72,5 %** pour les 63 lycées privés sous contrat contre **61,1 %** pour les 69 lycées publics.
* **À IPS comparable (`Q2_IPS`, soit un IPS compris entre 111,9 et 119,4) :** L'écart entre les deux secteurs se réduit à **6,9 points** sur le taux de mentions (69,3 % contre 62,4 %), tandis que la valeur ajoutée moyenne reste contrastée (**+2** dans le privé contre **-5** dans le public).
* **Piste d'amélioration :** Avec davantage de temps, l'analyse gagnerait à remplacer le découpage par quartiles statistiques par **quatre tranches d'IPS personnalisées**, afin de garantir des effectifs public/privé plus homogènes au sein de chaque groupe.
