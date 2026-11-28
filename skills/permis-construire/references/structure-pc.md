# Permis de Construire (PC / PCMI) — structure complète

> Sources : Code de l'urbanisme (Légifrance), notice officielle Cerfa n° 51434 (« Notice — permis de construire, d'aménager, de démolir, déclaration préalable ») et fiches service-public.gouv.fr (F1986, R11637, R20835), vérifiées en novembre 2026. Les numéros de version des Cerfa et la numérotation des pièces évoluent : **toujours contrôler la version en vigueur sur service-public.gouv.fr avant dépôt**. Les règles locales (PLU/PLUi, servitudes, SPR, PPR) se vérifient parcelle par parcelle sur le **Géoportail de l'urbanisme** (geoportail-urbanisme.gouv.fr) et auprès du service urbanisme de la commune — ne jamais les supposer.

## Cadre réglementaire

- **Code de l'urbanisme** : R421-1 et R421-14 (travaux soumis à PC), R431-4 à R431-34 (contenu du dossier), R423-23 et suivants (délais).
- **Cerfa** (versions relevées sur service-public.gouv.fr, nov. 2026) :
  - PCMI — maison individuelle et/ou ses annexes, avec ou sans démolition : **Cerfa 13406** (13406*17).
  - PC — autres constructions, avec ou sans démolition : **Cerfa 13409** (13409*17).
  - Permis d'aménager : formulaire distinct (Cerfa 16297) → `/permis-amenager`.
- **Recours obligatoire à l'architecte** (R431-2) : une personne physique (ou une exploitation agricole) qui construit pour elle-même n'en est dispensée que si ni la surface de plancher ni l'emprise au sol de la partie constitutive de surface de plancher ne dépassent **150 m²** (800 m² pour une construction agricole, 2 000 m² pour certaines serres de production). Une extension qui porte le total au-delà de 150 m² rend l'architecte obligatoire. Personne morale : architecte obligatoire (sauf exceptions agricoles).
- **Délai d'instruction de droit commun** (R423-23) : **2 mois** (PCMI), **3 mois** (PC), à compter du dossier complet.
- **Majorations** : notifiées par la mairie dans le mois qui suit le dépôt. En secteur protégé (site patrimonial remarquable, abords de monument historique — avis de l'ABF) : 3 mois (PCMI) et en principe 4 mois (PC) selon service-public.gouv.fr. ERP : délai porté à 5 mois (R423-28 — à vérifier). Monument historique, site classé, cœur de parc national, autorisation d'exploitation commerciale, etc. : délais spécifiques, à vérifier.
- **Dossier incomplet** : la mairie a 1 mois pour réclamer les pièces ; le demandeur a 3 mois pour les fournir, sinon rejet tacite.
- **Nombre d'exemplaires (dépôt papier)** : 4 dossiers complets + 5 exemplaires supplémentaires du plan de situation, du plan de masse et du plan en coupe ; 5 dossiers en secteur protégé (6 en parc national). Un seul dossier en dépôt dématérialisé.
- **Dématérialisation** : depuis le 1er janvier 2022, toutes les communes doivent pouvoir recevoir les demandes par voie électronique ; les communes de plus de 3 500 habitants disposent d'une téléprocédure dédiée (L423-3). Selon service-public.gouv.fr, une personne morale doit déposer en ligne si la commune compte plus de 3 500 habitants. Vérifier le guichet numérique de la commune.
- **Validité** : 3 ans à compter de la notification (ou de la date du permis tacite) ; prorogeable **2 fois 1 an** si les règles d'urbanisme et servitudes n'ont pas changé (demande au moins 2 mois avant l'échéance). Caducité si les travaux sont interrompus plus d'1 an.
- **Affichage et recours des tiers** : panneau de plus de 80 cm visible depuis la voie publique pendant toute la durée du chantier ; recours contentieux des tiers **2 mois** à compter du premier jour d'une période continue de 2 mois d'affichage sur le terrain (R600-2), recours notifié au bénéficiaire sous 15 jours francs (R600-1).
- **Achèvement** : DAACT (Cerfa 13408) à déposer en mairie à la fin des travaux, avec l'attestation RE2020 d'achèvement lorsque le projet y est soumis.

## Aiguillage — PC, DP, PA ou PD ? (identique dans les 4 skills urbanisme)

Vérifier d'abord que le PC est bien la bonne procédure. Seuils de droit commun (hors secteur protégé, où les règles sont plus strictes) :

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
| Piscine : bassin ≤ 10 m² / 10 à 100 m² non couverte ou couverture < 1,80 m / > 100 m² ou couverture > 1,80 m | Aucune / DP / PC |
| Lotissement avec voies, espaces ou équipements communs, ou situé en site classé, SPR ou abords MH | PA (R421-19 a) → `/permis-amenager` |
| Démolition dans une commune ayant institué le PD ou en secteur protégé (R421-27, R421-28) | PD → `/permis-demolir`, ou intégrée au PC (pièces PCMI19 / PC27) |

Définitions : **surface de plancher** (R111-22) = somme des surfaces closes et couvertes sous une hauteur de plafond > 1,80 m, mesurées au nu intérieur des façades, après déductions (embrasures, trémies, stationnement, combles non aménageables, locaux techniques, caves…). **Emprise au sol** (R420-1) = projection verticale du volume de la construction, tous débords et surplombs inclus (hors éléments de modénature et débords de toiture sans encorbellement ni poteaux). Le PLU peut définir sa propre emprise au sol pour ses règles internes.

## Pièces à fournir — PCMI (maison individuelle, Cerfa 13406)

Intitulés selon la notice Cerfa 51434. Les mêmes pièces existent pour le PC (codes PC1 à PC8).

### Pièces obligatoires dans tous les cas

| Code | Intitulé officiel | Points d'attention | Format |
|------|-------------------|--------------------|--------|
| PCMI1 | Un plan de situation du terrain (R431-7 a) | Échelle adaptée pour situer le terrain dans la commune (de l'ordre du 1/20 000 – 1/25 000 en zone rurale, plus grande en ville) ; orientation | Plan |
| PCMI2 | Un plan de masse des constructions à édifier ou à modifier (R431-9) | Coté dans les 3 dimensions ; bâtiments existants et projetés, arbres conservés/abattus/plantés, accès, raccordements aux réseaux ou assainissement individuel, points de vue des photos PCMI7/PCMI8 | Plan |
| PCMI3 | Un plan en coupe du terrain et de la construction (R431-10 b) | Profil du terrain naturel avant/après, implantation de la construction | Plan |
| PCMI4 | Une notice décrivant le terrain et présentant le projet (R431-8) | Voir structure ci-dessous | Texte (.docx) |
| PCMI5 | Un plan des façades et des toitures (R431-10 a) | Toutes les façades ; état initial et état futur si modification de l'existant | Plan |
| PCMI6 | Un document graphique permettant d'apprécier l'insertion du projet de construction dans son environnement (R431-10 c) | Photomontage, perspective ou axonométrie | Image |
| PCMI7 | Une photographie permettant de situer le terrain dans l'environnement proche (R431-10 d) | Original, pas une photocopie | Photo |
| PCMI8 | Une photographie permettant de situer le terrain dans le paysage lointain (R431-10 d) | Original, pas une photocopie | Photo |

### Pièces selon la situation (liste non exhaustive — contrôler le bordereau du Cerfa en vigueur)

| Code PCMI / PC | Quand ? | Intitulé |
|----------------|---------|----------|
| PCMI14-1 ou PCMI14-2 / PC16-1 ou PC16-1-1 | Projet soumis à la réglementation thermique ou environnementale (RE2020 pour la plupart des constructions neuves ; certaines extensions — vérifier l'applicabilité) | Formulaire attestant la prise en compte de la réglementation (RT : PCMI14-1 / PC16-1 ; exigences de performance énergétique et environnementale, RE2020 : PCMI14-2 / PC16-1-1), généré sur rt-re-batiment.developpement-durable.gouv.fr |
| PCMI14 / PC13 | Terrain dans une zone où un plan de prévention des risques impose une étude | Attestation de l'architecte ou de l'expert certifiant que l'étude a été réalisée et que le projet la prend en compte (R431-16 f) |
| PCMI13 / PC12 | Zone où les règles parasismiques ou paracycloniques imposent un contrôle technique | Attestation d'un contrôleur technique (R431-16 e) |
| PCMI21 / PC10-1 | Immeuble inscrit MH, site patrimonial remarquable, abords MH, opération de restauration immobilière, cœur de parc national | Notice complémentaire indiquant les matériaux utilisés et les modalités d'exécution des travaux (R431-14) |
| PCMI19 / PC27 | La demande de PC vaut aussi permis de démolir | Pièces du permis de démolir (R431-21) — voir `/permis-demolir` |
| PCMI20 / PC10 | Projet sur ou en surplomb du domaine public | Accord du gestionnaire du domaine (R431-13) |
| PC9 | Travaux intérieurs soumis à permis (secteurs particuliers) | Document graphique état initial / état futur (R431-11) |
| PC11 (code PCMI : voir bordereau) | Projet soumis à étude d'impact ou à examen au cas par cas | Étude d'impact ou décision de dispense (R431-16 a) |
| PC39 / PC40 | Établissement recevant du public | Dossiers spécifiques accessibilité et sécurité incendie |
| PCMI9 à PCMI12 / PC28 à PC31 | Terrain issu d'un lotissement, d'une ZAC ou d'un PUP | Certificat de surface constructible, achèvement des équipements, cahier des charges de cession, convention de participation |

**Ne sont pas des pièces du dossier PC** (ne pas les porter comme exigées dans la checklist, mais les signaler si utile) : l'étude géotechnique « loi ELAN » en zone d'exposition moyenne ou forte au retrait-gonflement des argiles (obligation liée à la vente du terrain et au contrat de construction, pas au dépôt) ; le titre de propriété (le demandeur atteste sa qualité dans le Cerfa, R423-1) ; le certificat d'urbanisme (démarche facultative distincte).

### Compléments recommandés en secteur protégé (non exigés par le code)

Utiles pour l'avis de l'ABF, à proposer comme « recommandé » et non « obligatoire » : fiches techniques ou échantillons des matériaux, références de teintes (RAL/NCS), détails des éléments sensibles (corniches, modénatures, garde-corps), vue depuis le monument en cas de covisibilité. Un échange préalable avec l'UDAP (unité départementale de l'architecture et du patrimoine) est conseillé.

## Structure de la notice descriptive (PCMI4 / PC4 — art. R431-8)

La notice comprend deux parties obligatoires : (1) l'état initial du terrain et de ses abords, (2) la présentation du projet répondant aux six questions de l'article R431-8. Tout ce que l'utilisateur n'a pas fourni reste en `[à préciser]` — ne jamais inventer de surfaces, hauteurs, matériaux ou règles de PLU.

### 1. État initial du terrain et de ses abords
Situation (commune, rue, références cadastrales `[à préciser]`), superficie et topographie, constructions existantes, végétation et éléments paysagers existants, accès et réseaux, contexte bâti et paysager environnant.

### 2. Présentation du projet (les six questions de R431-8)
- **a) Aménagement du terrain** : ce qui est modifié ou supprimé (végétation, murs, terrassements).
- **b) Implantation, organisation, composition et volume** des constructions nouvelles, notamment par rapport aux constructions ou paysages avoisinants (programme, destination, nombre de logements/locaux, surface de plancher créée, emprise au sol, hauteur — valeurs fournies par l'utilisateur ou `[à préciser]`).
- **c) Traitement des constructions, clôtures, végétation ou aménagements situés en limite de terrain.**
- **d) Matériaux et couleurs des constructions** (tableau ci-dessous). En secteur protégé, préciser aussi la mise en œuvre (ou produire la notice complémentaire PCMI21 / PC10-1).
- **e) Traitement des espaces libres, notamment les plantations** (y compris perméabilité des sols et gestion des eaux pluviales si le PLU l'exige).
- **f) Organisation et aménagement des accès** au terrain, aux constructions et aux aires de stationnement.

| Élément | Matériau | Couleur / finition |
|---------|----------|--------------------|
| Façades | `[à préciser]` | `[à préciser]` |
| Toiture / couverture | `[à préciser]` | `[à préciser]` |
| Menuiseries extérieures | `[à préciser]` | `[à préciser]` |
| Occultations | `[à préciser]` | `[à préciser]` |
| Clôtures et portail | `[à préciser]` | `[à préciser]` |
| Autres (soubassement, garde-corps…) | `[à préciser]` | `[à préciser]` |

### 3. Tableau de conformité au règlement local (facultatif, recommandé)

À remplir uniquement avec les articles du PLU/PLUi effectivement applicables à la parcelle (zone et règles lues sur le Géoportail de l'urbanisme). Ne jamais pré-remplir des valeurs « types ».

| Règle (article du PLU) | Prescription | Projet | Conforme ? |
|------------------------|--------------|--------|------------|
| Hauteur maximale | `[à préciser]` | `[à préciser]` | |
| Implantation / voies et emprises publiques | `[à préciser]` | `[à préciser]` | |
| Implantation / limites séparatives | `[à préciser]` | `[à préciser]` | |
| Emprise au sol maximale | `[à préciser]` | `[à préciser]` | |
| Espaces verts / pleine terre | `[à préciser]` | `[à préciser]` | |
| Stationnement | `[à préciser]` | `[à préciser]` | |

## Bordereau de dépôt

Document d'accompagnement interne à l'agence (le Cerfa contient son propre bordereau des pièces jointes, qui fait foi). Une ligne par pièce effectivement jointe.

| N° | Code | Intitulé | Nb d'exemplaires | Échelle / format | Observations |
|----|------|----------|------------------|------------------|--------------|
| 1 | PCMI1 | Plan de situation du terrain | `[4 + 5 suppl. en papier — à adapter]` | `[à préciser]` | |
| 2 | PCMI2 | Plan de masse | `[4 + 5 suppl. en papier — à adapter]` | `[à préciser]` | |
| … | … | … | … | … | … |

En-tête :

```
BORDEREAU DE DÉPÔT — PERMIS DE CONSTRUIRE [PCMI / PC]
Cerfa : [13406 / 13409] — version [à préciser]
Projet : [nom]
Adresse du terrain : [adresse] — Parcelle(s) : [références cadastrales]
Demandeur : [nom]
Architecte : [nom — n° d'inscription à l'Ordre] (si applicable)
Mode de dépôt : [guichet numérique / papier — mairie de [commune]]
Date de dépôt : [date]
```

Prévoir un espace pour le récépissé / tampon de la mairie.

---

## Exemple de prompt

**Utilisateur** : « Je dois déposer un PC pour une maison individuelle neuve à [commune]. Peux-tu me faire la checklist des pièces et la notice descriptive ? »

**Claude** : vérifie l'aiguillage (PC et non DP), demande les données manquantes (surfaces, secteur protégé, PPR, zone PLU), puis génère une checklist xlsx personnalisée et une notice PCMI4 en docx structurée selon R431-8, avec `[à préciser]` partout où l'information n'a pas été fournie.
