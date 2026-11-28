# Permis d'Aménager (PA) — structure complète

> Sources : Code de l'urbanisme (Légifrance), notice officielle Cerfa n° 51434 et fiche service-public.gouv.fr R21378 (Cerfa 16297), vérifiées en novembre 2026. Les numéros de version des Cerfa et la numérotation des pièces évoluent : **toujours contrôler la version en vigueur sur service-public.gouv.fr avant dépôt**. Les règles locales (PLU/PLUi, OAP, servitudes, secteurs protégés, risques) se vérifient parcelle par parcelle sur le **Géoportail de l'urbanisme** (geoportail-urbanisme.gouv.fr) et auprès de la mairie — ne jamais les supposer.

## Cadre réglementaire

- **Code de l'urbanisme** : R421-19 à R421-22 (champ d'application), R441-1 à R441-8-3 et R442-3 à R442-8 (contenu du dossier, lotissements), R423-23 et suivants (délais).
- **Cerfa** : **16297** « Demande de permis d'aménager » (16297*05 sur service-public.gouv.fr, nov. 2026). Ce n'est plus le formulaire du permis de construire (13409). Si l'opération comprend aussi des constructions ou des démolitions, vérifier sur service-public.gouv.fr quel formulaire et quelles pièces s'appliquent.
- **Concepteur obligatoire (lotissement)** : le projet architectural, paysager et environnemental (PAPE) d'un lotissement soumis à PA est établi avec les compétences nécessaires ; **au-delà de 2 500 m² de terrain à aménager**, recours obligatoire à un architecte ou à un paysagiste concepteur (R441-4-2).
- **Délai d'instruction** (R423-23) : **3 mois** à compter du dossier complet. Majorations notifiées dans le mois qui suit le dépôt (secteur protégé — avis de l'ABF, étude d'impact, site classé…) — durée à vérifier au cas par cas.
- **Nombre d'exemplaires (dépôt papier)** : 4 (exemplaires supplémentaires en secteur protégé) ; un seul en dépôt dématérialisé.
- **Validité** : 3 ans, prorogeable 2 fois 1 an.
- **Affichage et recours des tiers** : 2 mois à compter du premier jour d'une période continue de 2 mois d'affichage sur le terrain (R600-2).
- **Lotissement — vente des lots** : en principe après achèvement des travaux d'aménagement, sauf garantie d'achèvement (pièce PA11, R442-13 et R442-14 — à vérifier) ; DAACT (Cerfa 13408) à la fin des travaux.

## Quand le permis d'aménager est-il nécessaire ? (R421-19 à R421-22)

- **Lotissements** qui prévoient la création ou l'aménagement de **voies, d'espaces ou d'équipements communs** à plusieurs lots et propres au lotissement, **ou** qui sont situés dans un **site classé** (ou en instance), un **SPR** ou les **abords d'un monument historique** (R421-19 a). Les autres lotissements et divisions relèvent de la **DP** (R421-23 a, Cerfa 16703) → `/declaration-prealable`.
- Remembrements par une AFU libre prévoyant des voies ou espaces communs (R421-19 b).
- Création ou agrandissement d'un **terrain de camping** permettant l'accueil de **plus de 20 personnes ou de plus de 6 tentes, caravanes, résidences mobiles ou HLL** (R421-19 c) ; parcs résidentiels de loisirs et villages de vacances classés en hébergement léger (R421-19 d) ; réaménagement augmentant de plus de 10 % le nombre d'emplacements (R421-19 e).
- Terrain pour au moins deux **résidences démontables** créant plus de 40 m² de surface de plancher au total (R421-19 m).
- Terrains pour la pratique des **sports ou loisirs motorisés** (R421-19 g) ; parcs d'attractions ou aires de jeux et de sports de plus de 2 ha (R421-19 h) ; golfs de plus de 25 ha (R421-19 i).
- **Aires de stationnement ouvertes au public**, dépôts de véhicules, garages collectifs de caravanes pouvant contenir **au moins 50 unités** (R421-19 j) ; de 10 à 49 unités → DP.
- **Affouillements ou exhaussements** de plus de 2 m de hauteur/profondeur **sur au moins 2 hectares** (R421-19 k) ; sur 100 m² à moins de 2 ha → DP (R421-23 f). En SPR, abords MH, site classé ou réserve naturelle, le PA est requis dès 100 m² (R421-20).
- En secteur protégé, d'autres aménagements sont soumis à PA quelle que soit leur importance (R421-20 à R421-22 — à vérifier).

Situations fréquentes pour un architecte : petit lotissement avec voie de desserte commune, division en vue de construire en secteur protégé, aire de stationnement d'un projet ouvert au public.

## Aiguillage — PA, DP, PC ou PD ? (identique dans les 4 skills urbanisme)

| Situation | Formalité |
|-----------|-----------|
| Construction nouvelle, emprise au sol **et** surface de plancher ≤ 5 m², hauteur ≤ 12 m | Aucune (R421-2) — DP en SPR / abords MH / site classé |
| Construction nouvelle, emprise au sol **ou** surface de plancher > 5 m² et les deux ≤ 20 m² | DP (R421-9) — PC si hauteur > 12 m |
| Construction nouvelle > 20 m² | PC (R421-1) → `/permis-construire` |
| Extension : ≤ 20 m² → DP ; ≤ 40 m² en zone U d'un PLU → DP sauf total > 150 m² ; au-delà → PC | DP / PC |
| Lotissement ou division sans voies, espaces ou équipements communs, hors secteur protégé | DP (R421-23 a) → `/declaration-prealable` |
| Lotissement avec voies, espaces ou équipements communs, ou en site classé, SPR ou abords MH | PA (R421-19 a) |
| Stationnement ouvert au public : < 10 / 10 à 49 / ≥ 50 unités | Aucune / DP / PA |
| Affouillement ou exhaussement > 2 m : < 100 m² / 100 m² à < 2 ha / ≥ 2 ha | Aucune / DP / PA (PA dès 100 m² en secteur protégé) |
| Démolition dans une commune ayant institué le PD ou en secteur protégé | PD → `/permis-demolir`, ou intégrée au PA |

## Pièces à fournir — lotissement (intitulés de la notice Cerfa 51434)

### Pièces obligatoires pour tous les PA

| Code | Intitulé officiel |
|------|-------------------|
| PA1 | Un plan de situation du terrain (R441-2 a) |
| PA2 | Une notice décrivant le terrain et le projet d'aménagement prévu (R441-3) |
| PA3 | Un plan de l'état actuel du terrain à aménager et de ses abords (R441-4 1°) |
| PA4 | Un plan de composition d'ensemble du projet coté dans les trois dimensions (R441-4 2°) |

### Pièces complémentaires pour un lotissement (R442-3 à R442-8)

| Code | Intitulé officiel | Remarque |
|------|-------------------|----------|
| PA5 | Deux vues et coupes faisant apparaître la situation du projet dans le profil du terrain naturel | |
| PA6 | Une photographie permettant de situer le terrain dans l'environnement proche | |
| PA7 | Une photographie permettant de situer le terrain dans le paysage lointain | |
| PA8 | Le programme et les plans des travaux d'aménagement | Voirie, réseaux, collecte des déchets, raccordement des futurs lots |
| PA9 | Un document graphique faisant apparaître une ou plusieurs hypothèses d'implantation des bâtiments | |
| PA10 | Un projet de règlement, s'il est envisagé d'apporter des compléments aux règles d'urbanisme en vigueur | Facultatif ; le règlement ne peut pas contredire le PLU |
| PA11 | L'attestation de la garantie d'achèvement des travaux (R442-14) | Si le lotisseur demande à vendre les lots avant achèvement |
| PA12 | L'engagement du lotisseur de constituer une association syndicale des acquéreurs de lots (R442-7) | Sauf si les voies et espaces communs sont destinés à être transférés à la commune par convention (R442-8 — à vérifier) |
| PA12-1 | Attestation de réalisation d'une étude de sols et de sa prise en compte (R442-8-1) | Si le terrain est en secteur d'information sur les sols (SIS) |
| PA12-2 | Attestation de l'accord du lotisseur | Subdivision d'un lot d'un lotissement existant |

### Pièces selon la situation

| Code | Quand ? | Intitulé |
|------|---------|----------|
| PA13 | Terrain de camping ou hébergement touristique | Engagement d'exploiter le terrain selon le mode de gestion indiqué |
| PA14 | Projet soumis à étude d'impact (systématique ou après examen au cas par cas) | Étude d'impact ou décision de dispense. Seuils : annexe à l'article R122-2 du code de l'environnement (opérations d'aménagement, rubrique 39) — à vérifier selon la surface du terrain d'assiette et la surface de plancher |
| PA15-1 | Projet susceptible d'affecter un site Natura 2000 | Dossier d'évaluation des incidences |
| PA16 | Défrichement nécessaire | Copie de la lettre du préfet relative à l'autorisation de défrichement |
| Voir bordereau | Cœur de parc national, ERP, autres cas | Pièces spécifiques du Cerfa |

En secteur protégé (SPR, abords MH), la notice PA2 doit en outre préciser les matériaux utilisés et les modalités d'exécution des travaux (R441-8).

**Ne sont pas des pièces exigées du dossier** (à signaler éventuellement, pas à porter comme obligatoires) : le cahier des charges du lotissement (document contractuel de droit privé), une « attestation de desserte » des réseaux, l'étude hydraulique ou la note « loi sur l'eau » (procédure distincte au titre du code de l'environnement si les seuils sont atteints).

## Structure de la notice de présentation (PA2 — art. R441-3)

Deux parties : (1) l'état initial du terrain et de ses abords, (2) la présentation du projet répondant aux questions de la notice officielle Cerfa 51434 (a à f ci-dessous). Tout ce que l'utilisateur n'a pas fourni reste en `[à préciser]` — ne jamais inventer de surfaces, de nombre de lots ou de règles de PLU.

### 1. État initial du terrain et de ses abords
Situation et références cadastrales `[à préciser]`, superficie totale, topographie, constructions, végétation et éléments paysagers existants, voies et réseaux existants, contexte urbain et paysager, servitudes et contraintes connues (PPR, SIS, secteur protégé, OAP).

### 2. Présentation du projet
- **a) Aménagement prévu pour le terrain** : ce qui sera modifié ou supprimé (végétation, murs…).
- **b) Organisation et composition des aménagements nouveaux**, notamment par rapport aux constructions ou paysages avoisinants (nombre maximal de lots, surface de plancher maximale, destinations).
- **c) Traitement des voies et espaces publics ou collectifs** (traitement végétal et minéral).
- **d) Organisation et aménagement des accès au terrain et des aires de stationnement.**
- **e) Traitement des constructions, clôtures, végétation ou aménagements situés en limite de terrain.**
- **f) Équipements à usage collectif** (locaux à déchets, stationnement vélos, aires de jeux…).
- **Complément recommandé — gestion des eaux pluviales et raccordement aux réseaux** (eau, assainissement EU/EP, électricité, télécommunications), gestion future des espaces communs (association syndicale ou transfert à la commune), phasage éventuel des travaux.

Compléments : camping / hébergement touristique (impact visuel, trame paysagère, circulations — R441-6) ; constructions édifiées par l'aménageur (implantation, volumes, matériaux) ; secteur protégé (matériaux et modalités d'exécution — R441-8).

### 3. Insertion environnementale et compatibilité avec le PLU
Impact paysager et mesures d'insertion, préservation des éléments naturels remarquables, compatibilité avec les règles du PLU applicables à la parcelle et avec les OAP éventuelles (à vérifier sur le Géoportail de l'urbanisme).

### 4. Tableau récapitulatif des lots

| N° lot | Surface du lot | Destination | Surface de plancher maximale attribuée | Observations |
|--------|----------------|-------------|----------------------------------------|--------------|
| 1 | `[à préciser]` | `[à préciser]` | `[à préciser]` | |
| 2 | `[à préciser]` | `[à préciser]` | `[à préciser]` | |
| Voirie | `[à préciser]` | Espace commun | — | `[Gestion : association syndicale / transfert à la commune par convention — à préciser]` |
| Espaces verts | `[à préciser]` | Espace commun | — | |
| **Total** | `[à préciser]` | | `[surface de plancher maximale totale du lotissement]` | |

La surface de plancher maximale autorisée dans le lotissement est déclarée dans le Cerfa ; sa répartition entre lots peut être fixée dans le PA ou par le lotisseur au moment de la vente (certificat remis à l'acquéreur, R442-11 — à vérifier).
