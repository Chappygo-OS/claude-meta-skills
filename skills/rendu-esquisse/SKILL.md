---
name: rendu-esquisse
description: "Transformer une esquisse, une capture SketchUp, Revit ou une maquette de volumes en image d'intention avec ChatGPT (Images 2.6) ou Google Nano Banana (Gemini), sans ajouter d'étage, d'ouverture ni de volume : cadrage de la finalité, liste de conservation, prompts en deux variantes, un changement par passe, contrôle après chaque image et mentions. Utiliser pour un premier rendez-vous client, une réunion de conception, une intention à partager. Succède au skill « rendu-architectural-fidele ». Ne produit ni pièce de permis (voir insertion-paysagere-permis), ni vue à l'échelle, ni document technique."
---

# Rendu d'esquisse : de la base à l'image d'intention

Une esquisse ou une capture de maquette contient déjà la géométrie du projet ; le générateur d'images doit l'habiller (matériaux, lumière, contexte), pas la réinventer. Ce skill prépare la base, fige ce qui ne doit pas bouger, écrit les prompts pour ChatGPT ou Nano Banana, fait avancer l'image une modification à la fois et contrôle chaque résultat avant de le montrer.

## Ce que produit ce skill

- Une **fiche de cadrage** : finalité, base, liste de conservation, ce qui peut changer, rôle de chaque image jointe.
- Un **plan de passes** (2 à 5 passes, une modification par passe) et, pour chaque passe, un **prompt prêt à coller** en variante ChatGPT et en variante Nano Banana.
- Si l'outil disponible génère des images (ChatGPT, Gemini) : les images, chacune suivie de son **contrôle** ; sinon (Claude) : les prompts et le protocole de contrôle.
- Les **mentions** et l'**entrée d'archive**. Format exact : `references/modele-livrable.md`.

## Usage

```
/rendu-esquisse [esquisse ou capture jointe] [finalité] [matériaux et ambiance souhaités] [ce qui est figé]
```

Exemples :
```
/rendu-esquisse Capture SketchUp jointe, maison R+1, enduit chaux et bardage bois, pour le client mardi
/rendu-esquisse Croquis au feutre d'une extension, je veux une ambiance aquarelle, pas du photoréalisme
/rendu-esquisse Vue Revit en mode blanc, petit collectif R+3, 3 variantes de lumière pour la réunion de conception
```

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Base (esquisse, capture SketchUp/Revit/Archicad, maquette de volumes, photo de maquette) | Indispensable | Demander ; sans base, renvoyer vers une recherche d'intention en texte, signalée comme non fidèle |
| Finalité (client, conception interne, concours, réseaux ; permis exclu) | Indispensable | Poser la question ; permis → `insertion-paysagere-permis` |
| Nombre de niveaux, baies par façade, type de toiture | Indispensable | Les relever sur la base et les faire confirmer |
| Matériaux souhaités, nommés précisément | Utile | Matériaux neutres marqués « hypothèse » ; ne pas en inventer de nobles |
| Contexte (rural, urbain, vis-à-vis, orientation, saison, heure) | Utile | Contexte neutre, sans voisins inventés ; signalé |
| Références de style ou de matière (images) | Utile | Travailler sans ; si jointes, leur donner un rôle numéroté |
| Niveau de réalisme voulu (photoréaliste, esquisse rendue, aquarelle) | Utile | Recommandation selon la phase (étape 2) |
| Outil disponible (ChatGPT, Gemini, aucun) | Utile | Détecter ; à défaut, livrer les deux variantes |

Poser au maximum 3 à 5 questions bloquantes, en une seule fois. Questions types : 1) À qui l'image sera-t-elle montrée ? 2) Combien de niveaux et de baies par façade (pour vérification) ? 3) Quels matériaux de façade et de toiture ? 4) Photoréaliste ou dessin rendu ? 5) Disposez-vous de ChatGPT ou de Gemini avec génération d'images ?

## Cadre

Résumé dans `references/cadre.md` :
- **Guides officiels** : Google fournit un gabarit « croquis → photo » (garder les éléments du croquis, ajouter matériaux et détails) et recommande des descriptions narratives, précises sur les matériaux, avec le vocabulaire de prise de vue ; OpenAI recommande de commencer par le livrable, de séparer scène / sujet / détails / contraintes, de dire ce qui change et ce qui reste et de reprendre ces contraintes à chaque tour (guides consultés le 29/11/2026).
- **Choix d'outil** (bench du 29/11/2026, confiance moyenne) : Nano Banana 2.1 en premier pour l'esquisse → rendu (gabarit officiel, conserve le ratio d'entrée, rapide), ChatGPT en alternative, notamment pour les perspectives fuyantes. Aucun test indépendant ne compare encore NB 2.1 et GPT-Image-2.6 en architecture.
- **Règles héritées de « rendu-architectural-fidele »** : figer volumes, niveaux, ouvertures, toiture et cadrage ; n'ajouter ni étage ni ouverture ; si une information manque, la signaler sans inventer de géométrie ; si aucun outil d'image n'est disponible, le dire et fournir un prompt utilisable.
- **Contrôle** : grille commune `../controler-image-ia/references/controle.md`.

## Instructions

### Étape 1 — Cadrer la finalité et le risque
- **Objectif** : savoir si l'IA est le bon outil.
- **Actions** : identifier la finalité et l'outil disponible.
- **Règles** :
  - Pièce de permis (PC6, DP6) → ne pas produire ici ; renvoyer vers `insertion-paysagere-permis`. Photo PC7/PC8 → jamais par IA.
  - Vue devant être exacte à l'échelle ou au pixel, document technique → recommander le rendu depuis la maquette ou le dessin ; ne pas continuer.
  - Outil sans génération (Claude, ChatGPT sans outil image) → le dire ; livrer prompts et protocole.
- **Terminé quand** : finalité, outil et décision « on continue / on renvoie » sont écrits.

### Étape 2 — Choisir le niveau de réalisme
- **Objectif** : éviter qu'une image trop aboutie fige les attentes du client.
- **Règles** :
  - Esquisse, faisabilité, premier rendez-vous → « esquisse rendue » ou aquarelle conseillée : le client comprend que tout n'est pas décidé (des concepteurs rapportent des clients demandant pourquoi le projet ne ressemble pas au rendu : businessofhome.com, 16/10/2026).
  - APS validé, matériaux arrêtés → photoréalisme possible.
  - Photoréalisme destiné à être diffusé → mention IA (étape 8).
- **Terminé quand** : le niveau retenu et sa raison sont écrits.

### Étape 3 — Préparer la base
- **Objectif** : donner au modèle une géométrie lisible et rien d'autre.
- **Actions** : recadrer pour retirer cartouche, logos, textes et cotes (sinon ils réapparaissent dans l'image) ; préférer une vue blanche ou « argile » de la maquette ; traits nets et fermés pour une esquisse ; garder le cadrage définitif. Voir `references/cadre.md` (« Préparer la base »).
- **Règles** : esquisse confuse (traits qui se croisent, volumes ambigus) → la nettoyer ou faire une capture de maquette avant de générer : une base floue produit une géométrie inventée.
- **Terminé quand** : la base est unique, sans texte, au cadrage final.

### Étape 4 — Établir la liste de conservation
- **Objectif** : rendre chaque invariant vérifiable.
- **Actions** : relever sur la base et faire confirmer : niveaux ; baies par façade et par niveau, de gauche à droite ; type de toiture, sens du faîtage, débords ; volumes et saillies ; cadrage et ratio. Lister à part **ce qui peut changer** (matériaux, lumière, ciel, végétation, personnages).
- **Règles** : ce qui n'est pas visible sur la base (façade cachée, matériau non dit) n'est pas inventé : « non représenté » ou matériau neutre marqué hypothèse.
- **Terminé quand** : la liste est écrite en invariants comptables et validée par l'utilisateur.

### Étape 5 — Planifier les passes
- **Objectif** : une seule modification par passe.
- **Actions** : ordre type, à adapter :
  1. Passe 1 : base → image rendue, matériaux principaux, lumière neutre, aucun ajout.
  2. Passe 2 : lumière, heure, saison.
  3. Passe 3 : contexte proche (sol, végétation, clôture).
  4. Passe 4 : personnages et échelle humaine (facultatif).
  5. Passe 5 : style final (aquarelle, esquisse) si demandé.
- **Règles** : en passe 1, demander 2 ou 3 variantes et garder la plus fidèle (dérive possible au premier passage, desktoparchitect.com, 13/06/2026). Chaque passe repart de la dernière image validée.
- **Terminé quand** : le plan de passes est écrit avec, pour chacune, la seule chose qui change.

### Étape 6 — Rédiger les prompts
- **Objectif** : des prompts complets, prêts à coller.
- **Actions** : remplir le gabarit de `references/prompts.md` : intention → contexte et échelle → liste de conservation → changement demandé → matériaux nommés → caméra → lumière → contraintes de sortie. Produire la variante ChatGPT et la variante Nano Banana.
- **Règles** : matériaux nommés précisément (essence, pose, finition, teinte) ; références jointes numérotées avec un rôle ; jamais « à la manière de » un architecte nommé ; terminer par « aucun texte, aucun logo, aucun filigrane ».
- **Terminé quand** : chaque passe a ses deux prompts, la liste de conservation y figure en entier.

### Étape 7 — Générer et contrôler à chaque passe
- **Objectif** : ne jamais empiler une passe sur une image fausse.
- **Actions** : générer (si l'outil le permet), puis appliquer `../controler-image-ia/references/controle.md`, blocs B et D. Consigner le résultat.
- **Règles** :
  - Écart sur un point bloquant → corriger **uniquement ce point** à la passe suivante (gabarit « correction » de `references/prompts.md`).
  - Même point en échec après 3 passes ciblées → arrêter et recommander une méthode classique (rendu depuis la maquette, retouche manuelle).
  - L'image dérive de plus en plus → repartir de la base, pas de la dernière image.
- **Terminé quand** : la dernière image passe le contrôle ou l'abandon est motivé.

### Étape 8 — Conformité, mentions, archive
- **Objectif** : une image montrable sans tromper.
- **Actions** : appliquer le bloc C de `../controler-image-ia/references/controle.md` selon la finalité ; rédiger les mentions ; remplir l'entrée d'archive.
- **Règles** : client → « Image d'intention, non contractuelle » + information sur l'usage de l'IA ; diffusion publique d'une image photoréaliste → « Image générée par IA — projet non réalisé » (lecture prudente de l'AI Act art. 50, à confirmer) ; jamais présenter le projet comme réalisé ; pas de photo personnelle ni de plan confidentiel dans un compte grand public sans en vérifier les conditions.
- **Terminé quand** : mentions et archive figurent dans le livrable.

## Règles de décision essentielles

| Situation | Décision |
|---|---|
| Finalité permis | Renvoyer vers `insertion-paysagere-permis` ; PC7/PC8 jamais par IA |
| Base avec cartouche, cotes ou logo | Recadrer avant de générer |
| Esquisse ambiguë | Clarifier la base, ne pas laisser le modèle trancher |
| Information de géométrie manquante | La signaler, ne pas l'inventer |
| Phase amont, client non spécialiste | Esquisse rendue ou aquarelle plutôt que photoréalisme |
| Plusieurs changements demandés d'un coup | Les répartir en passes |
| Écart bloquant | Corriger ce seul point, liste de conservation reprise |
| 3 échecs sur le même point | Arrêter l'IA pour ce point |
| Aucun outil de génération | Le dire ; livrer prompts + protocole |

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. La finalité n'est pas un permis, ou l'utilisateur a été renvoyé vers le bon skill.
2. La liste de conservation est comptable et figure en entier dans chaque prompt.
3. Une seule modification par passe ; deux variantes de prompt par passe.
4. Chaque image livrée a son contrôle (grille commune) ; aucun écart bloquant non traité.
5. Mentions et entrée d'archive présentes ; aucune fonction d'outil affirmée hors sources.

## Intégrité des données

- Séparer **observé** (sur la base), **déclaré** (par l'utilisateur), **hypothèse** (matériau neutre, contexte supposé) et **recommandation**.
- Ne citer une capacité d'outil qu'avec sa source (voir `references/cadre.md`) ; sinon « à vérifier ».
- « À relever » plutôt qu'une hauteur ou un nombre plausible.
- Pas de données personnelles ni de plans confidentiels dans un outil sans en vérifier les conditions (CNIL, 18/07/2024).
- Préparer n'est pas publier, envoyer ni déposer.

## Limites

- Ne produit ni insertion de permis (`insertion-paysagere-permis`), ni avant/après d'un bâtiment existant (`avant-apres-renovation`), ni vue 3D à partir d'un plan (`plan-vers-vue-3d`).
- Variantes de matériaux ou de lumière sur une image validée : `variantes-materiaux-lumiere`. Intérieurs : `interieur-ambiance`.
- Contrôle final et verdict : `controler-image-ia`.
- Une image générée ne garantit ni précision métrique ni conformité aux plans ; elle ne remplace pas un rendu depuis la maquette.
