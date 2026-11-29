# Gabarits de prompts — avant/après de rénovation

Ordre fixe : **intention → contexte → liste de conservation → changement unique → matériaux → caméra identique → lumière identique → contraintes de sortie**. Joindre toujours la **dernière image validée** (en passe 1 : la photo d'origine). La liste de conservation est recopiée en entier à chaque passe et s'enrichit des travaux déjà validés.

## 1. Bloc de conservation type (à adapter)
```
À CONSERVER STRICTEMENT :
- Même cadrage, même point de vue, même horizon, même format et même taille d'image que la photo.
- Même ciel, même lumière, mêmes ombres, même saison.
- Bâtiment : [n] niveaux ; façade [rue] : RDC de gauche à droite [liste des baies avec taille relative] ; étage [liste] ; aucune baie ajoutée, supprimée, déplacée ou agrandie.
- Toiture : [type, pente, faîtage, débords, cheminée, fenêtres de toit].
- Éléments hors travaux, inchangés même s'ils sont abîmés : [câbles, coffret, descente d'eau, portail, clôture…].
- Contexte inchangé : [maison voisine à gauche, trottoir, arbre, véhicules] .
- Travaux déjà validés : [ex. enduit blanc cassé taloché fin, passe 1].
```

## 2. Passe 1 — surfaces de façade (ITE, enduit, teinte)

### Variante ChatGPT (Images 2.6)
Désigner la façade avec l'outil de sélection de l'éditeur d'image si disponible, puis :
```
LIVRABLE : version « projet » de cette photo pour un avant/après de rénovation, présentation client. Photo réelle, rendu photographique.
CHANGEMENT UNIQUE : modifie uniquement les surfaces de façade du bâtiment principal : isolation par l'extérieur finie par un [enduit minéral taloché fin, teinte blanc cassé légèrement chaud (référence indicative : …)]. [Si l'épaisseur est connue : les tableaux des fenêtres paraissent plus profonds, menuiseries conservées à leur place.]
[Bloc de conservation complet]
Ne change rien d'autre. Matériaux intacts et neufs, sans effet de dégradation. Aucun texte, aucun logo, aucun filigrane.
```

### Variante Nano Banana (Gemini)
```
À partir de la photo fournie, modifie uniquement les surfaces de façade de la maison pour qu'elles soient recouvertes d'un enduit minéral taloché fin de teinte blanc cassé légèrement chaud, comme après une isolation par l'extérieur.
Les fenêtres et la porte restent exactement à la même place, au même nombre et à la même taille : [liste]. La toiture, [les éléments hors travaux], la maison voisine, le trottoir, le ciel, la lumière et les ombres restent exactement identiques à la photo.
Garde le même cadrage et le même format, en conservant le style photographique d'origine. L'image ne comporte aucun texte ni logo.
```

## 3. Passe 2 — menuiseries
```
[ChatGPT] Modifie uniquement les menuiseries (fenêtres et porte-fenêtre) : [aluminium gris anthracite, profils fins, partition : un vantail / deux vantaux selon l'existant]. Chaque baie garde exactement sa position, ses dimensions et son nombre : [liste]. La porte d'entrée [reste identique / devient …].
[Bloc de conservation complet, avec « enduit blanc cassé validé en passe 1 »]. Ne change rien d'autre. Aucun texte, aucun logo, aucun filigrane.
```
```
[Nano Banana] À partir de l'image fournie, remplace uniquement les fenêtres par des menuiseries en aluminium gris anthracite à profils fins, chacune exactement à la même place et aux mêmes dimensions qu'avant, y compris [la petite fenêtre de la salle d'eau, plus petite que les autres]. Garde tout le reste exactement identique : l'enduit blanc cassé, la toiture, [éléments hors travaux], la maison voisine, le ciel et la lumière, en conservant la composition d'origine.
```

## 4. Passe 3 — toiture
```
[Nano Banana] À partir de l'image fournie, change uniquement le matériau de couverture pour [des tuiles plates en terre cuite, teinte brun nuancé], avec exactement la même pente, le même faîtage, les mêmes débords et [la même cheminée]. Garde tout le reste exactement identique, en conservant le style et la composition d'origine.
```
Variante ChatGPT : même contenu, introduit par « Modifie uniquement la couverture… Ne change rien d'autre » et suivi du bloc de conservation complet.

## 5. Passe 4 — accessoires
Un accessoire par passe (volets, garde-corps, descentes, éclairage), même structure.

## 6. Avec une référence de matériau
```
Image 1 : photo du bâtiment, référence de la géométrie et du contexte. Image 2 : échantillon d'enduit, référence de texture et de teinte uniquement.
Applique la texture et la teinte de l'image 2 aux surfaces de façade de l'image 1, sans rien changer d'autre à l'image 1.
```
Recadrer l'échantillon pour retirer étiquettes et logos (ils réapparaissent sinon).

## 7. Correction ciblée après contrôle
Gabarits de `../controler-image-ia/references/cadre.md` (section « Consignes de correction ») : un seul point, état attendu en positif, nombre exact, bloc de conservation complet.

## 8. Sans outil de génération (Claude)
Indiquer : « Je ne peux pas générer d'image ici ; collez ces prompts dans ChatGPT ou Gemini en joignant la photo d'origine, puis la dernière image validée à chaque passe. » Livrer les prompts de toutes les passes, le protocole de réintégration et la grille de contrôle.
