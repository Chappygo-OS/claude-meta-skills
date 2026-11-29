---
name: controler-image-ia
description: "Contrôler une image architecturale générée ou retouchée par IA (ChatGPT Images, Google Nano Banana / Gemini) avant de l'utiliser : fidélité à la base (niveaux, nombre et rythme des baies, toiture, alignements, échelle, zones qui ne devaient pas changer, texte ou logo parasite), conformité selon la finalité (client, PC6/DP6, PC7/PC8, concours, réseaux), mentions à apposer, entrée d'archive du prompt et des versions, et verdict : utilisable, à corriger avec une consigne ciblée, ou abandonner l'IA pour ce besoin. Utiliser après chaque génération, avant un rendez-vous client, un dépôt de permis, un concours ou une publication. Ne génère pas d'image et ne remplace ni un avis juridique ni la vérification des plans."
---

# Contrôler une image architecturale produite par IA

Les générateurs d'images rendent vite une image séduisante, mais aucun ne garantit la géométrie : un étage en trop, une fenêtre dédoublée, une toiture qui change de pente, un voisin effacé. Ce skill applique une grille de contrôle fixe à l'image, vérifie la conformité selon l'usage prévu, rédige les mentions et l'entrée d'archive, puis tranche. C'est le contrôle final de toute la série d'images architecturales.

## Ce que produit ce skill

- Un **rapport de contrôle** (1 à 2 pages) : identification, tableau de fidélité point par point, bloc conformité, mentions à apposer, verdict motivé.
- Si le verdict est « à corriger » : **une consigne de correction ciblée**, en deux variantes prêtes à coller (ChatGPT et Nano Banana), qui ne traite qu'un seul point.
- Une **entrée d'archive** (prompt, versions, décision) à copier dans le registre de l'agence.
- Format exact : `references/modele-livrable.md`.

## Usage

```
/controler-image-ia [image générée + base de référence] [finalité] [liste de conservation si elle existe] [prompt utilisé]
```

Exemples :
```
/controler-image-ia Voici l'esquisse et le rendu obtenu dans ChatGPT, c'est pour le rendez-vous client de jeudi
/controler-image-ia Photomontage pour la DP6 d'un ravalement, photo d'origine et image Gemini jointes
/controler-image-ia Je n'ai que la description : maison R+1, 4 fenêtres à l'étage, le rendu en montre 5 ?
/controler-image-ia Contrôle la série de 4 vues avant publication LinkedIn
```

## Entrées

| Information | Statut | Si absente |
|---|---|---|
| Image générée ou retouchée (ou sa description précise) | Indispensable | Demander l'image ; à défaut, contrôle **déclaratif** : chaque comptage est « non vérifiable sur description » |
| Base de référence (esquisse, capture de maquette, photo, élévation, plan) | Indispensable | Sans base, pas de contrôle de fidélité : seulement le bloc conformité, verdict « à corriger » au mieux |
| Finalité (client, PC6/DP6, PC7/PC8, concours, réseaux/site, interne) | Indispensable | Poser la question ; elle fixe la sévérité |
| Liste de conservation (« à conserver strictement ») | Utile | La reconstituer depuis la base et la faire valider |
| Prompt(s) utilisé(s), outil et modèle affichés | Utile | « À relever » dans l'archive |
| Numéro de passe et historique des corrections | Utile | Considérer la passe 1 ; compter les passes suivantes |
| Origine et droits des images d'entrée | Utile | Question dans le bloc conformité |
| Règlement du concours (si concours) | Indispensable pour un concours | Verdict suspendu sur C-CON-1 |

Poser au maximum 3 à 5 questions bloquantes, en une seule fois. Questions types : 1) À quoi servira l'image (client, permis, concours, publication) ? 2) Pouvez-vous joindre la base d'origine au même cadrage ? 3) Qu'est-ce qui devait rester strictement identique ? 4) Combien de passes de correction ont déjà été faites sur ce point ? 5) Les photos d'entrée sont-elles les vôtres ou celles du client ?

## Cadre

Le contrôle combine trois familles de sources, résumées dans `references/cadre.md` :

1. **Les guides officiels des éditeurs** : dire ce qui change et ce qui reste, reprendre les invariants à chaque tour car ils dérivent, faire un seul changement par tour, et réintégrer la zone validée dans l'original quand des pixels doivent rester identiques (OpenAI, guide de prompt GPT Image 2.5/2.6 ; Google, guide de génération d'images Gemini, consultés le 29/11/2026).
2. **Les pannes documentées** chez les praticiens : dérive de géométrie, étages en trop, fenêtres dupliquées, éléments déplacés entre les vues, changements de couleur en cascade, texte et logos parasites (sources datées dans `references/cadre.md`).
3. **Le cadre français et européen** : R*431-10 du Code de l'urbanisme (PC6, PC7, PC8), jurisprudence CE 452955 (2022) et 407149 (2018), pratiques commerciales trompeuses (L121-1, L121-2 C. consom.), AI Act art. 50 et lignes directrices de la Commission (20/07/2026), rapport CSPLA (09/07/2026), rapport CNOA sur l'IA (mai 2026), Code de déontologie des architectes (version consolidée au 21/07/2026).

La grille opérationnelle, avec identifiants stables, est `references/controle.md`. Elle est partagée par toute la série.

## Instructions

### Étape 1 — Cadrer le contrôle
- **Objectif** : savoir contre quoi et pour quoi on contrôle.
- **Actions** : identifier la finalité, la base de référence, le mode (visuel ou déclaratif), l'outil et le modèle, le numéro de passe. Lire `references/controle.md` (bloc A).
- **Règles** : finalité PC7/PC8 avec une image générée ou modifiée → verdict immédiat « abandonner l'IA pour ce besoin » (passer à l'étape 6). Une image de style ou de matière n'est jamais une référence de géométrie.
- **Terminé quand** : la finalité, la base et le mode sont écrits en tête du rapport.

### Étape 2 — Établir ou reprendre la liste de conservation
- **Objectif** : disposer d'invariants vérifiables.
- **Actions** : reprendre la liste fournie ; sinon la rédiger depuis la base : nombre de niveaux, baies par façade et par niveau, type de toiture et sens du faîtage, volumes et saillies, cadrage et ratio, zones de contexte, teintes d'origine.
- **Terminé quand** : chaque invariant est formulé de façon comptable ou observable (« R+1 façade sud : 3 fenêtres alignées sur les 3 baies du RDC »), pas « garder le projet ».

### Étape 3 — Contrôler la fidélité (points F1 à F15)
- **Objectif** : détecter tout écart avec la base.
- **Actions** : parcourir le bloc B de `references/controle.md` dans l'ordre. Compter niveau par niveau et baie par baie, de gauche à droite, en nommant chaque élément. Superposer ou basculer base et image pour repérer ce qui a bougé hors de la zone demandée.
- **Règles** :
  - Un comptage qui diffère de la base est confirmé par l'utilisateur avant d'être conclu (les modèles et Claude peuvent mal compter des éléments répétés).
  - En mode déclaratif, ne jamais conclure « conforme » sur un comptage : écrire « non vérifiable sur description » et donner la méthode de comptage à l'utilisateur.
  - Pour PC6/DP6, tout écart de géométrie ou de contexte est bloquant.
- **Terminé quand** : chaque point a un statut OK / Écart / Non vérifiable / Sans objet, et chaque écart est décrit avec sa localisation.

### Étape 4 — Contrôler la conformité selon la finalité
- **Objectif** : savoir si l'image peut être montrée, déposée ou publiée telle quelle.
- **Actions** : appliquer le bloc C de `references/controle.md` correspondant à la finalité, puis les points transversaux C-TR (données, droits, pastiche, paternité).
- **Règles** :
  - Concours sans règlement lu → C-CON-1 « à vérifier », verdict au mieux « à corriger ».
  - Réseaux ou site avec image photoréaliste → mention IA requise (formulée prudemment : lecture de l'AI Act art. 50, à confirmer pour un projet non construit).
  - Un avant/après ou une publication qui laisse croire qu'un projet est réalisé → écart bloquant.
  - « Image non contractuelle » ne corrige jamais une image trompeuse.
- **Terminé quand** : chaque point C applicable est OK, à faire (avec action) ou à vérifier.

### Étape 5 — Rédiger les mentions
- **Objectif** : livrer le texte exact à apposer près de l'image.
- **Actions** : choisir dans `references/cadre.md` (section « Mentions ») la ou les mentions adaptées à la finalité, et indiquer où les placer (sous l'image, dans la légende du post, sur la planche).
- **Règles** : mention visible, au plus tard à la première exposition ; ne pas compter sur les métadonnées C2PA/SynthID, perdues à la capture d'écran.
- **Terminé quand** : chaque mention est rédigée avec son emplacement.

### Étape 6 — Trancher
- **Objectif** : un verdict unique, motivé par les identifiants en échec.
- **Actions** : appliquer l'arbre de décision du bloc D de `references/controle.md`.

| Situation | Verdict |
|---|---|
| Image destinée à servir de photo PC7/PC8/DP7/DP8 | Abandonner l'IA pour ce besoin : photo réelle |
| PC6/DP6 : géométrie non vérifiable contre les plans, nouveau volume, ou contexte existant modifié | Abandonner l'IA : photomontage manuel ou rendu depuis la maquette |
| Besoin exact au pixel ou à l'échelle | Abandonner l'IA : méthode classique |
| Même point bloquant en échec après 3 passes ciblées | Abandonner l'IA pour ce point |
| Au moins un point B en échec, moins de 3 passes | À corriger avec consigne ciblée |
| Seulement des points M | Utilisable avec réserves (corriger pour un permis) |
| Aucun écart, mentions et archive prêtes | Utilisable |

- **Terminé quand** : le verdict cite les identifiants qui le justifient.

### Étape 7 — Écrire la consigne ciblée (si « à corriger »)
- **Objectif** : corriger un seul point sans en abîmer d'autres.
- **Actions** : choisir le point bloquant le plus structurant (ordre : niveaux > volumes > toiture > baies > cadrage > contexte > texte > matériaux). Rédiger la consigne avec les gabarits de `references/cadre.md` (section « Consignes de correction ») : variante ChatGPT et variante Nano Banana, toujours avec la liste de conservation complète.
- **Règles** :
  - Un seul point par consigne. Les autres écarts sont listés « pour les passes suivantes ».
  - Repartir de la dernière image validée ; si l'image a trop dérivé, repartir de la base.
  - Décrire l'état attendu en positif (« la façade sud du R+1 comporte exactement trois fenêtres ») : Google recommande de décrire l'état voulu plutôt que de lister des négations ; OpenAI recommande d'écrire « ne change rien d'autre » et de lister les invariants. Les gabarits combinent les deux.
  - Si des pixels doivent rester identiques (contexte, voisins, photo d'origine) : prévoir la réintégration de la zone corrigée dans l'original avec un calque et un masque.
- **Terminé quand** : la consigne tient en un bloc copiable par outil, et le compteur de passes est mis à jour.

### Étape 8 — Remplir l'entrée d'archive
- **Objectif** : tracer ce qui a été demandé, gardé et rejeté.
- **Actions** : remplir le tableau « Entrée d'archive » du bloc D de `references/controle.md`, y compris pour une image abandonnée.
- **Terminé quand** : aucun champ n'est vide (« à relever » si l'information manque).

### Mode série
Pour plusieurs images d'un même projet : contrôler chaque image avec F1 à F14, puis F15 (cohérence entre les vues) sur l'ensemble ; un seul rapport, un tableau par image, un verdict par image et un verdict de série.

### Si l'outil peut générer
Dans ChatGPT ou Gemini, ne pas lancer la correction sans accord : livrer le rapport et la consigne, puis proposer de l'exécuter. Dans Claude, qui ne génère pas d'images, livrer la consigne prête à coller.

## Livrable

Suivre `references/modele-livrable.md`. Exemple complet et fictif (une baie ajoutée détectée, consigne ciblée, contrôle de la passe 2) : `references/exemple.md`.

## Vérification avant livraison

Passer `references/checklist.md`. Contrôles bloquants :
1. La finalité et la base de référence sont écrites ; le mode (visuel ou déclaratif) est indiqué.
2. F1 et F2 sont comptés élément par élément, ou marqués « non vérifiable sur description » ; aucun « conforme » sur une estimation.
3. Le bloc C de la finalité est entièrement traité, y compris les points transversaux.
4. Le verdict cite les identifiants en échec et suit l'arbre de décision ; pas de « utilisable » sans mentions ni archive.
5. Une consigne de correction ne traite qu'un point et reprend toute la liste de conservation.

## Intégrité des données

- Séparer **observé** (sur l'image), **déclaré** (par l'utilisateur), **hypothèse** et **recommandation**.
- Ne jamais affirmer une fonctionnalité d'outil non documentée ; les noms de modèles se relèvent tels qu'affichés.
- Les points juridiques sont donnés avec leur source ; ce qui est incertain reste « à vérifier » ; ce skill n'est pas un avis juridique.
- « À relever » plutôt qu'une valeur plausible (hauteur, nombre de baies, modèle utilisé).
- Ne pas recopier dans le rapport de données personnelles du client (adresse complète, nom des voisins).
- Contrôler n'est pas publier, déposer ni envoyer.

## Limites

- Ne génère pas et ne corrige pas l'image elle-même : la consigne est exécutée dans l'outil d'images.
- Ne vérifie pas la conformité du projet au PLU ni la complétude d'un dossier : `permis-construire`, `declaration-prealable`.
- Ne critique pas la qualité architecturale du projet : `design-critic`.
- Pour produire les images : `rendu-esquisse`, `avant-apres-renovation`, `insertion-paysagere-permis`, `interieur-ambiance`, `variantes-materiaux-lumiere`, `plan-vers-vue-3d`, `habiller-image`, `planche-presentation`, `images-reseaux-sociaux`.
- Un contrôle visuel ne mesure pas : il ne remplace ni une cote, ni un relevé, ni un rendu depuis la maquette.
