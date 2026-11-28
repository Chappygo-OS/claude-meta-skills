# Permis de Démolir (PD) — structure complète

> Sources : Code de l'urbanisme (Légifrance), notice officielle Cerfa n° 51434 et fiche service-public.gouv.fr R1980 (Cerfa 13405), vérifiées en novembre 2026. Les numéros de version des Cerfa et la numérotation des pièces évoluent : **toujours contrôler la version en vigueur sur service-public.gouv.fr avant dépôt**. Savoir si la commune a institué le permis de démolir et si le bâtiment est en secteur protégé se vérifie pour la parcelle sur le **Géoportail de l'urbanisme** (geoportail-urbanisme.gouv.fr) et auprès de la mairie — ne jamais le supposer.

## Cadre réglementaire

- **Code de l'urbanisme** : R421-26 à R421-29 (champ d'application), R451-1 à R451-6-1 (contenu du dossier), R452-1 (début des travaux).
- **Cerfa** : **13405** « Demande de permis de démolir » (13405*15 sur service-public.gouv.fr, nov. 2026).
- **Délai d'instruction** (R423-23) : **2 mois** à compter du dossier complet. Majorations possibles (monument historique, secteur protégé…), notifiées par la mairie dans le mois qui suit le dépôt — durée à vérifier au cas par cas.
- **Nombre d'exemplaires (dépôt papier)** : 4 (exemplaires supplémentaires possibles en secteur protégé) ; un seul en dépôt dématérialisé.
- **Validité** : 3 ans, prorogeable 2 fois 1 an.
- **Début des travaux** : la démolition ne peut commencer qu'à l'expiration d'un délai de 15 jours à compter de la date à laquelle le permis est acquis (R452-1).
- **Affichage et recours des tiers** : panneau sur le terrain ; recours des tiers 2 mois à compter du premier jour d'une période continue de 2 mois d'affichage (R600-2).

## Quand le permis de démolir est-il obligatoire ?

Il n'est **pas** exigé partout. Il est obligatoire pour les travaux démolissant ou rendant inutilisable tout ou partie d'une construction :
- dans une commune (ou partie de commune) où le conseil municipal l'a **institué** par délibération (R421-27) ;
- dans le périmètre d'un **site patrimonial remarquable** (R421-28 a) ;
- sur une construction **inscrite au titre des monuments historiques**, ou située dans les **abords des monuments historiques** (R421-28 b) ;
- dans un **périmètre de restauration immobilière** (R421-28 c) ;
- dans un **site inscrit ou classé** (ou en instance de classement) (R421-28 d) ;
- sur une construction **identifiée comme à protéger par le PLU**, située dans un périmètre délimité par le PLU, ou, sans PLU, identifiée par délibération comme élément de patrimoine à protéger (R421-28 e).

**Dispenses** (R421-29) : notamment démolitions de bâtiments menaçant ruine ou insalubres ordonnées en application du code de la construction ou de la santé publique, démolitions en exécution d'une décision de justice définitive, bâtiments frappés de servitude de reculement, lignes électriques et canalisations.

Hors de ces cas, aucune autorisation de démolir n'est requise (mais les autres obligations — diagnostics, déchets, voisinage — demeurent).

**Démolition + reconstruction** : la demande de permis de construire ou d'aménager peut porter sur la démolition (pièces PCMI19 / PC27 du permis, R431-21) → `/permis-construire`. Une démolition partielle liée à des travaux soumis à DP peut aussi figurer dans la DP (vérifier le formulaire 16702).

## Aiguillage — PD, PC, DP ou PA ? (identique dans les 4 skills urbanisme)

| Situation | Formalité |
|-----------|-----------|
| Construction nouvelle, emprise au sol **et** surface de plancher ≤ 5 m², hauteur ≤ 12 m | Aucune (R421-2) — DP en SPR / abords MH / site classé (R421-11) |
| Construction nouvelle, emprise au sol **ou** surface de plancher > 5 m² et les deux ≤ 20 m² | DP (R421-9) — PC si hauteur > 12 m |
| Construction nouvelle > 20 m² (emprise au sol ou surface de plancher) | PC (R421-1) |
| Extension d'un existant créant > 5 m² et ≤ 20 m² | DP (R421-17 f) |
| Extension en **zone urbaine (U)** d'un PLU créant > 20 m² et ≤ 40 m² | DP, **sauf** si le total après travaux dépasse 150 m² → PC + architecte |
| Extension > 20 m² hors zone U, ou > 40 m² en zone U | PC (R421-14 a) |
| Changement de destination avec modification des structures porteuses ou de la façade | PC (R421-14 c) ; sans → DP (R421-17 b) |
| Lotissement avec voies, espaces ou équipements communs, ou en site classé, SPR ou abords MH | PA (R421-19 a) |
| Démolition dans les cas R421-27 / R421-28 ci-dessus | PD (Cerfa 13405), ou intégrée au PC / PA |
| Démolition hors de ces cas, ou cas R421-29 | Aucune autorisation d'urbanisme |

## Pièces à fournir (intitulés de la notice Cerfa 51434)

### Pièces obligatoires dans tous les cas (R451-2)

| Code | Intitulé officiel |
|------|-------------------|
| PD1 | Un plan de situation du terrain |
| PD2 | Un plan de masse des constructions à démolir ou, s'il y a lieu, à conserver |
| PD3 | Une photographie du ou des bâtiments à démolir (original, pas une photocopie) |

### Pièces selon la situation

| Code | Quand ? | Intitulé |
|------|---------|----------|
| PD4 + PD5 | Démolition **totale** d'un bâtiment inscrit au titre des monuments historiques | Notice expliquant les raisons pour lesquelles la conservation du bâtiment ne peut plus être assurée (R451-3 a) ; photographies des façades, toitures et dispositions intérieures (R451-3 b) |
| PD6 + PD7 + PD8 | Démolition **partielle** d'un bâtiment inscrit MH | Même notice et photographies ; descriptif des moyens mis en œuvre pour éviter toute atteinte aux parties conservées (R451-3 c) |
| PD9 | Démolition en **SPR** ou en **abords de monument historique** | Descriptif des moyens mis en œuvre pour éviter toute atteinte au patrimoine protégé (R451-4) |
| PD10, PD11 | Cœur de parc national ; site Natura 2000 | Dossiers environnementaux (voir bordereau) |
| PD13 | Projet soumis à étude d'impact ou à examen au cas par cas | Étude d'impact ou décision de dispense |

Le titre de propriété n'est pas demandé : le demandeur atteste sa qualité dans le Cerfa (R423-1).

### Obligations hors dossier (à rappeler, pas à joindre)

Ces diagnostics ne sont **pas** des pièces du permis de démolir, mais conditionnent le chantier :
- **Repérage amiante avant démolition** : bâtiments dont le permis de construire a été délivré avant le 1er juillet 1997 (code de la santé publique et code du travail).
- **Diagnostic PEMD** (produits, équipements, matériaux et déchets, ex-« diagnostic déchets ») : démolition ou réhabilitation significative de bâtiments de plus de 1 000 m² de surface de plancher, ou ayant accueilli des substances dangereuses (code de la construction et de l'habitation — seuils à vérifier).
- **Plomb** : repérage avant travaux recommandé, et requis au titre de la prévention des risques pour les travailleurs, notamment pour les bâtiments antérieurs à 1949 — à vérifier selon l'opération.
- Autres selon contexte : termites (zones délimitées par arrêté), état des mitoyennetés, référé préventif, déclaration de projet de travaux (DT) auprès des exploitants de réseaux.

## Structure de la notice de démolition

Le code n'impose pas de notice générale pour un PD ordinaire. Le document produit par ce skill sert :
- de **notice PD4 / PD6** si le bâtiment est inscrit MH (raisons pour lesquelles sa conservation ne peut plus être assurée) ;
- de **descriptif PD8 / PD9** en démolition partielle d'un MH ou en SPR / abords MH (moyens pour éviter toute atteinte au patrimoine) ;
- de **note de présentation facultative** dans les autres cas, utile pour l'instructeur.

Tout ce que l'utilisateur n'a pas fourni reste en `[à préciser]`.

### 1. Description du bâtiment à démolir
Adresse et références cadastrales `[à préciser]`, date de construction (approximative si inconnue), nature (habitation, annexe, commerce, mur…), emprise au sol, surface de plancher et hauteur, matériaux, état général, intérêt patrimonial éventuel, protection applicable (R421-27 / R421-28).

### 2. Motifs de la démolition
Justification (reconstruction, vétusté, projet d'aménagement…). Si reconstruction : description sommaire du projet futur et procédure associée (PC/PA). Pour un MH inscrit : raisons pour lesquelles la conservation ne peut plus être assurée (PD4/PD6).

### 3. Conditions de réalisation
Démolition totale ou partielle, méthode envisagée, parties conservées et moyens de les protéger (PD8), protection du patrimoine protégé voisin (PD9), gestion et valorisation des déchets, précautions vis-à-vis du voisinage (mitoyenneté, réseaux, voirie), calendrier prévisionnel, entreprise si connue.

### 4. Diagnostics et repérages
Liste des repérages réalisés ou à réaliser (amiante avant démolition, PEMD, plomb…), principaux résultats si disponibles, mesures prévues. Ne jamais indiquer un diagnostic comme réalisé sans confirmation de l'utilisateur.
