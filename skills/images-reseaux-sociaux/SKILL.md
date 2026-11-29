---
name: images-reseaux-sociaux
description: "Préparer les images d'une agence d'architecture pour LinkedIn, Instagram ou Facebook avec ChatGPT Images 2.6 ou Google Nano Banana : formats par plateforme, série visuelle cohérente, statut honnête de chaque projet (réalisé, en chantier, projet, concours), mention IA (AI Act art. 50, étiquettes des plateformes), droits des photos d'ouvrages livrés. Utiliser avant une publication, une série de posts ou un portfolio en ligne. Produit le tableau des visuels, les prompts (deux variantes), les légendes de statut et les mentions. Ne présente jamais un projet non réalisé comme réalisé, ne publie rien, ne rédige pas le calendrier éditorial complet."
---

# Images pour les réseaux sociaux

Sur un fil d'actualité, un rendu photoréaliste ressemble à une photo. Un architecte qui publie l'image générée d'un projet non construit sans le dire laisse croire à une réalisation : c'est trompeur pour le public, contraire à la déontologie et, depuis le 2 août 2026, potentiellement concerné par l'obligation de transparence de l'AI Act. Ce skill prépare des images au bon format, cohérentes entre elles, avec un statut clair pour chaque projet, les droits vérifiés et les mentions adaptées.

## Usage

```
/images-reseaux-sociaux [plateforme(s)] [images ou projets à publier] [statut de chaque projet] [objectif]
```

Exemples :
```
/images-reseaux-sociaux Série de 4 posts LinkedIn sur notre extension livrée et sur l'esquisse d'un nouveau projet
/images-reseaux-sociaux Carrousel Instagram : avant/après d'une rénovation, photos du photographe + 2 rendus IA
/images-reseaux-sociaux Je suis dans Claude, prépare les formats et les prompts Gemini pour un mois de visuels
```

## Ce que produit ce skill

- Un **tableau des visuels** : projet, statut, source de l'image, droits, plateforme, format, mention.
- Une **charte de série** (traitement, cadrage, couleurs, gabarit de légende) pour des publications cohérentes.
- Des **prompts prêts à coller** (Nano Banana et ChatGPT) pour adapter les formats ou produire des visuels d'intention.
- Les **légendes de statut** et **mentions IA** à placer sur l'image et dans le texte du post.
- Longueur : 1 à 3 pages. Gabarit : `references/modele-livrable.md`.

## Détecter l'outil disponible

| Environnement | Comportement |
|---|---|
| Gemini avec Nano Banana | Adapter formats (4:5, 9:16, 1:1, 16:9), séries cohérentes |
| ChatGPT avec l'outil image | Adapter formats ; GIF court (Images 2.6) ; textes courts sur visuel, vérifiés |
| Claude ou outil sans génération | Le dire ; livrer tableau, charte, prompts, légendes et mentions |

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Plateformes visées | Indispensable | Demander |
| Pour chaque projet : statut réel (livré, en chantier, permis obtenu, esquisse, concours lauréat ou non) | Indispensable | Demander ; sans statut, pas de publication préparée |
| Source de chaque image (photo de l'agence, photographe, rendu, image IA) | Indispensable | Demander ; « à relever » |
| Droits : contrat ou accord du photographe, accord du client (intérieurs, maison), co-auteurs | Indispensable pour les photos | Lister comme « à obtenir » ; bloquer la publication |
| Personnes identifiables sur les photos | À vérifier | Accord ou floutage |
| Charte graphique de l'agence | Utile | Proposer une charte de série sobre |
| Objectif (recrutement, notoriété, prospects) | Utile | Hypothèse ; calendrier : skill marketing `planifier-contenus-sociaux` |

Poser au maximum 3 à 5 questions bloquantes, en une fois.

## Cadre

Détail et sources : `references/cadre.md`.
1. **Statut honnête** : Code de déontologie (art. 10 bis publicité dans le respect de la loi ; art. 35 aucune appréciation erronée sur les moyens et la qualification) ; rapport CNOA sur l'IA (mai 2026) : ne pas présenter un projet artificiel comme réalisé ; Code de la consommation (L121-2) sur les présentations trompeuses.
2. **Transparence IA** : AI Act art. 50(4), applicable depuis le 02/08/2026 ; lignes directrices de la Commission du 20/07/2026 (bâtiments = « objets », ce qui « peut plausiblement exister »). Les étiquettes automatiques des plateformes (Meta « AI info », icône C2PA de LinkedIn) **ne remplacent pas** la mention de l'agence.
3. **Droits** : photo d'un photographe = son œuvre ; exception de panorama exclue pour un usage commercial (CPI L122-5 11°) ; image d'un bien et des personnes.
4. **Formats** : tableau dans `references/formats.md` (à revérifier dans l'aide officielle avant publication).

Prompts complets : `references/prompts.md`.

## Instructions pour Claude

### Étape 1 — Inventorier les projets et leur statut
- **Actions** : pour chaque projet, noter le statut réel et la date. Attribuer une légende de statut (`references/cadre.md`, §2).
- **Règle** : un projet non livré n'est jamais légendé « réalisation », « livré », « nos réalisations » ; un concours non lauréat n'est jamais présenté comme un projet en cours.
- **Terminé quand** : chaque projet a un statut et une légende.

### Étape 2 — Vérifier la source et les droits de chaque image
- **Actions** : remplir la colonne droits : photographe (contrat ou accord écrit, crédit exigé), client (intérieur, maison identifiable), personnes visibles, co-architectes ou sous-traitants à citer (art. 37 du Code de déontologie), ancien employeur (art. 45).
- **Règles** : droit manquant → visuel « bloqué » jusqu'à obtention. Ne jamais transformer avec l'IA la photo d'un photographe sans son accord (adaptation de son œuvre). Ne pas utiliser l'exception de panorama pour une publication de l'agence.
- **Terminé quand** : chaque visuel est « libre », « à obtenir » ou « bloqué ».

### Étape 3 — Définir la charte de série
- **Actions** : fixer cadrage dominant, traitement (lumière, saturation), gabarit de légende, position des mentions, emplacement d'un éventuel bandeau de statut.
- **Règles** : même traitement sur toute la série ; images IA et photos réelles distinguées visuellement (bandeau ou légende).
- **Terminé quand** : la charte tient en 5 à 8 lignes.

### Étape 4 — Produire les formats
- **Actions** : choisir le format par plateforme (`references/formats.md`). Pour une photo réelle : recadrer dans un logiciel classique de préférence ; l'IA seulement pour étendre un fond (retouche à signaler si elle change ce que montre la photo). Pour un rendu : régénérer ou étendre au bon ratio en conservant strictement le projet. Prompts : `references/prompts.md`.
- **Règles** :
  - Extension IA d'une **photo d'un bâtiment livré** qui ajoute ou modifie du bâti, de la végétation, un ciel spectaculaire → ce n'est plus une photo : mention IA, ou renoncer.
  - Ne jamais « embellir » une réalisation au-delà de la réalité (lignes directrices §116).
  - Texte sur l'image : court, vérifié mot à mot.
- **Terminé quand** : chaque visuel existe au bon format et passe l'étape 5.

### Étape 5 — Contrôler
- **Actions** : projet conforme (niveaux, baies, toiture, matériaux) ; aucun texte, logo ou filigrane parasite ; zone de sécurité (éléments importants hors des bords recadrés par l'aperçu) ; légende de statut et mentions présentes. Contrôle détaillé : skill `controler-image-ia` (`../controler-image-ia/references/controle.md`).
- **Règles** : un écart → corriger ce seul point ; trois échecs → recadrage manuel ou autre image.
- **Terminé quand** : journal rempli sans écart bloquant.

### Étape 6 — Mentions et remise
- **Actions** : sur l'image ou dans la première ligne du texte : statut + mention IA si l'image est générée ou modifiée de façon réaliste ; crédit photo ; co-auteurs. Archiver prompts et versions. Remettre à l'utilisateur, qui publie lui-même.
- **Terminé quand** : le livrable suit `references/modele-livrable.md` et passe `references/checklist.md`.

## Questions bloquantes types

À poser en un seul message, seulement si le brief n'y répond pas :
1. Pour chaque projet : est-il livré, en chantier, autorisé, à l'étude ou issu d'un concours (lauréat ou non) ?
2. Qui a pris les photos, et le contrat couvre-t-il les réseaux sociaux et les retouches ?
3. Les clients ont-ils accepté la publication de leur maison ou de leur intérieur ?
4. Quelles plateformes, et y a-t-il une charte graphique à respecter ?

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Rendu réaliste d'un projet non construit | Légende « Projet — image d'intention » + « Image générée par IA » visibles dès le premier regard |
| Photo réelle d'un ouvrage livré, recadrage simple | Crédit photo ; pas de mention IA |
| Photo réelle retouchée par IA (ciel, passants retirés) | Retouche mineure : mention recommandée par prudence ; ajout ou modification de bâti/végétation : mention IA obligatoire selon notre lecture de l'art. 50, ou renoncer |
| Concours non lauréat | « Concours [année] — projet non retenu » |
| Projet d'un ancien employeur | Seulement avec l'attestation de contribution (art. 45) |
| Photo du photographe sans contrat | Bloquée |
| Intérieur ou maison d'un client identifiable | Accord écrit du client |
| Étiquette « AI info » ou icône C2PA affichée par la plateforme | Garder la mention de l'agence (les métadonnées disparaissent aux captures et conversions) |

## Quand ne pas utiliser l'IA

- Pour fabriquer une image « de réalisation » : seules de vraies photos montrent un ouvrage livré.
- Pour modifier une photo de photographe sans son accord.
- Pour représenter l'équipe ou des clients réels : vraies photos avec accord.

## Conformité

- **Déontologie** : art. 10 bis, 12 (intégrité, transparence), 35, 37 (citer le sous-traitant dans les publications), 45 ; loi 77-2 art. 15 (signature de tous les architectes ayant contribué). Rapport CNOA IA (mai 2026, lu via la presse) : ne pas présenter un projet artificiel comme réalisé, informer le client, archiver les prompts.
- **AI Act art. 50(4)-(5)** : mention claire au plus tard à la première exposition ; amende jusqu'à 15 M€ ou 3 % du CA mondial, le montant le plus faible pour une PME (lignes directrices §152). Pas d'obligation rétroactive pour les images produites avant le 02/08/2026 (§154). Application exacte à un rendu non construit : **interprétation à confirmer**.
- **Consommation** : L121-1 et L121-2 (présentations trompeuses sur les caractéristiques essentielles) ; « non contractuelle » ne corrige pas une image trompeuse.
- **Influence commerciale** : « Images virtuelles » si visages ou silhouettes générés dans un contenu d'influence rémunéré (loi 2023-451, art. 5 ; rédaction actuelle **à vérifier**).
- **Données** : CNIL, Q/R IA générative (18/07/2024) ; pas de photos de clients dans un outil grand public sans vérifier ses conditions.

## Livrable

`references/modele-livrable.md`. Exemple fictif : `references/exemple.md`.

## Vérification avant livraison

`references/checklist.md` puis `controler-image-ia`. Contrôles bloquants :
1. Aucun projet non réalisé présenté comme réalisé ; chaque visuel a sa légende de statut.
2. Mention IA visible pour chaque image réaliste générée ou modifiée.
3. Droits de chaque photo vérifiés (photographe, client, personnes) et crédits présents.
4. Format conforme à la plateforme ; projet non déformé par l'adaptation.
5. Rien n'est publié par Claude.

## Intégrité des données

- Séparer **observé**, **déclaré**, **hypothèse**, **recommandation**.
- Aucun chiffre (surface, coût, délai, performance) dans une légende sans source de l'agence : « à relever ».
- Formats et règles des plateformes : vérifier dans l'aide officielle (URL + date) avant publication ; ils changent souvent.
- Ne citer un fait sur un modèle ou une règle qu'avec sa source (`references/cadre.md`).
- Préparer n'est pas publier.

## Limites et liens

- Ne rédige pas le calendrier éditorial ni les textes complets des posts : skill marketing `planifier-contenus-sociaux` (série marketing-skills, s'il est installé).
- Production d'images : `rendu-esquisse`, `avant-apres-renovation`, `variantes-materiaux-lumiere`, `habiller-image`, `planche-presentation`.
- Contrôle final : `controler-image-ia`.
