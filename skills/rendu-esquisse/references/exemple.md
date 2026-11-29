# Exemple fictif — maison-atelier, croquis au feutre vers image d'intention

> **Exemple fictif.** L'agence, le client, le projet et les fichiers sont inventés pour illustrer la méthode. Aucune image réelle n'est utilisée ; les images sont décrites en texte.

## Entrée fournie par l'utilisateur

« Agence fictive *Atelier Brume*. Projet : maison-atelier pour une céramiste, sur un terrain en pente douce en bord de bourg. J'ai un croquis au feutre en perspective (scanné), vue depuis le chemin d'accès. Je le montre à la cliente lundi, j'ai Gemini avec génération d'images. Matériaux pensés : bardage bois vertical et toiture monopente en bac acier. »

Questions bloquantes posées (en une fois) :
1. Photoréaliste ou dessin rendu ? → « Je ne sais pas. »
2. Pouvez-vous confirmer les volumes et les baies visibles sur le croquis ? → réponse ci-dessous.
3. L'image sera-t-elle publiée ? → « Non, seulement pour la cliente. »

Réponse 2 (déclarée, confirmée sur le croquis) : deux volumes de plain-pied accolés ; volume « atelier » à gauche, plus haut, toiture monopente qui monte vers la gauche, une grande baie vitrée verticale en façade et une porte pleine ; volume « habitation » à droite, plus bas, toiture monopente qui monte vers la droite, deux fenêtres carrées. Pas d'étage. Pas de terrasse dessinée.

---

## Livrable (extraits)

# Rendu d'esquisse — Maison-atelier « Clos des Argiles » — vue depuis le chemin — 29/11/2026

**Finalité** : client (non publié). **Outil** : Gemini (Nano Banana 2.1 affiché, déclaré).
**Niveau de réalisme** : aquarelle légère sur base de rendu — raison : phase esquisse, cliente non spécialiste, matériaux encore ouverts (recommandation).

### 1. Fiche de cadrage
| Élément | Contenu | Statut |
|---|---|---|
| Base | Croquis feutre scanné, contraste renforcé, annotation « atelier » effacée | Observé |
| Images jointes | Image 1 : croquis, seule référence de géométrie | Déclaré |
| Contexte | Pente douce, prairie, bord de bourg ; aucun voisin dessiné → aucun voisin ajouté | Déclaré |
| Matériaux | Bardage bois vertical ; bac acier ; menuiseries : non précisées → « aluminium gris foncé » | Hypothèse (à valider lundi) |
| Orientation du terrain | Inconnue → lumière diffuse neutre | **À relever** |

### 2. Liste de conservation
- Deux volumes de plain-pied, aucun étage.
- Volume gauche (atelier), plus haut : monopente montant vers la gauche ; une grande baie vitrée verticale et une porte pleine.
- Volume droit (habitation), plus bas : monopente montant vers la droite ; exactement deux fenêtres carrées.
- Aucune terrasse, pergola, balcon ni lucarne.
- Cadrage, point de vue depuis le chemin, format du croquis.

### 3. Plan de passes
| Passe | Seul changement | Départ |
|---|---|---|
| 1 | Croquis → rendu réaliste, matériaux, lumière neutre (3 variantes) | Base |
| 2 | Abords : prairie fauchée, chemin en stabilisé | Variante retenue |
| 3 | Traitement aquarelle légère | Image passe 2 |

### 4. Prompt passe 1 — variante Nano Banana (outil disponible)
```
Transforme ce croquis au feutre d'une maison-atelier de plain-pied en photographie d'architecture réaliste, destinée à présenter une intention à une cliente.
Garde exactement la géométrie du croquis : deux volumes de plain-pied accolés, sans étage ; à gauche le volume de l'atelier, plus haut, avec une toiture monopente qui monte vers la gauche, une grande baie vitrée verticale et une porte pleine ; à droite le volume d'habitation, plus bas, avec une toiture monopente qui monte vers la droite et exactement deux fenêtres carrées. Le terrain devant la maison est une prairie en pente douce, sans terrasse. Même cadrage et même format que le croquis.
Ajoute seulement les matériaux : bardage en lames de bois verticales, finition naturelle, intact et neuf ; couverture en bac acier gris anthracite ; menuiseries en aluminium gris foncé à profils fins.
Vue à hauteur d'œil depuis le chemin, verticales droites, lumière de jour douce sous un ciel voilé.
Les parties que le croquis ne montre pas restent sobres. L'image ne comporte aucun texte, logo ni filigrane. Propose trois variantes.
```
Variante ChatGPT (fournie pour mémoire, même contenu en blocs LIVRABLE / BASE / À CONSERVER STRICTEMENT / CHANGEMENT / MATÉRIAUX / CAMÉRA / LUMIÈRE / CONTRAINTES, cf. `prompts.md`).

### 5. Contrôle passe 1 (variante 2 retenue, décrite par l'utilisateur)
| ID | Attendu | Constaté | Statut |
|---|---|---|---|
| F1 | Plain-pied | Plain-pied | OK |
| F2 | Atelier : 1 baie + 1 porte ; habitation : 2 fenêtres | Idem (compté par l'utilisateur) | OK |
| F5 | Monopentes opposées | Conformes | OK |
| F6 | Aucune terrasse | **Terrasse bois avec pergola devant l'habitation** | **Écart (B)** |
| F11 | Aucun texte | Aucun | OK |

Verdict : **à corriger**, passe 1 sur F6. Consigne (Nano Banana) :
```
À partir de l'image fournie, modifie uniquement l'avant du volume d'habitation : la prairie en pente douce arrive directement au pied de la façade, comme sur le croquis.
Garde tout le reste exactement identique : deux volumes de plain-pied sans étage ; atelier à gauche, plus haut, monopente montant vers la gauche, une grande baie vitrée verticale et une porte pleine ; habitation à droite, plus basse, monopente montant vers la droite, exactement deux fenêtres carrées ; bardage bois vertical ; bac acier gris anthracite ; même cadrage, même lumière, même composition. L'image ne comporte aucun texte ni logo.
```
Correction : terrasse retirée, reste inchangé (contrôle F1–F11 OK). Passes 2 et 3 réalisées et contrôlées sans écart.

### 6. Conformité et mentions
| Point | Statut | Action |
|---|---|---|
| C-CLI-1 mention | À faire | Ci-dessous |
| C-CLI-2 information de la cliente | À faire | Phrase dans la présentation |
| C-CLI-3 pas d'embellissement | OK | Pas de voisinage ni de vue inventés |
| C-TR-1 compte | À vérifier | Compte Google professionnel ? |

Mention : « Image d'intention, non contractuelle. Réalisée avec l'aide d'un outil d'intelligence artificielle à partir du croquis de l'agence. Menuiseries et teintes à valider. » — sous l'image.

### 7. Entrée d'archive (extrait)
| ID | Outil | Images d'entrée | Prompts | Fichier | Contrôle | Décision |
|---|---|---|---|---|---|---|
| CDA-20261129-1 | Gemini, Nano Banana 2.1 (déclaré) | Image 1 : croquis agence | Passes 1, 1bis (F6), 2, 3 | cda-chemin-p3.png | OK | Utilisable (client) |

### 8. À relever et hypothèses
- Orientation du terrain (lumière à ajuster ensuite).
- Menuiseries aluminium gris foncé : hypothèse à valider avec la cliente.
