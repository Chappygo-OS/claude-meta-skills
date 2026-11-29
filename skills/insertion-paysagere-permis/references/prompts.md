# Prompts et recomposition — insertion paysagère

Les prompts peuvent être rédigés en français : Google indique fr-FR parmi les langues les mieux prises en charge (docs AI Studio, consultées le 29/11/2026). Un prompt = **une seule modification**.

## 1. Gabarit commun (ordre fixe)

```
[INTENTION] Retouche photographique documentaire pour une pièce de permis (insertion du projet).
Il ne s'agit pas d'une image publicitaire : fidélité stricte à la photo et aux plans.

[CONTEXTE ET ÉCHELLE] Photo de jour prise depuis [rue / point public], [maison / bâtiment] de [n] niveaux,
repères visibles : [porte d'entrée de X,XX m mesurée], [égout du toit voisin à X,XX m mesuré].

[À CONSERVER STRICTEMENT] Point de vue, cadrage, horizon et focale apparente ; tous les bâtiments voisins,
clôtures, réseaux, arbres et le ciel exactement comme sur la photo ; volumes, nombre de niveaux,
nombre et position des baies, forme et pente du toit ; lumière, ombres, saturation. [Éléments propres au projet.]

[CHANGEMENT UNIQUE] Modifier uniquement [élément précis et localisé] : [état actuel] → [état projeté].

[MATÉRIAUX] [Matériau exact de la notice : ex. enduit minéral gratté fin, teinte « ton pierre » référence [à relever]].

[CAMÉRA] Aucun changement de point de vue, de cadrage ni de ratio.

[LUMIÈRE] Identique à la photo d'origine (même heure, même direction des ombres).

[SORTIE] Même taille et même ratio que la photo d'origine. Aucun texte, aucun logo, aucun filigrane.
Ne rien ajouter ni retirer d'autre.
```

## 2. Variante ChatGPT (Images 2.6)

- Importer la photo de base. Pour une zone précise, utiliser l'outil **Sélection** de l'éditeur ou annoter la zone ; vérifier ensuite le débordement, car OpenAI indique que la sélection « n'est pas toujours précise ».
- Formulation recommandée par OpenAI : « change only X … do not change anything else », puis la liste des invariants. **Répéter la liste de conservation à chaque tour** : elle dérive sinon.
- Une image de référence (échantillon de matériau) se numérote et reçoit un rôle : « Image 1 : photo du site (base, à conserver). Image 2 : échantillon d'enduit, utiliser seulement la teinte et le grain. »
- Ne pas monter la qualité en espérant plus de fidélité : OpenAI indique qu'une qualité plus haute ne garantit pas un meilleur résultat.
- Le nombre maximal d'images d'entrée dans ChatGPT 2.6 n'est pas publié (**à vérifier**).

Exemple (classe A, couverture) :
```
Image 1 : photo du site, base à conserver. Image 2 : échantillon de tuile, utiliser seulement la teinte et la forme.
Modifier uniquement la couverture de la maison au centre : tuiles mécaniques rouges → tuiles plates ton brun
(Image 2). Garder exactement la même pente, le même faîtage, les mêmes rives, gouttières et cheminée.
[Liste de conservation complète.] Aucun texte, aucun logo, aucun filigrane. Ne rien changer d'autre.
```

## 3. Variante Nano Banana (2.1, Gemini)

- Gabarit d'édition Google : « En utilisant l'image fournie, modifie uniquement [élément] en [nouvel état] ; garde tout le reste exactement identique, en préservant le style, la lumière et la composition d'origine. »
- Google conseille des **descriptions positives** (« ciel identique à la photo ») plutôt qu'une liste de « pas de… » ; garder malgré tout la ligne finale « aucun texte, aucun logo ».
- Références numérotées avec rôle (jusqu'à 14 images au total en 2.1). Décrire aussi en mots les détails critiques de l'image à préserver.
- La sortie garde par défaut le ratio de l'entrée : ne pas demander d'autre format.
- NB 2.1 peut confondre gauche et droite (fiche modèle citée par archivinci.com, 30/10/2026) : désigner l'élément par sa position **et** par un repère visible (« la fenêtre au-dessus de la porte d'entrée »).

Exemple (classe A, enduit) :
```
En utilisant l'image fournie (photo du site), modifie uniquement l'enduit de la façade principale de la maison
au centre — celle qui porte la porte d'entrée bleue — : enduit blanc cassé actuel → enduit minéral gratté fin,
teinte sable clair. Les fenêtres, volets, appuis, la porte, la toiture, le muret et tous les bâtiments voisins
restent exactement identiques ; même lumière, mêmes ombres, même cadrage. Aucun texte ni logo dans l'image.
```

## 4. Formulations par type de modification (classe A)

| Modification | Précisions à donner | Piège connu |
|---|---|---|
| Couleur d'enduit / bardage | Teinte et finition de la notice ; nommer les éléments qui gardent leur couleur (menuiseries, appuis) | Le modèle recolore aussi les voisins ou les menuiseries |
| Couverture | Même pente, faîtage, rives, cheminée, gouttières | Changement de pente ou de débord |
| Menuiseries | Même nombre, mêmes dimensions, même position ; seule la couleur ou le matériau change | Baie ajoutée ou décalée (erreurs de comptage) |
| Végétation prévue | Essence, hauteur **à la plantation** déclarée dans la notice, position du plan de masse | Arbres adultes qui masquent le projet |
| Suppression d'un élément démoli | Désigner l'élément ; demander de restituer ce qui est **réellement** derrière s'il est visible sur une autre photo, sinon le signaler | Le modèle invente un arrière-plan ; à signaler dans la mention de méthode |

## 5. Classe B : annexe placée à la main

1. Construire le volume de l'annexe (maquette simple ou dessin coté) et le placer sur la photo dans un logiciel à calques, à l'échelle des deux repères mesurés.
2. Demander à l'IA **seulement** : « harmonise la lumière, l'ombre portée et le raccord au sol de l'objet ajouté ; ne modifie ni sa forme ni ses dimensions ; ne modifie rien d'autre ».
3. Recomposer et contrôler la hauteur de l'annexe sur les repères. Si la forme a bougé → revenir au placement manuel.

## 6. Recomposition sur la photo d'origine (obligatoire)

Principe OpenAI : là où des pixels doivent rester identiques, recomposer l'édition validée sur l'original plutôt que faire confiance au prompt.

1. Ouvrir la photo d'origine (calque du bas) et l'image générée (calque du haut) dans un logiciel à calques ; vérifier qu'elles ont **la même taille** — sinon redimensionner l'image générée et caler sur au moins deux points fixes (angle de toiture voisine, poteau).
2. Ajouter un masque au calque généré : ne laisser visible **que la zone autorisée** de la passe, avec un léger fondu sur le contour.
3. Comparer en alternance (masquer / afficher le calque) ou en mode « différence » : hors zone, l'image doit être identique à la photo.
4. Enregistrer le fichier à calques (archive) et un export aplati (planche).
5. Passe suivante : partir de cet export recomposé, pas de l'image générée brute.

## 7. Registre d'archivage (une ligne par passe)

| N° passe | Date | Outil et modèle | Fichier d'entrée | Prompt (texte intégral) | Fichier de sortie | Résultat du contrôle | Décision |
|---|---|---|---|---|---|---|---|
