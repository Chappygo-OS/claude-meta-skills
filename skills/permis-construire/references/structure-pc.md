# Permis de Construire (PC / PCMI) — structure complète

## Cadre réglementaire

- **Code de l'urbanisme** : articles R421-1 et suivants (champ d'application), R431-1 et suivants (contenu du dossier)
- **CERFA** : 13406*13 (PCMI — maison individuelle) ou 13409*13 (PC autre)
- **Seuil architecte obligatoire** : >150 m² de surface de plancher pour les particuliers (art. R431-2)
- **Délai d'instruction** : 2 mois (PCMI), 3 mois (PC), +1 mois si ABF/ERP/IGH
- **Nombre d'exemplaires** : 4 (PCMI) ou 5 (PC) + exemplaires supplémentaires si ABF

## Pièces à fournir — PCMI (Maison Individuelle)

### Pièces obligatoires dans tous les cas

| Pièce | Code | Description | Format |
|-------|------|-------------|--------|
| Plan de situation | PCMI1 | Localisation du terrain dans la commune, échelle 1/5000 ou 1/25000. Indiquer orientation, voies, points de repère. | Plan |
| Plan de masse | PCMI2 | Implantation du projet sur le terrain, côté en 3 dimensions, échelle 1/200 ou 1/500. Réseaux, accès, plantations, clôtures. | Plan |
| Plan en coupe | PCMI3 | Coupe transversale du terrain et de la construction, montrant l'implantation par rapport au terrain naturel. | Plan |
| Notice descriptive | PCMI4 | Description du terrain, du projet, des matériaux, des couleurs, de l'insertion dans l'environnement. | Texte (.docx) |
| Plan des façades et toitures | PCMI5 | Toutes les façades avec cotations, matériaux, ouvertures. État initial et état projeté si modification. | Plan |
| Document graphique d'insertion | PCMI6 | Photomontage ou perspective permettant d'apprécier l'insertion du projet dans son environnement. | Image |
| Photo environnement proche | PCMI7 | Photo du terrain et des constructions voisines immédiates. | Photo |
| Photo environnement lointain | PCMI8 | Photo montrant le terrain dans le paysage (rue, quartier). | Photo |

### Pièces selon la situation

| Pièce | Quand ? | Description |
|-------|---------|-------------|
| Attestation RE2020 | Construction neuve >50 m² | Attestation de prise en compte de la réglementation environnementale |
| Étude de sol (loi ELAN) | Zone d'exposition moyenne/forte au retrait-gonflement argiles | Étude géotechnique préalable (G1) |
| Notice ABF | Zone protégée | Notice détaillée sur l'insertion paysagère et architecturale |
| Plan intérieur | Si ERP | Plans des locaux avec circulations, issues de secours |
| Attestation accessibilité | Si ERP ou logement collectif | Conformité aux normes d'accessibilité |
| Étude d'impact | Si ICPE ou grand projet | Selon Code de l'environnement |
| Certificat de projet | Facultatif | Demande préalable d'information sur les règles applicables |

### Pièces complémentaires zone ABF

| Pièce | Description |
|-------|-------------|
| Notice détaillée matériaux | Échantillons ou fiches techniques des matériaux de façade, couverture, menuiseries |
| Palette colorimétrique | RAL ou NCS des couleurs extérieures |
| Détails architecturaux | Coupes de détail sur éléments sensibles (corniches, modénatures, garde-corps) |
| Vue depuis le monument | Photomontage montrant le projet vu depuis le monument historique protégé |

## Structure de la notice descriptive (PCMI4)

La notice PCMI4 est le document textuel principal. Elle doit permettre à l'instructeur de comprendre le projet sans voir les plans.

### 1. Présentation du terrain
Situation géographique (commune, quartier, rue), superficie et topographie, accès existants et futurs, végétation existante, constructions existantes, réseaux disponibles, contexte urbain.

### 2. Présentation du projet
Programme (destination, nombre de logements/locaux, surfaces), implantation sur le terrain (reculs, prospects, orientation), organisation intérieure, hauteur du projet, surfaces (plancher créée, emprise au sol, SHAB), stationnement prévu.

### 3. Insertion dans l'environnement
Parti architectural et justification des choix, volumétrie et rapport avec les constructions voisines, traitement des espaces extérieurs, plantations prévues.

### 4. Matériaux et couleurs

| Élément | Matériau | Couleur / Finition |
|---------|----------|-------------------|
| Façades principales | | |
| Façades secondaires | | |
| Toiture | | |
| Menuiseries extérieures | | |
| Volets | | |
| Clôtures | | |
| Portail | | |
| Soubassement | | |

### 5. Traitement des abords
Accès véhicules et piétons, aires de stationnement (matériau, perméabilité), clôtures (hauteur, matériau, transparence), espaces verts et plantations, gestion des eaux pluviales.

### 6. Conformité réglementaire (optionnel mais recommandé)

| Règle PLU | Prescription | Projet | Conforme |
|-----------|-------------|--------|----------|
| Hauteur max | | | |
| Recul / voie | | | |
| Recul / limites | | | |
| CES max | | | |
| Stationnement | | | |

## Bordereau de dépôt

| N° Pièce | Code | Intitulé | Nb exemplaires | Format | Observations |
|----------|------|----------|----------------|--------|-------------|
| 1 | PCMI1 | Plan de situation | 4 | A3 | 1/5000 |
| 2 | PCMI2 | Plan de masse | 4 | A1 | 1/200 |
| ... | ... | ... | ... | ... | ... |

En-tête :

```
BORDEREAU DE DÉPÔT — PERMIS DE CONSTRUIRE
Projet : [nom]
Adresse : [adresse]
Demandeur : [nom]
Architecte : [nom — N° Ordre]
Date de dépôt : [date]
Déposé en mairie de : [commune]
```

Espace pour tampon de la mairie + récépissé.

---

## Exemple de prompt

**Utilisateur** : "Je dois déposer un PC pour la maison Martin à Brest. Peux-tu me faire la checklist des pièces et la notice descriptive ?"

**Claude** : génère une checklist xlsx personnalisée (avec/sans ABF selon le cas) et une notice PCMI4 en docx avec toutes les sections pré-remplies à compléter par l'architecte.
