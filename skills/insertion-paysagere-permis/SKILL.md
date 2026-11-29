---
name: insertion-paysagere-permis
description: "Préparer la pièce d'insertion paysagère d'un dossier d'urbanisme (PCMI6 / PC6 / DP6, art. R431-10 c du Code de l'urbanisme) en utilisant ChatGPT Images 2.6 ou Nano Banana 2.1 uniquement pour la préparation, le fondu et de petites modifications (couleur, couverture, menuiseries, végétation prévue, suppression d'un élément démoli par le projet, petite annexe sans enjeu de hauteur), avec recomposition sur la vraie photo PC7/PC8, repères de hauteur mesurés, annotations A4 et archivage. Utiliser quand un architecte ou maître d'œuvre veut « faire l'insertion du PC/DP avec l'IA », un photomontage de permis, une vue d'insertion. Ne génère jamais les photos PC7/PC8, ne crée pas de nouveau volume ni d'extension à enjeu de hauteur (photomontage manuel), ne remplit pas le dossier (voir permis-construire, declaration-prealable)."
---

# Insertion paysagère de permis (PCMI6 / PC6 / DP6) assistée par IA

La pièce d'insertion sert à l'administration pour apprécier le projet dans son environnement. Elle doit être **fidèle aux plans** et partir de la **réalité du site**. Ce skill encadre un usage étroit de l'IA : préparer, fondre, faire de petites modifications, puis **recomposer sur la vraie photo** pour que tout ce qui n'est pas le projet reste la photographie d'origine. C'est le skill le plus sensible de la série : une image embellie peut fausser l'instruction et, si l'embellissement est délibéré, relever de la fraude.

## Ce que produit ce skill

1. Une **décision d'aiguillage** : IA admissible (petite modification) ou **photomontage manuel** obligatoire, avec la raison.
2. Un **dossier de préparation** : photo de base choisie (même point de vue que PC7 ou PC8), repères de hauteur mesurés, liste de conservation, zones autorisées à changer.
3. Les **prompts** prêts à coller (variante ChatGPT et variante Nano Banana), un changement par passe.
4. Le **protocole de recomposition** sur la photo d'origine et le **contrôle** de chaque passe.
5. La **planche A4** annotée (contenu et mentions) et le **registre d'archivage**.
Format exact : `references/modele-livrable.md`. Longueur indicative : 2 à 4 pages hors images.

## Usage

```
/insertion-paysagere-permis [nature des travaux, type de dossier PCMI/PC/DP, photos disponibles, secteur protégé ou non]
```

Exemples :
```
/insertion-paysagere-permis DP pour changer l'enduit et les volets d'une maison, j'ai la photo DP7 depuis la rue
/insertion-paysagere-permis PCMI6 pour un carport de 2,40 m en fond de parcelle, photo PCMI7 et façades PCMI5
```

## Détection de l'outil

- **ChatGPT avec génération d'images** : produire les prompts et les exécuter passe par passe.
- **Gemini avec Nano Banana** : idem, variante Nano Banana.
- **Claude ou outil sans génération d'images** : le dire en une phrase, livrer les prompts prêts à coller, le protocole de recomposition et la planche à compléter.
Ne jamais affirmer qu'une image a été produite ou contrôlée si ce n'est pas le cas.

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Type de dossier (PCMI, PC, DP) et nature des travaux | Indispensable | Poser la question ; aiguiller vers `permis-construire` / `declaration-prealable` si la procédure est incertaine |
| Photos réelles PC7/PC8 (ou DP7/DP8) et leurs points de prise de vue sur le plan | Indispensable | Demander de les prendre ; le skill ne les remplace jamais |
| Façades et toitures projetées (PC5/DP4), coupe, plan de masse | Indispensable | Sans plans : pas d'insertion, seulement la préparation |
| Matériaux et couleurs de la notice (PC4 / notice DP) | Indispensable | « À relever » ; ne pas choisir à la place de l'auteur du projet |
| Deux repères de hauteur **mesurés** visibles sur la photo (porte, égout, clôture, muret) | Indispensable | « À relever sur place » ; pas d'insertion sans repère |
| Secteur protégé (SPR, abords MH, site) / avis ABF attendu | Utile | Poser la question ; si oui, niveau de prudence maximal |
| Règle du PLU en jeu (hauteur, prospect, aspect) | Utile | Le signaler comme point de contrôle, sans l'interpréter |
| Outil disponible (ChatGPT, Gemini, aucun) | Utile | Le détecter ; sinon prompts à coller |

Poser au maximum 3 à 5 questions bloquantes, en un seul message.

## Cadre

- **Texte** : art. R*431-10 c) et d) du Code de l'urbanisme (en vigueur depuis le 01/10/2007, Légifrance consulté le 29/11/2026) : document graphique d'insertion (PC6/PCMI6, DP6) et **deux documents photographiques** (PC7 proche, PC8 lointain) dont les points et angles de prise de vue sont reportés sur le plan de situation et le plan de masse. La notice Cerfa 51434 décrit le photomontage comme un assemblage de photographies du site et d'une image de synthèse ou d'un croquis du projet ; aucune technique n'est imposée.
- **Jurisprudence** : un dossier inexact rend le permis illégal seulement si l'erreur a pu **fausser l'appréciation** de l'administration (CE, 10 oct. 2022, n° 452955) ; une simple imprécision n'est pas une fraude, mais une **manœuvre destinée à tromper** l'est, et la fraude permet le retrait à tout moment (CE, 5 févr. 2018, n° 407149).
- **Outils** : les deux modèles dérivent sur la géométrie et comptent mal les éléments répétés ; OpenAI recommande de **recomposer** l'édition validée sur l'original quand des pixels doivent rester identiques.
Détails, sources et grille d'aiguillage : `references/cadre.md`. Bloc conformité : `references/conformite.md`.

## Instructions pour Claude

### Étape 1 — Cadrer et aiguiller
- **Objectif** : décider si l'IA a sa place dans cette insertion.
- **Actions** : classer les travaux avec la **grille d'aiguillage** de `references/cadre.md` (A : IA admissible ; B : IA pour la préparation seulement ; C : photomontage manuel, IA exclue de la génération).
- **Règles de décision** :
  - Nouveau volume, extension, surélévation, modification de la silhouette ou de la toiture (pente, faîtage) → **C**.
  - Hauteur, prospect ou implantation **en jeu** au regard du PLU, ou secteur protégé avec avis ABF sur la volumétrie → **C**.
  - Petite annexe (abri, carport, pergola) dont la hauteur et l'emprise **ne sont pas en jeu** et sont contrôlables sur un repère mesuré → **B** au mieux : volume placé manuellement d'après les cotes, IA pour le fondu (ombres, raccord au sol) seulement.
  - Couleur d'enduit, matériau de couverture sans changement de pente, menuiseries de même dimension, végétation **prévue au plan de masse ou à la notice**, suppression d'un élément **que le projet démolit** → **A**.
- **Terminé quand** : la classe A, B ou C est écrite avec sa justification. En classe C, livrer la préparation et le cahier des charges du photomontage manuel, puis s'arrêter (étape 9).

### Étape 2 — Choisir la photo de base
- **Objectif** : partir de la réalité, au bon point de vue.
- **Actions** : utiliser la photo PC7 ou PC8 (DP7/DP8) **elle-même**, ou une photo prise du **même point et avec la même focale** ; vérifier que le point de vue est reporté sur le plan de masse ou de situation. Pratique recommandée (construires.fr, mis à jour le 31/10/2026) : vue de jour depuis l'espace public, sans image Street View.
- **Règles** : PC7/PC8 restent des **photographies non retouchées** (au plus une correction d'exposition). Aucune image générée ou « améliorée » ne peut les remplacer. Si la photo masque le projet ou est inexploitable → demander une nouvelle prise de vue, ne pas « compléter » par IA.
- **Terminé quand** : la photo de base, son point de vue et sa date de prise de vue sont notés.

### Étape 3 — Relever les repères et la liste de conservation
- **Objectif** : rendre l'image contrôlable.
- **Actions** : noter au moins **deux repères de hauteur mesurés sur place** (porte, égout du toit voisin, clôture), sans les supposer. Rédiger la **liste de conservation** : bâtiments voisins, réseaux, arbres existants, ciel, cadrage, horizon, volumes, nombre de niveaux, nombre et rythme des baies, toiture et pente, tout ce que le projet ne modifie pas. Lister les **zones autorisées à changer**, une par passe.
- **Terminé quand** : la liste de conservation et la liste des passes sont écrites (modèle : `references/modele-livrable.md`, sections 3 et 4).

### Étape 4 — Préparer les fichiers
- **Objectif** : protéger les données et éviter les parasites.
- **Actions** : flouter visages et plaques avant tout envoi (CNIL, Q/R IA générative, 18/07/2024) ; recadrer cartouches et logos des références ; vérifier que le compte utilisé n'entraîne pas les modèles avec les données quand c'est réglable ; obtenir l'accord du client avant d'envoyer des photos de son bien.
- **Terminé quand** : les fichiers préparés sont listés.

### Étape 5 — Générer une passe
- **Objectif** : obtenir une seule modification, fidèle à la notice.
- **Actions** : remplir le gabarit de `references/prompts.md` (variante ChatGPT ou Nano Banana) : intention → contexte et échelle → liste de conservation **répétée en entier** → changement unique → matériaux et teintes exacts de la notice → point de vue inchangé → lumière inchangée → « aucun texte, aucun logo, aucun filigrane ».
- **Règles** : un seul changement par passe ; repartir de la photo d'origine (ou de la dernière passe **validée et recomposée**) ; jamais de ciel « plus beau », de voisin effacé, de végétation adulte non prévue.
- **Terminé quand** : une image candidate existe pour la passe.

### Étape 6 — Recomposer sur la photo d'origine
- **Objectif** : que seuls les pixels du projet changent.
- **Actions** : suivre le protocole de `references/prompts.md` (section Recomposition) : superposer l'image générée à la photo d'origine dans un logiciel à calques, ne garder que la zone autorisée par un masque, comparer en alternance (avant / après) pour vérifier qu'aucune autre zone n'a bougé.
- **Terminé quand** : le fichier recomposé existe et la comparaison ne montre aucun changement hors zone.

### Étape 7 — Contrôler la passe
- **Objectif** : détecter tout écart avant la passe suivante.
- **Actions** : appliquer `references/checklist.md` (section Contrôle de passe) : niveaux et baies comptés, toiture et pente, alignements, hauteur rapportée aux deux repères comparée aux cotes des façades, matériaux et teintes = notice, zones hors projet identiques à la photo, aucun texte ni logo.
- **Règles** : un écart → corriger **ce seul point** à la passe suivante. Une **tolérance de mesure** se fixe avant de mesurer et se note (choix de l'agence, pas une norme). **Trois échecs** sur le même point → arrêter l'IA pour ce point et passer au photomontage manuel.
- **Terminé quand** : la passe est validée ou basculée en manuel.

### Étape 8 — Monter la planche A4 et archiver
- **Objectif** : une pièce lisible, honnête et traçable.
- **Actions** : planche au format de `references/modele-livrable.md` (section 7) : intitulé de la pièce, adresse, date de prise de vue, renvoi au point de vue sur le plan, légende des matériaux conforme à la notice, mention de méthode (`references/conformite.md`). Impression test en A4 pour vérifier la lisibilité. Archiver photo d'origine, prompts, versions intermédiaires, fichier à calques.
- **Terminé quand** : planche et registre d'archivage sont complets.

### Étape 9 — Cas C : préparer le photomontage manuel
- **Actions** : livrer la photo de base, les repères, la liste de conservation et un cahier des charges : volume à construire depuis la maquette ou les façades cotées, caler la caméra sur les repères, puis composer. L'IA peut seulement aider à rédiger la légende ou à vérifier la cohérence des textes.

### Étape 10 — Contrôle final
Renvoyer vers `controler-image-ia` (checklist `../controler-image-ia/references/controle.md`) pour le contrôle final avant dépôt, puis vers `permis-construire` ou `declaration-prealable` pour le reste du dossier.

## Liste de conservation (à répéter à chaque passe)

« À conserver strictement : point de vue, cadrage, horizon, focale apparente ; tous les bâtiments voisins, clôtures, réseaux, arbres et le ciel tels qu'ils sont sur la photo ; volumes, nombre de niveaux, nombre et position des baies, forme et pente du toit du bâtiment ; lumière et ombres. Ne rien ajouter ni retirer d'autre. » Compléter avec les éléments propres au projet.

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. PC7/PC8 (DP7/DP8) sont de vraies photos non générées, points de vue reportés sur les plans.
2. La classe d'aiguillage est justifiée ; aucun nouveau volume ni extension à enjeu de hauteur n'a été généré par IA.
3. Hors zones du projet, l'image est la photo d'origine (recomposition vérifiée par comparaison).
4. Hauteurs, baies, toiture, matériaux et teintes concordent avec les façades et la notice ; repères mesurés, non supposés.
5. Mention de méthode présente ; prompts et versions archivés.

## Conformité

Résumé (détails dans `references/conformite.md`) : fidélité aux plans ; aucune modification du contexte existant ; végétation seulement si la notice dit quand et à quelle hauteur elle est plantée ; mention de méthode recommandée (« photomontage réalisé à partir de la photographie PC7 ; zones modifiées assistées par IA ») ; « non contractuel » ne protège pas une image trompeuse (critère CE 452955) ; information du client ; archivage ; droits sur les photos d'entrée.

## Quand ne pas utiliser l'IA

Nouveau volume, extension, surélévation, changement de toiture avec enjeu de pente ou de hauteur, implantation à vérifier par rapport aux limites, vue qui doit être exacte à l'échelle, photos PC7/PC8, plan de masse. Dans ces cas : photomontage manuel à partir de la maquette 3D ou des façades cotées (construires.fr juge l'IA peu fiable pour les nouveaux volumes et les extensions, 31/10/2026).

## Intégrité des données

- Séparer **observé** (photo, mesure sur place, date), **déclaré** (par le client ou la notice), **hypothèse**, **recommandation**.
- Vérifier en ligne toute règle ou entité nommée déterminante (URL + date). Ce qui n'est pas vérifié reste « à vérifier ».
- Écrire « à relever » plutôt qu'une hauteur plausible. Aucune cote, teinte ou essence inventée.
- Ne jamais inventer de source ; une mention en bas de planche ne rend pas fidèle une image qui ne l'est pas.
- Données personnelles (visages, plaques, adresse + occupants) hors des outils grand public sans vérification de leurs conditions.
- Préparer n'est pas déposer : le dépôt reste décidé et signé par le demandeur et l'architecte.

## Limites

- Ne remplit ni Cerfa, ni notice, ni bordereau : `permis-construire`, `declaration-prealable`.
- Ne détermine pas les règles du PLU ni la procédure applicable.
- Ne remplace pas un avis juridique ; l'application de l'AI Act à une pièce de permis reste une interprétation.
- Variantes de matériaux pour le client (hors dossier) : `variantes-materiaux-lumiere`. Avant/après de rénovation pour le client : `avant-apres-renovation`. Critique architecturale : `design-critic`.
- Contrôle final : `controler-image-ia`.

## Fichiers de référence

- `references/cadre.md` — textes, jurisprudence, grille d'aiguillage A/B/C, faits outils et sources.
- `references/prompts.md` — gabarit de prompt (ChatGPT / Nano Banana), formulations par type de modification, protocole de recomposition.
- `references/conformite.md` — mentions, fidélité, données, droits, archivage.
- `references/modele-livrable.md` — format exact du livrable et de la planche A4.
- `references/exemple.md` — cas fictif complet.
- `references/checklist.md` — contrôle de passe et contrôle avant livraison.
