# Prompts — variantes de matériaux et de lumière

Un prompt par variante, toujours appliqué à l'**image mère V00**. Seul le bloc [CHANGEMENT] varie d'une variante à l'autre.

## 1. Gabarit commun (ordre fixe)

```
[INTENTION] Variante d'une image d'architecture déjà validée, pour une grille de comparaison
[de matériaux / de conditions] destinée à [client / concours / réseaux].

[CONTEXTE ET ÉCHELLE] [Maison / bâtiment] de [n] niveaux, [description courte], vue [depuis…].

[À CONSERVER STRICTEMENT] Cadrage, ratio, horizon et point de vue ; volumes, [n] niveaux, [n] baies à leur place,
forme et pente des toitures ; [menuiseries gris anthracite] ; [autres façades : enduit blanc cassé] ;
végétation, sol, personnages et véhicules tels qu'ils sont. Ne rien ajouter ni retirer d'autre.

[CHANGEMENT] [Bloc unique, voir sections 4 et 5.]

[CAMÉRA] Aucun changement de point de vue, de cadrage ni de ratio.

[LUMIÈRE] [Identique à l'image d'origine] ou [condition décrite dans le bloc changement].

[SORTIE] Même taille et même ratio que l'image d'origine ; photoréaliste ; aucun texte, aucun logo,
aucun filigrane.
```

## 2. Variante ChatGPT (Images 2.6)

- Repartir de V00 à chaque variante : nouvelle conversation ou réimport explicite de V00 (« Utilise uniquement l'image V00 jointe comme base, pas les images précédentes »).
- Variante de matériau localisée : **Sélection** ou annotation sur la zone (façade, soubassement, menuiseries) ; contrôler le débordement.
- « Change only X … do not change anything else » + liste des invariants, répétée à chaque tour (guide OpenAI).
- Imposer le format : un test publié a montré GPT Image 2 compressant un format large vers le carré (archigenai.com, 06/05/2026).
- Un échantillon photographié peut être joint : « Image 2 : échantillon, utiliser seulement la teinte et la texture. »

## 3. Variante Nano Banana (2.1, Gemini)

- « En utilisant l'image fournie, modifie uniquement [élément] en [nouvel état] ; garde tout le reste exactement identique, en préservant le style, la lumière et la composition d'origine. » (gabarit Google).
- Pour les conditions : décrire la scène en phrases (ciel, lumière, sol, végétation) et nommer ce qui reste (couleurs de façade).
- La sortie garde par défaut le ratio de l'entrée : ne pas demander d'autre format.
- Désigner les zones par repère visible (« le soubassement sous la grande baie ») plutôt que par gauche/droite.

## 4. Blocs [CHANGEMENT] — matériaux

```
Remplacer uniquement le bardage de la façade principale (au-dessus du soubassement) par un bardage
[mélèze prégrisé, lames verticales de 12 cm, pose jointive], intact et neuf. Les baies, leurs encadrements,
le soubassement, la toiture et la façade latérale en enduit blanc cassé restent exactement identiques.
```
```
Remplacer uniquement l'enduit des façades par une brique [rouge flammée, appareil en panneresse,
joint gris clair affleurant]. Mêmes baies, mêmes appuis, même toiture, mêmes menuiseries.
```
```
Changer uniquement la couleur des menuiseries extérieures : [gris anthracite] → [vert bronze mat].
Mêmes partitions, mêmes dimensions, même nombre de vantaux. Les façades gardent exactement leur couleur.
```

## 5. Blocs [CHANGEMENT] — conditions

```
Changer uniquement la saison en hiver : arbres caducs sans feuilles, herbe pâle, ciel couvert lumineux,
fine couche de neige sur la toiture et le sol. Les façades gardent exactement leur couleur :
[bardage mélèze naturel brun miel], [enduit blanc cassé]. Mêmes baies, même cadrage.
```
```
Changer uniquement l'heure : crépuscule (heure bleue), ciel bleu profond, éclairage intérieur chaud
dans le séjour du rez-de-chaussée et la chambre de l'étage côté gauche [liste fixe], éclairage extérieur
discret près de l'entrée. Les vitrages reflètent seulement le ciel. Façades et cadrage inchangés.
```
```
Changer uniquement la météo : pluie fine, sol et terrasse mouillés avec reflets doux, ciel gris clair.
Les matériaux restent intacts et neufs, sans traces d'usure. Façades, baies et cadrage inchangés.
```
Pour une série nocturne, garder **la même liste de pièces éclairées** dans toutes les variantes de nuit.

## 6. Correction ciblée (un point à la fois)

```
Sur cette variante, la façade latérale a changé de couleur. Restituer exactement l'enduit blanc cassé
de l'image V00. Ne rien changer d'autre.
```
```
Les vitrages de l'étage reflètent un arbre qui n'existe pas. Les vitrages reflètent seulement le ciel
du crépuscule. Ne rien changer d'autre.
```
Si la correction échoue : régénérer depuis V00 avec le bloc renforcé, ou recomposer.

## 7. Recomposition sur V00

Pour une variante de matériau, ce qui n'est pas concerné doit rester identique à V00 : superposer la variante à V00 dans un logiciel à calques, masquer tout sauf la zone modifiée, comparer en alternance (principe recommandé par OpenAI pour les pixels qui doivent rester identiques). Pour une série de conditions, la recomposition est limitée aux éléments fixes qui ont bougé (baies, menuiseries), car la lumière change partout.

## 8. Registre (une ligne par variante)

| Code | Date | Outil et modèle | Base (doit être V00) | Bloc changement | Prompt intégral | Sortie | Contrôle | Décision |
|---|---|---|---|---|---|---|---|---|
