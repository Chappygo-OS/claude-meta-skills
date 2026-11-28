# Déclaration Préalable (DP) — structure complète

> Sources : Code de l'urbanisme (Légifrance), notice officielle Cerfa n° 51434 (« Notice — permis de construire, d'aménager, de démolir, déclaration préalable ») et fiches service-public.gouv.fr (F17578, R2028, R1995), vérifiées en novembre 2026. Les numéros de version des Cerfa et la numérotation des pièces évoluent : **toujours contrôler la version en vigueur sur service-public.gouv.fr avant dépôt**. Les règles locales (PLU/PLUi, secteurs protégés, délibérations sur les clôtures ou le ravalement) se vérifient parcelle par parcelle sur le **Géoportail de l'urbanisme** (geoportail-urbanisme.gouv.fr) et auprès de la mairie — ne jamais les supposer.

## Cadre réglementaire

- **Code de l'urbanisme** : R421-9 à R421-12 et R421-17 à R421-25 (champ d'application), R431-35 à R431-37 et R441-9 à R441-10 (contenu du dossier), R423-23 et suivants (délais).
- **Cerfa** (service-public.gouv.fr, nov. 2026) — les anciens formulaires 13703 (DPMI) et 13404 ont été remplacés :
  - Constructions et travaux non soumis à permis de construire (y compris maison individuelle) : **Cerfa 16702** (16702*03).
  - Installations et aménagements non soumis à permis d'aménager (dont lotissements et divisions sans voies ni espaces communs) : **Cerfa 16703** (16703*03).
  - Vérifier le numéro imprimé sur le formulaire : de nombreuses mairies diffusent encore d'anciennes versions.
- **Architecte** : non obligatoire pour une DP. Mais si une extension en zone U porte la surface de plancher ou l'emprise au sol totale au-delà de 150 m², le projet bascule en PC avec architecte obligatoire (R421-14, R431-2).
- **Délai d'instruction** (R423-23) : **1 mois** à compter du dossier complet ; en principe **2 mois** en secteur protégé (SPR, abords de monument historique, site classé ou inscrit — avis de l'ABF). La mairie notifie toute majoration dans le mois qui suit le dépôt.
- **Dossier incomplet** : la mairie a 1 mois pour réclamer les pièces ; le déclarant a 3 mois pour les fournir.
- **Nombre d'exemplaires (dépôt papier)** : 2 ; 3 en secteur protégé (SPR, abords MH, site classé ou inscrit, réserve naturelle), 4 en cœur de parc national ; exemplaires supplémentaires de certains plans possibles. Un seul en dépôt dématérialisé.
- **Dématérialisation** : toutes les communes doivent pouvoir recevoir les demandes par voie électronique depuis le 1er janvier 2022 (téléprocédure dédiée dans les communes de plus de 3 500 habitants, L423-3).
- **Validité** : 3 ans, prorogeable **2 fois 1 an** (demande au moins 2 mois avant l'échéance) ; caducité si les travaux sont interrompus plus d'1 an.
- **Affichage et recours des tiers** : panneau de plus de 80 cm sur le terrain pendant toute la durée des travaux ; recours des tiers **2 mois** à compter du premier jour d'une période continue de 2 mois d'affichage (R600-2).
- **Achèvement** : DAACT (Cerfa 13408) à la fin des travaux.

## Aiguillage — DP, PC, PA ou PD ? (identique dans les 4 skills urbanisme)

Seuils de droit commun (hors secteur protégé, où les règles sont plus strictes). Si le projet dépasse un seuil DP, rediriger vers `/permis-construire` (ou `/permis-amenager`).

| Situation | Formalité |
|-----------|-----------|
| Construction nouvelle, emprise au sol **et** surface de plancher ≤ 5 m², hauteur ≤ 12 m | Aucune (R421-2) — DP en SPR / abords MH / site classé (R421-11) |
| Construction nouvelle, emprise au sol **ou** surface de plancher > 5 m² et les deux ≤ 20 m² | DP (R421-9) — PC si hauteur > 12 m |
| Construction nouvelle > 20 m² (emprise au sol ou surface de plancher) | PC (R421-1) |
| Extension d'un existant créant > 5 m² et ≤ 20 m² (emprise ou surface de plancher) | DP (R421-17 f) |
| Extension en **zone urbaine (U)** d'un PLU (ou document en tenant lieu) créant > 20 m² et ≤ 40 m² | DP, **sauf** si le total après travaux dépasse 150 m² (seuil R431-2) → PC + architecte |
| Extension > 20 m² hors zone U, ou > 40 m² en zone U | PC (R421-14 a) |
| Modification de l'aspect extérieur (menuiseries, toiture, façade) | DP (R421-17 a) |
| Changement de destination ou de sous-destination sans modification des structures porteuses ni de la façade | DP (R421-17 b) — aucune autorisation si changement de sous-destination au sein d'une même destination sans ces travaux |
| Changement de destination avec modification des structures porteuses ou de la façade | PC (R421-14 c) |
| Transformation de plus de 5 m² de surface close et couverte non comptée en surface de plancher (garage…) en surface de plancher | DP (R421-17 g) |
| Piscine : bassin ≤ 10 m² / 10 à 100 m² non couverte ou couverture < 1,80 m / > 100 m² ou couverture > 1,80 m | Aucune / DP / PC |
| Mur d'une hauteur ≥ 2 m (hors soutènement et hors clôtures) | DP (R421-9 e) |
| Clôture | DP **seulement** en SPR, abords MH, site classé, secteur délimité par le PLU ou commune ayant institué la DP par délibération (R421-12) ; sinon aucune formalité |
| Ravalement | DP **seulement** en SPR, abords MH, site inscrit/classé, réserve naturelle, immeuble protégé par le PLU ou commune l'ayant décidé par délibération (R421-17-1) ; sinon aucune formalité |
| Panneaux solaires au sol : < 3 kWc et ≤ 1,80 m / < 3 kWc et > 1,80 m / 3 kWc à < 1 MWc / ≥ 1 MWc | Aucune / DP / DP / PC (règles spécifiques en secteur protégé) |
| Lotissement ou division sans voies, espaces ou équipements communs, hors secteur protégé | DP (R421-23 a) — Cerfa 16703 |
| Lotissement avec voies, espaces ou équipements communs, ou situé en site classé, SPR ou abords MH | PA (R421-19 a) → `/permis-amenager` |
| Affouillement / exhaussement > 2 m sur ≥ 100 m² (et < 2 ha, hors secteur protégé) | DP (R421-23 f) |
| Démolition dans une commune ayant institué le PD ou en secteur protégé (R421-27, R421-28) | PD → `/permis-demolir` (la DP peut porter sur des démolitions : vérifier le formulaire) |

Définitions : **surface de plancher** (R111-22) = surfaces closes et couvertes sous une hauteur de plafond > 1,80 m, au nu intérieur des façades, après déductions. **Emprise au sol** (R420-1) = projection verticale du volume de la construction, débords et surplombs inclus (hors modénatures et débords de toiture sans encorbellement ni poteaux). Les deux critères comptent : il suffit que l'un dépasse le seuil.

## Pièces à fournir — DP constructions et travaux (Cerfa 16702)

Intitulés selon la notice Cerfa 51434. Seul DP1 est exigé dans tous les cas ; les autres dépendent de la nature des travaux.

| Code | Intitulé officiel | Quand ? |
|------|-------------------|---------|
| DP1 | Un plan de situation du terrain (R431-36 a) | Toujours |
| DP2 | Un plan de masse des constructions à édifier ou à modifier (R431-36 b) | Si le projet crée une construction ou modifie le volume d'une construction existante (véranda, abri, extension…) |
| DP3 | Un plan en coupe du terrain et de la construction (R431-10 b) | Si le profil du terrain est modifié (piscine creusée, terrassement…) |
| DP4 | Un plan des façades et des toitures (R431-10 a) | Si le projet modifie une façade ou une toiture ; états initial et futur |
| DP5 | Une représentation de l'aspect extérieur de la construction (R431-36 c) | Si le projet modifie l'aspect extérieur et que DP4 ne suffit pas à le montrer |
| DP6 | Un document graphique permettant d'apprécier l'insertion du projet dans son environnement (R431-10 c) | Si le projet crée ou modifie une construction visible depuis l'espace public, ou en SPR / abords MH |
| DP7 | Une photographie permettant de situer le terrain dans l'environnement proche (R431-10 d) | Mêmes cas que DP6 |
| DP8 | Une photographie permettant de situer le terrain dans le paysage lointain (R431-10 d) | Mêmes cas que DP6 |
| DP11 | Une notice faisant apparaître les matériaux utilisés et les modalités d'exécution des travaux (R431-14, R431-14-1) | Immeuble inscrit MH, SPR, abords MH, opération de restauration immobilière, cœur de parc national |

Pièces pour les aménagements (Cerfa 16703) : DP9 « plan sommaire des lieux » et DP10 « croquis et plan coté dans les trois dimensions » (R441-10), DP10-1 accord du lotisseur en cas de subdivision de lot. Autres pièces conditionnelles (DP11-1 et suivantes : parc national, Natura 2000, dérogations…) : voir le bordereau du Cerfa.

**Aucune attestation RE2020 n'est à joindre à une DP** (l'attestation PCMI14-2 / PC16-1-1 relève du permis de construire). Le titre de propriété n'est pas demandé (le déclarant atteste sa qualité dans le Cerfa).

### Compléments recommandés en secteur protégé (non exigés par le code)

Pour l'avis de l'ABF : références de teintes (RAL/NCS), fiches techniques des menuiseries ou matériaux, détails. À présenter comme « recommandé », pas comme pièce obligatoire. Un échange préalable avec l'UDAP est conseillé.

## Structure de la notice descriptive DP

Le code n'impose pas de notice générale pour une DP (contrairement à la notice PCMI4/PC4 d'un permis). Ce document est :
- **obligatoire sous la forme de la pièce DP11** en secteur protégé (matériaux et modalités d'exécution) ;
- **conseillé** dans les autres cas pour expliciter le projet à l'instructeur (pièce libre jointe au dossier).

Tout ce que l'utilisateur n'a pas fourni reste en `[à préciser]`.

### 1. État existant
Description de la construction et du terrain (surfaces existantes, hauteur, matériaux, couleurs actuelles), photos de l'existant référencées.

### 2. Projet
Nature des travaux, description des modifications, surfaces créées (emprise au sol et surface de plancher), hauteur.

### 3. Matériaux et couleurs (et, en secteur protégé, modalités d'exécution — DP11)

| Élément modifié | État existant | État projeté | Mise en œuvre (secteur protégé) |
|-----------------|---------------|--------------|---------------------------------|
| `[élément — à préciser]` | `[à préciser]` | `[à préciser]` | `[à préciser]` |

### 4. Insertion dans l'environnement
Justification des choix au regard du contexte et des règles du PLU applicables à la parcelle ; impact visuel depuis l'espace public.

## Cas courants en DP

**Ravalement** (seulement si soumis à DP, voir aiguillage) — DP4/DP5 pour les changements de teinte ou de matériau ; en secteur protégé, DP11 et avis de l'ABF.

**Changement de fenêtres / menuiseries** (modification de l'aspect extérieur) — DP4 état initial / état futur ; DP5 si nécessaire ; photos de l'existant.

**Clôture** (seulement si soumise à DP, voir aiguillage) — DP1, DP2 avec l'implantation, élévation (DP4/DP5) précisant hauteur et matériaux ; vérifier les règles de clôture du PLU.

**Extension de 5 à 20 m², ou jusqu'à 40 m² en zone U** — DP1, DP2, DP3 si le terrain est modifié, DP4, DP6 à DP8 si visible depuis l'espace public ; vérifier le seuil de 150 m² après travaux et les règles du PLU (emprise, hauteur, implantation).

**Piscine (bassin de 10 à 100 m², non couverte ou couverture < 1,80 m)** — DP1, DP2 (implantation), DP3 (coupe avec niveaux du terrain naturel et du bassin), local technique éventuel.
